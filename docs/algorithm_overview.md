# 算法思想与伪代码

本文档描述 BDM-CD 框架的核心算法设计。完整生产实现和模型权重未包含在本公开仓库中。

## 问题定义

给定输入人脸图像/视频帧 x，传统伪造检测器输出单一置信度 c = f(x)。BDM-CD 在此基础上构建：

1. **局部证据向量** R_t：将模型关注区域组织为结构化证据
2. **动态状态** S_t：时序帧间泄漏积分，降低抖动
3. **原型记忆匹配**：与四类吸引子状态比较
4. **竞争拒识**：不确定样本拒绝输出

## Algorithm 1: 局部证据向量构建

```
Input:  image x, gradcam heatmap H, fft spectrum F,
        rule-engine semantic cues L
Output: local evidence vector R

1.  Detect hot zones from H:
      HZ = {pixels | HSV red/yellow in jet colormap}
2.  Extract regional statistics:
      r_spatial = [HCI, IS10, HZR, HZIR, centroid_x, centroid_y]
3.  Extract spectral cues from F:
      r_spectral = [hf_energy_ratio, spectral_entropy, peak_freq]
4.  Extract semantic cues from L:
      r_semantic = [rule_match_count, max_rule_confidence]
5.  Concatenate:
      R = [r_spatial || r_spectral || r_semantic]
6.  Normalize R to unit L2 norm.
7.  Return R.
```

## Algorithm 2: BDM-CD 动态风险推理

```
Input:  local evidence vector R_t,
        previous state S_{t-1},
        prototype memory M = {M_genuine, M_forged, M_uncertain, M_multimodal},
        leak coefficient α ∈ [0.6, 0.8],
        temperature T,
        rejection threshold θ,
        competition margin δ
Output: risk score y_t, rejection decision u_t

1.  Update dynamic state:
      S_t = α · S_{t-1} + (1 - α) · R_t

2.  For each prototype k ∈ {1,2,3,4}:
      sim_k = (S_t · M_k) / (||S_t|| · ||M_k||)

3.  Temperature-controlled competition:
      p_k = exp(sim_k / T) / Σ_j exp(sim_j / T)

4.  Risk aggregation:
      y_t = p_forged + 0.5 · p_uncertain + λ · p_multimodal

5.  Dual-gate rejection:
      margin = max(p) - second_max(p)
      if max(p) < θ or margin < δ:
          u_t = REJECT, request_human_review()
      else:
          u_t = ACCEPT

6.  If u_t == ACCEPT and margin > δ_plasticity:
      Update closest prototype M_k* with learning rate η:
          M_k* = (1 - η) · M_k* + η · S_t

7.  Return (y_t, u_t).
```

## 复杂度分析

| 操作 | 复杂度 | 备注 |
|:---|:---|:---|
| 局部证据提取 | O(HW) per frame | 热区检测 + 排序 top-K% |
| 动态状态更新 | O(d) | d=~20 维证据向量 |
| 原型匹配 | O(K·d) | K=4 原型 |
| 竞争拒识 | O(K) | softmax + 门控 |
| 可塑性更新 | O(d) | 仅 ACCEPT 时触发 |

总增量 < 1ms per frame in CPU，适合实时部署。

## 与课程机制的对应

| 课程机制 | 算法组件 | 数学表达 |
|:---|:---|:---|
| 群体活动 | L2 局部证据群体 | R_t = [r_spatial, r_spectral, r_semantic] |
| 神经元动力学 | L3 动态状态递推 | S_t = α·S_{t-1} + (1-α)·R_t |
| 吸引子记忆 | L4 原型匹配 | sim_k = cos(S_t, M_k) |
| 竞争决策 | L5 软竞争 + 拒识 | softmax(T) + dual-gate |
| 突触可塑性 | 反馈回路 | M_k* ← (1-η)·M_k* + η·S_t |
