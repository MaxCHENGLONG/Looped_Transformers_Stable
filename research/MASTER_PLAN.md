# Looped Transformer 稳定性证明与 TAC 短文投稿：完整研究计划

> 项目目录：`Looped_Transformer_Research/`
> 目标期刊：**IEEE Transactions on Automatic Control (TAC)，Technical Note（短文）**
> 核心目标：**用控制理论证明 Looped Transformer 架构的稳定性**，并设计验证实验。

---

# 第 0 部分：三篇论文学习结论与缺口

## 0.1 论文 1：Geiping et al., 2025 (arXiv:2502.05171) — Huginn

**核心内容**

- 架构：prelude \(P\) -> 随机初始化 \(z_0\sim\mathcal N(0,\sigma^2 I)\) -> 循环块
  \(z_{k}=R(z_{k-1},e)\) 迭代 \(r\) 次 -> coda \(C\)。
- 输入 \(e\) 每一步注入（input injection）。
- 训练时随机采样递归次数，截断 BPTT；测试时可外推。
- 经验观察：许多 token 的潜在状态收敛到 **固定点**，但也出现 **orbit（轨道）** 和
  **slider（滑行）** 行为；输入注入促进与初始化无关的收敛（path independence）。

**缺口**

- 没有任何稳定性定义。
- 没有收敛速率、固定点存在唯一性、谱条件。
- 对 orbit/slider 只有现象描述，没有判据。

## 0.2 论文 2：Altafini, 2025 (arXiv:2511.11553) — 自注意力动力学多稳态

**核心内容**

- 连续时间模型：
  \[
  \dot x_i=(I-x_ix_i^\top)V\sum_{j=1}^n A_{ij}(x)x_j,\quad x_i\in S^{d-1}.
  \]
- 主要结果：
  - 多智能体 Oja 流有 Lyapunov 函数
    \(W(x)=\frac12(\lambda_1-\frac1n m^\top V m)\)，几乎全局收敛到主特征向量 \(v_1\)；
  - 自注意力系统中 consensus \(v_1\) 局部渐近稳定，其他 consensus 不稳定；
  - bipartite consensus 条件稳定；polygonal 不稳定；clustering 稳定性未解析。

**缺口**

- 作者明确把 **离散时间**、多头、MLP 留作 future work（第 7 节）。

## 0.3 论文 3：Blayney et al., 2026 (arXiv:2604.11791) — Looped LM 机制分析

**核心内容**

- 循环固定点：若 \(S^k(X')=X'\)，则任意循环置换后的层也达到固定点（Prop 4.1）。
- 若残差流有界，注意力模式 Lipschitz 依赖于残差流，残差流收敛 \(\Rightarrow\)
  注意力模式收敛（Prop 4.2）：
  \[
  \|S_\ell(X_t)-S_\ell(X_{t-1})\|
  \le \frac{2B\kappa_\ell L_{\mathrm{sm}}}{\sqrt d}
  \|X_{\ell,t}-X_{\ell,t-1}\|.
  \]
- 经验发现：输入注入与 norm 结构决定固定点稳定性；稳定模型可外推到未见过的递归次数。

**缺口**

- Prop 4.1/4.2 只是观察式命题，没有反馈系统的收缩/Lyapunov/ISS 证明。
- 没有谱条件，没有把稳定性与权重矩阵（尤其 \(V\)）联系。

## 0.4 我们的机会

把 looped transformer 写成离散时间非线性系统：

\[
z_{k+1}=R(z_k,e),
\]

然后用离散时间控制理论（收缩性、Lyapunov、ISS、线性化谱条件）证明稳定性，
并把 Altafini 的连续时间自注意力稳定性离散化。

---

# 第 1 部分：论文定位与核心贡献

## 1.1 论文标题建议

1. *Stability of Looped Transformer Architectures: A Discrete-Time Contraction and Multistability Analysis*
2. *Discrete-Time Self-Attention Dynamics: Consensus, Multistability, and Looped Transformer Stability*

## 1.2 核心贡献

1. 把 Geiping 架构建模为 \(z_{k+1}=R(z_k,e)\)，定义 fixed point、LES、ISS。
2. 证明收缩性 \(\Rightarrow\) 全局指数稳定 + ISS + 注意力模式输出稳定（定理 1、2）。
3. 给出一般 fixed point 的 Lyapunov 线性化判据（定理 3）。
4. 离散化 Altafini 自注意力动力学，证明 consensus 稳定阈值（定理 4）。
5. 用谱分类统一解释 fixed point / orbit / slider（命题 6）。
6. 设计控制风格的数值实验验证上述定理。

---

# 第 2 部分：统一符号

| 符号 | 含义 |
|---|---|
| \(x\in\mathbb R^{T\times d}\) | 输入 token 序列 |
| \(e=P(x)\) | prelude 输出的输入注入 |
| \(z_k\in\mathbb R^{T\times d}\) | 第 \(k\) 次递归后的潜在状态（残差流） |
| \(R(z,e)\) | recurrent block（adapter + Transformer 层 + 输出 norm） |
| \(z^*\) | 固定点 \(z^*=R(z^*,e)\) |
| \(P\) | \(R\) 对 \(z\) 的 Jacobian \(P=\partial R/\partial z(z^*,e)\) |
| \(Q\) | \(R\) 对 \(e\) 的 Jacobian \(Q=\partial R/\partial e(z^*,e)\) |
| \(S_\ell(z)\) | 第 \(\ell\) 层 softmax 注意力模式 |
| \(A_{ij}(x)\) | token \(i\) 对 token \(j\) 的注意力权重 |
| \(\Pi_{S^{d-1}}\) | 球面投影 \(\Pi_{S^{d-1}}(z)=z/\|z\|\) |
| \(\rho(M)\) | 矩阵 \(M\) 的谱半径 |
| \(\|\cdot\|\) | 诱导矩阵范数 / 向量范数 |

---

# 第 3 部分：核心公式与数学工具

## 3.1 Looped Transformer 作为离散时间系统

\[
z_{k+1}=R(z_k,e),\quad k=0,1,\dots
\]

- \(e\) 是外生输入（输入注入）。
- \(R\) 是共享的 recurrent block。
- 稳定性 = \(z_k\) 收敛到固定点 \(z^*\)，且对 \(z_0,e\) 的扰动不敏感。

**原因**：只有写成反馈系统，才能用控制理论定义稳定性、收缩、ISS，并利用
Lyapunov 方法。

## 3.2 线性化与 Neumann 级数

在固定点 \((z^*,e)\) 附近线性化：

\[
\delta_{k+1}=P\delta_k+Q\varepsilon,
\quad
\delta_k=z_k-z^*,\quad \varepsilon=e-e^*,
\]

\[
P=\left.\frac{\partial R}{\partial z}\right|_{(z^*,e)},\qquad
Q=\left.\frac{\partial R}{\partial e}\right|_{(z^*,e)}.
\]

线性系统的显式解：

\[
\delta_k = P^k\delta_0 + \sum_{j=0}^{k-1}P^j Q\varepsilon.
\]

等价地：

\[
\delta_k = \delta_\infty + P^k(\delta_0-\delta_\infty),
\quad
\delta_\infty = (I-P)^{-1}Q\varepsilon.
\]

其中 Neumann 级数收敛要求 \(\rho(P)<1\)：

\[
\sum_{j=0}^{\infty}P^j = (I-P)^{-1}.
\]

**原因**：这个公式把 looped transformer 的响应拆成“初值瞬态 \(P^k\delta_0\)”和
“输入注入受迫响应 \(\sum P^jQe\)”。稳定性完全由 \(P\) 的谱决定。

**几何意义（谱分类）**：

| \(P\) 的谱 | 线性系统行为 | Geiping 对应现象 |
|---|---|---|
| \(\rho(P)<1\) | 收敛到唯一固定点 | fixed point |
| 单位圆上 \(e^{i\theta}\) | 有界振荡 | orbit |
| 单位圆上 \(1\) | 线性漂移 \(\sim k\) | slider |
| \(\rho(P)>1\) | 发散 | 不稳定 |

## 3.3 收缩性与 Banach 不动点定理

若存在范数 \(\|\cdot\|\) 使 \(\|R(z,e)-R(z',e)\|\le \rho\|z-z'\|\)，\(\rho<1\)，
则 \(R\) 是压缩映射，存在唯一固定点，且迭代收敛。

**原因**：这是定理 1（全局指数稳定）的基础。

## 3.4 Lyapunov 线性化定理（离散时间）

对 \(z_{k+1}=R(z_k,e)\) 的固定点 \(z^*\)：

- \(\rho(\partial R/\partial z(z^*,e))<1\) \(\Rightarrow\) 局部指数稳定；
- \(\rho(\partial R/\partial z(z^*,e))>1\) \(\Rightarrow\) 不稳定；
- 指数稳定 \(\Rightarrow\) \(\rho(\partial R/\partial z(z^*,e))<1\)。

等价地，对任意 \(N\succ 0\)，离散 Lyapunov 方程

\[
P^\top M P - M = -N
\]

有唯一解 \(M\succ 0\)，此时 \(V(\delta)=\delta^\top M\delta\) 是局部 Lyapunov 函数。

**原因**：这是定理 3 的基础，也是实验上“算谱半径/解 Lyapunov 方程”验证稳定性的
工具。

## 3.5 Softmax 的 Lipschitz 常数

行 softmax 在 Frobenius/谱范数下是 \(1/2\)-Lipschitz（Nair 2025）：

\[
\|S(X)-S(Y)\|\le \frac12 \|A(X)-A(Y)\|.
\]

**原因**：用于定理 2 的注意力模式输出稳定上界。

---

# 第 4 部分：需要证明的定理清单

## 定理 1（收缩 \(\Rightarrow\) 全局指数稳定 + ISS）

**假设**

\[
\|R(z,e)-R(z',e)\|\le \rho\|z-z'\|,\quad \rho\in(0,1),
\]
\[
\|R(z,e)-R(z,e')\|\le L_e\|e-e'\|.
\]

**结论**

1. 对每个 \(e\)，存在唯一固定点 \(z^*(e)=R(z^*(e),e)\)；
2. \(\|z_k-z^*\|\le \rho^k\|z_0-z^*\|\)；
3. 固定点映射 Lipschitz：
   \[
   \|z^*(e)-z^*(e')\|\le \frac{L_e}{1-\rho}\|e-e'\|;
   \]
4. 轨迹级 ISS：
   \[
   \|z_k(e)-z_k(e')\|\le
   \rho^k\|z_0-z_0'\| + L_e\frac{1-\rho^k}{1-\rho}\|e-e'\|.
   \]

**作用**：架构层安全证书；解释 path independence；给出测试时任意递归次数的稳定性。
**证明工具**：Banach 不动点定理 + 几何级数。
**证明步骤**：
1. 固定 \(e\)，证明 \(R(\cdot,e)\) 是压缩映射；
2. 用 Banach 定理得到唯一固定点；
3. 归纳证明 \(\|z_{k+1}-z^*\|\le \rho\|z_k-z^*\|\)；
4. 对两个输入 \(e,e'\) 的固定点方程相减，用三角不等式和压缩性导出 Lipschitz 增益；
5. 对轨迹 \(z_k(e),z_k(e')\) 递推得到 ISS 界。

## 定理 2（注意力模式输出稳定）

在定理 1 条件下，对第 \(\ell\) 层注意力模式 \(S_\ell(z)\)：

\[
\|S_\ell(z_k)-S_\ell(z^*)\|
\le
\frac{2B\kappa_\ell L_{\mathrm{sm}}}{\sqrt d}
\|z_k-z^*\|
\le
\frac{2B\kappa_\ell L_{\mathrm{sm}}}{\sqrt d}\rho^k\|z_0-z^*\|,
\]

其中 \(\|X_\ell(z)\|\le B\)，\(\kappa_\ell=\|W_{Q,\ell}W_{K,\ell}^\top\|\)，
\(L_{\mathrm{sm}}\) 为 softmax Lipschitz 常数（可取 \(1/2\)）。

**作用**：潜在状态收敛 \(\Rightarrow\) 注意力模式同速率收敛；定量解释论文 3 的经验观察。
**证明工具**：论文 3 Prop 4.2 的代数计算 + 定理 1。
**证明步骤**：
1. 定义 \(A_\ell(X)=XW_QW_K^\top X^\top/\sqrt d\)；
2. 用论文 3 的展开式证明
   \(\|A_\ell(z_k)-A_\ell(z^*)\|\le \frac{2B\kappa_\ell}{\sqrt d}\|z_k-z^*\|\)；
3. 用 softmax Lipschitz \(L_{\mathrm{sm}}\) 复合；
4. 代入定理 1 的 \(\|z_k-z^*\|\le \rho^k\|z_0-z^*\|\)。

## 定理 3（一般固定点的 Lyapunov 线性化判据）

设 \(z^*\) 是 \(R(\cdot,e)\) 的固定点，\(P=\partial R/\partial z(z^*,e)\)。

**结论**：\(z^*\) 局部指数稳定 \(\iff\) \(\rho(P)<1\)。
此时对任意 \(N\succ 0\)，Lyapunov 方程
\[
P^\top M P-M=-N
\]
有唯一解 \(M\succ 0\)，且 \(V(\delta)=\delta^\top M\delta\) 满足
\[
V(z_{k+1}-z^*)-V(z_k-z^*)\le -\delta_k^\top N\delta_k.
\]

**作用**：给定任意训练好的模型，不求解析式，只需自动微分求 \(P\) 即可判定局部稳定性。
**证明工具**：离散时间 Lyapunov 间接法 + 逆定理。
**证明步骤**：
1. 线性化得 \(\delta_{k+1}=P\delta_k+O(\|\delta_k\|^2)\)；
2. 若 \(\rho(P)<1\)，取 \(N\succ0\)，解 Lyapunov 方程得 \(M\succ0\)；
3. 用 \(V\) 在非线性系统上的差分，由 \(O(\|\delta_k\|^2)\) 的小项保证局部负定；
4. 反之，若局部指数稳定，则 \(\rho(P)<1\)（由 \(P^k\) 的范数估计）。

## 定理 4（离散时间自注意力共识稳定性；Altafini 离散化）

考虑 token \(x_i\in S^{d-1}\)，离散 looped self-attention：

\[
x_i(k+1)=\Pi_{S^{d-1}}\Big[
x_i(k)+\eta(I-x_ix_i^\top)V\sum_j A_{ij}(x(k))x_j(k)
\Big],
\]

\[
A_{ij}(x)=\frac{\exp(\beta\langle Qx_i,Kx_j\rangle)}
{\sum_\ell \exp(\beta\langle Qx_i,Kx_\ell\rangle)}.
\]

假设 \(V=V^\top\)，\(\lambda_1>\lambda_2\ge\cdots\ge\lambda_d\)，\(\lambda_1>0\) 简单。

**结论**

1. 每个 consensus \(x_i=v_k\) 都是不动点；
2. 在 \(x_i=v_k\) 处切向线性化谱：
   \[
   \{1-\eta(\lambda_k-\lambda_h):h\ne k\}
   \cup
   \{1-\eta\lambda_k,\ \text{重数 }(n-1)(d-1)\};
   \]
3. \(x_i=v_1\) 局部指数稳定 \(\iff\)
   \[
   0<\eta<\eta^*=\frac{2}{\lambda_1-\min(0,\lambda_d)};
   \]
4. \(x_i=v_k\)（\(k\ge2\)）不稳定。

**作用**：把稳定性与 value 矩阵 \(V\) 的特征值和残差步长 \(\eta\) 联系起来；这是全文最
有 TAC 辨识度的结果，直接接 Altafini 的 future work。
**证明工具**：切向线性化 + 谱半径 + 行随机矩阵导数在 consensus 处为零。
**证明步骤**：完整逐行证明见 `research/theorem4_proof.md`，摘要如下：

1. 定义 \(f_i=(I-x_ix_i^\top)V\sum_j A_{ij}x_j\)，\(\Phi_i=\Pi_S(x_i+\eta f_i)\)；
2. 在 consensus 处 \(A_{ij}=1/n\)，故 \(f_i=0\)，consensus 是不动点；
3. 计算 \(\Pi_S\) 的导数：在切空间上是恒等，径向为零；
4. 计算 \(D f_i\)：
   - \(D P_i(v_k)[u_i]y_i = -\lambda_k u_i\)；
   - \(D y_i = V\bar u + \text{(attention 导数项)}\)；
   - 因为行随机 \(\sum_j A_{ij}=1\)，所以 \(\sum_j DA_{ij}=0\)，
     attention 导数项 \(=\sum_j DA_{ij}v_k=0\)；
   - 所以 \(D f_i[u]=V\bar u-\lambda_k u_i\)；
5. 切向线性化：
   \(u_i^+=(1-\eta\lambda_k)u_i+\eta V\bar u\)；
6. 直和分解：公共模态 \(u_i=w\) 与零均值模态 \(\bar u=0\)，得到谱；
7. 对 \(k=1\) 解 \(|1-\eta\lambda_1|<1\) 和 \(|1-\eta(\lambda_1-\lambda_h)|<1\)，
   得到 \(\eta^*\)；
8. 对 \(k\ge2\)，公共模态 \(w=v_1\) 给出特征值 \(1+\eta(\lambda_1-\lambda_k)>1\)，
   故不稳定。

## 定理 5（可选：离散时间 bipartite consensus 与多稳态）

在定理 4 模型下，bipartite consensus \(x_i=\pm v_k\) 的切向线性化可写成
\[
u^+=(I+\eta J_k)u,
\]
其中 \(J_k\) 有 \(2\times2\) 分块结构（按符号分组 \(n_1/n_2\) 与公共/差分模态分解）。
该平衡点局部指数稳定 \(\iff\rho(I+\eta J_k)<1\)。

**作用**：解释 looped transformer 中多模态收敛/orbit 行为。
**证明步骤（待完成）**：
1. 在 \(x_i=s_iv_k\)（\(s_i=\pm1\)）处写出 \(A_{ij}\) 的显式块结构（见 Altafini Lemma 7）；
2. 计算 \(D f_i\)，注意 bipartite 处 attention 导数项不为零；
3. 将 \(D f_i\) 投影到切空间，得到 \(J_k\)；
4. 用 \(\rho(I+\eta J_k)<1\) 给出稳定性条件，并在 \(d=4,n=10\) 上穷举数值验证。
**若 6 页写不下**：降为 remark 或附录。

## 命题 6（线性 looped transformer 的谱分类）

考虑线性化系统 \(z_{k+1}=Pz_k+Qe\)，显式解：

\[
z_k=P^kz_0+\sum_{j=0}^{k-1}P^jQe.
\]

1. 若 \(\rho(P)<1\)：所有轨迹收敛到唯一不动点 \(z_\infty=(I-P)^{-1}Qe\)；
2. 若 \(\rho(P)>1\)：几乎所有轨迹无界；
3. 若 \(\rho(P)=1\) 且单位圆上特征值半单：
   - 有特征值 \(1\) 且 \(Qe\) 在对应左特征空间有分量 \(\Rightarrow\) 线性漂移
     \(\sim k\)（slider）；
   - 有特征值 \(e^{i\theta}\)（\(\theta\notin 2\pi\mathbb Z\)）\(\Rightarrow\)
     有界振荡（orbit）。

**作用**：用 \(P\) 的谱统一解释 Geiping 论文 1 的 fixed point / orbit / slider 三类
轨迹；把经验现象变成控制判据。

---

# 第 5 部分：一步一步的执行计划

## Step 1：整理符号与模型（已完成 80%）

**要做什么**：在论文中固定模型定义和符号。

**公式**：
\[
z_{k+1}=R(z_k,e),\quad z_0\sim\mathcal N(0,\sigma^2I),
\]
\[
R(z,e)=\mathrm{RMSNorm}\circ B_{l_R}\circ\cdots\circ B_1\circ
\mathrm{Adapter}([z;e]).
\]

**原因**：后续所有定理、实验都建立在这个定义上。

**产出**：论文 Section II。

## Step 2：完成定理 1 的证明

**要做什么**：写出 Banach 压缩 + ISS 的完整证明。

**公式**：
\[
\|z_{k+1}-z^*\|=\|R(z_k,e)-R(z^*,e)\|\le\rho\|z_k-z^*\|,
\]
\[
\|z^*(e)-z^*(e')\|\le
\|R(z^*,e)-R(z^*,e')\|+\|R(z^*,e')-R(z^*,e')\|
\]
需小心推导得到
\[
\|z^*(e)-z^*(e')\|\le \frac{L_e}{1-\rho}\|e-e'\|.
\]

**原因**：定理 1 是全文的架构层“安全证书”。

## Step 3：完成定理 2 的证明

**要做什么**：复现论文 3 Prop 4.2 的展开式并合并定理 1。

**公式**：
\[
A_\ell(z_k)-A_\ell(z^*)
=\frac{1}{\sqrt d}\Big(\Delta M z_k^\top + z^*M\Delta^\top\Big),
\quad
\Delta=z_k-z^*,\quad M=W_QW_K^\top,
\]
\[
\|A_\ell(z_k)-A_\ell(z^*)\|\le \frac{2B\kappa_\ell}{\sqrt d}\|z_k-z^*\|,
\]
\[
\|S_\ell(z_k)-S_\ell(z^*)\|\le L_{\mathrm{sm}}\|A_\ell(z_k)-A_\ell(z^*)\|.
\]

**原因**：把“潜在状态稳定”传导到“注意力模式稳定”，解释可外推性。

## Step 4：完成定理 3 的证明

**要做什么**：写清离散时间 Lyapunov 间接法及其逆定理在 looped transformer 上的应用。

**公式**：
\[
\delta_{k+1}=P\delta_k+O(\|\delta_k\|^2),
\]
\[
P^\top MP-M=-N.
\]

**原因**：为实验 C 提供“算谱半径/解 Lyapunov 方程”的判据。

## Step 5：完成定理 4 的证明（已逐行完成初稿）

**要做什么**：把 `research/theorem4_proof.md` 压缩成论文版证明，并补一个引理：
“attention 导数在 consensus 处为零”。

**公式**：
\[
u_i^+=(1-\eta\lambda_k)u_i+\eta V\bar u,
\]
\[
\sigma(L)=\{1-\eta\lambda_k\}\cup\{1-\eta(\lambda_k-\lambda_h)\}_{h\ne k}.
\]

**原因**：这是全文最核心的控制理论结果。

## Step 6：完成定理 5 的 \(J_k\) 显式表达式

**要做什么**：在 bipartite consensus 处计算切向线性化。

**公式（起点）**：
\[
A_{ij}(x^*)=\frac{\exp(s_is_j\beta c)}
{\sum_\ell \exp(s_is_\ell\beta c)},\quad s_i=\pm1,
\]
\[
D A_{ij}(x^*)[u]\ne 0\quad\text{（与 consensus 不同）}.
\]

**原因**：解释多稳态。

## Step 7：完成命题 6 的证明

**要做什么**：用 Jordan 分解和几何级数部分和证明谱分类。

**公式**：
\[
\sum_{j=0}^{k-1}P^j=(I-P)^{-1}(I-P^k),
\]
当 \(\rho(P)<1\) 时成立；单位圆特征值单独分析。

**原因**：把 Geiping 的三类轨迹统一到谱判据。

## Step 8：跑合成实验 A/B（部分完成）

见第 6 部分。

## Step 9：训练或加载小规模 looped transformer，跑实验 C/D

见第 6 部分。

## Step 10：写论文

见第 7 部分。

## Step 11：投稿

见第 8 部分。

---

# 第 6 部分：实验设计

## 实验 A：定理 1 / 3 的收缩与 Lyapunov 验证（合成系统）

**目的**：验证收缩 \(\Rightarrow\) 收敛、ISS 增益、Lyapunov 方程判据。

**要做什么**：
1. 随机生成已知 Lipschitz 常数 \(\rho\in\{0.7,0.9,0.99\}\) 的 recurrent block
   （例如 \(R(z,e)=\rho\tanh(Wz+Ue)\) 或谱归一化 Transformer）；
2. 取多个 \(z_0\)，迭代 \(z_{k+1}=R(z_k,e)\)；
3. 用自动微分求 \(P\)，解 \(P^\top MP-M=-N\)；
4. 比较理论速率 \(\rho\)、实测速率、\(\rho(P)\)。

**用到的公式**：
\[
\|z_k-z^*\|\le \rho^k\|z_0-z^*\|,
\quad
\|z^*(e)-z^*(e')\|\le \frac{L_e}{1-\rho}\|e-e'\|,
\quad
P^\top MP-M=-N.
\]

**为什么**：定理 1 和 3 需要数值证据；控制审稿人习惯看速率与 Lyapunov 矩阵。

**产出**：收敛曲线、理论 vs 实测速率表、\(P\) 的特征值分布。

## 实验 B：定理 4 的离散自注意力稳定性（合成系统，已有初版）

**目的**：验证共识稳定阈值 \(\eta^*\) 与谱公式。

**要做什么**：
1. 取 \(d=3,n=10\)，随机对称 \(V\)（保证 \(\lambda_1>0\) 简单），随机 \(Q,K\)；
2. 对不同的 \(\eta\) 迭代离散 self-attention 300–500 步；
3. 记录到 \(v_1\) 的角误差，计算实测收缩率；
4. 比较理论谱半径
   \[
   \rho(L)=\max\{|1-\eta\lambda_1|,\max_{h\ne1}|1-\eta(\lambda_1-\lambda_h)|\};
   \]
5. 再取 \(d=4,n=10\) 穷举 bipartite consensus 稳定性（仿 Altafini Example 3）。

**用到的公式**：
\[
x_i(k+1)=\Pi_S\Big[x_i(k)+\eta(I-x_ix_i^\top)V\sum_j A_{ij}x_j(k)\Big],
\]
\[
\eta^*=\frac{2}{\lambda_1-\min(0,\lambda_d)}.
\]

**为什么**：这是定理 4 的直接数值验证，说明谱公式和阈值正确。

**产出**：`research/discrete_sa_stability.png`、\(\eta\)-谱半径曲线、相图。

## 实验 C：小规模 looped transformer 的 fixed point 稳定性

**目的**：在真实架构上验证定理 2/3。

**要做什么**：
1. 训练 3 类小模型（可参考论文 3 附录 B，d_model=512，4 层循环块）：
   - (i) 输入注入 + sandwich norm（预期稳定）；
   - (ii) 无输入注入 + pre-norm（稳定但退化）；
   - (iii) Ouro 式 norm（预期不稳定）。
2. 对每个模型，迭代 \(R\) 128 次得到数值固定点 \(z^*\)；
3. 用自动微分求 \(P=\partial R/\partial z(z^*,e)\)，算 \(\rho(P)\)；
4. 解 \(P^\top MP-M=-N\)，检查 \(M\succ0\)；
5. 实测相邻残差差比值 \(\|z_{k+1}-z_k\|/\|z_k-z_{k-1}\|\)，与 \(\rho(P)\) 比较；
6. 验证注意力模式上界（定理 2）。

**用到的公式**：
\[
\|z_{k+1}-z_k\|\approx \|P(z_k-z_{k-1})\|\le \rho(P)\|z_k-z_{k-1}\|,
\]
\[
\|S_\ell(z_k)-S_\ell(z^*)\|\le \frac{2B\kappa_\ell L_{\mathrm{sm}}}{\sqrt d}\|z_k-z^*\|.
\]

**为什么**：证明定理 3 可以作为真实模型的稳定性判据；区分稳定/不稳定架构。

**产出**：\(\rho(P)\) 表、Lyapunov 方程可解性、注意力模式差异曲线。

## 实验 D：外推稳定性（谱判据 vs 泛化）

**目的**：证明“稳定 \(\Rightarrow\) 可外推”。

**要做什么**：
1. 训练时用 4 次递归，测试 8/16/32/64 次；
2. 对每个模型算 \(\rho(P)\)；
3. 画 \(\rho(P)\) vs 外推性能（困惑度/下游任务精度）散点图；
4. 预期：\(\rho(P)<1\) 的模型性能保持，\(\rho(P)>1\) 的性能退化。

**用到的公式**：
\[
z_k = z_\infty + P^k(z_0-z_\infty),
\quad
\|z_k-z_\infty\|\le C\rho(P)^k.
\]

**为什么**：把控制判据与架构设计目标（外推）连接，说明定理有实际意义。

**产出**：\(\rho(P)\) vs 性能散点图、不同递归次数下的注意力模式漂移。

---

# 第 7 部分：论文写作大纲

**标题**：*Stability of Looped Transformer Architectures: A Discrete-Time
Contraction and Multistability Analysis*

**Section I：Introduction**
- Looped transformer 背景（Geiping/Huginn, Ouro, Retrofitted Llama）；
- 稳定性问题的重要性（测试时递归次数外推）；
- 本文贡献（定理 1–4 + 谱分类）。

**Section II：Problem Formulation and Preliminaries**
- \(z_{k+1}=R(z_k,e)\)；
- 固定点、局部/全局指数稳定、ISS 定义；
- Softmax Lipschitz、行随机矩阵性质。

**Section III：Contraction and ISS of Looped Transformers**
- 定理 1（收缩 \(\Rightarrow\) GES + ISS）；
- 定理 2（注意力模式输出稳定）；
- 定理 3（Lyapunov 线性化判据）。

**Section IV：Discrete-Time Self-Attention Dynamics**
- 离散 self-attention 模型；
- 定理 4（consensus 稳定性与阈值 \(\eta^*\)）；
- 定理 5 / Remark（bipartite consensus 与多稳态）。

**Section V：Spectral Classification of Latent Trajectories**
- 命题 6（\(\rho(P)\) 分类 fixed point / orbit / slider）；
- 与 Geiping 经验观察的对应表。

**Section VI：Numerical Experiments**
- 实验 A/B/C/D 的精简版。

**Section VII：Conclusion**
- 总结 + 局限（单头、无 MLP、局部结果）+ future work（多头、MLP、时变权重）。

---

# 第 8 部分：TAC 投稿策略

## 8.1 投稿类型与篇幅

- **Technical Note（短文）**，6–8 页双栏（以最新 TAC 模板为准）。
- 论文语言：控制理论为主，ML 术语必须定义清楚。

## 8.2 审稿人视角

- 控制审稿人看重：清晰的系统定义、稳定性定义、定理证明、可计算判据；
- ML 审稿人看重：与真实架构的关联、实验证据。
- 写作时把“stage of inference / attention sink”翻译成“输出收敛 / 注意力模式稳定”。

## 8.3 与现有文献的差异化

| 工作 | 连续时间 | 离散时间 | 收缩/ISS | 注意力输出稳定 | 谱分类 |
|---|---|---|---|---|---|
| Altafini 2025 | ✔ | ✘ | ✘ | ✘ | 部分 |
| Blayney 2026 | ✘ | 部分 | ✘ | 观察式 | ✘ |
| **本文** | ✘ | ✔ | ✔ | ✔ | ✔ |

## 8.4 风险与对策

- 定理 1 的全局 \(\rho<1\) 对真实 Transformer 过强 \(\Rightarrow\) 定位为“设计目标/充分条件”，并用定理 3 局部判据兜底；
- 定理 4 是单头、无 MLP 的简化模型 \(\Rightarrow\) 明确是 first step，定理 3 覆盖一般模型；
- 定理 5 写不下 \(\Rightarrow\) 降为 remark/附录；
- 无外网/算力无法下载大模型 \(\Rightarrow\) 合成实验 + 小模型 + 引用论文 3 公开数据。

## 8.5 时间线

| 阶段 | 内容 | 时间 |
|---|---|---|
| 1 | 定理 1–3 证明 | 第 1–2 周 |
| 2 | 定理 4 压缩成论文版 | 第 2–3 周 |
| 3 | 定理 5 / 命题 6 | 第 3–4 周 |
| 4 | 合成实验 A/B | 第 4–5 周 |
| 5 | 小模型训练与实验 C/D | 第 5–8 周 |
| 6 | 论文初稿 | 第 8–10 周 |
| 7 | 修改与投稿 | 第 10–12 周 |

---

# 第 9 部分：当前已完成的研究产物

| 文件 | 内容 |
|---|---|
| `research/TAC_short_paper_plan.md` | 早期研究计划 |
| `research/theorem4_proof.md` | 定理 4 逐行证明 |
| `research/linearized_response.md` | 线性化 \(z_k=P^kz_0+\sum P^jQe\) 的处理 |
| `research/linearized_demo.py` | LTI 响应公式数值验证 |
| `research/toy_stability.py` | 离散 Oja/自注意力收敛初测 |
| `research/jacobian_test.py` | consensus 处雅可比谱半径数值验证 |
| `research/discrete_sa_experiment.py` | 定理 4 阈值 \(\eta^*\) 与谱半径验证 |
| `research/discrete_sa_stability.png` | \(\eta\)-谱半径/实测速率图 |

---

# 第 10 部分：一句话总结

> 把 looped transformer 写成 \(z_{k+1}=R(z_k,e)\)，线性化得到
> \(z_k=P^kz_0+\sum_{j=0}^{k-1}P^jQe\)，稳定性归结为 \(\rho(P)\)。
> \(\rho(P)<1\) 给出固定点（定理 1/3）、注意力模式稳定（定理 2）、
> 离散自注意力共识阈值（定理 4）；单位圆谱给出 orbit/slider（命题 6）。
> 实验上通过算 \(P\) 的谱半径和解 Lyapunov 方程来验证，最终投 TAC 短文。

---

# 第 11 部分：理论推理缺口（更新）

> 详细版见 `research/THEORY_GAPS.md`。

按优先级：

1. **归一化残差版定理 4R（最高优先，已补初稿）**：真实 Transformer 层是
   \(x^+=\Pi_S(x+\eta V\sum A_{ij}x)\)，不是投影 Euler。其共识稳定阈值为
   \[
   \eta_{\rm res}^*=
   \begin{cases}
   \infty, & \lambda_d\ge-\lambda_1,\\
   \frac{2}{-\lambda_1-\lambda_d}, & \lambda_d<-\lambda_1.
   \end{cases}
   \]
   证明见 `research/theorem4_unprojected.md`。

2. **离散 Oja 的 Lyapunov 函数（高优先，未完成）**：证明 \(W\) 沿离散映射单调不增，
   得到几乎全局收敛；数值证据支持，严格证明待补。

3. **循环固定点稳定性（高优先，容易）**：整块循环的 Jacobian 为各层 Jacobian 乘积
   \(J_R=J_k\cdots J_1\)，\(\rho(J_R)<1\) 则循环轨迹局部指数稳定。

4. **Transformer 层 Lipschitz 界（中优先）**：给出定理 1 的可验证权重范数条件。

5. **bipartite consensus 显式 \(J_k\)（中优先）**：注意 attention 导数非零。

6. **多头注意力共识（低优先）**：单头结果可平移到 \(V_{\rm eff}=\sum_h V_h\)。

7. **时变 \(Q,K,V\)（future work）**。

8. **\(\eta=\eta^*\) 边界情形（remark）**：需要中心流形分析。


---

# 第 12 部分：新增参考文献 2605.25619 与离散 Oja Lyapunov 严格证明

## 12.1 新论文信息

- **Li and Altafini, "Analogies between Transformer Layers and Power Method",
  arXiv:2605.25619v1**（已加入项目）。
- 该文把 Transformer 层（去 FFN、L2 Norm）看作离散时间动力系统，给出
  - 多智能体离散 Oja 系统 (9) 的平衡点分类、Jacobian 谱、局部稳定性（Theorem 2）；
  - Lyapunov 函数 \(W(x)=-\frac{1}{2n^2}(\sum_j x_j)^\top F_V(\sum_j x_j)\)（Lemma 7）；
  - 单头自注意力系统的平衡点与局部稳定性（Theorem 3）；
  - 多头共享权重 Transformer 的共识稳定性（Theorem 1）。

## 12.2 我们的严格化工作

新论文 Lemma 7 的证明基于二阶截断，对 \(O(\eta^3)\) 余项未严格处理。
我们给出了完全严格的版本：

- **定理（离散 Oja Lyapunov 严格版）**：对
  \[
  \eta\le \frac{5}{72\|F_V\|},
  \]
  有
  \[
  W(x^+)-W(x)
  \le -\frac{\eta}{n}\left(\frac{5}{18}-4\eta\|F_V\|\right)D(x)\le0.
  \]
- 完整逐行证明见 `research/discrete_oja_lyapunov_rigorous.md`。
- 证明技巧：精确二次展开 \(Q(m+\delta)-Q(m)=2y^\top\delta+\delta^\top F_V\delta\)
  + 球面切向/径向分解 \(x_i^+=\cos\theta_i x_i+\sin\theta_i\hat g_i\)
  + 初等三角不等式，完全消除 \(O(\eta^3)\) 余项。

## 12.3 对 TAC 论文的影响

- 定理 9（缺口 2）已经解决：离散 Oja 的 Lyapunov 函数 + 收敛到平衡点。
- 我们在论文中应引用 2605.25619 作为基础，但强调我们的严格化步长界和
  looped transformer 的收缩/ISS 框架是新的。
- 与 2605.25619 的差异化：他们聚焦 power method 类比与真实 Transformer 实验；
  我们聚焦 looped transformer 稳定性证明（收缩、ISS、循环固定点、输出稳定）。

---

# 第 13 部分：与 2605.25619 的分工（重要）

- 2605.25619 是 **Chenglong Li 与导师 Claudio Altafini** 的合作论文，TAC 短文
  **不能与其重复**。
- 2605.25619 已包含：离散 Oja 平衡点分类、Jacobian 谱、局部稳定性、Lemma 7
  Lyapunov（二阶截断版）、自注意力局部稳定性、真实 Transformer power method 实验。
- 本 TAC 短文只把离散 Oja 全局收敛作为 **支撑引理**，并且用严格 Lyapunov 证明
  （消除二阶截断余项）替代 Lemma 7；然后重点放在 2605.25619 **没有**的内容：
  1. looped transformer recurrence \(z_{k+1}=R(z_k,e)\) 的建模；
  2. 收缩性 \(\Rightarrow\) GES + ISS（定理 1）；
  3. 注意力模式输出稳定（定理 2）；
  4. 一般 fixed point 的 Lyapunov 线性化判据（定理 3）；
  5. 循环固定点（cyclic fixed point）稳定性（定理 8）；
  6. 归一化残差自注意力共识稳定性（定理 4R）；
  7. 谱分类 fixed point / orbit / slider（命题 6）。
- 论文中引用 2605.25619 时，明确写为 companion paper，并只复用其平衡点分类和
  Jacobian 谱结果（作为引理），不重复其证明与实验。
- 论文标题建议仍围绕 Looped Transformer Stability，避免与 power method 类比重合。

---

# 第 14 部分：Looped Transformer 性质证明补全

所有性质证明已整理到 `research/proofs_looped_properties.md`：
- P1 良定性/有界性：归一化层有界引理 + 紧集不变；
- P2 循环固定点：循环轨迹构造；
- P3 收缩性 => 路径无关 + ISS：Banach + 几何级数；
- P6 谱分类：Jordan 分解 + 几何级数部分和；
- P7 循环固定点稳定性：链式法则 + Lyapunov 线性化；
- P4/P5/P8 见已有文件（`MASTER_PLAN`、`theorem4_unprojected.md`、`theorem4_proof.md`）。

下一步可开始撰写 TAC 正文 LaTeX。
