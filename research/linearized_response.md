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
