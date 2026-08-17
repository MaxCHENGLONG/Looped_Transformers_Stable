# TAC 短文研究计划：用控制理论证明 Looped Transformer 架构的稳定性

## 0. 三篇论文的学习结论

### 论文 1: Geiping et al. 2025 (arXiv:2502.05171) — Huginn
- 架构：prelude P -> 随机初始化 s0 -> 循环块 R(e, s) 迭代 r 次 -> coda C。
- 关键经验发现：
  - 输入注入 e 每步注入有助于稳定递归，促进与初始化无关的收敛（path independence）。
  - 很多 token 的潜在状态 s_i 收敛到固定点；但也存在 orbit 和 slider 等非固定点行为。
  - 训练使用随机递归次数 + 截断 BPTT，测试时可外推到更多次递归。
- 控制理论缺口：没有给出任何稳定性条件、收敛速率或固定点存在唯一性证明。

### 论文 2: Altafini 2025 (arXiv:2511.11553) — 自注意力动力学多稳态
- 连续时间 ODE 模型：ẋ_i = (I - x_i x_i^T) V Σ_j A_ij(x) x_j，状态在 S^{d-1} 上。
- 主要结果：
  - 多智能体 Oja 流：W(x)=1/2(λ1 - (1/n)m^T V m) 是 Lyapunov 函数，几乎全局收敛到 v1（Theorem 1）。
  - 自注意力动力学：consensus v1 局部渐近稳定；其他 consensus 不稳定；bipartite consensus 条件稳定；polygonal 不稳定；clustering 稳定性未解析（Theorem 2）。
- 明确把离散时间情形、多头、MLP 留作 future work（第 7 节）。这正是我们 TAC 短文的切入点。

### 论文 3: Blayney et al. 2026 (arXiv:2604.11791) — Looped LM 机制分析
- 提出循环固定点：S^k(X')=X' => 任意循环置换后的层也达到固定点（Prop 4.1）。
- 若残差流逐层有界，注意力模式 Lipschitz 依赖于残差流，残差流收敛 => 注意力模式收敛（Prop 4.2，常数 2BκL_sm/√d）。
- 经验发现：输入注入与 norm 结构影响固定点稳定性；稳定模型可外推到未见过的递归次数，不稳定模型不行。
- 缺口：Prop 4.1/4.2 只是观察式命题，没有反馈系统的 Lyapunov/收缩/ISS 证明，也没有谱条件。

## 1. 核心研究思路

把 looped transformer 写成离散时间非线性系统：

  z_{k+1} = R(z_k, e),   k = 0,...,L-1,   z_0 ~ N(0, σ²I)

其中 z_k 是残差流/潜在状态，e 是 prelude 输出的输入注入（外生输入），R 是共享的
recurrent block（adapter + 若干 pre-norm Transformer 层 + 输出 RMSNorm）。
“稳定性”定义为：对任意初始 z_0，z_k 收敛到（局部）唯一固定点 z*(e)，且注意力
模式 S_l(z_k) 收敛；系统对输入 e 有 ISS/ Lipschitz 性质。

我们要证明的定理分三层：
1. 架构层：收缩性 => 全局指数稳定 + 输入-状态稳定（ISS） + 注意力输出稳定。
2. 局部层：一般 fixed point 的 Lyapunov 线性化判据（可计算）。
3. 机制层：离散时间自注意力共识/多稳态的显式谱条件（把 Altafini 连续时间结果
   离散化，并与 value 矩阵谱联系起来）。

## 2. 需要证明的定理

### 定理 1（收缩性 => 全局指数稳定与 ISS，架构层）
设 R(·,e): X -> X（X 为有限维赋范线性空间，X 为闭集）满足：
  (A1) 存在 ρ ∈ (0,1)，对任意 z,z' ∈ X, e ∈ E：
       ||| R(z,e) - R(z',e) ||| ≤ ρ ||| z - z' |||；
  (A2) 存在 L_e ≥ 0：||| R(z,e) - R(z,e') ||| ≤ L_e ||| e - e' |||。
则：
  (i) 对每个 e，存在唯一固定点 z*(e)=R(z*(e),e)；
  (ii) 全局指数稳定：||| z_k(e) - z*(e) ||| ≤ ρ^k ||| z_0 - z*(e) |||；
  (iii) 固定点映射 Lipschitz（ISS 增益）：
       ||| z*(e) - z*(e') ||| ≤ L_e/(1-ρ) ||| e - e' |||；
  (iv) 轨迹级 ISS：对任意 e,e' 和初值 z_0,z_0'，
       ||| z_k(e) - z_k(e') ||| ≤ ρ^k ||| z_0 - z_0' ||| + L_e (1-ρ^k)/(1-ρ) ||| e-e' |||。

用途：这是架构设计的“安全证书”。只要 recurrent block 是 ρ-收缩，测试时迭代任意
多次都稳定，且对输入注入扰动不敏感；给“path independence”一个充分条件。
证明工具：Banach 不动点定理 + 离散 Gronwall/几何级数。

### 定理 2（注意力模式输出稳定，架构层，推广论文 3 的 Prop 4.2）
在定理 1 条件下，固定层 l 的注意力模式 S_l(z)=softmax(z W_Q W_K^T z^T/√d)。
若注意力输入有界 ||X_l(z)|| ≤ B，令 κ_l=||W_Q W_K^T||，L_sm 为 softmax Lipschitz
常数（可取 1/2, Nair 2025），则
  ||| S_l(z_k) - S_l(z*(e)) ||| ≤ (2Bκ_l L_sm/√d) ρ^k ||| z_0 - z*(e) |||。
即潜在状态收缩 => 注意力模式同速率收缩，模型对未见过的递归次数保持稳定推理行为。
用途：解释 Blayney 等观察到的“固定点达到后注意力头行为稳定”；为“稳定模型可外推”
提供定量上界。
证明工具：论文 3 的代数计算 + 定理 1。

### 定理 3（一般 fixed point 的 Lyapunov 线性化判据，可计算）
设 z* 是 R(·,e) 的 fixed point，J = ∂R/∂z(z*,e)。则 z* 局部指数稳定当且仅当
ρ(J) < 1。等价地，对任意 Q≻0，离散 Lyapunov 方程 J^T P J - P = -Q 有唯一解
P≻0，此时 V(δ)=δ^T P δ 是局部 Lyapunov 函数，满足
  V(z_{k+1}-z*) - V(z_k-z*) ≤ -δ_k^T Q δ_k。
用途：给定任意训练好的 looped transformer，我们不需要知道 R 的解析式，只需用
自动微分/幂迭代求 J 的谱半径或解 Lyapunov 方程，即可判定该 fixed point 的局部
稳定性并给出二次 Lyapunov 函数。这是实验部分的核心验证工具。
证明工具：离散时间 Lyapunov 间接法（线性化定理） + 离散 Lyapunov 逆定理。

### 定理 4（离散时间自注意力共识稳定性，机制层，Altafini 的离散化）
考虑 token x_i ∈ S^{d-1}，离散时间 looped self-attention：
  x_i(k+1) = Π_{S^{d-1}}[ x_i(k) + η (I - x_i(k)x_i(k)^T) V Σ_j A_ij(x(k)) x_j(k) ],
  A_ij(x) = softmax(β (Q x_i, K x_j))。
设 V=V^T，特征值 λ1 > λ2 ≥ ... ≥ λd，λ1 > 0 简单。则：
  (i) 每个 consensus x_i = v_k（v_k 为 V 的特征向量）都是 fixed point；
  (ii) 在 x_i=v_k 处，切向线性化谱为
       { 1 - η(λk - λh) : h≠k } ∪ { 1 - η λk, 重数 (n-1)(d-1) }；
  (iii) 主特征向量 consensus x_i=v_1 局部指数稳定 当且仅当
       0 < η < η* := 2 / max(λ1, λ1 - λd) = 2/(λ1 - min(0,λd))；
  (iv) 其他 consensus x_i=v_k（k≥2）不稳定（因为 1 + η(λ1-λk) > 1）。
  (v) β→0 时退化为多智能体 Oja 流的离散化，结论相同。

用途：这是全文的“控制理论核心”。它把 looped transformer 的局部稳定性直接与
value 矩阵 V 的特征值、残差步长 η 联系起来，给出一个可验证的阈值 η*。说明
为什么 Looped Transformer 的 recurrent block 会倾向把 token 推向 V 的主特征向量
方向（与 Altafini 的连续时间结论平行）。
证明工具：切向线性化 + 谱半径计算；attention 导数在 consensus 处为 0 的引理。
状态：我们已在 d=3,n=10 的 toy 上数值验证了该谱公式和阈值 η*（见
research/discrete_sa_stability.png, toy_stability.py）。

### 定理 5（可选，离散时间 bipartite consensus 与多稳态）
在定理 4 的模型下，bipartite consensus x_i = ±v_k 的切向线性化可显式写成
u^+ = (I + η J_k) u，其中 J_k 具有 2×2 分块结构（分块按 n1/n2 符号分组与公共/差分
模态分解）。该平衡点局部指数稳定当且仅当 ρ(I+ηJ_k)<1。进一步在 d=4,n=10 的
小系统上做穷举数值分类，预期得到与 Altafini 连续时间相似的多稳态图景：稳定
bipartite consensus 主要对齐 v1，少量对齐 v_d（当 λ_d<0 且 |λ_d|>λ1 时）。
用途：解释 looped transformer 中观察到的 orbit/多模态收敛行为，为“多稳态”提供
离散时间判据。若 6 页写不下，可移到附录或作为 remark。
证明工具：线性化；闭式谱表达式需要小心处理 attention 导数在 bipartite 处非零的
项（我们计划补全该计算）。

## 3. 实验设计（怎么验证每个定理）

### 实验 A：定理 1/3 的收缩与 Lyapunov 验证（合成系统）
- 随机生成具有已知 Lipschitz 常数 ρ ∈ {0.7,0.9,0.99} 的 recurrent block（如
  z_{k+1} = A z_k + b + ρ' tanh(...) 或谱归一化的小 Transformer）。
- 验证：
  - 不同 z_0 收敛到同一 z*(e)；
  - log ||z_k - z*|| 斜率 ≈ log ρ；
  - ||z*(e)-z*(e')|| ≤ L_e/(1-ρ)||e-e'|| 紧致性；
  - 用自动微分求 J，解 Lyapunov 方程，检验 P≻0。
- 输出：收敛曲线、理论 vs 实际速率表、Lyapunov 矩阵。

### 实验 B：定理 4 的离散自注意力稳定性（合成系统，已完成初版）
- d=3, n=10；d=20, n=100；V 随机对称，Q,K 随机。
- 验证：
  - consensus v1 在 η<η* 时收敛、η>η* 时发散/周期（阈值图，已得到初步结果）；
  - 谱公式 ρ(I+ηJ) 与实测收缩率一致（已得到初步结果）；
  - bipartite consensus 稳定性穷举（d=4,n=10，仿 Altafini Example 3）。
- 输出：η-谱半径曲线、相图、收敛轨迹 PCA 图。
- 已生成：research/discrete_sa_stability.png。

### 实验 C：真实/小规模 Looped Transformer 的 fixed point 稳定性（定理 2/3）
- 用小规模训练（如 d_model=512，4 层循环块，带输入注入，预训练 3.7B tokens，
  可参考论文 3 附录 B 的 nanochat 设置）得到 2-3 个模型：
  (i) 带输入注入 + sandwich norm（预期稳定）；
  (ii) 无输入注入 + pre-norm（稳定但退化）；
  (iii) Ouro 式 norm（预期不稳定）。
- 对每个模型：
  - 迭代 R 128 次估计 fixed point z*；
  - 求 J = ∂R/∂z(z*,e)（自动微分或有限差分），算 ρ(J)；
  - 解离散 Lyapunov 方程，判断 P≻0；
  - 实测收敛速率（相邻残差差比值）与 ρ(J) 比较；
  - 验证定理 2 的注意力模式上界（B、κ_l 用实际权重计算，L_sm=1/2）。
- 若算力允许，在 Huginn-0125 / Ouro-1.4B / Retrofitted Llama 上重复；否则用小
  模型 + 论文 3 的公开数据作为佐证。

### 实验 D：外推稳定性（定理 1/2 的架构意义）
- 训练时 4 次递归，测试 8/16/32/64 次递归，比较三类模型性能与 fixed point
  稳定性指标（ρ(J)、注意力模式差异）的相关性。
- 预期：ρ(J)<1 的模型可外推；ρ(J)>1 的模型随递归次数性能退化。
- 输出：ρ(J) vs 外推性能散点图、注意力模式差异曲线。

## 4. 投稿策略（TAC 短文）

- 期刊：IEEE Transactions on Automatic Control，投 Technical Note（短文）。
- 篇幅：6-8 页（以最新 TAC 模板为准），双栏。
- 标题建议："Stability of Looped Transformer Architectures: A Discrete-Time
  Contraction and Multistability Analysis" 或 "...: From Self-Attention Dynamics
  to Input-to-State Stability"。
- 结构建议：
  1. Introduction：looped transformer 的背景 + 稳定性问题的重要性（1页）。
  2. Preliminaries and Problem Formulation：把 Geiping 架构写成离散时间系统
     z_{k+1}=R(z_k,e)，定义 fixed point、LES、ISS（1页）。
  3. Contraction and ISS of Looped Transformers（定理 1、2、3）（2页）。
  4. Discrete-Time Self-Attention Dynamics: Consensus and Multistability
     （定理 4、5）（1.5页）。
  5. Numerical Experiments（1.5页，突出控制理论验证而非 LLM benchmark）。
  6. Conclusion。
- 与 TAC 的契合点：
  - 定理 4 直接承接 Altafini 2025（连续时间）的 future work（离散时间）。
  - 定理 1/2 给出 ISS/收缩/输出稳定的控制语言，区别于 ML 会议论文。
  - 数值实验按控制论文风格：谱半径、Lyapunov 方程、阈值 η*、相图。
- 审稿人画像：控制理论为主，ML 为辅。需要把 softmax、transformer 记号定义清楚，
  避免大模型黑话；把“attention head”“stage of inference”翻译成控制语言。
- 风险与对策：
  - 定理 1 的 ρ<1 对真实 transformer 可能过强 => 定位为“设计目标/充分条件”，
    并用局部 Lyapunov 定理 3 补充。
  - 定理 4 是单头、无 MLP 的简化模型 => 明确这是 first step，给出定理 3 作为
    一般模型的局部验证工具。
  - 若 6 页放不下定理 5，降为 remark 或附录。
- 时间线：理论证明 4-6 周；合成实验 2 周；小模型训练与验证 3 周；写作 3 周。

## 5. 当前已完成的研究产物
- research/toy_stability.py：离散时间多智能体 Oja 与自注意力的收敛/发散初测。
- research/jacobian_test.py：consensus 处全雅可比谱半径数值计算。
- research/discrete_sa_experiment.py + discrete_sa_stability.png：η vs 谱半径/
  实测收缩率，验证定理 4 的阈值 η*=2/λ1（当 V 正定）。
