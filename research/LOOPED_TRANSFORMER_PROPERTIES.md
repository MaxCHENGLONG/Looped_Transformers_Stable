# TAC 短文核心重构：以 Looped Transformer 的各种性质为中心

> 目标：把论文重心从“离散 Oja / power method”完全转移到 **looped transformer
> 的性质** 上。离散 Oja 只作为 canonical case 或支撑引理。
> 与 2605.25619 的分工：2605.25619 研究 power method 类比；本文研究
> looped transformer 作为离散时间反馈系统的性质。

---

## 0. 核心系统

Looped transformer 的 recurrent block：

\[
z_{k+1}=R(z_k,e),\qquad z_0\sim\mathcal N(0,\sigma^2 I),
\tag{LT}
\]

其中：

- \(z_k\in\mathcal Z\subseteq\mathbb R^{n\times d}\)：第 \(k\) 次递归后的潜在状态（残差流）；
- \(e=P(x)\)：prelude 输出的输入注入，视为外生输入；
- \(R(\cdot,e)\)：共享 recurrent block（adapter + 若干 pre-norm Transformer 层 + 输出 RMSNorm）。

**本文研究 \(R\) 的下列性质**：

| 性质 | 内容 | 数学表征 |
|---|---|---|
| P1 | 有界性 / 良定性 | \(R(\cdot,e)\) 映到紧集 \(\mathcal Z\) |
| P2 | 循环固定点 | \(S^k(X')=X'\Rightarrow\) 每层有不动点 |
| P3 | 收缩性 \(\Rightarrow\) 路径无关 + ISS | \(\mathrm{Lip}(R)<1\) |
| P4 | 局部指数稳定 | \(\rho(\partial R/\partial z)<1\) |
| P5 | 注意力模式输出稳定 | \(S_\ell(z_k)\to S_\ell(z^*)\) |
| P6 | 谱分类：fixed point / orbit / slider | \(P\) 的特征值在单位圆内 / 圆上 / 圆外 |
| P7 | 多层循环固定点的稳定性 | \(J_R=J_k\cdots J_1\) |
| P8 | 无 FFN 时的自注意力共识 | 收敛到 \(v_1(F_V)\) |

---

# 第 1 部分：性质清单与定理

## P1. 有界性 / 良定性（Well-posedness）

**命题 1（良定性）。**
设 recurrent block \(R(\cdot,e)\) 由若干 pre-norm Transformer 层组成，且每层输出
经过 RMSNorm/LayerNorm。则存在紧集 \(\mathcal Z\subset\mathbb R^{n\times d}\) 使得

\[
R(\mathcal Z,e)\subseteq\mathcal Z.
\]

因此 \eqref{eq:LT} 对任意 \(k\) 有定义，且所有迭代一致有界。

**证明思路**：逐层验证。注意力残差与 MLP 残差输出经 RMSNorm 后范数固定
（或乘以可学习标量后有界），最后一层 \(n_c\) 再归一化。有限层复合保持有界性。

**为什么重要**：稳定性分析的前提；也保证 \(W\) 型 Lyapunov 函数有下界。
**怎么验证**：实测各层残差流范数；比较不同递归次数下范数是否保持在紧集。

---

## P2. 循环固定点（Cyclic fixed point）

**命题 2（循环固定点，等价于 Blayney Prop 4.1，但写进控制框架）。**
设 \(R=B_k\circ\cdots\circ B_1\)，若存在 \(X'\) 使 \(R(X')=X'\)，则对任意循环置换
\((B_{f(1)},\dots,B_{f(k)})\)，存在 \(Z'\) 使

\[
B_{f(k)}\circ\cdots\circ B_{f(1)}(Z')=Z'.
\]

即整块不动点意味着层间循环轨迹的存在性。

**证明思路**：链式法则 + 归纳（论文 3 已给，本文作为命题重述）。
**为什么重要**：looped transformer 的经验行为是“每层一个固定点、整块循环走一圈”；
该命题说明这是整块收敛的自然推论。
**怎么验证**：PCA 轨迹重叠图（论文 3 Fig. 5）；层间固定点距离矩阵。

---

## P3. 收缩性 \(\Rightarrow\) 路径无关 + 输入-状态稳定

**定理 3（收缩与 ISS）。**
设存在范数 \(\|\cdot\|\) 和常数 \(\rho\in(0,1), L_e\ge0\)，使对任意 \(z,z',e,e'\)：

\[
\|R(z,e)-R(z',e)\|\le\rho\|z-z'\|,\qquad
\|R(z,e)-R(z,e')\|\le L_e\|e-e'\|.
\]

则：

1. 对每个 \(e\)，存在唯一固定点 \(z^*(e)=R(z^*(e),e)\)；
2. 全局指数稳定：
   \[
   \|z_k(e)-z^*(e)\|\le\rho^k\|z_0-z^*(e)\|;
   \]
3. 路径无关：\(z_k(e)\to z^*(e)\) 与 \(z_0\) 无关；
4. 固定点映射 Lipschitz（ISS）：
   \[
   \|z^*(e)-z^*(e')\|\le\frac{L_e}{1-\rho}\|e-e'\|;
   \]
5. 轨迹级 ISS：
   \[
   \|z_k(e)-z_k(e')\|\le
   \rho^k\|z_0-z_0'\|+L_e\frac{1-\rho^k}{1-\rho}\|e-e'\|.
   \]

**证明思路**：Banach 不动点定理 + 几何级数。
**为什么重要**：这是 looped transformer 最希望有的“安全证书”；解释输入注入的
稳定化作用与测试时递归次数外推。
**怎么验证**：合成压缩块 + 小模型估计 Lipschitz/收缩率。

---

## P4. 局部指数稳定性与 Lyapunov 判据

**定理 4（局部指数稳定）。**
设 \(z^*=R(z^*,e)\) 是固定点，\(P=\partial R/\partial z(z^*,e)\)。则
\(z^*\) 局部指数稳定 \(\iff \rho(P)<1\)。此时对任意 \(Q\succ0\)，
Lyapunov 方程

\[
P^\top M P-M=-Q
\]

有唯一解 \(M\succ0\)，\(V(\delta)=\delta^\top M\delta\) 是局部 Lyapunov 函数。

**证明思路**：离散时间 Lyapunov 间接法 + 逆定理。
**为什么重要**：对任意训练好的 looped transformer，只需自动微分求 \(P\) 即可判定
固定点稳定性；是实验 C/D 的核心工具。
**怎么验证**：求 \(P\)、算 \(\rho(P)\)、解 Lyapunov 方程、比较实测收敛速率。

---

## P5. 注意力模式输出稳定

**定理 5（注意力模式输出稳定）。**
在定理 3 条件下，对第 \(\ell\) 层注意力模式
\(S_\ell(z)=\mathrm{softmax}(zW_Q W_K^\top z^\top/\sqrt d)\)：

\[
\|S_\ell(z_k)-S_\ell(z^*)\|
\le
\frac{2B\kappa_\ell L_{\rm sm}}{\sqrt d}\rho^k\|z_0-z^*\|,
\]

其中 \(\|z_\ell(z)\|\le B\)，\(\kappa_\ell=\|W_QW_K^\top\|\)，
\(L_{\rm sm}\) 为 softmax Lipschitz 常数（可取 \(1/2\)）。

**证明思路**：论文 3 Prop 4.2 的代数式 + 定理 3。
**为什么重要**：把潜在状态稳定性传导到可观测的注意力模式；解释“稳定模型
在未见递归次数下保持推理阶段稳定”。
**怎么验证**：比较注意力模式差异上界与实测差异；稳定/不稳定模型对比。

---

## P6. 谱分类：fixed point / orbit / slider

**定理 6（谱分类）。**
在线性化系统 \(z_{k+1}=Pz_k+Qe\) 中，轨迹类型由 \(P\) 的谱决定：

| \(P\) 的谱 | 轨迹类型 | Geiping 术语 |
|---|---|---|
| \(\rho(P)<1\) | 收敛到唯一固定点 | fixed point |
| 单位圆上 \(e^{i\theta}\) | 有界振荡 | orbit |
| 单位圆上 \(1\) | 线性漂移 \(\sim k\) | slider |
| \(\rho(P)>1\) | 发散 | unstable |

**证明思路**：Jordan 分解 + 几何级数部分和
\(\sum_{j=0}^{k-1}P^j=(I-P)^{-1}(I-P^k)\)（\(\rho(P)<1\)）。
**为什么重要**：把 Geiping 的经验三类轨迹变成谱判据，是本论文最直观的“性质”。
**怎么验证**：对稳定/不稳定模型画 \(P\) 的特征值分布；对合成 \(P\) 验证轨迹类型。

---

## P7. 多层循环固定点的稳定性

**定理 7（循环固定点稳定性）。**
设 \(R=B_k\circ\cdots\circ B_1\)，循环固定点为
\(X_{i+1}=B_i(X_i)\)，\(X_1=B_k(X_k)\)。令
\(J_i=\partial B_i/\partial z(X_i)\)。则该循环局部指数稳定当且仅当

\[
\rho(J_kJ_{k-1}\cdots J_1)<1.
\]

**证明思路**：链式法则，整块固定点 \(X_1\) 的切向 Jacobian 为乘积。
**为什么重要**：把定理 4 从“整块固定点”推广到“层间循环固定点”；这是 looped
transformer 最典型的稳定行为。
**怎么验证**：小模型逐层求 \(J_i\)，算乘积谱半径，比较层间循环轨迹的收敛速率。

---

## P8. 无 FFN 时的自注意力共识（canonical case）

**命题 8（归一化残差自注意力共识，定理 4R 的特例）。**
对无 FFN 的单头 looped 层

\[
x_i^+=\Pi_{S^{d-1}}\Big(x_i+\eta V\sum_j A_{ij}(x)x_j\Big),
\]

在 \(V=V^\top\)、\(\lambda_1>0\) 简单的假设下，共识 \(x_i=v_1\) 是局部指数稳定的
（当 \(\lambda_d\ge-\lambda_1\) 时对任意 \(\eta>0\)；当 \(\lambda_d<-\lambda_1\) 时
对 \(\eta<2/(-\lambda_1-\lambda_d)\)）；其他共识不稳定。

**证明思路**：切向线性化（见 `theorem4_unprojected.md`）。
**为什么重要**：给出一个能完全解析的 looped transformer 特例，把稳定性与 value
矩阵特征值联系起来。
**怎么验证**：合成 toy + 真实 Transformer 层（去 FFN、L2 Norm）的 token-\(v_1\)
对齐度。

---

# 第 2 部分：论文结构（以性质为主线）

**Title**: *Looped Transformer Architectures as Discrete-Time Nonlinear Systems:
Stability, Input-Output Properties, and Spectral Classification*

**Section I: Introduction**
- looped transformer 背景；
- 稳定性与可外推性的关系；
- 本文用控制理论研究 looped transformer 的性质（P1–P8）。

**Section II: Looped Transformer Model and Problem Formulation**
- 架构与系统 \eqref{eq:LT}；
- 性质定义：固定点、循环固定点、LES、ISS、输出稳定；
- 良定性（命题 1）。

**Section III: Structural Properties**
- 循环固定点（命题 2）；
- 收缩性与 ISS（定理 3）；
- 局部 Lyapunov 判据（定理 4）；
- 循环固定点稳定性（定理 7）。

**Section IV: Output Stability and Spectral Classification**
- 注意力模式输出稳定（定理 5）；
- 谱分类 fixed point / orbit / slider（定理 6）。

**Section V: A Canonical Case: Looped Self-Attention**
- 无 FFN 的共识稳定性（命题 8）；
- 与连续时间 Oja 的联系（引用 2605.25619）。

**Section VI: Numerical Experiments**
- 性质 P1–P8 的逐一验证；
- 合成实验 + 小模型 + 预训练模型（Huginn/Ouro/Retrofitted Llama）。

**Section VII: Conclusion**

---

# 第 3 部分：离散 Oja 的位置

- 离散 Oja 全局收敛定理只作为 **附录/引理**，服务于 P8 的“如果注意力退化为均匀
  注意力，则可全局收敛到 \(v_1\)”。
- 论文正文不展开 power method 类比；只在 P8 一句话提及：
  “In the uniform-attention limit \(A_{ij}\to1/n\), (P8) reduces to the discrete
  multiagent Oja iteration; a global convergence lemma is included in the Appendix
  following [12] with a rigorous Lyapunov proof.”
- 这样与 2605.25619 完全不重复。

---

# 第 4 部分：每个性质的验证实验

| 性质 | 实验 |
|---|---|
| P1 良定性 | 逐层范数统计；不同递归次数的范数分布 |
| P2 循环固定点 | 层间固定点距离矩阵；PCA 轨迹重叠 |
| P3 收缩/ISS | 合成压缩块；小模型估计收缩率；输入扰动响应 |
| P4 局部稳定 | 自动微分求 \(P\)；\(\rho(P)\)；Lyapunov 方程 |
| P5 输出稳定 | 注意力模式差异 vs 上界 |
| P6 谱分类 | \(P\) 的特征值分布；合成 \(P\) 的 fixed point/orbit/slider 轨迹 |
| P7 循环固定点稳定 | 逐层 \(J_i\) 乘积谱半径 |
| P8 自注意力共识 | toy 自注意力；真实层 token-\(v_1\) 对齐度 |

---

# 第 5 部分：下一步

1. 将上述 P1–P8 写成 LaTeX 正文骨架（定理按性质排列）；
2. 补 P1、P2、P7 的证明；
3. P4、P5、P8 已有证明，可直接写入；
4. 实验部分按 P1–P8 组织图表。
