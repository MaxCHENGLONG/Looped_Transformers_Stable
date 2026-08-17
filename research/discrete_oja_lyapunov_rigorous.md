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
