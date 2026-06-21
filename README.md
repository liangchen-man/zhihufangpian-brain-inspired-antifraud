# 智护防骗 AI 助老反诈系统 — 类脑视觉伪造检测

> **Public Companion Repository** — 课程报告配套公开仓库

[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Report Status](https://img.shields.io/badge/report-course--final-blue)]()
[![Sensitive Clean](https://img.shields.io/badge/sensitive-removed-red)]()

## 概述

本仓库是《类脑动态记忆与竞争决策启发下的 Image-to-Image 人脸伪造检测改进方案设计——以"智护防骗"AI 助老反诈系统为应用背景》课程报告的 **公开配套仓库**。

**重要声明：本仓库不是完整生产系统。** 核心检测算法、模型权重、API 密钥、数据库、真实用户数据已全部移除。仓库仅保留架构文档、方法设计说明、公开实验图表、脱敏统计表、API stub 和可运行的 toy demo。

## 项目背景

随着 AIGC 深度伪造技术对老年人群体的电信诈骗威胁加剧，需要多模态、可解释、具备不确定拒识能力的伪造检测系统。"智护防骗"工程原型支持文本、图片、音频、视频四模态检测，并基于类脑计算原理设计了 BDM-CD（Brain-inspired Dynamic Memory and Competitive Decision）改进方案。

## 仓库结构

```
zhihufangpian_public_repo/
  README.md                    ← 本文件
  LICENSE                      ← MIT License
  .gitignore
  SECURITY.md                  ← 安全与保密说明
  docs/
    architecture.md            ← 系统架构说明
    brain_inspired_design.md   ← BDM-CD 类脑方案设计
    algorithm_overview.md      ← 算法思想与伪代码
    experiment_summary.md      ← 实验总览与边界
    boundary_statement.md      ← 实现边界声明
  backend_public/
    app.py                     ← Flask app stub
    routes/
      detection_api_stub.py    ← 检测 API stub
    services/
      video_detector_stub.py   ← 视频检测 stub
      explanation_stub.py      ← 可解释性 stub
      rule_engine_stub.py      ← 规则引擎 stub
    requirements.txt
  report_assets_public/
    figures/                   ← 公开论文图表
    tables/                    ← 脱敏统计表
  examples/
    api_response_examples.json ← API 响应示例
```

## 论文中展示 vs 仓库中保留

| 论文中允许展示 | 本仓库保留策略 |
|:---|:---|
| BDM-CD 总体框架图 | ✅ `figures/` 中提供 |
| 类脑机制→模块映射表 | ✅ `tables/` 中提供 |
| 数学公式（S_t = α·S_{t-1} + ...） | ✅ 文档中完整保留 |
| 模块级伪代码 (Algorithm 1) | ✅ 文档中完整保留 |
| Grad-CAM / FFT 解释性示例图 | ✅ `figures/` 中提供 |
| 实验统计图（EMA 动态状态 / 热区统计） | ✅ `figures/` 中提供 |
| 生产源码（detector/explanation/rule_engine 完整实现） | ❌ 替换为 stub |
| 模型权重（.pt/.pth/.onnx/.h5） | ❌ 不包含 |
| API 密钥 / Token / Secret | ❌ 不包含 |
| 数据库记录（.db/.sqlite） | ❌ 不包含 |
| 真实用户上传文件 | ❌ 不包含 |
| 规则引擎 44 条完整规则和权重 | ❌ 替换为 stub |

## 快速开始

### 1. 安装依赖

```bash
cd backend_public
pip install -r requirements.txt
```

### 2. 运行公开 stub demo

```bash
python app.py
```

服务运行在 `http://localhost:5000`，提供以下端点（stub 模式）：

| 端点 | 方法 | 说明 |
|:---|:---:|:---|
| `/api/detect/text` | POST | 文本诈骗检测 stub |
| `/api/detect/image` | POST | 图片伪造检测 stub |
| `/api/detect/audio` | POST | 音频伪造检测 stub |
| `/api/detect/video` | POST | 视频伪造检测 stub |
| `/api/explain` | POST | 可解释性 stub |
| `/api/health` | GET | 健康检查 |

所有端点返回标准 JSON 响应（格式见 `examples/api_response_examples.json`）。

### 3. API 响应格式

```json
{
  "risk_score": 0.0,
  "confidence_list": [],
  "decision": "stub_only",
  "explanation": "This public repository exposes API shape only. Production model, decision rules, and credentials are withheld for privacy and IP reasons.",
  "explanation_cues": {
    "gradcam_path": null,
    "fft_path": null,
    "note": "Visualization examples are provided as report assets only."
  }
}
```

## 保密内容清单

以下内容已从本公开仓库**完全移除**：

| 类别 | 移除项 | 原因 |
|:---|:---|:---|
| 认证凭据 | `.env`, API key, access key, token, cookie | 安全 |
| 数据库 | `*.db`, `*.sqlite`, `*.sqlite3`, `instance/` | 用户隐私 |
| 模型权重 | `*.pt`, `*.pth`, `*.onnx`, `*.h5`, `*.pkl`, `*.ckpt` | 知识产权 |
| 用户数据 | `uploads/`, 音频/视频/图片文件, 历史记录 | 用户隐私 |
| 生产源码 | 完整 detector/explanation/rule_engine 实现 | 知识产权 |
| 构建产物 | `*.apk`, `Library/`, `Temp/`, `Obj/`, `Build/`, `_build_work/` | 非必要 |
| 日志 | `*.log`, `logs/`, `__pycache__/`, `backups/` | 非必要 |
| 规则细节 | 生产规则引擎完整模式、权重和敏感词表 | 安全 |

详见 `SECURITY.md`。

## 如何引用

如果参考了本仓库或课程报告，请引用：

```
白霄腾. 类脑动态记忆与竞争决策启发下的 Image-to-Image 人脸伪造检测改进方案设计——
以"智护防骗"AI 助老反诈系统为应用背景 [课程报告]. 类脑计算, 2026.
```

## 技术栈

- Python 3.10+ / Flask
- Android (Kotlin) / Unity (C#)
- 阿里云 API
- Grad-CAM++ / FFT
- matplotlib (图表)

## 许可

MIT License — 详见 `LICENSE`。

## 联系

课程相关问题请联系报告作者。安全相关问题请先阅读 `SECURITY.md` 再通过 appropriate channel 报告。
