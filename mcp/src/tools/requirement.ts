/**
 * 工具:需求查询(被指派需求列表 + 需求详情)
 * mock 数据见 mock-requirements.ts;接真实需求系统时,
 * 把取数逻辑抽到独立的 api/ 模块,本文件只改调用处
 */
import type { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { z } from "zod";
import {
  MOCK_PROJECTS,
  MOCK_REQUIREMENTS,
  type Project,
  type RequirementDetail,
  type RequirementSummary,
} from "./mock-requirements.js";

// 按项目编号查找项目(不区分大小写)
function findProjectByNumber(projectNumber: string): Project | undefined {
  return MOCK_PROJECTS.find(
    (project) => project.number.toLowerCase() === projectNumber.toLowerCase()
  );
}

// 按项目编号或项目 ID 解析项目:纯数字按项目 ID 处理
function resolveProject(projectKey: string): Project | undefined {
  if (/^\d+$/.test(projectKey)) {
    return MOCK_PROJECTS.find((project) => project.id === projectKey);
  }
  return findProjectByNumber(projectKey);
}

// 列表响应去掉描述与附件
function toSummary({
  description,
  attachments,
  ...summary
}: RequirementDetail): RequirementSummary {
  return summary;
}

export function registerRequirementTools(server: McpServer): void {
  // 工具 1:查询被指派的需求列表,可按项目编号过滤
  server.registerTool(
    "list_assigned_requirements",
    {
      title: "查询被指派的需求列表",
      description:
        "查询当前测试人员被指派的需求列表,包含开发人员、测试人员、状态名称等;可按项目编号过滤,不传项目编号时返回全部需求。",
      inputSchema: {
        projectNumber: z
          .string()
          .optional()
          .describe("项目编号,例如 T3028;不传则查询全部被指派需求"),
      },
    },
    async ({ projectNumber }) => {
      let projectId: string | undefined;
      if (projectNumber) {
        const project = findProjectByNumber(projectNumber);
        // 项目编号不存在时明确报错,避免与"项目下无需求"混淆
        if (!project) {
          return {
            content: [{ type: "text", text: `未找到项目编号:${projectNumber}` }],
            isError: true,
          };
        }
        projectId = project.id;
      }

      const list = MOCK_REQUIREMENTS.filter(
        (item) => !projectId || item.projectId === projectId
      ).map(toSummary);

      return {
        content: [{ type: "text", text: JSON.stringify(list, null, 2) }],
      };
    }
  );

  // 工具 2:查询需求详情,并校验需求归属
  server.registerTool(
    "get_requirement_detail",
    {
      title: "查询需求详情",
      description:
        "根据项目编号或项目 ID 与需求 ID 查询需求详情,返回附件、开发人员、测试人员、描述等信息;查询时校验需求是否归属于该项目。",
      inputSchema: {
        project: z
          .string()
          .describe(
            "项目编号或项目 ID,例如 T3028 或 233408781663338563;纯数字按项目 ID 处理"
          ),
        requirementId: z.string().describe("需求 ID,例如 74241"),
      },
    },
    async ({ project: projectKey, requirementId }) => {
      const project = resolveProject(projectKey);
      if (!project) {
        return {
          content: [{ type: "text", text: `未找到项目:${projectKey}` }],
          isError: true,
        };
      }

      const detail = MOCK_REQUIREMENTS.find((item) => item.id === requirementId);
      if (!detail) {
        return {
          content: [{ type: "text", text: `未找到需求:${requirementId}` }],
          isError: true,
        };
      }

      // 需求必须归属于指定项目
      if (detail.projectId !== project.id) {
        return {
          content: [
            {
              type: "text",
              text: `需求 ${requirementId} 不属于项目 ${projectKey}`,
            },
          ],
          isError: true,
        };
      }

      return {
        content: [{ type: "text", text: JSON.stringify(detail, null, 2) }],
      };
    }
  );
}
