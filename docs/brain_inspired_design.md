# BDM-CD 类脑方案设计

## 概述

BDM-CD（Brain-inspired Dynamic Memory and Competitive Decision）是一个将类脑计算机制映射为人脸伪造检测后端的方案设计框架。它不替代已有检测器，而是在检测器输出之上构建类脑风格的状态建模、记忆匹配和竞争决策机制。

## 五层架构（对应 5 个课程机制）

```
L1: Preprocessing & Normalization
      ↓
L2: Local Evidence Group ──→ 群体活动 (Population Activity)
  · Grad-CAM hot zones → regional evidence
  · FFT band cues → spectral evidence
  · Rule-engine matches → semantic evidence
      ↓
L3: Dynamic State Update ──→ 神经元动力学 (Neuronal Dynamics)
  S_t = α·S_{t-1} + β·W_r·R_t + γ·M_t
  · EMA smoothing with leak coefficient α
  · Threshold-crossing flip detection
      ↓
L4: Prototype Memory ──→ 吸引子记忆 (Attractor Memory)
  · Four prototypes: Genuine / Forged / Uncertain / Multi-modal-forged
  · Cosine similarity matching
      ↓
L5: Competitive Rejection ──→ 竞争决策 (Competitive Decision)
  · Softmax with temperature T
  · Dual-gate rejection:
    - Max confidence < θ_reject
    - Competition margin < δ_margin
      ↓
  Feedback loop ──→ 突触可塑性 (Synaptic Plasticity)
  · Prototype update with learning rate η
  · Evidence weight modulation
```

## 核心公式

### 动态状态更新

```
S_t = α · S_{t-1} + (1 - α) · c_t
```

其中 c_t 为 t 时刻的检测器置信度，α ∈ [0.6, 0.8] 为泄漏系数。

### 竞争拒识

```
p_i = exp(z_i / T) / Σ_j exp(z_j / T)
decision = reject  if  max(p) < θ_reject  OR  max(p) - second_max(p) < δ_margin
```

### 原型记忆匹配

```
sim(S_t, M_k) = (S_t · M_k) / (||S_t|| · ||M_k||)
k* = argmax_k sim(S_t, M_k)
```

## 伪代码

```
Algorithm 1: BDM-CD dynamic risk inference

Input:  local evidence vector R_t,
        previous state S_{t-1},
        prototype memory M = {M_1, M_2, M_3, M_4},
        evidence weight W_r,
        leak coefficient α,
        temperature T,
        rejection threshold θ,
        competition margin δ
Output: risk score y_t, rejection decision u_t

1.  Normalize R_t to unit length.
2.  Update dynamic state:
      S_t = α · S_{t-1} + (1 - α) · W_r · R_t
3.  Match S_t with each prototype M_k:
      sim_k = cosine_similarity(S_t, M_k)  for k = 1..4
4.  Apply temperature-controlled softmax:
      p_k = softmax(sim_k / T)  for k = 1..4
5.  Compute risk score:
      y_t = p_forged + 0.5 · p_uncertain + λ · p_multimodal_forged
6.  Dual-gate rejection:
      if max(p) < θ OR max(p) - second_max(p) < δ:
          u_t = REJECT
      else:
          u_t = ACCEPT
7.  Return (y_t, u_t).
```

## 与现有方法的差异

| 维度 | 传统二分类 | BDM-CD |
|:---|:---|:---|
| 证据粒度 | 整图 → 单一分数 | 多区域局部证据向量 |
| 时序建模 | 无 | EMA 动态状态递推 |
| 身份记忆 | 无 | 四类原型吸引子 |
| 不确定处理 | 强制二分类 | 双重门控拒识 |
| 可解释性 | 黑盒 | 热区+频域+规则匹配 |

## 工程实现边界

- BDM-CD 当前为**方案设计**，不是已完整实现的端到端类脑检测器
- 工程原型中的 4 模态检测器为传统架构（CNN + API）
- EMA 动态状态实验为基于已存储历史置信度的后处理分析
- 真正的 Hopfield 网络训练、在线突触可塑性仍属未来工作
