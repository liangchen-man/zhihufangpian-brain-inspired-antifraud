# 系统架构说明 — 智护防骗

## 总体架构

"智护防骗"工程原型是一个多模态 AI 反诈检测系统，支持文本、图片、音频、视频四种输入模态。

### 架构层次

```
┌──────────────────────────────────────────┐
│           Frontend (Android / Unity)      │
├──────────────────────────────────────────┤
│           API Gateway (Flask)             │
├──────────┬──────────┬──────────┬─────────┤
│  Text    │  Image   │  Audio   │  Video  │
│  Detector│  Detector│  Detector│ Detector│
├──────────┴──────────┴──────────┴─────────┤
│         Explanation Engine                │
│    (Grad-CAM++ / FFT / Rule Match)        │
├──────────────────────────────────────────┤
│     Rule Engine + Case Library            │
├──────────────────────────────────────────┤
│     Risk Fusion & Decision Layer          │
└──────────────────────────────────────────┘
```

### 数据流

1. 用户通过 Android App 或 Unity Web 前端提交检测请求（文本/图片/音频/视频）
2. API Gateway 路由到对应模态的检测器
3. 检测器调用底层模型/API 获取初步判定
4. Explanation Engine 生成可解释性输出（Grad-CAM、FFT 频谱、规则命中）
5. Rule Engine 和 Case Library 提供规则匹配和相似案例参考
6. Risk Fusion 层综合多源信号产生最终风险评分和决策

## 公开版与生产版的差异

| 组件 | 生产版 | 公开版 |
|:---|:---|:---|
| 文本检测器 | 阿里云 NLP API + 自有规则 | stub |
| 图片检测器 | EfficientNet-B4 + 自有分类器 | stub |
| 音频检测器 | Vosk 唤醒词 + 阿里云 ASR | stub |
| 视频检测器 | 阿里云 FaceBody API + 逐帧推理 | stub |
| 解释引擎 | 完整 Grad-CAM++ / FFT 生成 | stub |
| 规则引擎 | 44 条规则/模式/权重项 | stub |
| 案例库 | 完整案例检索 | stub |
| 数据库 | SQLite (7 表 + 视图 + 触发器) | 不包含 |
