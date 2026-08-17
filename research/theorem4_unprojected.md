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
