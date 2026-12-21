#!/bin/sh

# 脚本说明:
#   导出 opencode v2 会话记录。传入的 ID 可以是主会话，也可以是子会话(子会话会自动定位其主会话)；
#   支持一次传入多个会话 ID，逐个会话处理。
#   会话只有两层(主会话 + 其子会话)，每个会话组导出到: 当前目录/<传入的会话ID>/ 下，文件名为 <会话ID>.json。
#
# 用法:
#   传一个:  sh opencode2_export_all.sh ses_abc123
#   传多个:  sh opencode2_export_all.sh ses_abc123 ses_def456 ses_ghi789

set -uex

export OPENCODE_CONFIG="$HOME/.config/opencode-v2/opencode_v2.json"
export OPENCODE_CONFIG_DIR="$HOME/.config/opencode-v2"
export XDG_DATA_HOME="$HOME/.local/share/opencode-v2"
export XDG_CACHE_HOME="$HOME/.cache/opencode-v2"
export XDG_STATE_HOME="$HOME/.local/state/opencode-v2"
export TMPDIR="$HOME/.cache/opencode-v2/tmp"

# opencode 可执行文件与数据库路径
export OPENCODE_BIN=/home/cuixujia/.opencode/bin/opencode2
export OPENCODE_DB=/home/cuixujia/.local/share/opencode-v2/opencode/opencode.db

if [ $# -eq 0 ]; then
    echo "用法: sh $0 <会话ID>(主会话或子会话均可，可传多个)"
    exit 1
fi

OUTPUT_BASE="$(pwd)"

# 汇总信息，每行格式: "会话目录 -> 导出会话数"
SUMMARY=""

for INPUT_ID in "$@"
do
    echo "===== 开始处理会话: $INPUT_ID ====="

    # 定位主会话: 有父取父、无父取自身；查不到即输入不存在
    ROOT_ID=$(sqlite3 "${OPENCODE_DB}" "SELECT CASE WHEN COALESCE(parent_id, '') = '' THEN id ELSE parent_id END FROM session_v2 WHERE id = '${INPUT_ID}';")
    if [ -z "${ROOT_ID}" ]; then
        echo "错误: 数据库中未找到会话 ${INPUT_ID}，跳过"
        echo "============================="
        continue
    fi

    if [ "${ROOT_ID}" = "${INPUT_ID}" ]; then
        echo "判定: 传入的是主会话 -> ${ROOT_ID}"
    else
        echo "判定: 传入的是子会话，已定位到其主会话 -> ${ROOT_ID}"
    fi

    # 收集主会话及其全部子会话 ID(只有两层，查一次即可)
    CHILDREN=$(sqlite3 "${OPENCODE_DB}" "SELECT id FROM session_v2 WHERE parent_id = '${ROOT_ID}';")
    ALL_IDS="${ROOT_ID} ${CHILDREN}"

    OUTPUT_DIR="${OUTPUT_BASE}/${INPUT_ID}"
    mkdir -p "${OUTPUT_DIR}"

    echo "共找到 $(echo $ALL_IDS | wc -w | tr -d ' ') 个会话，导出目录: $OUTPUT_DIR"
    echo "---"

    # 逐个导出并统计成功数
    OK_COUNT=0
    for SESSION_ID in $ALL_IDS
    do
        OUTPUT_FILE="${OUTPUT_DIR}/${SESSION_ID}.json"

        echo "正在导出会话: $SESSION_ID -> $OUTPUT_FILE"

        "${OPENCODE_BIN}" session export "$SESSION_ID" > "$OUTPUT_FILE"

        if [ $? -eq 0 ]; then
            echo " 成功导出: $OUTPUT_FILE"
            OK_COUNT=$((OK_COUNT + 1))
        else
            echo " 导出失败: $SESSION_ID"
        fi
        echo "-----------------------------"
    done

    SUMMARY="${SUMMARY}${OUTPUT_DIR} -> ${OK_COUNT}
"
done

echo "=================== 导出汇总 ==================="
printf '%s' "${SUMMARY}"
echo "所有任务处理完成。"
