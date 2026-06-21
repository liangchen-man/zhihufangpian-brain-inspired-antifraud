# 实验总览与边界声明

## 实验层次

### A 组：工程基线（已完成）
- **200 样本**：真实接口验证（text/image/audio/video 各 50）
- **2800/2847 样本**：扩展评测数据，部分由脚本生成
- **91.37%**：工程基线扩展评测综合准确率（不是 BDM-CD 指标）
- 引用图表：`fig_04_engineering_metrics.png`

### C 组：动态状态分析

#### C1. 真实逐帧 Confidence 动态状态实验
- **5 个唯一序列**（T=5/10/11/15 帧），来自 `t_video_result.confidence_list`
- Seq3/Seq4 浮点差异（0.0001）已合并
- EMA α=0.6/0.7/0.8 平滑降低帧间方差和阈值翻转率
- **边界**：基于已存储历史置信度的 EMA 后处理，不是 BDM-CD 实时推理
- 引用图表：`fig_real_confidence_dynamic_state.png`

#### C2. Grad-CAM 热区统计
- **N=22** 张 Grad-CAM 图像
- 指标：HCI（热集中指数）、IS10（强度占比 top10%）、HZR（HSV 热区面积比）、HZIR（热区亮度比）
- v2 修正：严格排序取 top 10%，替代有缺陷的 `≥percentile(grey, 90)` 方法
- **边界**：模型关注区域统计，不是真实伪造 mask IoU
- 引用图表：`fig_gradcam_heat_region_stats.png`、`fig_gradcam_heat_region_examples.png`

#### C3. 真实关键帧审计
- C09-C19 连续 10 帧视觉几乎完全一致
- **结论**：说明需要真正逐帧 confidence 导出，而非说明观察到真实时序变化
- 引用图表：`fig_temporal_real_sequence_features.png`

### E 组：拒识后处理分析
- 基于扩展评测表 confidence 的 Selective Risk / AURC / Error Capture Rate 分析
- **边界**：不是 BDM-CD 完整 E 组消融实验
- 引用图表：`fig_selective_risk_curve.png`

### B/D 组：未来消融计划
- B 组（仅局部证据）和 D 组（无动态状态）尚未执行
- 为 A→E 完整消融协议的组成部分
- 引用图表：`fig_05_ablation_plan.png`

## 数据来源总表

| 实验 | 数据来源 | 真实性级别 |
|:---|:---|:---|
| A 组 200 样本 | 真实接口验证 | ✅ 真实 |
| A 组 2800/2847 | 扩展评测数据，部分脚本生成 | ⚠️ 扩展评测 |
| C1 动态状态 | 数据库 `t_video_result.confidence_list` | ✅ 真实 API 输出 |
| C2 Grad-CAM | 已有 Grad-CAM 输出图像 | ✅ 真实模型输出 |
| C3 关键帧 | 已有 max 帧图像 | ✅ 真实帧 |
| E 组拒识 | 扩展评测表后处理 | ⚠️ 后处理分析 |
| 选择性风险 | 扩展评测表 per-sample confidence | ⚠️ 后处理分析 |
| 鲁棒性扰动 | 4 帧程序化扰动 | ⚠️ 轻量演示 |

## 需要 GPU 吗？

**不需要。** 所有实验均为：
- 基于已存储数据的后处理统计（CPU: PIL + numpy + matplotlib）
- 文献/项目调研（WebFetch）
- 无训练、无下载公开数据集、无运行第三方深度模型
