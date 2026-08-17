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
