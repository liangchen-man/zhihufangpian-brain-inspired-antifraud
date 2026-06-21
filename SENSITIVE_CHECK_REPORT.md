# SENSITIVE_CHECK_REPORT.md — 脱敏检查报告

> 检查日期: 2026-06-21 | 目标目录: `zhihufangpian_public_repo_20260621/`

## 扫描命令

```bash
# 凭据检测
grep -rn "ACCESS_KEY\|SECRET\|TOKEN\|API_KEY\|password" --include="*.py" --include="*.md" --include="*.json" --include="*.txt" .

# 数据库
find . -name "*.db" -o -name "*.sqlite" -o -name "*.sqlite3"

# 模型权重
find . -name "*.pt" -o -name "*.pth" -o -name "*.onnx" -o -name "*.h5" -o -name "*.pkl" -o -name "*.ckpt"

# 用户数据
find . -path "*/uploads/*" -o -path "*/instance/*"

# 环境变量
find . -name ".env" -o -name "*.env"

# 日志与缓存
find . -name "*.log" -o -path "*/logs/*" -o -path "*/__pycache__/*"
```

## 发现项

| # | 扫描目标 | 结果 | 说明 |
|:---:|:---|:---:|:---|
| 1 | ACCESS_KEY | 0 hits | — |
| 2 | SECRET | 0 hits (仅 SECURITY.md 文档说明性引用) | ✅ 安全 |
| 3 | TOKEN | 0 hits | — |
| 4 | API_KEY | 0 hits (仅 SECURITY.md 文档说明性引用) | ✅ 安全 |
| 5 | password | 0 hits | — |
| 6 | *.db | 0 files | — |
| 7 | *.sqlite / *.sqlite3 | 0 files | — |
| 8 | *.pt / *.pth / *.onnx | 0 files | — |
| 9 | *.h5 / *.pkl / *.ckpt | 0 files | — |
| 10 | uploads/ | 0 paths | — |
| 11 | instance/ | 0 paths | — |
| 12 | .env | 0 files | — |
| 13 | *.log / logs/ | 0 files | — |
| 14 | __pycache__/ | 0 files | — |

## 处理方式

- **SECURITY.md 中的说明性引用**：`API key`、`token`、`secret`、`password` 仅出现在 SECURITY.md 中描述"已移除"的语境中，不是真实凭据。无需处理。
- **所有 stub 模块**：`video_detector_stub.py`、`explanation_stub.py`、`rule_engine_stub.py` 仅返回固定 JSON，不含任何生产逻辑或凭据。
- **所有文档**：`docs/` 中的 Markdown 文件仅含架构描述、伪代码和实验总结，不含源码或凭据。

## 最终判定

✅ **SAFE** — 公开仓库未发现任何敏感内容。可以安全上传到 GitHub。

## 敏感内容排除清单

| 类别 | 已排除项 |
|:---|:---|
| 认证凭据 | `.env`, Aliyun AccessKey/Secret, API token, cookie |
| 数据库 | `zhihu_anti_fraud.db` (150行 t_video_result + 1145行 t_detection_task)，`instance/` 目录 |
| 模型权重 | EfficientNet-B4, Vosk, 所有 .pt/.pth/.onnx/.h5/.pkl/.ckpt |
| 用户数据 | `instance/uploads/` 全部视频/图片/音频文件 |
| 生产源码 | `stable_detector.py` 完整检测逻辑，`demo.py` Grad-CAM/FFT 生成，规则引擎 44 条完整规则 |
| 构建产物 | APK, Unity Library/Temp/Build |
| 日志 | logs/, __pycache__/, backups/ |

## 核心算法 Stub 替换清单

| 原生产文件 | 公开替代 | 替换方式 |
|:---|:---|:---|
| `app/services/stable_detector.py` (检测器核心) | `backend_public/services/video_detector_stub.py` | 返回固定 JSON |
| `app/services/explanation/demo.py` (Grad-CAM/FFT) | `backend_public/services/explanation_stub.py` | 返回固定 JSON |
| `app/services/stable_detector.py` (规则引擎) | `backend_public/services/rule_engine_stub.py` | 返回固定 JSON |
| `app/routes/integration_app.py` (API 路由) | `backend_public/routes/detection_api_stub.py` | 保留路由结构，移除业务逻辑 |
| `app/database.py` (7 表 schema) | `docs/architecture.md` | 仅概念架构描述 |
