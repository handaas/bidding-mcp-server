# 标讯项目动态

[该MCP服务提供全面的招投标信息查询功能，包括中标统计、招标统计、采购统计、招投标信息查询、拟建项目查询等，帮助用户进行招投标分析和市场机会发现。](https://www.handaas.com/)


## 主要功能

- 🔍 企业关键词模糊搜索
- 🏆 企业中标统计分析
- 📋 企业招标统计分析
- 💼 企业采购统计分析
- 📄 招投标信息查询
- 🏗️ 拟建项目查询
- 🔎 招投标信息搜索
- 🎯 潜在商机搜索
- 🛒 采购信息搜索
- 📑 招投标与采购详情查询
- 🏢 企业工商照面、简介与标签查询
- 🕸️ 企业四级股权与对外投资穿透图谱
- 👥 企业主要人员（董监高）信息查询
- 🧭 企业实际控制人与控制链路穿透
- ⚖️ 企业法律诉讼风险概况核查

## 环境要求

- Python 3.10+
- 依赖包：python-dotenv, requests, mcp

## 本地快速启动

### 1. 克隆项目
```bash
git clone https://github.com/handaas/bidding-mcp-server
cd bidding-mcp-server
```

### 2. 创建虚拟环境&安装依赖

```bash
python -m venv mcp_env && source mcp_env/bin/activate
pip install -r requirements.txt
```

### 3. 环境配置

复制环境变量模板并配置：

```bash
cp .env.example .env
```

编辑 `.env` 文件，配置以下环境变量：

```env
INTEGRATOR_ID=your_integrator_id
SECRET_ID=your_secret_id
SECRET_KEY=your_secret_key
```

### 4. streamable-http启动服务

```bash
python server/mcp_server.py streamable-http
```

服务将在 `http://localhost:8000` 启动。

#### 支持启动方式 stdio 或 sse 或 streamable-http

### 5. Cursor / Cherry Studio MCP配置

```json
{
  "mcpServers": {
    "handaas-mcp-server": {
      "type": "streamableHttp",
      "url": "http://127.0.0.1:8000/mcp"
    }
  }
}
```

## STDIO版安装部署

### 设置Cursor / Cherry Studio MCP配置

```json
{
  "mcpServers": {
    "bidding-mcp-server": {
      "command": "uv",
      "args": ["run", "mcp", "run", "{workdir}/server/mcp_server.py"],
      "env": {
        "PATH": "{workdir}/mcp_env/bin:$PATH",
        "PYTHONPATH": "{workdir}/mcp_env",
        "INTEGRATOR_ID": "your_integrator_id",
        "SECRET_ID": "your_secret_id",
        "SECRET_KEY": "your_secret_key"
      }
    }
  }
}
```

## 使用官方Remote服务

### 1. 直接设置Cursor / Cherry Studio MCP配置

```json
{
  "mcpServers": {
    "bidding-mcp-server":{
      "type": "streamableHttp",
      "url": "https://mcp.handaas.com/bidding/bidding_bigdata?token={token}"  
      }
  }
}
```

### 注意：integrator_id、secret_id、secret_key及token需要登录 https://www.handaas.com/ 进行注册开通平台获取


## 可用工具

本服务共提供 **16 个工具**：

| 序号 | 工具英文名 | 工具中文名 | 核心说明 |
| ---: | --- | --- | --- |
| 1 | `bid_bigdata_fuzzy_search` | 关键词查询企业 | 按企业名称、人名、品牌、产品、岗位等关键词模糊查询相关企业列表 |
| 2 | `bid_bigdata_bid_win_stats` | 企业中标统计 | 根据企业名称、统一社会信用代码等获取企业标讯信息中中标信息统计项，包括标的分布、金额分布、区域… |
| 3 | `bid_bigdata_bidding_info` | 企业招投标信息 | 查询企业参与的招标与中标公告明细、标的物、项目地区与金额 |
| 4 | `bid_bigdata_tender_stats` | 企业招标统计 | 根据企业名称、统一社会信用代码等获取企业标讯信息中招标信息统计项，包括标的分布、金额分布、区域… |
| 5 | `bid_bigdata_procurement_stats` | 企业采购统计 | 根据企业名称或ID，获取企业采购统计信息，包括采购产品分布、采购区域分布、采购数量、地区、… |
| 6 | `bid_bigdata_bid_search` | 招投标搜索 | 查询和筛选招投标信息，通过提供多种过滤条件如招标类型、招标单位类型、地理位置、项目金额范围等，… |
| 7 | `bid_bigdata_planned_projects` | 拟建公告 | 查询企业审批或公示阶段的拟建工程与信息化项目、待采设备与建设地点 |
| 8 | `bid_bigdata_potential_opportunities` | 潜在商机搜索 | 查询周期性高频招标甲方的潜在复购商机，识别历史招标间隔与预计下次采购日期 |
| 9 | `bid_bigdata_purchase_search` | 采购信息搜索 | 按商品关键词、地区和发布日期搜索企业采购信息线索 |
| 10 | `bid_bigdata_bidding_detail` | 招投标详情 | 按招投标公告 ID 查询招投标详情（含采购单位联系人、中标单位与附件列表） |
| 11 | `bid_bigdata_purchase_detail` | 采购信息详情 | 按采购信息 ID 查询采购详情（含规格型号、交货地区、截止时间与剩余天数） |
| 12 | `bid_bigdata_enterprise_base_info` | 工商照面 | 获取企业工商登记信息、企业简介与业务标签，识别主营业务方向 |
| 13 | `bid_bigdata_four_level_graph` | 企业四级图谱 | 一次性获取向上四级股东与向下四级对外投资结构，辅助关联关系排查 |
| 14 | `bid_bigdata_enterprise_main_person_info` | 主要人员 | 查询工商公示的法定代表人、董事、监事与高级管理人员任职清单 |
| 15 | `bid_bigdata_actual_controller` | 实际控制人 | 识别企业最终实际控制人、表决/持股比例及多层控股路径 |
| 16 | `bid_bigdata_litigation_risk_profile` | 法律诉讼风险概况 | 汇总法院公告、立案、开庭、裁判文书、被执行人、失信与限高等诉讼风险记录 |

### 1. bid_bigdata_fuzzy_search
**功能**: 企业关键词模糊查询

根据提供的企业名称、人名、品牌、产品、岗位等关键词模糊查询相关企业列表。

**参数**:
- `matchKeyword` (必需): 匹配关键词 - 查询各类信息包含匹配关键词的企业
- `pageIndex` (可选): 分页开始位置
- `pageSize` (可选): 分页结束位置 - 一页最多获取50条数据

**返回值**:
- `total`: 总数
- 其他企业相关信息

### 2. bid_bigdata_bid_win_stats
**功能**: 企业中标统计分析

根据企业名称、统一社会信用代码等获取企业标讯信息中中标信息统计项，包括标的分布、金额分布、区域分布及中标趋势等。

**参数**:
- `matchKeyword` (必需): 匹配关键词 - 企业名称/注册号/统一社会信用代码/企业id
- `keywordType` (可选): 主体类型 - name：企业名称，nameId：企业id，regNumber：注册号，socialCreditCode：统一社会信用代码

**返回值**:
- `winbidAmountStatList`: 中标金额分布
  - `range`: 金额范围
  - `percent`: 比例
  - `count`: 数量
- `winbidAreaStat`: 区域分布
  - `area`: 区域
  - `count`: 数量
- `winbidStatList`: 中标标的分布
  - `subjectMatter`: 标的物
  - `count`: 数量
  - `percent`: 比例
- `winbidTrend`: 中标趋势
  - `year`: 年份
  - `count`: 数量

### 3. bid_bigdata_bidding_info
**功能**: 企业招投标信息查询

根据输入的企业标识符，查询并返回该企业参与的招投标信息，包括招投标公告类型、项目地区、公告详情及与之相关的企业信息。

**参数**:
- `matchKeyword` (必需): 匹配关键词 - 企业名称/注册号/统一社会信用代码/企业id
- `pageSize` (可选): 分页大小 - 一页最多获取50条数据
- `keywordType` (可选): 主体类型 - name：企业名称，nameId：企业id，regNumber：注册号，socialCreditCode：统一社会信用代码
- `pageIndex` (可选): 页码 - 从1开始

**返回值**:
- `total`: 总数
- `biddingId`: 招投标Id
- `infoType`: 招投标公告类型
- `projectRegion`: 项目地区
- `publishDate`: 公告发布时间
- `subjectMatterList`: 标的物
- `title`: 公告标题
- `role`: 招投标角色 - 招标，中标
- `projectAmount`: 项目金额
- `winningBidderList`: 中标企业
- `purchasingBidderList`: 招标企业

### 4. bid_bigdata_tender_stats
**功能**: 企业招标统计分析

根据企业名称、统一社会信用代码等获取企业标讯信息中招标信息统计项，包括标的分布、金额分布、区域分布及招标趋势等。

**参数**:
- `matchKeyword` (必需): 匹配关键词 - 企业名称/注册号/统一社会信用代码/企业id
- `keywordType` (可选): 主体类型 - name：企业名称，nameId：企业id，regNumber：注册号，socialCreditCode：统一社会信用代码

**返回值**:
- `tenderAmountStatList`: 招标金额分布
  - `range`: 金额范围
  - `percent`: 比例
  - `count`: 数量
- `tenderAreaStat`: 区域分布
  - `area`: 区域
  - `count`: 数量
- `tenderStatList`: 招标标的分布
  - `subjectMatter`: 标的物
  - `count`: 数量
  - `percent`: 比例
- `tenderTrend`: 招标趋势
  - `year`: 年份
  - `count`: 数量

### 5. bid_bigdata_procurement_stats
**功能**: 企业采购统计分析

根据企业名称或ID，获取企业采购统计信息，包括采购产品分布、采购区域分布等。

**参数**:
- `keywordType` (可选): 主体类型 - name：企业名称，nameId：企业id，regNumber：注册号，socialCreditCode：统一社会信用代码
- `matchKeyword` (必需): 匹配关键词 - 企业名称/注册号/统一社会信用代码/企业id

**返回值**:
- `purchasingProductStatList`: 采购产品分布
  - `count`: 采购数量
  - `percent`: 占比
  - `product`: 产品名称
- `purchasingAreaStatList`: 采购区域分布
  - `times`: 客户数
  - `area`: 地区

### 6. bid_bigdata_bid_search
**功能**: 招投标信息搜索

查询和筛选招投标信息，通过提供多种过滤条件返回符合条件的招投标公告详细信息。

**参数**:
- `matchKeyword` (可选): 搜索关键词 - 默认按最新发布时间返回全部
- `biddingType` (可选): 信息类型 - 招标类型枚举
- `biddingRegion` (可选): 项目地区 - 多选，支持省份，城市
- `biddingAnncPubStartTime` (可选): 发布开始日期 - 格式："2024-08-01"
- `biddingAnncPubEndTime` (可选): 发布结束日期 - 格式："2024-11-01"
- `searchMode` (可选): 搜索模式 - 标题匹配，标的物匹配，全文匹配
- `biddingProjectMaxAmount` (可选): 项目金额最大值 - 单位：万
- `biddingPurchasingType` (可选): 招标单位类型 - 政府，学校，医院等
- `biddingProjectMinAmount` (可选): 项目金额最小值 - 单位：万
- `pageIndex` (可选): 分页索引
- `pageSize` (可选): 分页大小 - 一页最多获取50条

**返回值**:
- `total`: 总数
- `biddingAnncTitle`: 公告标题
- `biddingContent`: 正文
- `biddingId`: 公告id
- `biddingInfoType`: 公告类型
- `biddingProjectType`: 项目类型
- `biddingPublishTime`: 公告时间
- `biddingEndTime`: 招标截止时间
- `biddingProjectID`: 项目编号
- `biddingAgentInfoList`: 招标代理机构信息列表
- `biddingPurchasingInfoList`: 招标单位相关信息列表
- `biddingWinningInfoList`: 中标单位相关信息列表
- `biddingRegion`: 招投标所属地区
- `hasFile`: 有无附件

### 7. bid_bigdata_planned_projects
**功能**: 拟建项目查询

查询企业拟建公告的信息，提供通过企业名称、注册号、社会信用代码或企业ID等多种方式检索拟建项目的相关详情。

**参数**:
- `matchKeyword` (必需): 匹配关键词 - 企业名称/注册号/统一社会信用代码/企业id
- `pageIndex` (可选): 页码 - 从1开始
- `pageSize` (可选): 分页大小 - 一页最多获取50条数据
- `keywordType` (可选): 主体类型 - name：企业名称，nameId：企业id，regNumber：注册号，socialCreditCode：统一社会信用代码

**返回值**:
- `total`: 总数
- `ppId`: 项目id
- `deviceList`: 待采设备
- `ppRegion`: 建设地点
- `ppTitle`: 项目名称
- `ppContent`: 项目内容
- `ppPublishTime`: 发布时间
- `ppApprovalTime`: 评审时间

### 8. bid_bigdata_potential_opportunities
**功能**: 潜在商机搜索

查询周期性高频招标甲方的潜在复购商机，识别历史招标间隔与预计下次采购时间窗口。

**参数**:
- `matchKeyword` (可选): 搜索关键词 - 默认按最新发布时间返回全部
- `biddingRegion` (可选): 项目地区
- `industry` (可选): 行业（国标一级/二级行业）
- `projectType` (可选): 项目类别 - 货物、服务、工程，可逗号分隔
- `enterpriseType` (可选): 主体分类 - 企业、事业单位、政府机关
- `biddingInterval` (可选): 招标间隔枚举 - 1个月内、3个月内、6个月内、1年内、1年以上
- `biddingStartTime` (可选): 开始日期 - 格式："YYYY-MM-DD"
- `biddingEndTime` (可选): 结束日期 - 格式："YYYY-MM-DD"
- `pageIndex` (可选): 页码 - 从1开始
- `pageSize` (可选): 分页大小 - 一页最多获取50条数据

**返回值**:
- `total`: 总数
- `resultList`: 潜在商机列表

### 9. bid_bigdata_purchase_search
**功能**: 采购信息搜索

按商品关键词、地区和发布日期搜索企业采购信息线索。

**参数**:
- `matchKeyword` (可选): 采购商品或关键词
- `purchaseAddress` (可选): 采购地区
- `publishStartDate` (可选): 发布开始日期 - 格式："YYYY-MM-DD"（需与结束日期同时传参）
- `publishEndDate` (可选): 发布结束日期 - 格式："YYYY-MM-DD"（需与开始日期同时传参）
- `pageIndex` (可选): 页码 - 从1开始
- `pageSize` (可选): 分页大小 - 一页最多获取50条数据

**返回值**:
- `total`: 总数
- `resultList`: 采购线索列表

### 10. bid_bigdata_bidding_detail
**功能**: 招投标详情查询

按招投标公告 ID 查询公告详情，包含采购单位联系人、中标单位与附件列表等信息。

**参数**:
- `matchKeyword` (必需): 招投标公告 ID（由招投标搜索或企业招投标记录返回的 `biddingId`）

**返回值**:
- 招投标公告详情及采购单位、中标单位与附件信息

### 11. bid_bigdata_purchase_detail
**功能**: 采购详情查询

按采购信息 ID 查询采购详情，包含规格型号、交货地区、截止时间与剩余天数等信息。

**参数**:
- `matchKeyword` (必需): 采购信息 ID（由采购信息搜索返回的 `purchaseId`）

**返回值**:
- 采购信息详情、规格型号、交货地区与截止时间信息

### 12. bid_bigdata_enterprise_base_info
**功能**: 工商照面

输入企业全称查询工商登记照面信息、企业简介和业务标签，用于核验企业基础注册属性及识别主营业务方向。

**参数**:
- `keyword` (必需): 企业全称

**返回值**:
- `base_info`: 企业工商登记基础信息（统一社会信用代码、法定代表人、注册资本、成立日期、所属行业、经营范围与登记状态等）
- `desc`: 企业简介
- `tag`: 企业业务标签列表

### 13. bid_bigdata_four_level_graph
**功能**: 企业四级图谱

一次性查询企业向上四级股东（工商公示及最新公示）与向下四级对外投资穿透图谱，用于集团股权结构梳理与关联主体核查。

**参数**:
- `matchKeyword` (必需): 企业名称、企业ID、注册号或统一社会信用代码
- `keywordType` (可选): 主体类型枚举（name/nameId/regNumber/socialCreditCode），默认 name

**返回值**:
- `calHolderList`: 工商公示股东多级穿透树
- `calStockHolderList`: 最新公示股东多级穿透树
- `calInvestList`: 对外投资多级穿透树
- `isHolderOverLength` / `isInvestOverLength`: 列表是否超长截断标记

### 14. bid_bigdata_enterprise_main_person_info
**功能**: 主要人员

查询企业工商公示的主要人员信息，返回董事、监事、经理及其他高级管理人员姓名与职务，用于高管交叉任职与关联核查。

**参数**:
- `keyword` (必需): 企业全称

**返回值**:
- 企业主要人员列表（含人员姓名、职务名称与关联主体标识等）

### 15. bid_bigdata_actual_controller
**功能**: 实际控制人

查询企业最终实际控制人及其多层股权控制链路，返回控制人主体名称、类型、直接与累计控制比例及完整控制路径明细。

**参数**:
- `matchKeyword` (必需): 企业名称、企业ID、注册号或统一社会信用代码
- `keywordType` (可选): 主体类型枚举（name/nameId/regNumber/socialCreditCode），默认 name

**返回值**:
- `entityId` / `name` / `entityType`: 实际控制人标识、名称与主体类型
- `percent` / `percentTotal`: 直接持股或表决比例、累计控制比例
- `pathCount` / `paths`: 控制链路数量与逐级控制路径明细

### 16. bid_bigdata_litigation_risk_profile
**功能**: 法律诉讼风险概况

查询企业法律诉讼风险概况，汇总法院公告、立案公告、开庭公告、裁判文书、被执行人、失信被执行人及限制高消费等统计与明细。

**参数**:
- `matchKeyword` (必需): 匹配关键词 - 企业名称/注册号/统一社会信用代码/企业id，如果没有企业全称则先调取fuzzy_search接口获取企业全称。
- `keywordType` (可选): 主体类型 - 主体类型枚举（name：企业名称，nameId：企业id，regNumber：注册号，socialCreditCode：统一社会信用代码）

**返回值**:
- `courtAnnouncementCount` / `filingCount` / `courtHearingCount`: 法院公告、立案与开庭统计
- `judgmentCount` / `executedCount` / `dishonestCount` / `highConsumptionCount`: 裁判文书、被执行、失信与限高统计
- 各类司法涉诉记录列表与风险概况明细

## 使用场景

1. **政府采购**: 查询合适的招标项目，了解招投标动态
2. **企业投标**: 查找投标机会，分析竞争对手情况
3. **市场分析**: 分析招投标市场趋势，制定商业策略
4. **风险评估**: 评估企业招投标能力和履约能力
5. **商业拓展**: 发现潜在商业机会和合作伙伴
6. **行业研究**: 了解特定行业的招投标活跃度

## 使用注意事项

1. **企业全称要求**: 在调用需要企业全称的接口时，如果没有企业全称则先调取bid_bigdata_fuzzy_search接口获取企业全称
2. **分页限制**: 一页最多获取50条数据
3. **时间格式**: 日期参数格式为"YYYY-MM-DD"
4. **金额单位**: 项目金额单位为万元
5. **地区筛选**: 支持按省份、城市进行多选筛选

## 使用提问示例

### bid_bigdata_fuzzy_search (企业关键词模糊搜索)
1. 帮我查找包含"中建"关键词的企业信息
2. 搜索与"中铁"相关的企业列表
3. 查询名称中包含"华为"的公司

### bid_bigdata_bid_win_stats (企业中标统计分析)
1. 分析中国建筑股份有限公司的中标统计情况
2. 查询华为技术有限公司的中标金额分布
3. 中铁建设集团的中标趋势分析

### bid_bigdata_bidding_info (企业招投标信息查询)
1. 查询中国建筑参与的招投标项目信息
2. 华为最近的招投标记录有哪些？
3. 中铁建设的招投标公告详情

### bid_bigdata_tender_stats (企业招标统计分析)
1. 分析国家电网的招标统计情况
2. 查询中石油的招标金额分布
3. 中国移动的招标趋势分析

### bid_bigdata_procurement_stats (企业采购统计分析)
1. 分析华为的采购产品分布情况
2. 查询阿里巴巴的采购区域分布
3. 腾讯的采购统计数据

### bid_bigdata_bid_search (招投标信息搜索)
1. 搜索最近的5G基站建设招标项目
2. 查找广东省的政府采购招标信息
3. 搜索金额在1000万以上的工程招标项目

### bid_bigdata_planned_projects (拟建项目查询)
1. 查询中国建筑的拟建项目信息
2. 华为有哪些拟建工程项目？
3. 中铁建设的拟建项目详情

### bid_bigdata_potential_opportunities (潜在商机搜索)
1. 查询广东省制造业近半年有周期性复购需求的招标甲方
2. 搜索医疗器械领域的潜在复购商机线索

### bid_bigdata_purchase_search (采购信息搜索)
1. 搜索深圳市近期发布的电工电气采购线索
2. 查询近期包装材料相关的企业采购信息

### bid_bigdata_bidding_detail (招投标详情查询)
1. 根据公告 ID 查询该招投标项目的采购联系人与附件详情

### bid_bigdata_purchase_detail (采购详情查询)
1. 根据采购信息 ID 查询采购规格型号与交货地区要求
