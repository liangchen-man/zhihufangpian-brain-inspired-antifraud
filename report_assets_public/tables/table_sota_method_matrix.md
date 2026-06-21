# Table — 开源强基线方法能力矩阵

> 用途：Related Work / Method Positioning。本表盘点开源伪造检测方法，定位 BDM-CD 在方法谱系中的位置。
> 边界：所有第三方方法均为文献/项目调研结果，**本文未复现**。BDM-CD 标注为"方案设计"。

| 方法 | 代码/项目 | 发表/出处 | 输入 | 输出 | 局部定位 | 时序建模 | 拒识/可靠性 | 跨生成器泛化 | 与 BDM-CD 的关系 |
|------|----------|----------|------|------|:---:|:---:|:---:|:---:|------|
| DeepfakeBench | [SCLBD/DeepfakeBench](https://github.com/SCLBD/DeepfakeBench) | NeurIPS 2023 D&B | 图像/视频帧 | 二分类概率 + AUC/EER/AP | 部分spatial detector支持(Grad-CAM等) | 8个video detector支持 | 无原生拒识 | 支持cross-domain evaluation | BDM-CD若进入正式验证阶段，应参考其统一数据/模型/指标协议；A→E消融可对标其frame-level + video-level双轨评估 |
| TruFor | [grip-unina/TruFor](https://grip-unina.github.io/TruFor/) | CVPR 2023 | RGB图像 | pixel-level localization map + integrity score + reliability map | ✅ 核心能力：异常定位图 | ✗ 单帧 | ✅ TCP reliability map | 强（cheapfakes+deepfakes） | L2"局部证据群体"可对齐TruFor的定位图+可靠性图范式；Noiseprint++启发频域证据权重调制 |
| UniversalFakeDetect | [WisconsinAIVision/UniversalFakeDetect](https://github.com/WisconsinAIVision/UniversalFakeDetect) | CVPR 2023 | RGB图像 | real/fake + AP/Acc | ✗ 整图分类 | ✗ 单帧 | ✗ 无条件拒识 | ✅ **核心贡献**：GAN→Diffusion跨生成器泛化 | BDM-CD原型记忆可借鉴CLIP嵌入空间做身份/伪造原型聚类；L4跨域检索可受益于其冻结骨干+线性分类范式 |
| CNNDetection | [peterwang512/CNNDetection](https://peterwang512.github.io/CNNDetection/) | CVPR 2020 | RGB图像(ProGAN训练) | real/fake | ✗ 整图分类 | ✗ | 部分扰动鲁棒性讨论 | ✅ 单生成器→多生成器泛化 | 鲁棒性扰动分析(degradation robustness)启发BDM-CD的扰动压力测试；"shallow fake"检测失败的教训论证需要拒识出口 |
| DIRE | [ZhendongWang6/DIRE](https://github.com/ZhendongWang6/DIRE) | ICCV 2023 | RGB图像 | Diffusion Reconstruction Error + real/fake | ✗ 误差图可作为定位信号但非核心输出 | ✗ 单帧 | 对JPEG/压缩抵抗 | ✅ 扩展到8种扩散模型 | I2I局部重绘可能来自扩散模型；BDM-CD L2频域证据可纳入DIRE式重构误差；DiffusionForensics benchmark可纳入未来评估协议 |
| 智护防骗工程基线 | (本项目后端) | 2026 | 文本/图片/音频/视频(关键帧) | 四模态概率 + 风险等级 + Grad-CAM/FFT可视化 | Grad-CAM++热力图 + FFT频谱 | ✗ 逐帧独立 | 规则阈值+规则引擎后处理 | ✗ 固定模型组合 | **BDM-CD的A组Baseline**；现有4模态检测+可解释性输出为L1/L2提供工程底座 |
| **BDM-CD（本方案）** | (中期PDF) | 设计阶段 | I2I单帧+视频序列 | 风险等级+可疑区域+身份一致性+跨模态冲突+核验建议 | ✅ L2六类局部证据向量(眼/口/肤/边界/频谱/时序) | ✅ L3泄漏积分状态递推 | ✅ L5软竞争+拒识阈值(θ/δ) | 计划：跨生成器泛化验证(F4) | — |

## 补充说明

### 方法选取逻辑
- **DeepfakeBench**: 代表标准化评测协议——BDM-CD 若要进入正式论文阶段，不应另起炉灶，而应在其框架下注册新方法。
- **TruFor**: 代表"局部定位 + 可靠性"——是当前最接近 BDM-CD L2+L5 思想的已有系统。
- **UniversalFakeDetect**: 代表跨生成器泛化——BDM-CD 的原型记忆在概念上与其 CLIP 特征空间的跨域检索一致。
- **CNNDetection**: 代表早期但经典的"单模型跨生成器泛化+扰动敏感性"——其失败案例论证了拒识的必要性。
- **DIRE**: 代表扩散生成时代的检测——I2I 编辑越来越多使用扩散模型，DIRE 的重构误差可作为 L2 频域证据的扩展。

### 关键差异
BDM-CD 与上述方法的核心差异不在单一模块，而在**将局部证据、时间状态、记忆检索与竞争拒识组织为一条层级信用分配通路**——这种"证据→状态→记忆→竞争→可塑性"的信息处理链在当前开源方法中尚无直接对应。

### 边界声明
- 上表中除"智护防骗工程基线"外，所有方法均**未在本文中复现**。
- 方法能力判断来自项目主页/README/论文摘要的公开信息，非完整实测对比。
- BDM-CD 行标注为"方案设计"，仅 D1-D7 来自中期PDF。

> 生成日期: 2026-06-21 | 来源: GitHub项目主页 + 论文主页调研
