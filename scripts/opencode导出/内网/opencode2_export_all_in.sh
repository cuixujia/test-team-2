#!/bin/sh

set -uex

BASE_DIR=/home/tgwork/tgonwork/harness/instance
BIN_PATH=${BASE_DIR}/opencode
export OPENCODE_DB=${BASE_DIR}/data/opencode.db

# 用法: sh export_sessions.sh <会话ID>
#   传入的 ID 可以是主会话，也可以是子会话。
#   会话只有两层(主会话 + 其子会话)，脚本据此定位主会话并导出主会话及其全部子会话。

# 检查参数
if [ $# -eq 0 ]; then
    echo "用法: sh $0 <会话ID>(主会话或子会话均可)"
    exit 1
fi

INPUT_ID="$1"
OUTPUT_DIR="$(pwd)"

echo "开始导出会话，输入会话ID: $INPUT_ID，文件将输出到目录: $OUTPUT_DIR"

# 1) 一条 SQL 直接定位主会话 ROOT_ID：有父取父、无父取自身；查不到即输入不存在
ROOT_ID=$(sqlite3 "${OPENCODE_DB}" "SELECT CASE WHEN COALESCE(parent_id, '') = '' THEN id ELSE parent_id END FROM session_v2 WHERE id = '${INPUT_ID}';")
if [ -z "${ROOT_ID}" ]; then
    echo "错误: 数据库中未找到会话 ${INPUT_ID}"
    exit 1
fi

# 2) 打印定性结果：ROOT_ID 等于输入说明传入的就是主会话，否则传入的是子会话
if [ "${ROOT_ID}" = "${INPUT_ID}" ]; then
    echo "判定: 传入的是主会话 -> ${ROOT_ID}"
else
    echo "判定: 传入的是子会话，已定位到其主会话 -> ${ROOT_ID}"
fi

# 3) 收集主会话及其全部子会话 ID(只有两层，直接查一次即可)
CHILDREN=$(sqlite3 "${OPENCODE_DB}" "SELECT id FROM session_v2 WHERE parent_id = '${ROOT_ID}';")
ALL_IDS="${ROOT_ID} ${CHILDREN}"

echo "共找到 $(echo $ALL_IDS | wc -w | tr -d ' ') 个会话"
echo "---"

# 4) 遍历所有会话 ID 逐个导出
for SESSION_ID in $ALL_IDS
do
    OUTPUT_FILE="$OUTPUT_DIR/${SESSION_ID}.json"

    echo "正在导出会话: $SESSION_ID -> $OUTPUT_FILE"

    "${BIN_PATH}" session export "$SESSION_ID" > "$OUTPUT_FILE"

    if [ $? -eq 0 ]; then
        echo " 成功导出: $OUTPUT_FILE"
    else
        echo " 导出失败: $SESSION_ID"
    fi
    echo "-----------------------------"
done

echo "所有任务处理完成。"
