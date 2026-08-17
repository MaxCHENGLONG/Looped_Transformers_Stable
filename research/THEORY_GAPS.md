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
