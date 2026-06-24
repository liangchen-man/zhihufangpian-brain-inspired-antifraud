# 智护防骗 AI 助老反诈系统 — BDM-CD 类脑视觉伪造检测

> **《类脑计算》课程报告配套公开仓库**

[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Report Status](https://img.shields.io/badge/report-course--final-blue)]()

## 概述

本仓库是《类脑动态记忆与竞争决策启发下的 Image-to-Image 人脸伪造检测改进方案设计——以"智护防骗"AI 助老反诈系统为应用背景》课程报告的 **公开配套仓库**。

核心主题是 **BDM-CD（Brain-inspired Dynamic Memory and Competitive Decision）**——将群体活动、神经元动力学、吸引子记忆、竞争决策和突触可塑性五种类脑计算机制映射为人脸伪造检测的改进方案。应用背景为"智护防骗"AI 助老反诈系统，支持文本、图片、音频、视频四模态检测。

> 为避免泄露密钥、真实样本和部署配置，本仓库移除了 API 密钥、数据库、真实上传文件和模型权重，保留课程展示所需的代码结构、接口示例和实验图表。

## BDM-CD 五层框架

```
L1: Preprocessing & Normalization
      ↓
L2: Local Evidence Group ──→ 群体活动 (Population Activity)
  · Grad-CAM 热区 → 区域证据
  · FFT 频段线索 → 频谱证据
  · 规则引擎匹配 → 语义证据
      ↓
L3: Dynamic State Update ──→ 神经元动力学 (Neuronal Dynamics)
  S_t = α·S_{t-1} + β·W_r·R_t + γ·M_t
      ↓
L4: Prototype Memory ──→ 吸引子记忆 (Attractor Memory)
  · 四类原型：真实身份一致 / 局部编辑 / 低质量不确定 / 高风险伪造
      ↓
L5: Competitive Rejection ──→ 竞争决策 (Competitive Decision)
  · 温度控制软竞争 + 双重门控拒识
      ↓
  Feedback loop ──→ 突触可塑性 (Synaptic Plasticity)
```

## 仓库结构

```
zhihufangpian-brain-inspired-antifraud/
  README.md                         ← 本文件
  LICENSE                           ← MIT License
  .gitignore
  docs/
    brain_inspired_design.md        ← BDM-CD 类脑方案设计
    bdm_cd_algorithm_overview.md    ← 算法思想与伪代码
    experiment_summary.md           ← 实验总览
    engineering_baseline.md         ← 工程基线说明
  backend_public/
    app.py                          ← Flask app stub
    routes/
      detection_api_demo.py         ← 检测 API demo
    services/
      video_detector_demo.py        ← 视频检测 demo
      explanation_demo.py           ← 可解释性 demo
      rule_engine_demo.py           ← 规则引擎 demo
    requirements.txt
  report_assets_public/
    figures/                        ← 公开论文图表
    tables/                         ← 统计表
  examples/
    api_response_examples.json      ← API 响应示例
```

## 快速开始

```bash
cd backend_public
pip install -r requirements.txt
python app.py
```

服务运行在 `http://localhost:5000`，提供以下端点（demo 模式）：

| 端点 | 方法 | 说明 |
|:---|:---:|:---|
| `/api/detect/text` | POST | 文本诈骗检测 demo |
| `/api/detect/image` | POST | 图片伪造检测 demo |
| `/api/detect/audio` | POST | 音频伪造检测 demo |
| `/api/detect/video` | POST | 视频伪造检测 demo |
| `/api/explain` | POST | 可解释性 demo |
| `/api/health` | GET | 健康检查 |

## 实验图表

本仓库包含以下实验图表（位于 `report_assets_public/figures/`）：

- BDM-CD 五层架构图
- 50 组 Grad-CAM + FFT 多样本证据墙（Celeb-DF v1，10 源 × 14 目标身份）
- 真实逐帧 confidence 动态状态图（EMA 平滑，5 个唯一序列）
- Grad-CAM 热区统计图（HCI/IS10/HZR 指标）
- Coverage-Risk / Selective Risk 曲线
- 鲁棒性扰动演示图
- A→E 消融协议图
- SOTA 方法矩阵与 Benchmark 对齐

## 类脑机制映射

| 课程机制 | BDM-CD 模块 | 数学表达 |
|:---|:---|:---|
| 群体活动 | L2 局部证据群体 | R_t = [r_spatial, r_spectral, r_semantic] |
| 神经元动力学 | L3 动态状态递推 | S_t = α·S_{t-1} + (1-α)·R_t |
| 吸引子记忆 | L4 原型匹配 | sim_k = cos(S_t, M_k) |
| 竞争决策 | L5 软竞争 + 拒识 | softmax(T) + dual-gate |
| 突触可塑性 | 反馈回路 | M_k* ← (1-η)·M_k* + η·S_t |

## 技术栈

- Python 3.10+ / Flask
- Android (Kotlin) / Unity (C#)
- Grad-CAM++ / FFT 可解释性
- matplotlib / numpy / PIL（图表与实验）

## 专利

白霄腾本人为相关发明专利的申请人及第一发明人。专利名称：《一种基于多模态检测与 LSTM 模型的适老化反诈智护系统》，申请号 202511444365.8，申请日 2025-10-10，状态：国家知识产权局已受理。

## 如何引用

```
白霄腾. 类脑动态记忆与竞争决策启发下的 Image-to-Image 人脸伪造检测改进方案设计——
以"智护防骗"AI 助老反诈系统为应用背景 [课程报告]. 类脑计算, 2026.
```

## 许可

MIT License — 详见 `LICENSE`。
