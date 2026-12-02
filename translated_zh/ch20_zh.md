# 第 20 章：浓差过电位

## 20.1 定义

在第 1.5 节中，浓差过电位被定义为：紧邻电极表面、恰在分散双电层之外的参比电极，与溶液本体中的另一参比电极之间的电位差，减去在电流分布不变、但电极表面与本体溶液之间没有浓度变化时这两个参比电极之间本应具有的电位差。这些参比电极应当采用与工作电极上所考虑的相同的电极反应。

这一理想化的定义基于这样的概念：电极附近存在发生浓度变化的扩散层，而本体溶液的组成均匀。测量中要减去欧姆电位，因此所得的浓差过电位与参比电极在本体溶液中的确切位置无关。所减去的欧姆电位并不是实际的欧姆电位降，而是在组成均匀（电流分布相同）的溶液中将会出现的欧姆电位降。这样做的好处是，该欧姆电位降可以通过求解拉普拉斯方程算出，正如第 18 章那样，而不必显式考虑电极附近的浓度变化，因为这种变化会破坏拉普拉斯方程在该区域的有效性。我们将在下一章看到这一方法如何发挥作用，届时所要处理的是低于极限电流、但已达到极限电流相当大比例的电流分布。

在第 1.5 节中，我们还考虑了溶液中电位变化的另一种可能分解，其中欧姆部分是指电流密度在各处都变为零时会立即消失的那一部分。这种分解有一个实际缺点：在大多数几何构型中，即使电极附近没有浓度变化，切断通往电极的外电流也并不自动保证局部电流密度处处为零[1]。它在理论上也有缺点：这样计算欧姆电位降时，会直接包含组成变化的部分影响。

根据第 2 章的推导，可移动参比电极（相对于固定参比电极）的电位 $V_{r}$ 随位置的变化为

$$
\nabla V_{r} = -\sum_{i} \frac{s_{i}}{n F} \nabla\mu_{i}, \tag{20.1}
$$

其中参比电极的电极反应由方程 2.6 给出。选取某一离子物种 $n$，即可将上式写成

$$
\nabla V_{r} = \frac{1}{z_{n}F} \nabla\mu_{n} - \sum_{i} \frac{s_{i}}{n F} (\nabla\mu_{i} - \frac{z_{i}}{z_{n}} \nabla\mu_{n}), \tag{20.2}
$$

由于

$$
\sum_{i}z_{i}s_{i} = -n. \tag{20.3}
$$

代入方程 2.68 可得

$$
\nabla V_{r} = - \frac{\mathbf{i}}{\kappa} - \sum_{i} \frac{s_{i}}{n F} (\nabla\mu_{i} - \frac{z_{i}}{z_{n}} \nabla\mu_{n}) - \sum_{j} \frac{t_{j}^{0}}{z_{j}F} (\nabla\mu_{j} - \frac{z_{j}}{z_{n}} \nabla\mu_{n}). \tag{20.4}
$$

右侧前两项分别是欧姆电位降和与特定电极反应有关的项。后两项以离子的中性组合的电化学势梯度表示，在没有浓度变化时为零，此时 $\kappa$ 为常数。

下面利用方程 11.69 将浓度引入方程 20.4，于是得到

$$
\nabla V_{r} = - \frac{\mathbf{i}}{\kappa} - \frac{R T}{n F} \sum_{i}s_{i}\nabla \ln c_{i}f_{i,n} - \frac{R T}{F} \sum_{j} \frac{t_{j}^{0}}{z_{j}} \nabla \ln c_{j}f_{j,n}, \tag{20.5}
$$

其中 $f_{i,n}$ 是物种 $i$ 相对于离子物种 $n$ 的摩尔活度系数（见方程 11.71）。最后一项代表扩散电位（见方程 11.11）。

如果减去没有浓度变化时本应存在的欧姆电位降，并对整个扩散层积分，即得到如上定义的浓差过电位

$$
\eta_{c} = \int_{0}^{\infty}i_{y}( \frac{1}{\kappa} - \frac{1}{\kappa_{\infty}} )d y + \frac{R T}{n F} \sum_{i}s_{i}\ln \frac{(c_{i}f_{i,n})_{\infty}}{(c_{i}f_{i,n})_{0}} + \frac{R T}{F} \int_{0}^{\infty}\sum_{j} \frac{t_{j}^{0}}{z_{j}} \frac{\partial \ln c_{j}f_{j,n}}{\partial y} \tag{20.6}
$$

其中 $\infty$ 表示本体溶液，0 表示电极表面（在分散双电层之外）。电流密度 $i_{y}$ 在扩散层中近似为常数，可取其等于电极处的值 $i_{n}$。对于稀溶液，可以忽略活度系数，并令迁移数由方程 11.9 给出，于是得到

$$
\eta_{c} = i_{n}\int_{0}^{\infty}( \frac{1}{\kappa} - \frac{1}{\kappa_{\infty}} )d y + \frac{R T}{n F} \sum_{i}s_{i}\ln \frac{c_{i\infty}}{c_{i0}} + F\int_{0}^{\infty}\sum_{j} \frac{z_{j}D_{j}}{\kappa} \frac{\partial c_{j}}{\partial y} d y, \tag{20.7}
$$

其中使用了 Nernst-Einstein 关系 11.41。方程 20.7 可与参考文献 [2] 中的方程 30 进行比较。

在方程 20.6 和 20.7 的积分中减去 $i_{y}/\kappa_{\infty}$，相当于减去没有浓度变化时本应存在的欧姆贡献。因此，浓差过电位等于浓差电池的电位差，加上扩散层内电导率变化所引起的欧姆贡献，后者在逻辑上可以归因于电极附近的浓度变化。

## 20.2 二元电解质

涉及单一电解质溶液的浓差电池的电位已在第 2.6 节中讨论。根据方程 2.85，这种情况下的浓差过电位可以表示为

$$
\eta_{c} = i_{n}\int_{0}^{\infty}( \frac{1}{\kappa} - \frac{1}{\kappa_{\infty}} )d y - \frac{\nu R T}{F} \int_{0}^{\infty}( \frac{t_{-}^{0}}{z_{+}\nu_{+}} - \frac{s_{-}}{n\nu_{-}} + \frac{s_{0}c}{nc_{0}} ) \frac{\partial \ln cf_{+-}}{\partial y} d y. \tag{20.8}
$$

对于稀溶液，这可以简化为

$$
\begin{aligned}
\eta_{c} &= \frac{i_{n}}{z_{+}\nu_{+}F^{2}(z_{+}u_{+} - z_{-}u_{-})} \int_{0}^{\infty}( \frac{1}{c} - \frac{1}{c_{\infty}} ) d y \\
&\quad + \frac{z_{+} - z_{-}}{z_{+}} \frac{R T}{F} ( \frac{t_{-}^{0}}{z_{-}} + \frac{s_{-}}{n} )\ln \frac{c_{\infty}}{c_{0}} .
\end{aligned} \tag{20.9}
$$

（在方程 20.8 中，$c_{0}$ 是溶剂浓度；在方程 20.9 中，它是电极处 $c$ 的值。）

人们很自然会想进一步简化浓差过电位的这一表达式。为计算方程 20.9 中的积分，可将浓度分布近似为（比较图 17.1）

$$
\begin{aligned}
c &= c_{0} + (c_{\infty} - c_{0}) \frac{y}{\delta} for y < \delta \\
&= c_{\infty} for y > \delta,
\end{aligned} \tag{20.10}
$$

其中 $\delta$ 由下式给出

$$
\frac{\partial c}{\partial y} = \frac{c_{\infty} - c_{0}}{\delta} \quad\text{at}\quad y = 0. \tag{20.11}
$$

那么

$$
\int_{0}^{\infty}( \frac{1}{c} - \frac{1}{c_{\infty}} )d y = \frac{\delta}{c_{\infty} - c_{0}} \ln \frac{c_{\infty}}{c_{0}} - \frac{\delta}{c_{\infty}} = \frac{\ln (c_{\infty}/c_{0}) - (c_{\infty} - c_{0})/c_{\infty}}{\partial c/\partial y_{y=0}} . \tag{20.12}
$$

现在

$$
\frac{i_{n}}{F} ( \frac{s_{-}}{n} + \frac{t_{-}^{0}}{z_{-}} ) = \nu_{-}D \frac{\partial c}{\partial y} |_{y=0}. \tag{20.13}
$$

因此，利用 Nernst-Einstein 关系 11.41，浓差过电位变为

$$
\begin{aligned}
\eta_{c} &= \frac{R T}{z_{+}z_{-}F} \frac{z_{+} - z_{-}}{1 + (z_{-}s_{-}/nt_{-}^{0})} \\
&\quad \times{[1 + \frac{z_{-}s_{-}}{n} (2 + \frac{z_{-}s_{-}}{nt_{-}^{0}} )]\ln \frac{c_{\infty}}{c_{0}} - t_{+}^{0}(1 - \frac{c_{0}}{c_{\infty}} )}
\end{aligned} \tag{20.14}
$$

而对于金属沉积反应（$s_{-} = 0$），该式简化为

$$
\eta_{c} = \frac{(z_{+} - z_{-})R T}{z_{+}z_{-}F} [\ln \frac{c_{\infty}}{c_{0}} - t_{+}^{0}(1 - \frac{c_{0}}{c_{\infty}} )]. \tag{20.15}
$$

这是习题 1.1 的基础。

## 20.3 支持电解质

对于支持电解质过量的溶液，应当可以忽略扩散层中电导率的变化。于是，浓差过电位的方程 20.7 变为

$$
\eta_{c} = \frac{R T}{n F} \sum_{i}s_{i}\ln \frac{c_{i\infty}}{c_{i0}} + \frac{F}{\kappa_{\infty}} \sum_{j}z_{j}D_{j}(c_{j\infty} - c_{j0}). \tag{20.16}
$$

此外，最后一项也仅为反应物浓度与支持电解质浓度之比的量级，因此可以忽略，于是得到

$$
\eta_{c} = \frac{R T}{n F} \sum_{i}s_{i}\ln \frac{c_{i\infty}}{c_{i0}} . \tag{20.17}
$$

## 20.4 计算值

浓差过电位最显著的特征是：当某一反应物在电极处的浓度变为零时，浓差过电位趋于无穷大，这对应于极限电流。浓差过电位还可用于计算完整电池的电流-电位关系，如图 1.12 和图 1.13 所示。（图中可见，在极限电流下表面过电位也趋于无穷大，因为交换电流密度趋于零。）对于许多电池几何构型，计算更为困难。第 21 章将讨论这一问题。

浓差过电位的性质可以通过若干实例来说明。图 1.11 是针对旋转圆盘电极[3]、利用方程 20.6 或 20.8（即不采用稀溶液近似）计算得到的。 $i$ 和 $\eta_{c}$ 的值取盘中心处的值，以应对电流分布不均匀的情形。

表 20.1 和表 20.2 给出了按方程 20.7 计算的旋转圆盘电极的 $\eta_{c}$ 值。浓度分布是用附录 C 中计算电迁移对极限电流影响的计算机程序算出的，但电极处的反应物浓度取非零值。因此，其中已经引入了稀溶液近似：忽略活度系数的变化，电导率和迁移数采用方程 11.7 和 11.9，并采用 Nernst-Einstein 关系 11.41。

表 20.1 针对铜沉积，将计算结果与方程 20.15 和 20.17 作了比较，从而检验了推导这些方程时所用附加近似所引入的误差。表中体现了扩散电位的存在。例如， $c_{R0}/c_{R\infty} = 0.7$ 和 $r = 0.25$ 时的值为 - $6.69\,\text{mV}$，其绝对值大于 $r = 0$ 和 $r = 1$ 时的相应值。表 20.2 针对铁氰酸根离子的还原，方程 20.17 在整个表列范围内都适用，且在 $r = 1$ 时精确成立。

Table 20.1 Values of concentration overpotential $\etac$ (in mV) for copper deposition on a rotating disk from solutions of copper sulfate and sulfuric acid, with complete dissociation of bisulfate ions

| $c_{R0}/c_{R\infty}$ \ $r^{a}$ | 0.1 | 0.25 | 0.5 | 0.7 | 0.9 | 0.95 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $0^{b}$ | -49.84 | -27.85 | -12.63 | -6.06 | -1.67 | -0.800 |
| 0 | -50.52 | -28.27 | -12.79 | -6.10 | -1.67 | -0.798 |
| 0.25 | -37.35 | -23.94 | -12.65 | -6.69 | -2.01 | -0.984 |
| 0.5 | -34.23 | -21.62 | -11.38 | -6.04 | -1.83 | -0.897 |
| 0.7 | -32.18 | -19.96 | -10.33 | -5.43 | -1.63 | -0.799 |
| 0.9 | -30.39 | -18.48 | -9.35 | -4.85 | -1.44 | -0.704 |
| 0.99 | -29.66 | -17.87 | -8.95 | -4.61 | -1.36 | -0.663 |
| $1^{c}$ | -29.58 | -17.81 | -8.90 | -4.58 | -1.35 | -0.659 |

$^{a}$ $a_{r} = c_{H^{+}}^{\infty}/2c_{SO_{4}^{2-}}^{\infty}$ 。$^{b}$ 方程 20.15。$^{c}$ 方程 20.17。

Table 20.2 Values of concentration overpotential $\etac$ (in mV) for reduction of ferricyanide ions on a rotating disk from solutions equimolar in potassium ferricyanide and potassium ferrocyanide and with various amounts of added potassium hydroxide

| $c_{R0}/c_{R\infty}$ \ $r^{a}$ | 0.1 | 0.25 | 0.5 | 0.7 | 0.9 | 0.95 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 0 | -74.22 | -48.67 | -27.15 | -15.14 | -4.84 | -2.41 |
| 0.25 | -74.85 | -49.22 | -27.57 | -15.42 | -4.95 | -2.46 |
| 0.5 | -75.47 | -49.79 | -28.02 | -15.73 | -5.08 | -2.53 |
| 0.7 | -76.04 | -50.32 | -28.44 | -16.03 | -5.20 | -2.59 |
| 0.9 | -76.78 | -51.01 | -29.00 | -16.44 | -5.36 | -2.68 |
| 0.99 | -77.21 | -51.41 | -29.34 | -16.68 | -5.46 | -2.73 |
| 1 | -77.27 | -51.47 | -29.38 | -16.71 | -5.47 | -2.74 |

$^{a}$ $a_{r} = c_{OH^{-}}^{\infty}/c_{K^{+}}^{\infty}$ 。

## 习题

20.1 对于硫酸溶液（设其解离为氢离子和硫酸根离子）中的电极反应 Pb(s) $+ SO_{4}^{2-} \rightleftharpoons PbSO_{4}(s) + 2e^{-}$，证明浓差过电位可近似为

$$
\eta_{c} = -\frac{(z_{+} - z_{-})R T}{z_{+}z_{-}F}[\ln \frac{c_{\infty}}{c_{0}} - t_{-}^{0}(1 - \frac{c_{0}}{c_{\infty}})].
$$

20.2 对于硫酸溶液（设其解离为氢离子和硫酸根离子）中的电极反应 $PbO_{2}(s) + SO_{4}^{2-} + 4H^{+} + 2e^{-} \rightleftharpoons PbSO_{4}(s) + 2H_{2}O$，证明浓差过电位可近似为

$$
\eta_{c} = \frac{(z_{+} - z_{-})R T}{z_{+}z_{-}F}[\frac{1 + 3t_{-}^{0}}{1 + t_{-}^{0}}\ln \frac{c_{\infty}}{c_{0}} - \frac{t_{+}^{0}t_{-}^{0}}{1 + t_{-}^{0}}(1 - \frac{c_{0}}{c_{\infty}})].
$$

20.3 对于阳极，方程 20.15 可以给出 $\eta_{c}$ 的负值。解释这种情况是如何产生的，并讨论在阳极具有负过电位是否违反了任何基本物理定律。

20.4 以过量支持电解质中的 Fe(II)/Fe(III) 氧化还原反应 $Fe^{2+} \rightleftharpoons Fe^{3+} + e^{-}$ 为例，证明方程 8.23 和 8.24 经重新整理可给出速率方程

$$
i = i_{0}^{\infty}\{ \frac{c_{10}}{c_{1\infty}}\exp[ \frac{(1 - \beta)n F}{R T}\eta ] - \frac{c_{20}}{c_{2\infty}}\exp[ -\frac{\beta n F}{R T}\eta ] \},
$$

其中物种 1 为亚铁离子，物种 2 为铁离子，$\eta$ 为总过电位 $\eta_{s} + \eta_{c}$，$i_{0}^{\infty}$ 为本体组成下的交换电流密度；若遵循方程 8.28 之后关于反应级数的规则，其组成依赖性为

$$
i_{0}^{\infty} = nFk_{c}^{1 - \beta}k_{a}^{\beta}c_{1\infty}^{\beta}c_{2\infty}^{1 - \beta}.
$$

## 符号说明

- $c$ 二元电解质的浓度， $mol/cm^{3}$

- $c_{i}$ 物种 $i$ 的浓度， $mol/cm^{3}$

- $D$ 二元电解质的扩散系数， $cm^{2}/s$

- $D_{i}$ 物种 $i$ 的扩散系数， $cm^{2}/s$

- $f_{i,n}$ 物种 $i$ 相对于物种 $n$ 的摩尔活度系数

- $f_{+-}$ 二元电解质的平均摩尔活度系数

- $F$ 法拉第常数，$96,487\,\text{C/mol}$

- $i$ 电流密度， $A/cm^{2}$

- $n$ 参与电极反应的电子数

- $R$ 通用气体常数， $8.3143\,\text{J/mol}$·$K$

- $s_{i}$ 电极反应中物种 $i$ 的化学计量系数

- $t_{i}^{0}$ 物种 $i$ 相对于物种 0 速度的迁移数

- $T$ 绝对温度， $K$

- $u_{i}$ 物种 $i$ 的迁移率， $cm^{2} mol/J\cdot s$

- $V_{r}$ 参比电极的电位， $V$

- $y$ 距电极的法向距离， $\text{cm}$

- $z_{i}$ 物种 $i$ 的电荷数

- $\delta$ 等效扩散层厚度， $\text{cm}$

- $\eta_{c}$ 浓差过电位， $V$

- $\kappa$ 电导率， $\text{S/cm}$

- $\mu_{i}$ 物种 $i$ 的电化学势， $\text{J/mol}$

- $\nu = \nu_{+} + \nu_{-}$

- $\nu_{+}, \nu_{-}$ 一个电解质分子解离所生成的阳离子和阴离子数目

- 下标

- 0 表示电极表面

- $\infty$ 表示本体溶液

## 参考文献

1. John Newman, “Ohmic Potential Measured by Interrupter Techniques,” Journal of the Electrochemical Society, 117 (1970), 507-508.

2. John Newman, “The Effect of Migration in Laminar Diffusion Layers,” International Journal of Heat and Mass Transfer, 10 (1967), 983-997.

3. J. Newman and $L$. Hsueh, “The Effect of Variable Transport Properties on Mass Transfer to a Rotating Disk,” Electrochimica Acta, 12 (1967), 417-427.
