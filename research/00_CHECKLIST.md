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
