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
