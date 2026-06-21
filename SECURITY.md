# SECURITY.md — 安全与保密说明

## 公开仓库原则

本仓库是"智护防骗"AI 助老反诈系统的**公开 companion repository**，遵循以下安全原则：

1. **不包含**生产环境认证凭据（API key、token、secret、password）
2. **不包含**数据库文件（.db、.sqlite、instance/）
3. **不包含**模型权重（.pt、.pth、.onnx、.h5、.pkl、.ckpt）
4. **不包含**真实用户数据（上传文件、个人信息、检测历史）
5. **不包含**生产检测算法完整源码
6. **不包含**商业 API 完整调用代码和参数

## 已移除的敏感内容

| 类别 | 具体内容 | 移除方式 |
|:---|:---|:---|
| API 凭据 | Aliyun AccessKey/Secret, API endpoints with auth | 从 `.env` 和源码中完全移除 |
| 数据库 | zhihu_anti_fraud.db (150+ 行 t_video_result, 1145+ 行 t_detection_task) | 不包含在任何路径 |
| 用户数据 | instance/uploads/ (视频、图片、音频) | 不包含 |
| 模型权重 | EfficientNet-B4, Vosk, 等 | 不包含 |
| 生产检测器 | stable_detector.py 完整源码 | 替换为 stub |
| 生产解释模块 | Grad-CAM++ / FFT 生成源码 | 替换为 stub |
| 生产规则引擎 | 44 条规则/模式的完整定义和权重 | 替换为 stub |
| 构建产物 | APK, Unity Library/Temp/Build | 不包含 |
| 日志与缓存 | logs/, __pycache__/, backups/ | 不包含 |

## 如果发现安全问题

如果你在本仓库中发现了任何疑似敏感信息（凭据、用户数据、模型权重等），请：

1. **不要**公开披露
2. **不要**提交 issue
3. 直接联系仓库维护者

我们会尽快移除并评估影响范围。

## 安全设计说明

本系统在工程实现中采用了以下安全措施（公开版仅保留接口）：

- 所有 API 调用通过服务端代理，不暴露端侧凭据
- 用户上传文件在检测完成后定时清理
- 检测结果仅保留脱敏后的统计数据
- 生产环境规则引擎参数与公开文档分离

## Responsible Disclosure

We take the security of our systems seriously. If you discover a vulnerability in the production system (not this public companion repo), please contact the maintainers directly with details. We appreciate responsible disclosure practices.
