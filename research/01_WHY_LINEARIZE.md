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
