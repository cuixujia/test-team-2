/**
 * 验证脚本:通过 Streamable HTTP 连接本机的 MCP server
 * 运行方式(两个终端):
 *   1. npm run start
 *   2. npm run test:client
 */
import { Client } from "@modelcontextprotocol/sdk/client/index.js";
import { StreamableHTTPClientTransport } from "@modelcontextprotocol/sdk/client/streamableHttp.js";

const url = new URL(process.env.MCP_URL ?? "http://127.0.0.1:18080/mcp");
const client = new Client({ name: "test-client", version: "0.0.2" });
await client.connect(new StreamableHTTPClientTransport(url));

// 列出能力
const { tools } = await client.listTools();
const { resources } = await client.listResources();
console.log("tools:", tools.map((t) => t.name).join(", "));
console.log("resources:", resources.map((r) => r.uri).join(", "));

// 校验工具数量与名称,确保只暴露两个需求查询工具
const toolNames = tools.map((t) => t.name).sort();
if (toolNames.join(",") !== "get_requirement_detail,list_assigned_requirements") {
  throw new Error(`工具列表不符合预期:${toolNames.join(", ")}`);
}

// 不传项目编号:查询全部被指派需求
const all = await client.callTool({
  name: "list_assigned_requirements",
  arguments: {},
});
const allData = JSON.parse(all.content[0].text);
console.log("all count:", allData.length);
if (allData.length !== 2) {
  throw new Error(`全部需求数量不符合预期:${allData.length}`);
}
// 头像字段必须剔除
if (all.content[0].text.includes('"avatar"')) {
  throw new Error("列表返回值仍包含 avatar 字段");
}

// 按项目编号过滤
const filtered = await client.callTool({
  name: "list_assigned_requirements",
  arguments: { projectNumber: "D8005" },
});
const filteredData = JSON.parse(filtered.content[0].text);
console.log("D8005 count:", filteredData.length);
if (filteredData.length !== 2) {
  throw new Error(`D8005 需求数量不符合预期:${filteredData.length}`);
}

// 详情:项目编号 + 需求 ID
const detail = await client.callTool({
  name: "get_requirement_detail",
  arguments: { project: "D8005", requirementId: "74233" },
});
const detailData = JSON.parse(detail.content[0].text);
console.log("detail ->\n" + detail.content[0].text);
if (detail.content[0].text.includes('"avatar"')) {
  throw new Error("详情返回值仍包含 avatar 字段");
}
if (
  detailData.reqNumber !== "D8005_RQ00026" ||
  detailData.description !== "" ||
  !Array.isArray(detailData.attachments)
) {
  throw new Error("详情结构与最新数据结构不一致");
}

// 详情:纯数字按项目 ID 处理
const detailById = await client.callTool({
  name: "get_requirement_detail",
  arguments: { project: "13", requirementId: "74233" },
});
if (detailById.content[0].text !== detail.content[0].text) {
  throw new Error("项目编号与项目 ID 查询详情结果不一致");
}

// 详情:未提供详情文件的需求按同一结构补齐
const detailFallback = await client.callTool({
  name: "get_requirement_detail",
  arguments: { project: "D8005", requirementId: "74234" },
});
const fallbackData = JSON.parse(detailFallback.content[0].text);
if (
  fallbackData.description !== "" ||
  !Array.isArray(fallbackData.attachments) ||
  fallbackData.shouldTest !== "1"
) {
  throw new Error("补齐后的详情结构不一致");
}

// 不存在的项目编号
const missingProject = await client.callTool({
  name: "get_requirement_detail",
  arguments: { project: "T3028", requirementId: "74233" },
});
console.log(
  "missing project ->",
  missingProject.content[0].text,
  "| isError:",
  missingProject.isError === true
);

await client.close();
console.log("OK: HTTP 链路验证通过");
