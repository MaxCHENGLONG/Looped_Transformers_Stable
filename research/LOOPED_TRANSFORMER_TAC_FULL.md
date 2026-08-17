# Looped Transformer 稳定性研究：单一完整文档（供逐项检查）

> 本文件整合了全部研究计划、性质定义、定理、证明、公式、实验与投稿策略。
> 与 2605.25619（Li & Altafini, Power Method）的关系：本文聚焦 **looped transformer
> 的各种性质**；2605.25619 聚焦 power method 类比。本文只把离散 Oja 全局收敛作为
> 附录支撑引理，不与其重复。

## 目录

1. **逐项检查清单**
2. **核心系统与性质总览**（P1–P8）
3. **为什么线性化**
4. **架构特征与理论映射**
5. **线性化与 Neumann 级数**
6. **性质 P1、P2、P3、P6、P7 的完整证明**
7. **性质 P8：归一化残差自注意力共识（定理 4R）完整证明**
8. **投影 Euler 自注意力共识（定理 4）完整证明**
9. **离散 Oja Lyapunov 严格证明**
10. **总体研究计划（含实验 A–D、TAC 投稿策略）**
11. **理论缺口清单**
12. **附录：合并定理 LaTeX 版**

---



---

# 文件：00_CHECKLIST.md

# 第 0 部分：逐项检查清单（Step-by-step）

> 按以下顺序检查，每项都对应后文中的完整公式与证明。

## Step 0：确认论文定位
- [ ] 本文与 2605.25619 的分工是否清晰？（见文末 MASTER_PLAN 第 13 部分）
- [ ] 论文标题是否聚焦 Looped Transformer，而非 Power Method？

## Step 1：核心系统定义
- [ ] \(z_{k+1}=R(z_k,e)\) 是否写清？
- [ ] \(e\)（输入注入）、\(R\)（recurrent block）是否定义？
- [ ] 固定点、循环固定点、LES、ISS 是否定义？

## Step 2：线性化
- [ ] \(P=\partial R/\partial z\)、\(Q=\partial R/\partial e\) 是否写清？
- [ ] 线性解 \(z_k=P^k z_0+\sum_{j=0}^{k-1}P^jQe\) 是否写出？
- [ ] 不动点 \(z_\infty=(I-P)^{-1}Qe\) 是否写出？
- [ ] \(z_k=z_\infty+P^k(z_0-z_\infty)\) 是否写出？

## Step 3：性质 P1–P8 证明检查
- [ ] P1 良定性：归一化层有界引理 + 紧集 \(\mathcal Z\) 不变
- [ ] P2 循环固定点：循环轨迹构造
- [ ] P3 收缩/ISS：Banach + 几何级数
- [ ] P4 局部稳定：\(\rho(P)<1\iff\) LES；Lyapunov 方程
- [ ] P5 注意力输出稳定：softmax Lipschitz + \(2B\kappa L_{\rm sm}/\sqrt d\)
- [ ] P6 谱分类：\(\rho(P)<1\) / 单位圆 \(e^{i\theta}\) / 单位圆 \(1\)
- [ ] P7 循环固定点稳定：\(J_R=J_k\cdots J_1\)，\(\rho(J_R)<1\)
- [ ] P8 自注意力共识：定理 4R 谱公式与阈值

## Step 4：离散 Oja Lyapunov（附录）
- [ ] \(W(x)=-\frac{1}{2n^2}(\sum_j x_j)^\top F_V(\sum_j x_j)\) 是否定义？
- [ ] 下降不等式 \(\Delta W\le -\frac{\eta}{n}(\frac{5}{18}-4\eta\|F_V\|)D(x)\)
- [ ] 步长条件 \(\eta<\frac{5}{72\|F_V\|}\)
- [ ] 与 2605.25619 Lemma 7 的差异是否说明？

## Step 5：实验检查
- [ ] 实验 A：合成收缩块，验证 P3/P4
- [ ] 实验 B：合成自注意力，验证 P8 阈值
- [ ] 实验 C：小模型 fixed point 稳定性，验证 P4/P5
- [ ] 实验 D：外推稳定性，验证 P3/P6

## Step 6：投稿检查
- [ ] TAC Technical Note 6–8 页
- [ ] 控制理论读者可读（所有 ML 术语有定义）
- [ ] 与 2605.25619 无重复


---

# 文件：LOOPED_TRANSFORMER_PROPERTIES.md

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


---

# 文件：01_WHY_LINEARIZE.md

# 补充说明：为什么线性化？论文里怎么写得通顺？

## 1. 一句话回答

Looped transformer 的非线性递归 \(z_{k+1}=R(z_k,e)\) 没有闭式解；我们把它在固定点
附近线性化为 \(z_{k+1}=Pz_k+Qe\)，不是为了“简化而简化”，而是因为：
**线性化是局部稳定性判据（Lyapunov 间接法）、谱分类、以及实际模型计算验证的
统一工具。**

## 2. 线性化的四个具体目的

### 目的 1：局部稳定性判定
非线性映射 \(R\) 在固定点 \(z^*\) 的局部稳定性，由 Jacobian
\(P=\partial R/\partial z(z^*,e)\) 的谱半径完全决定：

\[
\rho(P)<1 \iff z^*\ \text{局部指数稳定}.
\]

这是离散时间 Lyapunov 间接法，是严格定理，不是近似。没有它，我们只能做数值仿真，
不能证明稳定性。

### 目的 2：得到可计算的验证工具
对训练好的大模型，\(R\) 的解析式几乎无法处理，但 \(P\) 可以用自动微分求出来。
然后：
- 算 \(\rho(P)\)；
- 解 Lyapunov 方程 \(P^\top MP-M=-Q\)；
- 用 \(V(\delta)=\delta^\top M\delta\) 给出局部 Lyapunov 函数。
这使定理 4 变成实验上可操作的判据。

### 目的 3：解释轨迹形状（fixed point / orbit / slider）
线性系统 \(z_{k+1}=Pz_k+Qe\) 的显式解

\[
z_k = P^k z_0 + \sum_{j=0}^{k-1}P^jQe
= z_\infty + P^k(z_0-z_\infty),
\quad
z_\infty=(I-P)^{-1}Qe
\]

告诉我们：
- \(\rho(P)<1\)：\(P^k\to0\)，收敛到 fixed point；
- 单位圆上 \(e^{i\theta}\)：部分和有界振荡，对应 orbit；
- 单位圆上 \(1\)：\(\sum_{j=0}^{k-1}1=k\)，线性漂移，对应 slider；
- \(\rho(P)>1\)：发散。

这正好把 Geiping 等观察到的三类经验轨迹变成谱判据（P6）。

### 目的 4：为全局结果做铺垫
线性化只给“局部”结果；要得到与初值无关的收敛（路径无关）和输入扰动鲁棒性，
我们再加上收缩性（P3）。两者互补：
- 线性化：局部、弱假设、可计算；
- 收缩性：全局、强假设、保证唯一固定点。

## 3. 论文里怎么写得通顺

建议在 Section II 末尾或 Section III 开头写这样一段：

> Since the recurrent block \(R\) is a composition of attention and MLP layers,
> a closed-form solution of the nonlinear recurrence
> \(z_{k+1}=R(z_k,e)\) is not available. We therefore analyze the looped
> transformer with two complementary control-theoretic tools.
> First, we linearize (1) around a fixed point \(z^*\). By Lyapunov's indirect
> method, the spectral radius of the Jacobian
> \(P=\partial R/\partial z(z^*,e)\) is necessary and sufficient for local
> exponential stability; moreover, the spectrum of \(P\) classifies the
> possible limiting trajectories (fixed point, orbit, slider). Second, we
> study the contraction property of \(R\), which yields global exponential
> stability and input-to-state stability with respect to the input injection
> \(e\). The linearization is therefore not an ad hoc simplification: it is
> the local stability certificate and the computational tool used in all
> subsequent sections.

这样读者会清楚：**线性化不是绕路，而是全文的局部稳定性判据和实验工具。**

## 4. 一句话总结

| 问题 | 答案 |
|---|---|
| 为什么线性化？ | 因为非线性没有闭式解，局部稳定性必须由 Jacobian 谱决定 |
| 线性化给什么？ | \(\rho(P)<1\) 判据、Lyapunov 函数、收敛速率、谱分类 |
| 线性化局限？ | 只给局部结果；全局要靠收缩性（P3） |
| 论文如何衔接？ | 先把线性化定义为工具，再分别用于 P4/P5/P6/P7/P8 |


---

# 文件：02_ARCHITECTURE_MAPPING.md

# 补充说明：Looped Transformer 架构特征与理论映射

## 1. 架构特征（来自论文 1 与论文 3）

### 特征 A：三段式结构
- prelude \(P\) 嵌入 token，输出输入注入 \(e\)；
- 核心 recurrent block \(R\) 被循环 \(r\) 次；
- coda \(C\) 解码最终状态。
- 数学形式：
\[
e=P(x),\quad
z_0\sim\mathcal N(0,\sigma^2I),\quad
z_i=R(e,z_{i-1}),\ i=1,\dots,r,\quad
p=C(z_r).
\]

### 特征 B：输入注入每步发生
- 每步输入不是只用上一状态 \(z_{i-1}\)，而是 \(R(e,z_{i-1})\)，\(e\) 由 prelude
  产生并保持不变。
- Adapter 通常把 \([z_{i-1};e]\) 拼起来再投影到隐藏维。
- 经验作用：促进路径无关（path independence）和固定点收敛；没有输入注入时
  系统可能只受初值/边界条件支配，无法表示数据依赖的梯度下降（论文 1 Remark 3.1）。

### 特征 C：随机递归深度训练 + 截断 BPTT
- 训练时每个 batch 从 log-normal Poisson 分布采样递归次数 \(r\)；
- 只对最后 \(k\) 步做截断反向传播；
- 测试时可任意增加递归次数。
- 含义：模型训练时只见过有限深度，测试外推深度需要稳定性。

### 特征 D：sandwich norm 层结构
- 每个 Transformer 层：
\[
\hat x_l=n_2(x_{l-1}+\mathrm{Attn}(n_1(x_{l-1}))),
\qquad
x_l=n_4(\hat x_l+\mathrm{MLP}(n_3(\hat x_l))),
\]
- 核心块末尾还有 \(n_c\)（RMSNorm）。
- 含义：状态每次循环输出后被重新归一化，所以 \(z_k\) 的范数被控制在紧集上。
  这正是 P1 的架构来源；也使得“球面离散动力学”是合理的 canonical model。

### 特征 E：潜在轨迹的类型
- 论文 1 观察到三类：
  - fixed point：多数 token 收敛；
  - orbit：周期性轨道，用于算术等需要计数的任务；
  - slider：沿一个方向缓慢漂移，可用来计数递归次数。
- 论文 3 进一步确认：稳定模型在层内形成固定点；整块形成循环轨迹；
  注意力模式随状态收敛而稳定。

### 特征 F：架构选择决定稳定性
- 输入注入 + 合适 norm（Huginn、Retrofitted Llama）：达到循环固定点，可外推；
- Ouro 式 norm（归一化 attention/MLP 输出而非残差流）且无输入注入：
  不收敛到固定点，外推时推理阶段不稳定；
- 无输入注入的 pre-norm 模型虽然收敛，但所有层收敛到同一个退化固定点。

## 2. 我们的理论如何对应这些特征

| 架构特征 | 我们的理论 |
|---|---|
| 三段式 \(z_i=R(e,z_{i-1})\) | 核心系统 \(z_{k+1}=R(z_k,e)\) |
| 每步输入注入 \(e\) | \(e\) 为外生输入；P3 的 ISS 研究 \(z^*(e)\) 对 \(e\) 的 Lipschitz 依赖 |
| 输出 RMSNorm \(n_c\) | P1 有界性；P8 球面模型 |
| 层内 sandwich norm | P1 证明中的“归一化层输出有界”引理 |
| 循环块含 \(l_R\) 层 | P2 循环固定点、P7 逐层 Jacobian 乘积 |
| 随机深度训练 + 截断 BPTT | 测试外推需要稳定性；P3/P4 给出可外推条件 |
| 固定点 / orbit / slider | P6 谱分类 |
| 注意力模式稳定 | P5 输出稳定 |
| 输入注入促进固定点 | P3 中 \(R(\cdot,e)\) 收缩性与 \(z^*(e)\) 对 \(e\) 的 Lipschitz 依赖 |
| 无 FFN 时向 \(v_1\) 对齐 | P8 自注意力共识 |

## 3. 理论假设与真实架构的对应与差距

### 忠实对应的部分
- 状态范数有界（P1）与 sandwich norm + \(n_c\) 一致；
- 循环块是时间不变映射 \(R(\cdot,e)\) 与权重共享一致；
- 输入注入 \(e\) 每步重复与 Huginn 架构一致；
- 循环固定点在层级的出现与论文 3 观察一致。

### 需要声明的近似
- P8 忽略 MLP、RoPE、causal mask、多头、QK 偏置；
- P3 的全局收缩性对真实 Transformer 可能过强，应作为设计准则而非既有事实；
- P4 的局部线性化是实际模型可计算的判据，比 P3 更贴近应用；
- 连续/球面 Oja 模型假设 \(V\) 对称、\(\lambda_1\) 简单正，真实 \(F_V\) 一般非对称；
  非对称时 2605.25619 已有数值/局部讨论，本文只把对称情形作为可解析特例。

## 4. 一句话

我们的理论不是把 looped transformer 强行塞进 Oja 模型，而是：
**用 \(z_{k+1}=R(z_k,e)\) 抓住权重共享与输入注入；用 P1–P8 描述其结构、稳定性、
输出与谱特征；把无 FFN、均匀注意力的 Oja 仅作为可完全解析的 canonical case。**


---

# 文件：linearized_response.md

# Looped Transformer 线性化后的响应：\(z_k = P^k z_0 + \sum P^j e\) 该怎么处理

## 1. 先修正下标：一般形式是 Neumann 级数

假设 looped transformer 的 recurrent block 是 \(z_{k+1}=R(z_k,e)\)。
把它在固定点（或原点）附近线性化，得到线性系统

\[
z_{k+1} = P z_k + Q e,
\qquad
P=\frac{\partial R}{\partial z},\quad
Q=\frac{\partial R}{\partial e}.
\tag{L1}
\]

(L1) 的解为

\[
z_k = P^k z_0 + \sum_{j=0}^{k-1} P^j Q e.
\tag{L2}
\]

等价地（把 \(j\) 重新编号）：

\[
z_k = P^k z_0 + \sum_{j=1}^{k} P^{j-1} Q e
= P^k z_0 + \sum_{j=1}^{k} P^{k-j} Q e.
\]

你写的
\[
z_k = P^k z_0 + \sum_{j=1}^{k} P^j e
\tag{L3}
\]
对应的是 **\(Q=P\) 的特殊情形**，即线性化后的 recurrence 为
\(z_{k+1}=P(z_k+e)=Pz_k+Pe\)（输入先与状态相加，再通过 \(P\)）。
在一般情况下，\(Q\ne P\)，所以更安全的写法是 (L2)。

---

## 2. 怎么“考虑”这个公式：瞬态 + 受迫响应

把 (L2) 拆成两项：

\[
z_k = \underbrace{P^k z_0}_{\text{初值引起的瞬态}}
+ \underbrace{\sum_{j=0}^{k-1}P^j Q e}_{\text{输入注入引起的受迫响应}}.
\]

- **第一项 \(P^k z_0\)**：只由初始状态 \(z_0\) 决定，与输入无关。
  若 \(\rho(P)<1\)，则 \(P^k\to 0\)，初值影响消失——这就是 Geiping 等
  观察到的 **path independence（与初始化无关）**。
- **第二项 \(\sum_{j=0}^{k-1}P^j Q e\)**：只由输入注入 \(e\) 决定。
  若 \(\rho(P)<1\)，该 Neumann 级数收敛：

\[
\lim_{k\to\infty}\sum_{j=0}^{k-1}P^j = (I-P)^{-1},
\]

因此

\[
z_\infty := \lim_{k\to\infty} z_k = (I-P)^{-1}Q e.
\]

而 \(z_\infty\) 正是线性系统的不动点：

\[
z_\infty = P z_\infty + Q e
\;\Longrightarrow\;
z_\infty = (I-P)^{-1}Q e.
\]

于是 (L2) 可以改写成更漂亮的误差形式：

\[
z_k = z_\infty + P^k(z_0 - z_\infty).
\tag{L4}
\]

**这就是线性化的 looped transformer 的完整回答：**

\[
\boxed{
\;z_k = (I-P)^{-1}Q e + P^k\big(z_0-(I-P)^{-1}Q e\big).\;}
\]

- 若 \(\rho(P)<1\)：\(z_k\to z_\infty\)，收敛速率为 \(\rho(P)\)；
- 若 \(\rho(P)=1\)：初值影响不消失，受迫响应可能线性增长（slider）或振荡（orbit）；
- 若 \(\rho(P)>1\)：不稳定，\(z_k\) 发散。

---

## 3. 与我们要写的定理的关系

### 3.1 与定理 1（收缩/ISS）的关系

如果 \(P\) 在一个诱导范数下满足 \(\|P\|\le\rho<1\)，那么

\[
\|z_k-z_\infty\|\le \rho^k\|z_0-z_\infty\|,
\]

并且

\[
\|z_\infty(e)-z_\infty(e')\|
=
\|(I-P)^{-1}Q(e-e')\|
\le
\frac{\|Q\|}{1-\|P\|}\|e-e'\|.
\]

这正是定理 1 中固定点映射 Lipschitz 常数 \(L_e/(1-\rho)\) 的线性版本。

### 3.2 与定理 3（Lyapunov 线性化）的关系

定理 3 的 \(J\) 就是这里的 \(P\)。局部指数稳定 \(\iff \rho(P)<1\)。
验证时只需求 \(P=\partial R/\partial z(z^*,e)\)，然后检查
\(\rho(P)<1\) 或解 Lyapunov 方程 \(P^\top M P - M = -N\)。

### 3.3 与定理 4（离散自注意力共识）的关系

在定理 4 中，我们算出的切向线性化算子 \(L\) 就是这里的 \(P\)：

\[
L(u)_i = (1-\eta\lambda_k)u_i + \eta V\bar u.
\]

所以定理 4 的谱就是 \(P\) 的谱。把定理 4 的稳定性条件 \(\eta<\eta^*\)
翻译成 \(\rho(P)<1\) 即可。

### 3.4 一个额外的 TAC 命题（建议写进论文）

**命题（线性 looped transformer 的极限行为分类）。**
考虑 \(z_{k+1}=Pz_k+Qe\)。设 \(P\) 有 Jordan 分解，则：

1. 若 \(\rho(P)<1\)：所有轨迹收敛到唯一不动点
   \(z_\infty=(I-P)^{-1}Qe\)；
2. 若 \(\rho(P)>1\)：几乎所有轨迹无界；
3. 若 \(\rho(P)=1\) 且单位圆上的特征值均为半单：
   - 若 \(P\) 有特征值 \(1\) 且 \(Qe\) 在对应左特征空间上有分量，
     则受迫响应含 \(\sim k\) 的线性漂移（**slider**）；
   - 若单位圆上的特征值为 \(e^{i\theta}\)，\(\theta\not\in 2\pi\mathbb Z\)，
     则受迫响应有界振荡（**orbit/cycle**）；
   - 若 \(1\) 的分量为零，则受迫响应有界。

**这个命题的价值**：Geiping et al. 在论文 1 中观察到三类潜在轨迹——
fixed point、orbit、slider。上面的线性命题用 \(P\) 的谱一次解释清楚：
三类行为分别对应 \(P\) 的谱在单位圆内、单位圆上 \(e^{i\theta}\)、单位圆上 \(1\)。
这比纯经验描述强得多，而且完全符合 TAC 的品味。

---

## 4. 实验上怎么验证

1. **提取 \(P,Q\)**：对训练好的 looped transformer，先迭代
   \(z_{k+1}=R(z_k,e)\) 得到数值不动点 \(z^*\)；然后用自动微分求
   \(P=\partial R/\partial z(z^*,e)\)，\(Q=\partial R/\partial e(z^*,e)\)。

2. **验证公式 (L4)**：
   - 取三个不同 \(z_0\)，画 \(\|z_k-z_\infty\|\)，与
     \(\|P^k(z_0-z_\infty)\|\) 比较；
   - 画 \(z_k - z_\infty\) 与 \(P^k(z_0-z_\infty)\) 的夹角/残差。

3. **验证 Neumann 级数**：
   - 用 \(\sum_{j=0}^{k-1}P^j Q e\) 预测 \(z_k\)，与实际非线性迭代对比；
   - 用 \((I-P)^{-1}Qe\) 预测最终固定点，与迭代 128 步的 \(z^*\) 比较。

4. **谱分类实验**：
   - 对 Huginn / Ouro / Retrofitted Llama（或小模型），画 \(P\) 的特征值
     在复平面上的分布；
   - 预测：稳定模型谱在单位圆内（或非常接近圆内），Ouro 类不稳定模型
     在单位圆上有 \(1\) 或 \(e^{i\theta}\) 特征值。

5. **与定理 4 连接**：
   - 在小规模离散自注意力模型上，\(P=L\)，谱公式
     \(\{1-\eta\lambda_k\}\cup\{1-\eta(\lambda_k-\lambda_h)\}\) 可以直接
     与公式 (L4) 的收敛速率 \(\rho(P)\) 对照。

---

## 5. 一句话总结

你写的 \(P^k S_0+\sum P^j e\) 应理解为 **线性化 looped transformer 的
“瞬态 + Neumann 级数受迫响应”**。论文中我们要做的，就是：

\[
z_k = \underbrace{P^k z_0}_{\text{path dependence 消失}}
+ \underbrace{\sum_{j=0}^{k-1}P^j Q e}_{\text{收敛到 }(I-P)^{-1}Qe}
\quad\xrightarrow{\;\rho(P)<1\;}\quad
z_\infty=(I-P)^{-1}Qe.
\]

再补一个谱分类命题（\(\rho(P)<1\) 固定点；单位圆 \(e^{i\theta}\) orbit；
单位圆 \(1\) slider；\(\rho(P)>1\) 发散），就把 Geiping 的三种经验轨迹
变成了控制理论的谱判据。


---

# 文件：proofs_looped_properties.md

# Looped Transformer 性质 P1、P2、P3、P6、P7 的完整证明

> 其余性质：P4 见定理 3（Lyapunov 线性化），P5 见定理 2（注意力输出稳定），
> P8 见 `research/theorem4_unprojected.md`（归一化残差自注意力共识）。
> 本文档补齐 P1、P2、P3、P6、P7 的严格证明。

---

## P1. 良定性 / 有界性

### 命题 P1

设 recurrent block \(R(\cdot,e)\) 形如

\[
R(z,e)=\mathcal N_{\rm out}\circ L_K\circ\cdots\circ L_1(z,e),
\]

其中每个 \(L_j\) 为任意连续映射（adapter、attention 残差、MLP 残差等），
\(\mathcal N_{\rm out}\) 是最终归一化层（RMSNorm 或 LayerNorm，可含可学习尺度参数）。
则存在紧集 \(\mathcal Z\subset\mathbb R^{n\times d}\)，使得

\[
R(\mathcal Z,e)\subseteq \mathcal Z.
\]

因此对任意初始状态 \(z_0\in\mathbb R^{n\times d}\)（包括随机初始化 \(z_0\sim\mathcal N(0,\sigma^2I)\)），
迭代 \(z_{k+1}=R(z_k,e)\) 对一切 \(k\ge0\) 有定义，且对 \(k\ge1\) 有
\(z_k\in\mathcal Z\)，即状态一致有界。

### 证明

对矩阵 \(z\in\mathbb R^{n\times d}\)，记第 \(i\) 行为 \(z_i\in\mathbb R^d\)。

**引理（归一化层的有界性）。**
设 \(\mathcal N\) 是 RMSNorm（或 LayerNorm），对每个 token 独立作用：

\[
\mathcal N(z)_i=\frac{z_i}{\operatorname{RMS}(z_i)}\odot g
\quad(\text{RMSNorm})
\]

或

\[
\mathcal N(z)_i=\frac{z_i-\mu_i}{\sigma_i}\odot g
\quad(\text{LayerNorm}),
\]

其中 \(g\in\mathbb R^d\) 是可学习尺度向量（通常有界）。则

\[
\|\mathcal N(z)_i\|\le M:=\sqrt d\,\|g\|_\infty
\]

对任意 \(z\) 成立。若无尺度参数，则 \(M=\sqrt d\)。

**证明**：对 RMSNorm，
\(\operatorname{RMS}(z_i)=\|z_i\|/\sqrt d\)，故
\[
\mathcal N(z)_i=\frac{\sqrt d\,z_i}{\|z_i\|}\odot g
\]
（当 \(z_i=0\) 时由 \(\epsilon>0\) 保持良定义），其范数
\[
\|\mathcal N(z)_i\|\le \sqrt d\,\|g\|_\infty.
\]
LayerNorm 同理，因为 \((z_i-\mu_i)/\sigma_i\) 是单位向量（或范数 \(\sqrt d\)）。
引理得证。

取
\[
\mathcal Z:=\{z\in\mathbb R^{n\times d}: \|z_i\|\le M,\ i=1,\dots,n\}.
\]
这是 \(\mathbb R^{n\times d}\) 中的有界闭集，故紧致。因为
\[
R(z,e)=\mathcal N_{\rm out}\big(L_K\circ\cdots\circ L_1(z,e)\big),
\]
且 \(\mathcal N_{\rm out}\) 把任意输入映到 \(\mathcal Z\)，所以
\[
R(z,e)\in\mathcal Z,\quad \forall z\in\mathcal Z,\ \forall e.
\]
即 \(R(\mathcal Z,e)\subseteq\mathcal Z\)，且更一般地 \(R(\mathbb R^{n\times d},e)\subseteq\mathcal Z\)。

于是 \(z_{k+1}=R(z_k,e)\) 对任意 \(z_0\) 有定义，且 \(z_k\in\mathcal Z\) 对一切
\(k\ge1\) 成立，因此一致有界。
命题得证。

---

## P2. 循环固定点

### 命题 P2

设 \(R=B_k\circ B_{k-1}\circ\cdots\circ B_1\)，其中 \(B_i:\mathcal Z\to\mathcal Z\)。
若存在 \(X\in\mathcal Z\) 使 \(R(X)=X\)，则对任意循环置换
\((B_s,B_{s+1},\dots,B_{s-1})\)（下标模 \(k\)），存在 \(X_s\in\mathcal Z\) 使

\[
B_{s-1}\circ B_{s-2}\circ\cdots\circ B_s(X_s)=X_s.
\]

换言之，整块固定点意味着每个循环置换都有固定点，且这些固定点构成一个循环轨迹：

\[
X_1\xrightarrow{B_1}X_2\xrightarrow{B_2}\cdots\xrightarrow{B_k}X_1.
\]

### 证明

令 \(X_1=X\)，并递推定义

\[
X_{i+1}=B_i(X_i),\quad i=1,\dots,k,
\]

下标按模 \(k\) 理解。由 \(B_k\circ\cdots\circ B_1(X_1)=X_1\)，有 \(X_{k+1}=X_1\)。
于是得到长度为 \(k\) 的循环：

\[
X_1\xrightarrow{B_1}X_2\xrightarrow{B_2}\cdots
\xrightarrow{B_{k-1}}X_k\xrightarrow{B_k}X_1.
\]

对任意 \(s\in\{1,\dots,k\}\)，沿该循环从 \(X_s\) 出发，连续作用

\[
B_s,\ B_{s+1},\ \dots,\ B_{s-1}
\]

（下标模 \(k\)），恰好绕一圈回到 \(X_s\)。即

\[
B_{s-1}\circ B_{s-2}\circ\cdots\circ B_s(X_s)=X_s.
\]

因此 \(X_s\) 是循环置换
\((B_s,B_{s+1},\dots,B_{s-1})\) 对应的 stacked block 的固定点。
命题得证。

---

## P3. 收缩性 \(\Rightarrow\) 路径无关 + 输入-状态稳定

### 定理 P3

设 \(R:\mathcal Z\times\mathcal E\to\mathcal Z\)，\(\mathcal Z\) 是完备度量空间（或
\(\mathbb R^{N}\) 的闭集），且存在 \(\rho\in(0,1)\)、\(L_e\ge0\)，使对任意
\(z,z'\in\mathcal Z\)，\(e,e'\in\mathcal E\)：

\[
\|R(z,e)-R(z',e)\|\le\rho\|z-z'\|,
\tag{A1}
\]

\[
\|R(z,e)-R(z,e')\|\le L_e\|e-e'\|.
\tag{A2}
\]

则：

1. **存在唯一固定点**：对每个 \(e\in\mathcal E\)，存在唯一的
   \(z^*(e)=R(z^*(e),e)\)；
2. **全局指数稳定**：
   \[
   \|z_k(e)-z^*(e)\|\le\rho^k\|z_0-z^*(e)\|;
   \]
3. **路径无关**：\(z_k(e)\to z^*(e)\) 与 \(z_0\) 无关；
4. **固定点映射 Lipschitz（ISS 增益）**：
   \[
   \|z^*(e)-z^*(e')\|\le\frac{L_e}{1-\rho}\|e-e'\|;
   \]
5. **轨迹级 ISS**：
   \[
   \|z_k(e)-z_k(e')\|\le
   \rho^k\|z_0-z_0'\|+L_e\frac{1-\rho^k}{1-\rho}\|e-e'\|.
   \]

### 证明

**(1) 存在唯一固定点。** 固定 \(e\in\mathcal E\)。由 (A1)，映射
\(T_e(z):=R(z,e)\) 是压缩映射。\(\mathcal Z\) 作为 \(\mathbb R^N\) 的闭子集
（或完备度量空间）是完备的。由 Banach 不动点定理，\(T_e\) 有唯一不动点
\(z^*(e)\in\mathcal Z\)。

**(2) 全局指数稳定。** 对 \(k\ge0\)，
\[
\|z_{k+1}-z^*\|=\|R(z_k,e)-R(z^*,e)\|
\le\rho\|z_k-z^*\|.
\]
归纳得
\[
\|z_k-z^*\|\le\rho^k\|z_0-z^*\|.
\]

**(3) 路径无关。** 由 (2)，\(\rho^k\to0\)，故对任意 \(z_0\)，
\[
\lim_{k\to\infty}z_k(e)=z^*(e),
\]
极限不依赖于 \(z_0\)。

**(4) 固定点映射 Lipschitz。** 对 \(e,e'\)，由不动点方程：
\[
\|z^*(e)-z^*(e')\|
=\|R(z^*(e),e)-R(z^*(e'),e')\|.
\]
用三角不等式拆成两部分：
\[
\begin{aligned}
\|z^*(e)-z^*(e')\|
&\le
\|R(z^*(e),e)-R(z^*(e'),e)\|\\
&\quad+\|R(z^*(e'),e)-R(z^*(e'),e')\|.
\end{aligned}
\]
由 (A1)、(A2)：
\[
\|z^*(e)-z^*(e')\|
\le \rho\|z^*(e)-z^*(e')\|+L_e\|e-e'\|.
\]
移项：
\[
(1-\rho)\|z^*(e)-z^*(e')\|\le L_e\|e-e'\|,
\]
故
\[
\|z^*(e)-z^*(e')\|\le\frac{L_e}{1-\rho}\|e-e'\|.
\]

**(5) 轨迹级 ISS。** 记 \(d_k=\|z_k(e)-z_k(e')\|\)。则
\[
\begin{aligned}
d_{k+1}
&=\|R(z_k(e),e)-R(z_k(e'),e')\|\\
&\le
\|R(z_k(e),e)-R(z_k(e'),e)\|\\
&\quad+\|R(z_k(e'),e)-R(z_k(e'),e')\|\\
&\le
\rho d_k+L_e\|e-e'\|.
\end{aligned}
\]
归纳得
\[
d_k\le\rho^k d_0+L_e\sum_{j=0}^{k-1}\rho^j\|e-e'\|
=\rho^k d_0+L_e\frac{1-\rho^k}{1-\rho}\|e-e'\|.
\]
命题得证。

---

## P6. 谱分类：fixed point / orbit / slider

### 命题 P6

考虑线性系统

\[
z_{k+1}=Pz_k+Qe,\qquad z_0\in\mathbb R^N.
\tag{LTI}
\]

其显式解为

\[
z_k=P^kz_0+\sum_{j=0}^{k-1}P^jQe.
\tag{sol}
\]

则：

1. 若 \(\rho(P)<1\)，所有轨迹收敛到唯一不动点
   \(z_\infty=(I-P)^{-1}Qe\)；
2. 若 \(\rho(P)>1\)，存在初始状态使轨迹无界（不稳定）；
3. 若 \(\rho(P)=1\) 且单位圆上的特征值半单，则：
   - 若 \(P\) 有特征值 \(1\) 且 \(Qe\) 在对应左特征空间上有非零分量，
     则受迫响应含线性漂移 \(\sim k\)（slider）；
   - 若单位圆上有特征值 \(e^{i\theta}\)（\(\theta\notin 2\pi\mathbb Z\)），
     则受迫响应有界振荡（orbit）。

### 证明

**(1) \(\rho(P)<1\)。** 由矩阵谱半径的 Gelfand 公式，\(\|P^k\|\to0\)，故
\(P^kz_0\to0\)。又因 \(I-P\) 可逆（\(1\notin\sigma(P)\)），恒等式
\[
(I-P)\sum_{j=0}^{k-1}P^j=I-P^k
\]
成立。于是
\[
\sum_{j=0}^{k-1}P^j=(I-P)^{-1}(I-P^k)\xrightarrow{k\to\infty}(I-P)^{-1}.
\]
代入 (sol)：
\[
z_k\to z_\infty:=(I-P)^{-1}Qe.
\]
并且 \(z_\infty=Pz_\infty+Qe\)，即不动点。

**(2) \(\rho(P)>1\)。** 取 \(P\) 的特征值 \(\lambda\) 使 \(|\lambda|>1\)，对应特征向量
\(v\ne0\)。取 \(z_0=v\)、\(e=0\)，则
\[
z_k=P^kv=\lambda^k v,\qquad \|z_k\|=|\lambda|^k\|v\|\to\infty.
\]
故系统不稳定。

**(3) \(\rho(P)=1\)。** 设 \(P\) 半单（可对角化），否则用 Jordan 块类似处理，
漂移阶数为多项式。令特征值分解
\(P=\sum_{\ell}\lambda_\ell v_\ell w_\ell^\top\)（右特征向量 \(v_\ell\)、左特征向量
\(w_\ell\)）。则
\[
P^k=\sum_\ell \lambda_\ell^k v_\ell w_\ell^\top,
\]
\[
\sum_{j=0}^{k-1}P^j
=\sum_\ell \Big(\sum_{j=0}^{k-1}\lambda_\ell^j\Big) v_\ell w_\ell^\top.
\]

- 对 \(|\lambda_\ell|<1\)：\(\lambda_\ell^k\to0\)，部分和收敛，贡献有限。
- 对 \(\lambda_\ell=e^{i\theta}\)，\(\theta\notin 2\pi\mathbb Z\)：
  \[
  \sum_{j=0}^{k-1}\lambda_\ell^j
  =\frac{1-\lambda_\ell^k}{1-\lambda_\ell}
  \]
  分子、分母均有界，因此该模态对受迫响应的贡献有界振荡（orbit）。
- 对 \(\lambda_\ell=1\)：
  \[
  \sum_{j=0}^{k-1}1^k=k.
  \]
  若 \(w_\ell^\top Qe\ne0\)，则该模态给出
  \(k\,v_\ell(w_\ell^\top Qe)\)，即线性漂移（slider）。
  若 \(w_\ell^\top Qe=0\)，则受迫响应中无此模态，保持有界。
  对 \(\lambda_\ell=-1\)：部分和
  \(\sum_{j=0}^{k-1}(-1)^j\in\{0,1\}\) 有界，属于周期-2 的 orbit。

综上，三类行为（fixed point / orbit / slider）由 \(P\) 在单位圆内、单位圆上
非实、单位圆上 \(1\) 的谱完全刻画。命题得证。

---

## P7. 多层循环固定点的稳定性

### 命题 P7

设 \(R=B_k\circ B_{k-1}\circ\cdots\circ B_1\)，其中每个 \(B_i\) 在 \(\mathcal Z\) 上
\(C^1\)。设存在循环固定点

\[
X_1\xrightarrow{B_1}X_2\xrightarrow{B_2}\cdots
\xrightarrow{B_{k-1}}X_k\xrightarrow{B_k}X_1,
\]

即 \(X_{i+1}=B_i(X_i)\)，\(X_{k+1}=X_1\)（下标模 \(k\)）。令

\[
J_i=\left.\frac{\partial B_i}{\partial z}\right|_{z=X_i},
\qquad
J_R=J_kJ_{k-1}\cdots J_1.
\]

则：

1. 整块映射 \(R\) 在 \(X_1\) 处的切向 Jacobian 为 \(J_R\)；
2. 循环固定点（层间轨迹）局部指数稳定 **当且仅当**
   \[
   \rho(J_R)<1;
   \]
3. 若 \(\rho(J_R)<1\)，则每个层状态 \(X_i\) 在一次完整循环后按因子
   \(\rho(J_R)\) 收缩。

### 证明

**(1) Jacobian 计算。** 由链式法则，对
\(R(z)=B_k(B_{k-1}(\cdots B_1(z)\cdots))\)，
在 \(z=X_1\) 处求导：

\[
\begin{aligned}
DR(X_1)
&=
DB_k(X_k)\cdot DB_{k-1}(X_{k-1})\cdots DB_1(X_1)\\
&=
J_kJ_{k-1}\cdots J_1\\
&=
J_R.
\end{aligned}
\]

这里 \(X_{i+1}=B_i(X_i)\)，所以 \(B_i\) 在 \(X_i\) 处求导。

**(2) 整块固定点稳定性。** 因为 \(R(X_1)=X_1\)，且 \(R\) 是 \(C^1\) 映射，由离散
时间 Lyapunov 线性化定理：

- 若 \(\rho(J_R)<1\)，则 \(X_1\) 是 \(R\) 的局部指数稳定固定点；
- 若 \(\rho(J_R)>1\)，则 \(X_1\) 不稳定；
- 局部指数稳定也要求 \(\rho(J_R)<1\)。

**(3) 层间轨迹的循环稳定性。** 对层状态施加小扰动 \(\delta_i\)，一阶传播为

\[
\delta_{i+1}=J_i\delta_i,\qquad i=1,\dots,k,
\]

其中 \(\delta_{k+1}\) 是下一循环中 \(X_1\) 的扰动。一次完整循环：

\[
\delta_1^+=J_k\cdots J_1\delta_1=J_R\delta_1.
\]

若 \(\rho(J_R)<1\)，则存在范数和常数 \(C,\rho_0<1\)，使
\[
\|\delta_1(n)\|\le C\rho_0^n\|\delta_1(0)\|,
\]
其中 \(n\) 是循环次数。同时每个层状态 \(X_i(n)\) 的扰动
\(\delta_i(n)=J_{i-1}\cdots J_1\delta_1(n-1)\) 也以相同速率指数衰减。
因此层间循环轨迹局部指数稳定。

命题得证。

---

## 附：这些证明在论文中的位置

- P1：Section II（良定性）；
- P2：Section III（结构性质）；
- P3：Section III（收缩与 ISS）；
- P4：Section III（局部稳定，已有）；
- P5：Section IV（输出稳定，已有）；
- P6：Section IV（谱分类）；
- P7：Section III（循环固定点稳定性）；
- P8：Section V（canonical case，已有）。


---

# 文件：theorem4_unprojected.md

# 定理 4（归一化残差版）：实际 Looped Transformer 层的共识稳定性

## 为什么需要这个版本

真实 Transformer 层是 **残差 + LayerNorm/RMSNorm**：

\[
x^+ = \mathrm{RMSNorm}(x+\mathrm{Attn}(x)),
\]

而不是先把 attention 结果投影到切空间。因此更贴近真实架构的简化模型是

\[
x_i(k+1)=\Pi_{S^{d-1}}\Big[
x_i(k)+\eta V\sum_{j=1}^n A_{ij}(x(k))x_j(k)
\Big],
\tag{Res}
\]

其中没有 \((I-x_ix_i^\top)\) 投影。我们称它为 **归一化残差自注意力
（normalized residual self-attention）**。

当 \(\eta\to 0\) 时，(Res) 的一阶 Taylor 展开给出

\[
x_i(k+1)
=
x_i+\eta\big[y_i-(x_i^\top y_i)x_i\big]+O(\eta^2),
\]

即定理 4 的投影版。所以 **投影版是 \(\eta\to0\) 的一阶极限**；
**残差版才是有限 \(\eta\)（实际 \(\eta=1\)）的正确离散模型**。

---

## 定理 4R（归一化残差自注意力的共识稳定性）

考虑

\[
x_i(k+1)=\Pi_{S^{d-1}}\Big[
x_i(k)+\eta V\sum_{j=1}^n A_{ij}(x(k))x_j(k)
\Big],
\]

\[
A_{ij}(x)=\frac{\exp(\beta\langle Qx_i,Kx_j\rangle)}
{\sum_\ell\exp(\beta\langle Qx_i,Kx_\ell\rangle)}.
\]

假设 \(V=V^\top\)，特征值 \(\lambda_1>\lambda_2\ge\cdots\ge\lambda_d\)，
\(\lambda_1>0\) 简单。则：

1. **不动点**：若 \(1+\eta\lambda_k>0\)，则 consensus \(x_i=v_k\) 是不动点。
   特别地，\(x_i=v_1\) 对一切 \(\eta>0\) 是不动点。

2. **切向线性化谱**：在 \(x_i=v_k\) 处（设 \(1+\eta\lambda_k>0\)），
   \[
   u_i^+=\frac{u_i+\eta V\bar u}{1+\eta\lambda_k},
   \]
   谱为
   \[
   \left\{\frac{1}{1+\eta\lambda_k}\ \text{(重数 }(n-1)(d-1)\text{)}\right\}
   \cup
   \left\{\frac{1+\eta\lambda_h}{1+\eta\lambda_k}:h\ne k\right\}.
   \]

3. **主特征向量共识稳定性**：\(x_i=v_1\) 局部指数稳定 **当且仅当**
   \[
   0<\eta<\eta_{\rm res}^*:=
   \begin{cases}
   \infty, & \lambda_d\ge -\lambda_1,\\
   \dfrac{2}{-\lambda_1-\lambda_d}, & \lambda_d<-\lambda_1.
   \end{cases}
   \]
   即：若 \(V\) 没有“太负”的特征值（\(\lambda_d\ge -\lambda_1\)），
   则主特征向量共识对任意 \(\eta>0\) 局部指数稳定。

4. **其他共识**：对 \(k\ge2\) 且 \(1+\eta\lambda_k>0\)，\(x_i=v_k\) 不稳定
   （公共模态 \(h=1\) 给出特征值 \((1+\eta\lambda_1)/(1+\eta\lambda_k)>1\)）。

---

## 证明（逐行）

### 第一步：不动点

在 \(x_i=v_k\) 处，\(A_{ij}=1/n\)，故
\[
V\sum_j A_{ij}x_j=Vv_k=\lambda_k v_k.
\]
于是
\[
x_i+\eta V\sum_j A_{ij}x_j
=(1+\eta\lambda_k)v_k.
\]
若 \(1+\eta\lambda_k>0\)，则
\[
\Pi_{S^{d-1}}\big((1+\eta\lambda_k)v_k\big)=v_k.
\]
故 consensus 是不动点。

### 第二步：线性化

记 \(y_i(x)=V\sum_j A_{ij}(x)x_j\)，映射为
\[
\Phi_i(x)=\Pi_{S^{d-1}}\big(x_i+\eta y_i(x)\big).
\]
在 consensus 处，由行随机矩阵性质（同定理 4 证明）：
\[
D y_i(x^*)[u]=V\bar u,
\]
其中 \(u_i\in T_{v_k}S^{d-1}\)，\(\bar u=\frac1n\sum_j u_j\)。

令
\[
g_i(x)=x_i+\eta y_i(x),
\]
则
\[
D g_i(x^*)[u]=u_i+\eta V\bar u.
\]
且
\[
g_i(x^*)=(1+\eta\lambda_k)v_k.
\]

球面投影的导数：
\[
D\Pi_{S^{d-1}}(z)[w]
=\frac{1}{\|z\|}\left(I-\frac{zz^\top}{\|z\|^2}\right)w.
\]
在 \(z=(1+\eta\lambda_k)v_k\) 处，对切向量 \(w\)（\(w^\top v_k=0\)）：
\[
D\Pi_{S^{d-1}}\big((1+\eta\lambda_k)v_k\big)[w]
=\frac{w}{1+\eta\lambda_k}.
\]
因此
\[
u_i^+
=
D\Phi_i(x^*)[u]
=
\frac{u_i+\eta V\bar u}{1+\eta\lambda_k}.
\tag{*}
\]

### 第三步：谱分解

与定理 4 相同，切空间分解为公共模态 \(W_{\rm com}=\{u_i=w\}\) 和
零均值模态 \(W_0=\{\bar u=0\}\)。

- 在 \(W_0\) 上：
  \[
  u_i^+=\frac{1}{1+\eta\lambda_k}u_i,
  \]
  特征值 \(1/(1+\eta\lambda_k)\)，重数 \((n-1)(d-1)\)。

- 在 \(W_{\rm com}\) 上，\(u_i=w\)，\(\bar u=w\)：
  \[
  w^+=\frac{w+\eta Vw}{1+\eta\lambda_k}.
  \]
  对 \(w=v_h\)（\(h\ne k\)）：
  \[
  v_h^+=\frac{1+\eta\lambda_h}{1+\eta\lambda_k}v_h,
  \]
  特征值 \((1+\eta\lambda_h)/(1+\eta\lambda_k)\)。

### 第四步：\(v_1\) 的稳定性

对 \(k=1\)，特征值为
\[
\mu_0=\frac{1}{1+\eta\lambda_1},\qquad
\mu_h=\frac{1+\eta\lambda_h}{1+\eta\lambda_1},\ h\ne1.
\]
因 \(\lambda_1>0,\eta>0\)，\(|\mu_0|<1\) 自动成立。

对 \(h\ne1\)，\(\lambda_h<\lambda_1\)，所以
\[
1+\eta\lambda_h<1+\eta\lambda_1.
\]
且 \(1+\eta\lambda_1>0\)。于是
\[
|\mu_h|<1
\iff
1+\eta\lambda_h>-(1+\eta\lambda_1)
\iff
2+\eta(\lambda_1+\lambda_h)>0.
\]
若 \(\lambda_1+\lambda_h\ge0\)，该式对任意 \(\eta>0\) 成立。
若 \(\lambda_1+\lambda_h<0\)，则要求
\[
\eta<\frac{2}{-\lambda_1-\lambda_h}.
\]
对所有 \(h\ne1\) 取最紧条件（即 \(h=d\)，因为 \(\lambda_d\) 最小）：
\[
\eta<\eta_{\rm res}^*:=
\begin{cases}
\infty, & \lambda_d\ge -\lambda_1,\\
\dfrac{2}{-\lambda_1-\lambda_d}, & \lambda_d<-\lambda_1.
\end{cases}
\]
因此 \(x_i=v_1\) 局部指数稳定当且仅当 \(0<\eta<\eta_{\rm res}^*\)。

### 第五步：\(v_k\)（\(k\ge2\)）不稳定

当 \(1+\eta\lambda_k>0\) 时，公共模态 \(w=v_1\) 给出
\[
\frac{1+\eta\lambda_1}{1+\eta\lambda_k}>1,
\]
因为 \(\lambda_1>\lambda_k\)。故 \(\rho(L)>1\)，不稳定。

**证毕。**

---

## 与投影版定理 4 的对比

| 模型 | 映射 | 阈值 |
|---|---|---|
| 投影 Euler（数学极限） | \(x_i+\eta(I-x_ix_i^\top)V\sum A_{ij}x_j\) | \(\eta^*=\frac{2}{\lambda_1-\min(0,\lambda_d)}\) |
| 归一化残差（实际层） | \(x_i+\eta V\sum A_{ij}x_j\) | \(\eta_{\rm res}^*=\infty\) 或 \(\frac{2}{-\lambda_1-\lambda_d}\) |

**解释**：实际残差 + Norm 比切空间投影 Euler 更稳定，因为归一化把径向分量
也利用起来，等价于更大的稳定步长。这个结论对 looped transformer 是**好消息**，
说明真实的 \(\eta=1\) 层在 \(\lambda_d\ge-\lambda_1\) 时局部稳定。

**注意**：两版模型在 \(\eta\to0\) 的一阶极限相同，所以连续时间 ODE（Altafini）
的局部稳定性结论一致；差别只出现在有限 \(\eta\) 的离散时间。


---

# 文件：theorem4_proof.md

# 定理 4 的完整逐行证明

## 定理 4（离散时间自注意力共识稳定性）

考虑 token \(x_i\in S^{d-1}\)，\(i=1,\dots,n\)，以及离散时间 looped self-attention：

\[
x_i(k+1)=\Pi_{S^{d-1}}\Big[x_i(k)+\eta(I-x_i(k)x_i(k)^\top)
V\sum_{j=1}^n A_{ij}(x(k))x_j(k)\Big],
\tag{1}
\]

其中 \(\eta>0\)，\(\Pi_{S^{d-1}}(z)=z/\|z\|\)，且

\[
A_{ij}(x)=\frac{\exp(\beta \langle Qx_i,Kx_j\rangle)}
{\sum_{\ell=1}^n \exp(\beta \langle Qx_i,Kx_\ell\rangle)},
\qquad \beta\ge 0,\; Q,K,V\in\mathbb R^{d\times d}.
\]

假设 \(V=V^\top\)，特征值为 \(\lambda_1>\lambda_2\ge\cdots\ge\lambda_d\)，
\(\lambda_1>0\) 简单，对应单位特征向量 \(v_1,\dots,v_d\)。则：

1. **每个 consensus 都是平衡点**：\(x_i=v_k\)（\(i=1,\dots,n\)，\(k=1,\dots,d\)）
   是系统 (1) 的不动点。

2. **切向线性化谱**：在 \(x_i=v_k\) 处，切向线性化的谱为
   \[
   \{1-\eta(\lambda_k-\lambda_h): h\ne k\}
   \;\cup\;
   \{1-\eta\lambda_k,\ \text{重数 }(n-1)(d-1)\}.
   \]

3. **主特征向量共识的稳定性**：\(x_i=v_1\) 局部指数稳定 **当且仅当**
   \[
   0<\eta<\eta^*:=\frac{2}{\lambda_1-\min(0,\lambda_d)}.
   \]

4. **其他共识不稳定**：对 \(k=2,\dots,d\)，\(x_i=v_k\) 不稳定。

---

## 证明

### 第一步：定义向量场与映射

定义
\[
f_i(x):=(I-x_ix_i^\top)\,V\sum_{j=1}^n A_{ij}(x)x_j,
\qquad
\Phi_i(x):=\Pi_{S^{d-1}}\big(x_i+\eta f_i(x)\big).
\]
则 (1) 写成
\[
x_i(k+1)=\Phi_i(x(k)).
\]

因为 \(x_i^\top f_i(x)=0\)（投影算子 \(I-x_ix_i^\top\) 把任何向量投到
\(T_{x_i}S^{d-1}\)），所以
\[
\|x_i+\eta f_i(x)\|^2=\|x_i\|^2+\eta^2\|f_i(x)\|^2=1+\eta^2\|f_i(x)\|^2\ge 1,
\]
故 \(\Pi_{S^{d-1}}\) 在 (1) 中良定义。

### 第二步：证明 consensus 是不动点

取 \(x^*=(v_k,\dots,v_k)\)。此时对所有 \(i,j\)，
\[
\langle Qx_i^*,Kx_j^*\rangle=\langle Qv_k,Kv_k\rangle=:c,
\]
与 \(i,j\) 无关，因此
\[
A_{ij}(x^*)=\frac{e^{\beta c}}{\sum_{\ell=1}^n e^{\beta c}}=\frac1n.
\tag{2}
\]
于是
\[
\sum_{j=1}^n A_{ij}(x^*)x_j^*
=\frac1n\sum_{j=1}^n v_k=v_k.
\]
所以
\[
f_i(x^*)=(I-v_kv_k^\top)Vv_k
=\lambda_k(I-v_kv_k^\top)v_k
=\lambda_k(v_k-v_k\|v_k\|^2)=0.
\tag{3}
\]
进而
\[
x_i^*+\eta f_i(x^*)=v_k+0=v_k,
\qquad
\Pi_{S^{d-1}}(v_k)=v_k.
\]
故 \(\Phi(x^*)=x^*\)，即 consensus 是不动点。\(\square\)（定理第 1 部分）

### 第三步：\(\Pi_{S^{d-1}}\) 在 \(v_k\) 处的导数

对 \(v\in S^{d-1}\) 和小的 \(\delta\)，
\[
\Pi_{S^{d-1}}(v+\delta)
=\frac{v+\delta}{\sqrt{1+2\langle v,\delta\rangle+\|\delta\|^2}}
=v+(I-vv^\top)\delta+O(\|\delta\|^2).
\tag{4}
\]
因此
\[
D\Pi_{S^{d-1}}(v_k)[w]=(I-v_kv_k^\top)w.
\]
特别地，
- 若 \(w\in T_{v_k}S^{d-1}\)（即 \(w^\top v_k=0\)），则
  \(D\Pi_{S^{d-1}}(v_k)[w]=w\)；
- 若 \(w=\alpha v_k\)（径向方向），则
  \(D\Pi_{S^{d-1}}(v_k)[\alpha v_k]=0\)。

### 第四步：计算 \(f_i\) 在 consensus 处的切向导数

令 \(u=(u_1,\dots,u_n)\)，其中
\[
u_i\in T_{v_k}S^{d-1}=\{u:u^\top v_k=0\}.
\]
记
\[
P_i(x)=I-x_ix_i^\top,
\qquad
y_i(x)=V\sum_{j=1}^n A_{ij}(x)x_j,
\]
则 \(f_i(x)=P_i(x)y_i(x)\)。

在 \(x^*\) 处，
\[
P_i(x^*)=I-v_kv_k^\top,
\qquad
y_i(x^*)=\lambda_k v_k.
\tag{5}
\]
由乘法法则，
\[
D f_i(x^*)[u]
=
\Big(D P_i(v_k)[u_i]\Big)y_i(x^*)
+
P_i(v_k)\,\Big(D y_i(x^*)[u]\Big).
\tag{6}
\]

**计算 (6) 第一项。** 因为
\[
D P_i(v_k)[u_i]=-u_iv_k^\top-v_ku_i^\top,
\]
作用在 \(y_i(x^*)=\lambda_kv_k\) 上得到
\[
\big(-u_iv_k^\top-v_ku_i^\top\big)\lambda_kv_k
=-\lambda_ku_i(v_k^\top v_k)-\lambda_kv_k(u_i^\top v_k)
=-\lambda_ku_i.
\tag{7}
\]
这里用了 \(v_k^\top v_k=1\) 和 \(u_i^\top v_k=0\)。

**计算 (6) 第二项。** 先算
\[
D y_i(x^*)[u]
=
V\sum_{j=1}^n
\Big(
\big(D A_{ij}(x^*)[u]\big)x_j^*
+
A_{ij}(x^*)u_j
\Big).
\]
由 (2)，\(x_j^*=v_k\)，\(A_{ij}(x^*)=1/n\)，所以
\[
D y_i(x^*)[u]
=
V\sum_{j=1}^n\big(D A_{ij}(x^*)[u]\big)v_k
+
V\,\bar u,
\tag{8}
\]
其中
\[
\bar u:=\frac1n\sum_{j=1}^n u_j.
\]

因为 \(A\) 是行随机矩阵，即对任意 \(x\) 和任意 \(i\)，
\[
\sum_{j=1}^n A_{ij}(x)=1.
\]
两边对方向 \(u\) 求方向导数，得到
\[
\sum_{j=1}^n D A_{ij}(x^*)[u]=0.
\tag{9}
\]
于是
\[
\sum_{j=1}^n\big(D A_{ij}(x^*)[u]\big)v_k
=
\Big(\sum_{j=1}^n D A_{ij}(x^*)[u]\Big)v_k
=0.
\tag{10}
\]
这是证明中最关键的一步：**attention 权重的一阶变化在 consensus 处对 \(y_i\)
的贡献为零**，因为 \(x_j^*\) 对 \(j\) 是常向量 \(v_k\)，而行和为常数。

代回 (8)：
\[
D y_i(x^*)[u]=V\bar u.
\tag{11}
\]
再作用 \(P_i(x^*)=I-v_kv_k^\top\)：
\[
P_i(v_k)V\bar u
=
V\bar u-v_kv_k^\top V\bar u
=
V\bar u-\lambda_k v_k(v_k^\top \bar u).
\]
由于 \(u_j^\top v_k=0\) 对每个 \(j\) 成立，故 \(\bar u^\top v_k=0\)，于是
\[
P_i(v_k)V\bar u=V\bar u.
\tag{12}
\]

**合并两项。** 把 (7)、(12) 代入 (6)：
\[
D f_i(x^*)[u]
=
V\bar u-\lambda_k u_i.
\tag{13}
\]

### 第五步：得到切向线性化映射

因为 \(D f_i(x^*)[u]\in T_{v_k}S^{d-1}\)，由第三步，
\[
D\Phi_i(x^*)[u]
=
D\Pi_{S^{d-1}}(v_k)\big[u_i+\eta D f_i(x^*)[u]\big]
=
u_i+\eta D f_i(x^*)[u].
\]
代入 (13)：
\[
u_i^+
=
u_i+\eta(V\bar u-\lambda_k u_i)
=
(1-\eta\lambda_k)u_i+\eta V\bar u.
\tag{14}
\]
这就是 consensus 处切向线性化映射。

### 第六步：切向空间的直和分解与特征值

切向空间
\[
T_{v_k}(S^{d-1})^n
=
\{u=(u_1,\dots,u_n): u_i^\top v_k=0,\ i=1,\dots,n\}.
\]
把 \(T_{v_k}(S^{d-1})^n\) 分解为两个 \(L\)-不变子空间：

\[
W_{\rm com}:=\{u: u_i=w\ \forall i,\ w\in T_{v_k}S^{d-1}\},
\]

\[
W_0:=\{u:\bar u=0,\ u_i\in T_{v_k}S^{d-1}\}.
\]

这里 \(L\) 是 (14) 右端的线性算子：
\[
L(u)_i=(1-\eta\lambda_k)u_i+\eta V\bar u.
\]

**（a）在 \(W_0\) 上：** 若 \(\bar u=0\)，则
\[
L(u)_i=(1-\eta\lambda_k)u_i.
\]
所以 \(W_0\) 中每个非零向量都是特征值为 \(1-\eta\lambda_k\) 的特征向量。
\[
\dim W_0
=
\dim T_{v_k}(S^{d-1})^n-\dim W_{\rm com}
=
n(d-1)-(d-1)
=
(n-1)(d-1).
\]
因此特征值 \(1-\eta\lambda_k\) 的重数为 \((n-1)(d-1)\)。

**（b）在 \(W_{\rm com}\) 上：** 若 \(u_i=w\) 对所有 \(i\)，则 \(\bar u=w\)，且
\[
L(u)_i=(1-\eta\lambda_k)w+\eta Vw.
\]
把 \(V\) 限制在 \(T_{v_k}S^{d-1}\) 上：由于 \(V\) 对称，
\(\{v_h:h\ne k\}\) 是该不变子空间的一组特征基，对应特征值 \(\lambda_h\)。
对 \(w=v_h\)（\(h\ne k\)）：
\[
L_{\rm com}(v_h)
=(1-\eta\lambda_k)v_h+\eta\lambda_h v_h
=\big[1-\eta(\lambda_k-\lambda_h)\big]v_h.
\]
所以得到 \(d-1\) 个特征值
\[
1-\eta(\lambda_k-\lambda_h),\qquad h=1,\dots,k-1,k+1,\dots,d.
\]

综上，切向线性化 \(L\) 的谱为
\[
\sigma(L)
=
\{1-\eta\lambda_k\ \text{(重数 }(n-1)(d-1)\text{)}\}
\;\cup\;
\{1-\eta(\lambda_k-\lambda_h):h\ne k\}.
\tag{15}
\]
\(\square\)（定理第 2 部分）

### 第七步：\(v_1\) 共识的局部指数稳定性

由离散时间 Lyapunov 间接法（线性化定理）：
- 若 \(\rho(L)<1\)，则不动点局部指数稳定；
- 若 \(\rho(L)>1\)，则不动点不稳定；
- 局部指数稳定蕴涵 \(\rho(L)<1\)：若 \(z^*\) 局部指数稳定，则存在
  \(C>0,\mu\in(0,1)\) 使 \(\|\Phi^k(z)-z^*\|\le C\mu^k\|z-z^*\|\)。
  取 \(z=z^*+\varepsilon u\) 并令 \(\varepsilon\to0\)，得
  \(\|L^k u\|\le C\mu^k\|u\|\)，故 \(\|L^k\|\le C\mu^k\)，
  从而 \(\rho(L)\le\mu<1\)。因此 \(\rho(L)=1\) 时不可能局部指数稳定。

所以 \(x_i=v_1\) 局部指数稳定 **当且仅当**
\[
\rho(L)<1.
\]

当 \(k=1\) 时，由 (15)，
\[
\rho(L)
=
\max\Big\{
|1-\eta\lambda_1|,\;
\max_{h\ne 1}|1-\eta(\lambda_1-\lambda_h)|
\Big\}.
\]

因为 \(\lambda_1>0\) 且对 \(h\ne 1\)，\(\lambda_1-\lambda_h>0\)，所以：
\[
|1-\eta\lambda_1|<1
\iff
0<\eta<\frac{2}{\lambda_1},
\tag{16}
\]
\[
|1-\eta(\lambda_1-\lambda_h)|<1
\iff
0<\eta<\frac{2}{\lambda_1-\lambda_h}.
\tag{17}
\]
对所有 \(h\ne 1\) 同时成立当且仅当
\[
0<\eta<
\min\left\{
\frac{2}{\lambda_1},\;
\min_{h\ne 1}\frac{2}{\lambda_1-\lambda_h}
\right\}.
\]
由于 \(\lambda_d\le\lambda_h\)，故 \(\lambda_1-\lambda_d\ge\lambda_1-\lambda_h\)，所以
\[
\min_{h\ne 1}\frac{2}{\lambda_1-\lambda_h}
=
\frac{2}{\lambda_1-\lambda_d}.
\]
因此
\[
0<\eta<
\min\left\{\frac{2}{\lambda_1},\frac{2}{\lambda_1-\lambda_d}\right\}.
\]

最后化简。若 \(\lambda_d\ge 0\)，则 \(\lambda_1-\lambda_d\le\lambda_1\)，故
\(\frac{2}{\lambda_1-\lambda_d}\ge\frac{2}{\lambda_1}\)，于是
\[
\min\left\{\frac{2}{\lambda_1},\frac{2}{\lambda_1-\lambda_d}\right\}
=\frac{2}{\lambda_1}
=\frac{2}{\lambda_1-\min(0,\lambda_d)}.
\]
若 \(\lambda_d<0\)，则 \(\lambda_1-\lambda_d>\lambda_1\)，故
\(\frac{2}{\lambda_1-\lambda_d}<\frac{2}{\lambda_1}\)，于是
\[
\min\left\{\frac{2}{\lambda_1},\frac{2}{\lambda_1-\lambda_d}\right\}
=\frac{2}{\lambda_1-\lambda_d}
=\frac{2}{\lambda_1-\min(0,\lambda_d)}.
\]
两种情形统一写成
\[
\eta^*=\frac{2}{\lambda_1-\min(0,\lambda_d)}.
\]
所以 \(x_i=v_1\) 局部指数稳定 **当且仅当**
\[
0<\eta<\eta^*=\frac{2}{\lambda_1-\min(0,\lambda_d)}.
\]
\(\square\)（定理第 3 部分）

### 第八步：\(v_k\)（\(k\ge 2\)）共识不稳定

当 \(k\ge 2\) 时，在 \(W_{\rm com}\) 中取 \(w=v_1\in T_{v_k}S^{d-1}\)。
由 (15)，对应的特征值为
\[
1-\eta(\lambda_k-\lambda_1)
=
1+\eta(\lambda_1-\lambda_k).
\]
因为 \(\lambda_1>\lambda_k\) 且 \(\eta>0\)，所以
\[
1+\eta(\lambda_1-\lambda_k)>1.
\]
故 \(\rho(L)>1\)，由线性化定理，不动点 \(x_i=v_k\) 不稳定。
\(\square\)（定理第 4 部分）

**证毕。**

---

## 两个补充说明

1. **\(\beta\to 0\) 退化到多智能体 Oja 流离散化。**
   当 \(\beta\to 0\)，\(A_{ij}(x)\to 1/n\)，系统 (1) 变为
   \[
   x_i(k+1)=\Pi_{S^{d-1}}\Big[x_i(k)+\eta(I-x_ix_i^\top)
   V\,\frac1n\sum_j x_j(k)\Big],
   \]
   与多智能体 Oja 流的 Euler 投影格式一致。上述谱计算和稳定条件不变。

2. **\(\eta=\eta^*\) 的边界情形。**
   当 \(\eta=\eta^*\) 时，\(\rho(L)=1\)（某个特征值为 \(-1\)），线性化有
   单位圆上的特征值。此时局部指数稳定不成立（指数稳定要求
   \(\rho(L)<1\)）；是否亚线性稳定由高阶项决定，需要用中心流形
   理论单独分析。在论文中可以把该边界情形写成一个 remark。


---

# 文件：discrete_oja_lyapunov_rigorous.md

# 离散 Oja Lyapunov 函数的严格证明

> 参考文献：Chenglong Li and Claudio Altafini, "Analogies between Transformer Layers
> and Power Method", arXiv:2605.25619（本项目新增 2605.25619v1.pdf）。
> 该文补充材料 Lemma 7 给出了 \(W(x)=-\frac{1}{2n^2}(\sum_j x_j)^\top F_V(\sum_j x_j)\)
> 是离散 Oja 系统 Lyapunov 函数的结论，但其证明基于二阶截断，对 \(O(\eta^3)\)
> 余项的处理不够严格。
> 本文档给出一个**完全严格**的版本，显式步长界 \(\eta\le 5/(72\|F_V\|)\)。

---

## 1. 系统与记号

离散多智能体 Oja 系统（均匀注意力）：

\[
x_i^+ = \frac{x_i+\eta y}{\|x_i+\eta y\|},
\qquad
y=F_V m,
\qquad
m=\frac1n\sum_{j=1}^n x_j,
\tag{1}
\]

其中 \(x_i\in S^{d-1}\)，\(F_V=F_V^\top\) 非奇异，特征值
\(\lambda_1>\lambda_2\ge\cdots\ge\lambda_d\)，\(\lambda_1>0\) 简单。

定义 Lyapunov 候选函数

\[
W(x)=-\frac{1}{2n^2}\Big(\sum_{j=1}^n x_j\Big)^\top F_V
\Big(\sum_{j=1}^n x_j\Big)
=-\frac12 m^\top F_V m
=-\frac12 Q(m),
\tag{2}
\]

其中 \(Q(m)=m^\top F_V m\)。

对每个 token 定义径向分量 \(r_i\) 与切向分量 \(g_i\)：

\[
r_i=x_i^\top y,\qquad
g_i=(I-x_ix_i^\top)y=y-r_ix_i.
\tag{3}
\]

记

\[
D(x)=\sum_{i=1}^n \|g_i\|^2.
\tag{4}
\]

---

## 2. 主要结论

**定理（离散 Oja Lyapunov 严格版）。**
设 \(\eta>0\) 满足

\[
\eta \le \frac{5}{72\|F_V\|}.
\tag{5}
\]

则沿系统 (1)：

\[
W(x^+)-W(x)
\le
-\frac{\eta}{n}\left(\frac{5}{18}-4\eta\|F_V\|\right) D(x)
\le 0.
\tag{6}
\]

进一步：

1. \(W(x(k))\) 单调不增且收敛；
2. \(\sum_{k=0}^\infty D(x(k))<\infty\)，故 \(D(x(k))\to0\)；
3. 轨道的任何极限点都是平衡点，即对每个 \(i\)，
   \[
   (I-x_ix_i^\top)y=0,
   \]
   等价地 \(y\) 与每个 \(x_i\) 共线（或 \(y=0\)），属于 consensus /
   bipartite consensus / polygonal 三类平衡点。

---

## 3. 证明

### 第一步：精确二次展开

令 \(m^+=m+\delta\)，\(\delta=m^+-m\)。因 \(Q(m)=m^\top F_V m\) 是二次型：

\[
Q(m^+)-Q(m)
=2m^\top F_V\delta+\delta^\top F_V\delta
=2y^\top\delta+\delta^\top F_V\delta.
\tag{7}
\]

于是

\[
W(x^+)-W(x)
=-\frac12\big(Q(m^+)-Q(m)\big)
=-y^\top\delta-\frac12\delta^\top F_V\delta.
\tag{8}
\]

### 第二步：切向/径向分解与球面几何

对每个 \(i\)，令

\[
s_i=1+\eta r_i,\qquad
u_i=\frac{\eta\|g_i\|}{s_i},
\qquad
\theta_i=\arctan u_i.
\]

因为 \(\eta\le 5/(72\|F_V\|)<1/(2\|F_V\|)\)，有

\[
|r_i|\le \|y\|\le \|F_V\|,
\quad
\eta|r_i|\le \eta\|F_V\|<\frac12,
\quad
s_i\ge\frac12>0.
\]

又 \(\|g_i\|\le\|y\|\le\|F_V\|\)，所以

\[
u_i=\frac{\eta\|g_i\|}{s_i}
\le \frac{\eta\|F_V\|}{1/2}
=2\eta\|F_V\|
\le \frac{5}{36}<1,
\qquad
\theta_i\le\frac\pi4.
\]

将 \(y=r_ix_i+g_i\) 代入 (1) 的分子：

\[
x_i+\eta y
=(1+\eta r_i)x_i+\eta g_i
=s_i x_i+\eta g_i.
\]

归一化后：

\[
x_i^+
=\frac{s_i x_i+\eta g_i}{\sqrt{s_i^2+\eta^2\|g_i\|^2}}
=\frac{x_i+u_i\hat g_i}{\sqrt{1+u_i^2}}
=\cos\theta_i\,x_i+\sin\theta_i\,\hat g_i,
\tag{9}
\]

其中 \(\hat g_i=g_i/\|g_i\|\)（若 \(g_i=0\)，则 \(x_i^+=x_i\)，以下不等式仍然成立）。

于是

\[
v_i:=x_i^+-x_i
=(\cos\theta_i-1)x_i+\sin\theta_i\,\hat g_i.
\tag{10}
\]

### 第三步：下界 \(y^\top\delta\)

由 (10)，

\[
y^\top v_i
=(\cos\theta_i-1)\,r_i+\sin\theta_i\,\|g_i\|.
\tag{11}
\]

对 \(\theta\in[0,\pi/4]\)：

\[
\cos\theta-1\ge -\frac{\theta^2}{2},
\qquad
\sin\theta\ge \frac56\theta.
\]

因此

\[
(\cos\theta_i-1)r_i
\ge -\frac{\theta_i^2}{2}|r_i|
\ge -\frac{\theta_i^2}{2}\|F_V\|.
\]

又

\[
\theta_i^2\le u_i^2
=\frac{\eta^2\|g_i\|^2}{s_i^2}
\le 4\eta^2\|g_i\|^2,
\]

因为 \(s_i\ge1/2\)。故

\[
(\cos\theta_i-1)r_i
\ge -2\eta^2\|F_V\|\,\|g_i\|^2.
\tag{12}
\]

另一方面，

\[
\sin\theta_i\,\|g_i\|
\ge \frac56\theta_i\|g_i\|
\ge \frac56\cdot\frac{u_i}{2}\|g_i\|
=\frac{5\eta}{12s_i}\|g_i\|^2,
\]

其中用了 \(\theta_i=\arctan u_i\ge u_i/2\)（对 \(0\le u_i\le1\)）。
又因 \(s_i=1+\eta r_i\le 1+\eta\|F_V\|\le 3/2\)，得 \(1/s_i\ge 2/3\)，所以

\[
\sin\theta_i\,\|g_i\|
\ge \frac{5\eta}{12}\cdot\frac23\|g_i\|^2
=\frac{5\eta}{18}\|g_i\|^2.
\tag{13}
\]

合并 (11)–(13)：

\[
y^\top v_i
\ge \left(\frac{5\eta}{18}-2\eta^2\|F_V\|\right)\|g_i\|^2.
\tag{14}
\]

对 \(i\) 平均：

\[
y^\top\delta
=\frac1n\sum_i y^\top v_i
\ge \frac{\eta}{n}\left(\frac{5}{18}-2\eta\|F_V\|\right)D(x).
\tag{15}
\]

### 第四步：上界 \(\delta^\top F_V\delta\)

由 (10)：

\[
\|v_i\|^2
=(\cos\theta_i-1)^2+\sin^2\theta_i
=2(1-\cos\theta_i)
\le \theta_i^2
\le u_i^2
\le 4\eta^2\|g_i\|^2.
\tag{16}
\]

由 Cauchy–Schwarz：

\[
\|\delta\|^2
=\left\|\frac1n\sum_i v_i\right\|^2
\le \frac1n\sum_i\|v_i\|^2
\le \frac{4\eta^2}{n}\sum_i\|g_i\|^2
=\frac{4\eta^2}{n}D(x).
\tag{17}
\]

因此

\[
\delta^\top F_V\delta
\le \|F_V\|\,\|\delta\|^2
\le \frac{4\eta^2\|F_V\|}{n}D(x).
\tag{18}
\]

于是

\[
-\frac12\delta^\top F_V\delta
\le \frac{2\eta^2\|F_V\|}{n}D(x).
\tag{19}
\]

### 第五步：合并得到 Lyapunov 下降

由 (8)、(15)、(19)：

\[
\begin{aligned}
W(x^+)-W(x)
&=-y^\top\delta-\frac12\delta^\top F_V\delta\\
&\le
-\frac{\eta}{n}\left(\frac{5}{18}-2\eta\|F_V\|\right)D(x)
+\frac{2\eta^2\|F_V\|}{n}D(x)\\
&=
-\frac{\eta}{n}\left(\frac{5}{18}-4\eta\|F_V\|\right)D(x).
\end{aligned}
\tag{20}
\]

当 \(\eta\le 5/(72\|F_V\|)\) 时，

\[
\frac{5}{18}-4\eta\|F_V\|\ge
\frac{5}{18}-\frac{20}{72}
=\frac{5}{18}-\frac{5}{18}=0.
\]

故

\[
W(x^+)-W(x)\le -\frac{\eta}{n}\left(\frac{5}{18}-4\eta\|F_V\|\right)D(x)\le0.
\tag{21}
\]

并且若 \(D(x)>0\)，则严格小于 0。

### 第六步：收敛到平衡点（离散 LaSalle 型论证）

1. \(W\) 在紧流形 \((S^{d-1})^n\) 上有下界，故 \(W(x(k))\) 收敛；
2. 由 (21) 求和：
   \[
   \frac{\eta}{n}\left(\frac{5}{18}-4\eta\|F_V\|\right)
   \sum_{k=0}^{\infty}D(x(k))
   \le W(x(0))-\inf W<\infty,
   \]
   故 \(D(x(k))\to0\)；
3. 由于 \(D(x)=Σ_i\|(I-x_ix_i^\top)y\|²\)，\(D(x(k))\to0\) 表明轨道的任意
   极限点 \(x^*\) 满足
   \[
   (I-x_i^*x_i^{*\top})y^*=0,\quad i=1,\dots,n,
   \]
   其中 \(y^*=F_V m^*\)。这正是平衡点条件：\(y^*\) 与每个 \(x_i^*\) 共线
   （当 \(y^*\ne0\) 时给出 consensus 或 bipartite consensus）或 \(y^*=0\)
   （polygonal equilibria）。

结合稳定性分析（只有 \(v_1\) 共识局部稳定，其余平衡点不稳定），即得到
对几乎所有权值初始条件收敛到 \(v_1\) 的结论。

**证毕。**

---

## 4. 与 2605.25619 Lemma 7 的对比

| 项目 | 2605.25619 Lemma 7 | 本文档 |
|---|---|---|
| 步长条件 | \(\eta\le 1/(2\|F_V\|)\) | \(\eta\le 5/(72\|F_V\|)\) |
| \(O(\eta^3)\) 余项 | 未严格处理 | 严格消除（用球面几何不等式与精确二次展开） |
| 下降速率常数 | \(1-2\eta\|F_V\|\) | \(5/18-4\eta\|F_V\|\) |
| 结论 | 非增 + 收敛到平衡点 | 相同（严格版） |

**说明**：我们的步长界更保守（约为其 \(1/14\)），但完全严格。该常数可通过更精细的
不等式（例如用 \(\sin\theta\ge \theta-\theta^3/6\) 并优化 \(u_i\) 上界）改善；对
TAC 短文来说，存在显式严格界比追求最优常数更重要。

---

## 5. 后续可优化方向

1. **改善常数**：在 \(\eta\le 5/(72\|F_V\|)\) 下，实际 \(u_i\le 5/36\)，可以
   用 \(\arctan u\ge u/(1+u^2/3)\) 和 \(\sin\theta\ge \theta-\theta^3/6\) 得到
   更大的可行步长（可能接近 \(1/(2\|F_V\|)\)）。
2. **精确单调性**：数值实验表明在 \(\eta\le1/(2\|F_V\|)\) 甚至更大范围内 \(W\)
   仍然单调；可尝试证明精确不等式
   \[
   W(x^+)-W(x)\le -\frac{\eta}{n}(1-2\eta\|F_V\|)D(x).
   \]
   若证出，则完全恢复 2605.25619 的常数。
3. **推广到自注意力（\(A_{ij}\) 非常数）**：自注意力模型没有已知的全局 Lyapunov
   函数；局部稳定性用线性化（定理 4/4R）。


---

# 文件：MASTER_PLAN.md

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


---

# 文件：THEORY_GAPS.md

# 理论推理缺口清单（按优先级排序）

> 本文件只关注 **理论推理** 还缺什么。实验与写作缺口见 `MASTER_PLAN.md`。

---

## 缺口 1（最高优先级，已补初稿）：区分“投影 Euler”与“归一化残差”两种离散模型

**问题**：定理 4 用的是
\[
x_i^+=\Pi_S(x_i+\eta(I-x_ix_i^\top)V\sum A_{ij}x_j),
\]
这是 Altafini 连续时间 ODE 的投影 Euler 离散化。但真实 Transformer 层是
**残差 + Norm**：
\[
x_i^+=\Pi_S(x_i+\eta V\sum A_{ij}x_j).
\]
两者一阶极限相同，但有限 \(\eta\) 的稳定性阈值差很多。

**要补的定理**：归一化残差自注意力共识稳定性（定理 4R）。

**关键公式**：
\[
u_i^+=\frac{u_i+\eta V\bar u}{1+\eta\lambda_k},
\]
\[
\sigma(L)=\left\{\frac{1}{1+\eta\lambda_k}\right\}
\cup
\left\{\frac{1+\eta\lambda_h}{1+\eta\lambda_k}:h\ne k\right\},
\]
\[
\eta_{\rm res}^*=
\begin{cases}
\infty, & \lambda_d\ge-\lambda_1,\\
\frac{2}{-\lambda_1-\lambda_d}, & \lambda_d<-\lambda_1.
\end{cases}
\]

**为什么重要**：实际 looped transformer 的 \(\eta\) 对应残差系数 1，投影版阈值
\(\eta^*=2/\lambda_1\) 对真实模型太苛刻，会得出错误结论。必须两个模型都写。

**状态**：已写初稿 `research/theorem4_unprojected.md`，数值验证通过
（`theorem4_unprojected` 谱公式与有限差分雅可比一致）。

---

## 缺口 2（已解决）：离散时间多智能体 Oja 的 Lyapunov 函数（全局收敛）

**状态**：已严格证明，见 `research/discrete_oja_lyapunov_rigorous.md`。

**结论**：对归一化残差离散 Oja 系统
\(x_i^+=\Pi_S(x_i+\eta F_V m)\)，取
\(W(x)=-\frac{1}{2n^2}(\sum_j x_j)^\top F_V(\sum_j x_j)\)。
当
\[\eta\le \frac{5}{72\|F_V\|}\]
时，
\[
W(x^+)-W(x)\le -\frac{\eta}{n}\left(\frac{5}{18}-4\eta\|F_V\|\right)D(x)\le0,
\]
其中 \(D(x)=\sum_i\|(I-x_ix_i^\top)F_V m\|^2\)。
由离散 LaSalle 型论证，所有轨道收敛到平衡点集（consensus / bipartite / polygonal）。

**与 2605.25619 Lemma 7 的关系**：该文给出条件 \(\eta\le 1/(2\|F_V\|)\) 但
证明依赖二阶截断；我们给出更保守但严格的常数 \(5/(72\|F_V\|)\)，并完全消除
\(O(\eta^3)\) 余项。

---

## 缺口 3（高优先级）：循环固定点（cyclic fixed point）的稳定性

**问题**：论文 3 的 Prop 4.1 说 \(S^k(X')=X'\) 则循环置换也有固定点。
但我们的定理 3 只处理整块 \(R\) 的固定点。Looped Transformer 的典型行为是
**层间循环轨迹**，每层各自收敛到不同点。

**要补的定理**：设 \(R=B_k\circ\cdots\circ B_1\)，存在 \(X_1,\dots,X_k\) 使
\[
X_{i+1}=B_i(X_i),\quad X_1=B_k(X_k).
\]
则整块固定点 \(X_1\) 的切向线性化是
\[
J_R=J_k J_{k-1}\cdots J_1,
\qquad
J_i=\left.\frac{\partial B_i}{\partial z}\right|_{X_i}.
\]
若 \(\rho(J_R)<1\)，则该循环轨迹局部指数稳定。

**关键公式**：
\[
\delta_{i+1}=J_i\delta_i,\qquad
\delta_1^+=J_R\delta_1.
\]

**为什么重要**：把定理 3 推广到论文 3 的循环固定点，直接解释“每层一个 fixed point、
整块走循环”的经验观察。

**难度**：低（链式法则 + 线性化定理）。应写成一个 proposition。

---

## 缺口 4（中优先级）：定理 1 的可验证收缩条件（Transformer 层的 Lipschitz 界）

**问题**：定理 1 假设 \(R\) 是 \(\rho\)-压缩，但没有给出实际 Transformer 层满足
\(\rho<1\) 的条件。需要一组可计算的充分条件。

**要补的引理/命题**：
1. 行 softmax 的 Lipschitz 界（已有 \(L_{\rm sm}=1/2\)）；
2. 注意力层 \(\mathrm{Attn}(X)=\mathrm{softmax}(XW_QW_K^\top X^\top/\sqrt d)XW_V\)
   的 Lipschitz 界，用 \(\|W_QW_K^\top\|,\|W_V\|,B\) 表示；
3. MLP 层 Lipschitz 界（激活函数 Lipschitz + 权重范数）；
4. RMSNorm/LayerNorm 在有界集 \(\Omega\)（\(\|x\|\in[m,M]\)）上的 Lipschitz 界；
5. 组合给出 \(\mathrm{Lip}(R)\) 的充分条件，进而得到 \(\rho<1\) 的权重范数条件。

**关键公式（起始点）**：
\[
\|A(X)-A(Y)\|\le \frac{2B\kappa}{\sqrt d}\|X-Y\|,
\]
\[
\|X W_V-Y W_V\|\le \|W_V\|\|X-Y\|,
\]
\[
\|\mathrm{RMSNorm}(X)-\mathrm{RMSNorm}(Y)\|\le \frac{\gamma}{m}\|X-Y\|
\quad(\|X\|,\|Y\|\ge m).
\]

**为什么重要**：让定理 1 从“假设”变成“设计准则”，并给出权重谱范数约束，
直接指导架构设计。

**难度**：中。关键是处理残差 \(x+F(x)\) 的 Lipschitz 常数 \(1+L_F\) 与后续 Norm
的收缩效应之间的权衡。

---

## 缺口 5（中优先级）：bipartite consensus 的显式稳定性条件

**问题**：定理 5 目前只有框架，没有 \(J_k\) 显式表达式。

**要补的内容**：
- 对投影 Euler 和归一化残差两个模型，分别写出 bipartite consensus
  \(x_i=s_iv_k\)（\(s_i=\pm1\)）处的切向线性化；
- 注意 bipartite 处 attention 导数不为零（与 consensus 不同）；
- 给出 \(\rho(I+\eta J_k)<1\) 或显式特征值条件。

**关键起点**：
\[
A_{ij}(x^*)=\frac{\exp(s_is_j\beta c)}{\sum_\ell\exp(s_is_\ell\beta c)},
\quad
c=v_k^\top Q^\top K v_k.
\]
对 \(\beta=0\)（Oja）应能完全显式化；对 \(\beta>0\) 至少给出矩阵形式与数值判据。

**为什么重要**：解释多稳态；与 Altafini 的 bipartite 结果对应。

**难度**：中高。若 6 页写不下，可作为附录或 remark。

---

## 缺口 6（低优先级）：多头注意力的共识稳定性

**问题**：真实模型是多头。Altafini 连续时间多头只给出共识稳定性，我们离散版也应写。

**要补的 corollary**：
\[
x_i^+=\Pi_S\left(x_i+\eta\sum_{h=1}^H V_h\sum_j A_{h,ij}(x)x_j\right)
\]
在共识 \(x_i=v\) 处的线性化与 \(V_{\rm eff}=\sum_h V_h\) 的单头情形同构，
于是若 \(V_{\rm eff}\) 对称、主特征值正简单，则共识稳定。

**为什么重要**：向真实架构再进一步。

**难度**：低（只需验证 consensus 处 \(A_h=1/n\) 且导数项消失）。

---

## 缺口 7（低优先级/可作 future work）：时变 \(Q_t,K_t,V_t\)

连续时间 Altafini 也列为 future work。离散时间时变权重需要一致谱条件。
建议在 conclusion 写一句，不作为主要定理。

---

## 缺口 8（边界情形）：\(\eta=\eta^*\) 时的高阶稳定性

投影版和残差版在阈值处都有单位圆上的特征值（-1）。需要中心流形/高阶分析才能
判定是否稳定。论文中作为 remark 说明即可。

---

## 理论补全后的论文结构

- Section III：定理 1（收缩/ISS）、定理 2（注意力输出稳定）、定理 3（Lyapunov
  线性化）、定理 8（循环固定点）。
- Section IV：定理 4（投影 Euler）、定理 4R（归一化残差）、定理 5（bipartite）、
  命题 6（谱分类）、定理 9（Oja 离散 Lyapunov，若证出）。
- Section V：数值实验（合成 + 小模型）。

## 建议证明顺序

1. 先写定理 4R 的论文版证明（已有逐行草稿）。
2. 写定理 8（循环固定点，最容易）。
3. 尝试定理 9（离散 Lyapunov），成功则大幅提升论文档次；失败则降级为数值观察。
4. 推导缺口 4 的 Lipschitz 引理（使定理 1 可验证）。
5. 最后攻定理 5（bipartite），视页数决定放正文还是附录。


---

# 文件：paper_merged_theorem.tex（合并定理 LaTeX 版）

```latex
% ======================================================================
% TAC 短文片段：离散 Oja 全局收敛定理（合并版，论文版）
% 与 arXiv:2605.25619 (Li & Altafini) 的分工见文末注释。
% ======================================================================

\documentclass[11pt]{article}
\usepackage{amsmath,amssymb,amsthm}
\usepackage{bbm}
\newtheorem{theorem}{Theorem}
\newtheorem{lemma}[theorem]{Lemma}
\newtheorem{proposition}[theorem]{Proposition}
\newtheorem{remark}[theorem]{Remark}

\begin{document}

\section{Discrete-Time Multiagent Oja System}

Consider $n$ tokens $x_i\in S^{d-1}$, $i=1,\dots,n$, and the
normalized-residual discrete-time Oja iteration
\begin{equation}
  x_i(k+1)=\Pi_{S^{d-1}}\big(x_i(k)+\eta\, F_V m(k)\big),\qquad
  m(k)=\frac1n\sum_{j=1}^n x_j(k),
  \label{eq:oja}
\end{equation}
where $\Pi_{S^{d-1}}(z)=z/\|z\|$ and $\eta>0$ is the residual gain.

\begin{lemma}[Equilibria, \cite{LiAltafini2026}]
\label{lem:equilibria}
Under Assumption~\ref{ass:F}, all equilibria of \eqref{eq:oja} belong to one of
the following classes:
(i) consensus $x_i=v_k$ for all $i$; (ii) bipartite consensus $x_i=\pm v_k$;
(iii) polygonal equilibria $\{x_i\in S^{d-1}: F_V\sum_j x_j=0\}$.
\end{lemma}

\begin{lemma}[Jacobian spectrum at consensus, \cite{LiAltafini2026}]
\label{lem:spectrum}
Under Assumption~\ref{ass:F}, at a consensus equilibrium $x_i=v_k$, the
intrinsic tangent Jacobian of \eqref{eq:oja} has eigenvalues
\begin{equation}
  \frac{1+\eta\lambda_h}{|1+\eta\lambda_k|},\quad h\neq k,\qquad\text{and}\qquad
  \frac{1}{|1+\eta\lambda_k|}\quad\text{with multiplicity } nd-d-n+1.
\end{equation}
Consequently, for $0<\eta<1/(2\max\{\lambda_1,|\lambda_d|\})$:
(i) $x_i=v_1$ is locally exponentially stable for all $\eta>0$ if
$\lambda_d\ge-\lambda_1$, and for
$\eta<2/|\lambda_1+\lambda_d|$ if $-\lambda_d>\lambda_1$;
(ii) every consensus $x_i=v_k$, $k\ge2$, is unstable;
(iii) all bipartite consensus equilibria and all polygonal equilibria are
unstable.
\end{lemma}

\begin{theorem}[Global convergence of the discrete Oja iteration]
\label{thm:global}
Let Assumption~\ref{ass:F} hold and let
\begin{equation}
  0<\eta<\eta_{\max}:=
  \frac{5}{72\,\|F_V\|}.
  \label{eq:etamax}
\end{equation}
Then:
\begin{enumerate}
\item[(i)] the function
\begin{equation}
  W(x)=-\frac{1}{2n^2}\Big(\sum_{j=1}^n x_j\Big)^{\!\top}
  F_V\Big(\sum_{j=1}^n x_j\Big)
\end{equation}
is nonincreasing along \eqref{eq:oja}, and every trajectory converges to the
set of equilibria of Lemma~\ref{lem:equilibria};
\item[(ii)] the principal consensus $x_i=v_1$ (and its antipodal $x_i=-v_1$)
is locally exponentially stable, while all other equilibria are unstable;
\item[(iii)] consequently, for almost every initial condition
$(x_1(0),\dots,x_n(0))\in(S^{d-1})^n$, all tokens converge to $v_1$ or to
$-v_1$.
\end{enumerate}
\end{theorem}

\begin{proof}
We prove the three statements separately.

\paragraph{(i) Lyapunov monotonicity and convergence to the equilibrium set.}
Let $m^+=m+\delta$ and $y=F_V m$. Since
$Q(m)=m^\top F_V m$ is quadratic,
\begin{equation}
  Q(m^+)-Q(m)=2y^\top\delta+\delta^\top F_V\delta.
  \label{eq:quadratic}
\end{equation}
Thus, with $W=-\frac12 Q$,
\begin{equation}
  W(x^+)-W(x)=-y^\top\delta-\frac12\delta^\top F_V\delta.
  \label{eq:DeltaW}
\end{equation}

For each $i$, set
\begin{equation}
  r_i=x_i^\top y,\qquad
  g_i=(I-x_ix_i^\top)y=y-r_ix_i,\qquad
  D(x)=\sum_{i=1}^n\|g_i\|^2.
  \label{eq:defs}
\end{equation}
Because $\|m\|\le1$, we have $\|y\|\le\|F_V\|$, $|r_i|\le\|F_V\|$, and
$\|g_i\|\le\|F_V\|$. Since $\eta<\frac{5}{72\|F_V\|}<\frac{1}{2\|F_V\|}$,
the scalar
$s_i:=1+\eta r_i$
satisfies
\begin{equation}
  s_i\ge 1-\eta\|F_V\|>\frac12>0.
\end{equation}
Define $u_i=\eta\|g_i\|/s_i$ and $\theta_i=\arctan u_i$. Then
$u_i\le 2\eta\|F_V\|<1$ and $\theta_i\le\pi/4$. Moreover, substituting
$y=r_ix_i+g_i$ into \eqref{eq:oja} gives
\begin{equation}
  x_i^+=\cos\theta_i\,x_i+\sin\theta_i\,\hat g_i,
  \qquad \hat g_i=g_i/\|g_i\|.
  \label{eq:geodesic}
\end{equation}
Consequently,
\begin{equation}
  v_i:=x_i^+-x_i
  =(\cos\theta_i-1)x_i+\sin\theta_i\,\hat g_i.
  \label{eq:vi}
\end{equation}

\emph{Lower bound on $y^\top\delta$.}
From \eqref{eq:vi},
\begin{equation}
  y^\top v_i=(\cos\theta_i-1)r_i+\sin\theta_i\,\|g_i\|.
  \label{eq:yvi}
\end{equation}
For $\theta\in[0,\pi/4]$,
\[
  \cos\theta-1\ge-\frac{\theta^2}{2},\qquad
  \sin\theta\ge\frac56\theta.
\]
Hence
\[
  (\cos\theta_i-1)r_i
  \ge-\frac{\theta_i^2}{2}|r_i|
  \ge-\frac{\theta_i^2}{2}\|F_V\|.
\]
Since $s_i\ge1/2$,
\[
  \theta_i^2\le u_i^2=\frac{\eta^2\|g_i\|^2}{s_i^2}\le4\eta^2\|g_i\|^2,
\]
and therefore
\begin{equation}
  (\cos\theta_i-1)r_i
  \ge -2\eta^2\|F_V\|\,\|g_i\|^2.
  \label{eq:cosbound}
\end{equation}
On the other hand, using $\arctan u\ge u/2$ for $0\le u\le1$ and
$s_i\le1+\eta\|F_V\|\le3/2$,
\[
  \sin\theta_i\,\|g_i\|
  \ge\frac56\theta_i\|g_i\|
  \ge\frac{5\eta}{12s_i}\|g_i\|^2
  \ge\frac{5\eta}{18}\|g_i\|^2.
  \label{eq:sinbound}
\]
Combining \eqref{eq:yvi}--\eqref{eq:sinbound},
\[
  y^\top v_i\ge
  \Big(\frac{5\eta}{18}-2\eta^2\|F_V\|\Big)\|g_i\|^2.
\]
Averaging over $i$ yields
\begin{equation}
  y^\top\delta
  =\frac1n\sum_i y^\top v_i
  \ge \frac{\eta}{n}\Big(\frac{5}{18}-2\eta\|F_V\|\Big)D(x).
  \label{eq:lower}
\end{equation}

\emph{Upper bound on $\delta^\top F_V\delta$.}
From \eqref{eq:vi},
\[
  \|v_i\|^2=2(1-\cos\theta_i)\le\theta_i^2\le u_i^2\le4\eta^2\|g_i\|^2.
\]
By Cauchy--Schwarz,
\[
  \|\delta\|^2
  =\Big\|\frac1n\sum_i v_i\Big\|^2
  \le\frac1n\sum_i\|v_i\|^2
  \le\frac{4\eta^2}{n}D(x).
\]
Therefore
\begin{equation}
  \delta^\top F_V\delta
  \le\|F_V\|\,\|\delta\|^2
  \le\frac{4\eta^2\|F_V\|}{n}D(x).
  \label{eq:upper}
\end{equation}

Inserting \eqref{eq:lower} and \eqref{eq:upper} into \eqref{eq:DeltaW},
\begin{align}
  W(x^+)-W(x)
  &\le-\frac{\eta}{n}\Big(\frac{5}{18}-2\eta\|F_V\|\Big)D(x)
  +\frac{2\eta^2\|F_V\|}{n}D(x)\notag\\
  &=-\frac{\eta}{n}\Big(\frac{5}{18}-4\eta\|F_V\|\Big)D(x).
  \label{eq:descent}
\end{align}
Under $\eta<\frac{5}{72\|F_V\|}$, the bracket is strictly positive; hence
$W(x^+)\le W(x)$, with strict decrease unless $D(x)=0$.

Since $(S^{d-1})^n$ is compact, $W$ is bounded below and $W(x(k))$ converges.
Summing \eqref{eq:descent} over $k$ yields
\[
  \sum_{k=0}^{\infty}D(x(k))<\infty,
\]
hence $D(x(k))\to0$. For any limit point $x^*$ of the trajectory, continuity
gives $D(x^*)=0$, i.e.,
\[
  (I-x_i^*x_i^{*\top})F_V m^*=0,\quad i=1,\dots,n.
\]
Thus $F_V m^*$ is collinear with each $x_i^*$ (or zero), and Lemma
\ref{lem:equilibria} implies that $x^*$ is an equilibrium.

\paragraph{(ii) Local stability of equilibria.}
Condition \eqref{eq:etamax} implies $\eta<1/(2\max\{\lambda_1,|\lambda_d|\})$
and, when $-\lambda_d>\lambda_1$,
$\eta<2/|\lambda_1+\lambda_d|$; indeed the latter follows from
$5/(72\|F_V\|)<2/|\lambda_1+\lambda_d|$ whenever $-\lambda_d>\lambda_1$.
Hence, by Lemma~\ref{lem:spectrum}, the only locally exponentially stable
equilibrium is the principal consensus $x_i=v_1$ (up to the antipodal sign);
all other consensus points, all bipartite consensus points, and all polygonal
equilibria are unstable.

\paragraph{(iii) Almost global convergence.}
Part (i) guarantees that every trajectory approaches the set of equilibria.
Part (ii) shows that exactly two of these equilibria ($\pm v_1$) are locally
exponentially stable, while all others are unstable with stable manifolds of
codimension at least one, hence of measure zero in $(S^{d-1})^n$. Therefore
for Lebesgue-almost every initial condition the trajectory converges to
$v_1$ or to $-v_1$.
\end{proof}

\begin{remark}[Relation to \cite{LiAltafini2026}]
\label{rem:relation}
The discrete Oja model \eqref{eq:oja}, its equilibrium classification, and
its local stability analysis are developed in our companion paper
\cite{LiAltafini2026}. The new ingredients of the present paper are:
(i) the looped-transformer recurrence
$z_{k+1}=R(z_k,e)$ and its contraction/ISS analysis;
(ii) the cyclic-fixed-point stability criterion;
(iii) the attention-pattern output-stability bound; and
(iv) the rigorous Lyapunov proof above, which removes the second-order
truncation used in \cite{LiAltafini2026} and gives the explicit (conservative
but fully strict) step-size bound $\eta<\frac{5}{72\|F_V\|}$.
\end{remark}

\end{document}

```
