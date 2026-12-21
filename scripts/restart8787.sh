#!/usr/bin/env bash
# Manual deployment only; do not combine with systemd process management.
set -Eeuo pipefail
umask 077

APP_DIR=/home/apps/tiangong-work
JAR="$APP_DIR/tiangong-work-service.jar"
CONFIG="$APP_DIR/server.properties"
LOG="$APP_DIR/server.log"
JAVA="${JAVA_BIN:-java}"
HEALTH_URL="${RQ_HEALTH_URL:-http://127.0.0.1:8787/api/health}"
die() { echo "错误：$*" >&2; exit 1; }

for cmd in ss flock curl readlink; do
  command -v "$cmd" >/dev/null || die "缺少命令：$cmd"
done
[[ -r "$JAR" && -r "$CONFIG" && -d "$APP_DIR/lib" ]] || die '请检查 /home/apps 下的 JAR、server.properties 和 lib/。'
[[ -w "$APP_DIR" ]] || die '当前账号无法写入 /home/apps。'
"$JAVA" -version
cd "$APP_DIR"
exec 9>"$APP_DIR/.restart8787.lock"
flock -n 9 || die '另一个重启操作正在执行。'

# Preserve the original password-file behavior; allow a local file as well.
ENV_FILE="${RQ_ENV_FILE:-}"
if [[ -z "$ENV_FILE" ]]; then
  if [[ -f "$APP_DIR/business.env" ]]; then
    ENV_FILE="$APP_DIR/business.env"
  elif [[ -f /etc/tiangong-work/business.env ]]; then
    ENV_FILE=/etc/tiangong-work/business.env
  fi
fi
if [[ -n "$ENV_FILE" ]]; then
  [[ -r "$ENV_FILE" ]] || die "无法读取：$ENV_FILE"
  set -a
  . "$ENV_FILE"
  set +a
fi
# Existing development password supplied by the user. Env/file values take precedence.
export RQ_DB_PASSWORD="${RQ_DB_PASSWORD:-rmpf_dev_tg}"
export RQ_SERVER_CONFIG="$CONFIG"
export RQ_PORT=8787
unset RQ_STORAGE
# Keep the existing RQ_HOST and other connection settings unchanged.

is_app() {
  local pid="$1" exe cwd arg next='' entry
  local -a args=() entries=()
  exe=$(readlink "/proc/$pid/exe" 2>/dev/null) || return 1
  [[ "${exe##*/}" == java ]] || return 1
  while IFS= read -r -d '' arg; do args+=("$arg"); done < "/proc/$pid/cmdline" 2>/dev/null || return 1
  cwd=$(readlink "/proc/$pid/cwd" 2>/dev/null) || cwd=''
  for arg in "${args[@]}"; do
    if [[ -n "$next" ]]; then
      IFS=: read -r -a entries <<< "$arg"
      for entry in "${entries[@]}"; do
        [[ "$entry" == "$JAR" ]] && return 0
        if [[ "$cwd" == "$APP_DIR" && ( "$entry" == tiangong-work-service.jar || "$entry" == ./tiangong-work-service.jar ) ]]; then
          return 0
        fi
      done
      next=''
    fi
    case "$arg" in -cp|-classpath|--class-path|-jar) next=yes ;; esac
  done
  return 1
}

echo '1/3 查找并正常停止本项目的旧进程'
PIDS=()
for proc in /proc/[0-9]*; do
  pid="${proc##*/}"
  if is_app "$pid"; then PIDS+=("$pid"); fi
done
for pid in "${PIDS[@]}"; do
  if is_app "$pid"; then
    echo "停止旧进程：$pid"
    kill -TERM "$pid" || die "无法停止 $pid，请使用原运行账号。"
  fi
done
for ((i=0; i<30; i++)); do
  pending=0
  for pid in "${PIDS[@]}"; do
    if is_app "$pid"; then pending=1; fi
  done
  [[ "$pending" == 0 ]] && break
  sleep 1
done
for pid in "${PIDS[@]}"; do
  if is_app "$pid"; then die "进程 $pid 在 30 秒后仍未停止，请查看日志；未强制杀进程。"; fi
done
LISTENERS=$(ss -H -ltn 'sport = :8787')
[[ -z "$LISTENERS" ]] || die '8787 仍被占用。未停止无法确认身份的进程，请检查端口和服务管理方式。'

echo '2/3 后台启动服务'
nohup "$JAVA" -cp "$JAR:$APP_DIR/lib/*" com.hzbank.work.app.Server \
  >> "$LOG" 2>&1 < /dev/null 9>&- &
NEW_PID=$!
echo "$NEW_PID" > "$APP_DIR/backend8787.pid"

echo '3/3 检查进程和健康接口'
for ((i=0; i<30; i++)); do
  sleep 2
  if ! kill -0 "$NEW_PID" 2>/dev/null; then
    die "启动进程已退出，请查看：tail -n 100 $LOG"
  fi
  if curl --fail --silent --output /dev/null --connect-timeout 2 --max-time 3 "$HEALTH_URL" &&
     kill -0 "$NEW_PID" 2>/dev/null; then
    echo "启动成功：PID=$NEW_PID，端口=8787"
    echo "日志：$LOG"
    echo '健康接口正常；请再从客户端验证业务读写。'
    exit 0
  fi
done
die "进程仍在运行，但健康检查未通过；未自动杀进程。请查看日志：$LOG"
