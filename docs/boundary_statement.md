# 实现边界声明

本文档严格区分三类工作状态，服务于课程报告的透明性要求。

## 一、已实现的工程系统

| 组件 | 状态 | 证明路径 |
|:---|:---:|:---|
| 四模态检测 API（text/image/audio/video） | ✅ 已实现 | `app/routes/integration_app.py` |
| 规则引擎（FRAUD_PATTERNS=11组, HIGH_RISK_RULES=17条, SENSITIVE_TERM_WEIGHTS=13条, AI_STYLE_PATTERNS=3组, 合计44条） | ✅ 已实现 | `app/services/stable_detector.py` |
| 案例知识库检索 | ✅ 已实现 | `app/services/case_library.py` |
| Grad-CAM++ / FFT 可解释性生成 | ✅ 已实现 | `app/services/explanation/demo.py` |
| 多模态融合验证 | ✅ 已实现 | `app/routes/integration.py` |
| 数据库（7 表 + 视图 + 触发器） | ✅ 已实现 | `app/database.py` |
| Android 端侧 App | ✅ 已实现 | Unity + Android 工程 |
| 工程基线评测（200 样本真实 + 2800 扩展评测） | ✅ 已完成 | 扩展评测 Excel/JSON |

## 二、BDM-CD 方案设计（论文主体）

| 组件 | 状态 | 说明 |
|:---|:---:|:---|
| 五层架构设计 | 📐 方案设计 | `fig_02_bdm_cd_framework.png` |
| 类脑机制→模块映射 | 📐 方案设计 | `table_01_course_mapping.md` |
| 局部证据群体（L2） | 📐 方案设计 | 基于已有 Grad-CAM/FFT 输出概念验证 |
| 动态状态更新（L3） | 🔬 后处理验证 | 基于已存储历史 confidence 的 EMA 分析，非实时推理 |
| 原型记忆（L4） | 📐 方案设计 | 四类原型概念定义，未实现 Hopfield 训练 |
| 竞争拒识（L5） | 📐 方案设计 + 🔬 后处理 | Selective Risk/AURC 基于扩展评测表后处理 |
| 可塑性反馈回路 | 📐 方案设计 | 概念定义，未实现在线更新 |
| A→E 完整消融 | 📐 验证计划 | B/D/E 完整的 BDM-CD 消融尚未执行 |

## 三、未来工作

| 方向 | 说明 |
|:---|:---|
| 完整 BDM-CD 端到端实现 | 将 L2-L5 集成为统一推理管道 |
| Hopfield 原型记忆训练 | 用现代 Hopfield 网络替代余弦相似度匹配 |
| 在线突触可塑性 | 实现基于 Hebbian 规则的证据权重自适应 |
| 真正逐帧 confidence 导出 | 修改 video_update 管道，保存完整 per-frame 序列 |
| 自建 I2I-local 数据集 | 构建面向局部编辑伪造的标准化评测集 |
| 完整 A→E 消融 | 在 I2I-local + FF++ 上执行全部 5 组消融实验 |
| 跨模态大模型融合 | 探索多模态大模型作为统一检测骨干 |
| DeepfakeBench 标准化注册 | 在标准化框架下提交 BDM-CD 方法 |

## 边界约束

- 论文中 Grad-CAM 热区 = 模型关注区域，≠ 真实伪造 mask
- 论文中 FFT 频谱 = 频域线索，≠ 伪造证明
- 论文中动态状态实验 = EMA 后处理，≠ BDM-CD 实时推理
- 论文中 91.37% = 工程基线指标，≠ BDM-CD 指标
- DeepfakeBench/TruFor/UniversalFakeDetect/CNNDetection/DIRE = 文献调研，未复现

## 公开仓库的代码策略

| 代码类别 | 公开策略 |
|:---|:---|
| API 路由框架 | ✅ stub（接口签名 + 返回示例） |
| 检测器核心逻辑 | ❌ stub only |
| 规则引擎 | ❌ stub only（44条规则的完整定义和权重不公开） |
| 可解释性生成 | ❌ stub only |
| 数据库 Schema | ✅ 概念描述，不含数据 |
| 实验统计脚本 | ✅ final_experiments 审计和统计脚本（脱敏后） |
