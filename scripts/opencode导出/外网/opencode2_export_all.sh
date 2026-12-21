#!/bin/sh

set -uex

export OPENCODE_CONFIG="$HOME/.config/opencode/opencode_v2.json"
export OPENCODE_CONFIG_DIR="$HOME/.config/opencode"
export XDG_DATA_HOME="$HOME/.local/share/opencode-v2"
export XDG_CACHE_HOME="$HOME/.cache/opencode-v2"
export XDG_STATE_HOME="$HOME/.local/state/opencode-v2"
export TMPDIR="$HOME/.cache/opencode-v2/tmp"

# 用法: sh export_sessions.sh <主会话ID>

# 检查参数
if [ $# -eq 0 ]; then
    echo "用法: sh $0 <主会话ID>"
    exit 1
fi

PARENT_ID="$1"
OUTPUT_DIR="$(pwd)"

echo "开始导出会话，文件将输出到目录: $OUTPUT_DIR"

# 收集所有会话 ID：主会话 + 子会话
ALL_IDS="$PARENT_ID"
#CHILD_IDS=$(opencode2 db "SELECT id FROM session WHERE parent_id = '$PARENT_ID';" | awk 'NR>1 && NF{print $1}')
CHILD_IDS=$(sqlite3 "$(opencode2 debug paths db)" "SELECT id FROM session_v2 WHERE parent_id = '$PARENT_ID';" | awk 'NR>1 && NF{print $1}')
for cid in $CHILD_IDS; do
    ALL_IDS="$ALL_IDS $cid"
done

echo "共找到 $(echo $ALL_IDS | wc -w | tr -d ' ') 个会话"
echo "---"

# 遍历所有会话 ID 逐个导出
for SESSION_ID in $ALL_IDS
do
    OUTPUT_FILE="$OUTPUT_DIR/${SESSION_ID}.json"

    echo "正在导出会话: $SESSION_ID -> $OUTPUT_FILE"

    opencode2 session  export "$SESSION_ID" > "$OUTPUT_FILE"

    if [ $? -eq 0 ]; then
        echo " 成功导出: $OUTPUT_FILE"
    else
        echo " 导出失败: $SESSION_ID"
    fi
    echo "-----------------------------"
done

echo "所有任务处理完成。"
