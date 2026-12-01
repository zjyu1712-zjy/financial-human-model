# 模型衍生产品：本余（BenYu）

**正式全称：本余——基于AI与行为经济学的青年生活资源智能规划平台**  
当前产品与研究基线：**v2.0 Frozen（2026-12-01）**  
核心传播口号：**“花钱不手抖，月底不心慌，下班有生活。”**  
独立主仓库：[zjyu1712-zjy/life-budget](https://github.com/zjyu1712-zjy/life-budget)

![《本余》项目总览框架](./assets/01-project-overview-framework.png)

## 与金融学人模型的关系

本余是金融学人模型研究探索的衍生产品，承接有限资源分配、个人偏好、生活取舍与周期复盘的研究方向，面向 22—28 岁初入职场、独立租房青年形成独立产品与商业方案。

本目录保留本余已敲定的通用研究与商业基线快照；产品工程与长期迭代在独立主仓库 [life-budget](https://github.com/zjyu1712-zjy/life-budget) 推进。原金融学人历史模型代码与研究资料继续归档。

## 本次归档内容（v2.0 Frozen）

| 文件 / 目录 | 内容说明 |
| :--- | :--- |
| [`product_spec_frozen.md`](./product_spec_frozen.md) | 完整冻结总规范 v2.0：四大痛点、四大核心模块、定制陪伴猫咪、四层解耦混合决策引擎、数据与隐私合规红线、纯 C 端阶梯定价与四阶段营销增长、2027 实证与独立 App 1.0 路线及风险兜底 |
| [`2026-12-01-finalized-research-baseline.md`](./2026-12-01-finalized-research-baseline.md) | 从 v1.18 到 v2.0 的定稿升级与口径变更记录 |
| [`financial-model/`](./financial-model/README.md) | 2028—2032 五年纯 C 端商业化三表联动财务模型（`bp_financial_model.py` + `bp_financials.json` + 指标摘要）：35 万元启动资金、2030 年 4,250 会员扭亏、LTV/CAC 6.58、五年保守 NPV +28.44 万元、IRR 41.47% |
| [`assets/`](./assets/) | 6 张 300+ DPI 统一风格高清架构与财务图（项目总览框架、组织治理、三阶段合作生态、产品模块与交互流程、四层混合决策引擎、五年财务趋势与敏感性） |
| [`scripts/`](./scripts/) | 4 份可复现图表渲染 Python 脚本，支持团队直接微调重出高清图 |

> 注：本目录仅收录通用产品、技术、财务与架构研究成果，不包含任何校园竞赛申报行政材料、个人隐私信息或校内专项经费预算。
