/**
 * mock 数据:来自星云需求列表/详情导出
 * 已剔除 avatar 字段(若存在),避免头像 base64 撑爆上下文
 */

// 开发/测试人员
export interface RequirementUser {
  userId: string;
  userAccount: string;
  employeeName: string;
  status: string;
  id: string;
  userStatus: string;
}

// 需求列表项(不含描述与附件)
export interface RequirementSummary {
  id: string;
  folderId: string;
  folderName: string;
  reqNumber: string;
  name: string;
  status: string;
  statusName: string;
  statusColor: string;
  version: string;
  functionNum: string;
  proposer: string;
  proposerName: string;
  devStartDate?: string;
  devEndDate?: string;
  devDate: string[];
  devDoneDate?: string;
  testStartDate?: string;
  testEndDate?: string;
  testDate: string[];
  testDoneDate?: string;
  devs: RequirementUser[];
  tests: RequirementUser[];
  remark: string;
  createUser: string;
  createName: string;
  createDate: string;
  modifyUser: string;
  modifyName: string;
  modifyDate: string;
  shouldTest?: string;
  projectId: string;
}

// 需求详情:列表项 + 描述 + 附件
export interface RequirementDetail extends RequirementSummary {
  description: string;
  attachments: Array<Record<string, unknown>>;
}

// 项目:number 用于按项目编号过滤,id 用于需求归属校验
export interface Project {
  id: string;
  number: string;
}

// mock 项目
export const MOCK_PROJECTS: Project[] = [
  {
    "id": "13",
    "number": "D8005"
  }
];

// mock 需求数据:列表字段 + 描述/附件
export const MOCK_REQUIREMENTS: RequirementDetail[] = [
  {
    "id": "74233",
    "folderId": "2886",
    "folderName": "默认模块",
    "reqNumber": "D8005_RQ00026",
    "name": "01",
    "status": "1",
    "statusName": "未上线",
    "statusColor": "#5185eab8",
    "version": "asd",
    "functionNum": "56",
    "proposer": "1",
    "proposerName": "系统管理员",
    "devStartDate": "2023-05-08",
    "devEndDate": "2024-06-11",
    "devDate": [
      "2023-05-08",
      "2024-06-11"
    ],
    "devDoneDate": "2024-05-28",
    "testStartDate": "2024-05-08",
    "testEndDate": "2024-05-25",
    "testDate": [
      "2024-05-08",
      "2024-05-25"
    ],
    "testDoneDate": "2024-05-28",
    "devs": [
      {
        "userId": "1",
        "userAccount": "TE_admin",
        "employeeName": "系统管理员",
        "status": "3",
        "id": "1",
        "userStatus": "1"
      }
    ],
    "tests": [
      {
        "userId": "1",
        "userAccount": "TE_admin",
        "employeeName": "系统管理员",
        "status": "3",
        "id": "1",
        "userStatus": "1"
      }
    ],
    "description": "",
    "remark": "13123",
    "createUser": "1",
    "createName": "系统管理员",
    "createDate": "2024-05-28 14:31:09",
    "modifyUser": "1",
    "modifyName": "系统管理员",
    "modifyDate": "2024-05-28 14:32:15",
    "attachments": [],
    "projectId": "13"
  },
  {
    "id": "74234",
    "folderId": "2886",
    "folderName": "默认模块",
    "reqNumber": "D8005_RQ00027",
    "name": "02",
    "status": "1",
    "statusName": "未上线",
    "statusColor": "#5185eab8",
    "version": "",
    "functionNum": "0",
    "proposer": "1",
    "proposerName": "系统管理员",
    "devDate": [],
    "testDate": [],
    "devs": [
      {
        "userId": "1",
        "userAccount": "TE_admin",
        "employeeName": "系统管理员",
        "status": "3",
        "id": "1",
        "userStatus": "1"
      },
      {
        "userId": "2",
        "userAccount": "devops",
        "employeeName": "devops",
        "status": "1",
        "id": "2",
        "userStatus": "1"
      }
    ],
    "tests": [
      {
        "userId": "1",
        "userAccount": "TE_admin",
        "employeeName": "系统管理员",
        "status": "1",
        "id": "1",
        "userStatus": "1"
      },
      {
        "userId": "2",
        "userAccount": "devops",
        "employeeName": "devops",
        "status": "1",
        "id": "2",
        "userStatus": "1"
      }
    ],
    "description": "",
    "remark": "",
    "createUser": "1",
    "createName": "系统管理员",
    "createDate": "2024-05-28 14:55:59",
    "modifyUser": "1",
    "modifyName": "系统管理员",
    "modifyDate": "2024-05-28 14:55:59",
    "shouldTest": "1",
    "attachments": [],
    "projectId": "13"
  }
];
