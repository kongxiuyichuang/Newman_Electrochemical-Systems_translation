# 第 17 章：对流输运问题

## 17.1 对流输运的简化近似

对于在含过量支持电解质的溶液中微量离子组分的反应，应当可以忽略离子迁移对该反应离子通量的贡献（见第 11.5 节），于是方程 16.1 变为

$$
\mathbf{N}_{i} = -D_{i}\nabla c_{i} + \mathbf{v}c_{i}, \tag{17.1}
$$

将其代入方程 16.2，得到

$$
\frac{\partial c_{i}}{\partial t} + \mathbf{v}\cdot\nabla c_{i} = D_{i}\nabla^{2}c_{i}. \tag{17.2}
$$

这可以称为对流扩散方程。类似的方程也适用于非电解质溶液中的对流传热与对流传质。由于这些领域已有详尽的研究，因此可以把许多结果应用于满足方程 17.2 的电化学系统。与此同时，对于过于复杂而无法解析求解的系统，电化学系统有时反而是检验这些结果、或得出新结果的最方便的实验手段。

理解对流输运问题的关键，是扩散层的概念。通常由于扩散系数很小，只有在电极表面附近的薄区域内，浓度才明显偏离其本体值。该区域内速度很小，扩散对输运过程起主要作用。区域很薄可使分析简化，但把扩散层当作停滞区则是错误的。图 17.1 给出扩散层内的浓度分布，电极表面位于图的左侧。远离表面处对流输运占主导，而在表面处只有扩散。

传热与传质研究中通常涉及各种几何条件下的层流与湍流。流动可能来自某种表征程度不同的搅拌（强制对流），也可能源于传递过程中溶液中产生的密度差（自然对流）。下面讨论几个例子；无需求全，因为对流传热与对流传质在许多教科书和专著中已有详尽论述。[1-4] 关于电化学系统中的传质也有若干综述。[5-7] 所选例子主要是已经在电化学系统中研究过的。此外还收入了一些具有普遍有效性的理论结果，因为它们特别适用于电解质溶液，其中施密特数总是很大。

![Figure 17.1: Concentration profile in the diffusion layer.](images/Figure_17_1.png)

## 17.2 旋转圆盘电极

作为对流输运问题的第一个例子，旋转圆盘电极是电化学家所熟知的。设想一个大的（或无限的）圆盘在无限大流体介质中绕其轴旋转，从而可以忽略壁面效应与端部效应。实际上，只要圆盘设计得当，这些边缘效应即可忽略。因此，我们考察图 17.2 所示的电极，即一个嵌在同样旋转的较大绝缘平面中的圆盘电极。Riddiford 已对该系统作了综述。[8]

圆盘的旋转起到搅拌流体的作用。该问题的流体力学方面见第 15.4 节。这些结果的要点是：把新鲜反应物输运到表面的、垂直于圆盘的速度分量只取决于 $z$，而与 $r$ 无关：

$$ v_{z} = \sqrt{\nu\Omega}H(z\sqrt{\frac{\Omega}{\nu}}). \tag{17.3} $$

因此，浓度没有理由依赖于除到圆盘的垂直距离之外的任何量，于是对流扩散方程 17.2 简化为

$$
v_{z} \frac{d c_{i}}{d z} = D_{i} \frac{d^{2}c_{i}}{d z^{2}} , \tag{17.4}
$$

边界条件为

$$
c_{i} = c_{0} \quad\quad\text{at}\quad z = 0 \quad\quad\text{and}\quad c_{i} = c_{\infty} \quad\quad\text{at}\quad z = \infty. \tag{17.5}
$$

在极限电流下，$c_{0} = 0$。因此，把新鲜反应物输运到电极的对流速度在整个圆盘表面上处处相同，这一事实在数学上使对流扩散方程化为常微分方程，在实用上则使电极处的反应速率处处相同，与离旋转轴的距离无关。

![Figure 17.2: Rotating-disk electrode.](images/Figure_17_2.png)

Levich[9] 分析过上述流体运动条件下旋转圆盘的传质。与之类似的热传递问题直到 1948 年才由 Wagner[10] 处理。

方程 17.4 是关于 $d c_{i}/d z$ 的一阶微分方程，积分可得

$$
\ln \frac{d c_{i}}{d z} = \frac{1}{D_{i}} \int_{0}^{z}v_{z}d z + \ln K \tag{17.6}
$$

或者

$$
\frac{d c_{i}}{d z} = K \exp ( \frac{1}{D_{i}} \int_{0}^{z}v_{z}d z). \tag{17.7}
$$

第二次积分得到

$$
c_{i} = c_{0} + K \int_{0}^{z}\exp (\int_{0}^{z} \frac{v_{z}}{D_{i}} d z)d z. \tag{17.8}
$$

现在根据边界条件 17.5 确定常数 $K$ :

$$
\begin{aligned}
\frac{c_{\infty} - c_{0}}{K} &= \int_{0}^{\infty}\exp (\int_{0}^{z} \frac{v_{z}}{D_{i}} d z)d z \\
&= \sqrt{\frac{\nu}{\Omega}} \int_{0}^{\infty}\exp [Sc\int_{0}^{\eta} H(\zeta)d\zeta]d\eta,
\end{aligned} \tag{17.9}
$$

其中最后一个表达式用到方程 17.3 以及施密特数 Sc $= v/D_{i}$ 的定义。于是解可表示为

$$ \Theta = \frac{\int_{0}^{z}\exp (\int_{0}^{z} \frac{v_{z}}{D_{i}} d z)d z}{\int_{0}^{\infty}\exp (\int_{0}^{z} \frac{v_{z}}{D_{i}} d z)d z} , \tag{17.10} $$

其中

$$ \Theta = \frac{c_{i} - c_{0}}{c_{\infty} - c_{0}} \tag{17.11} $$

是一个无量纲的浓度。

圆盘表面的通量密度为

$$
N_{in} = -D_{i} \frac{d c_{i}}{d z} |_{z=0} = -D_{i}K, \tag{17.12}
$$

再由方程 16.8，电流密度可表示为

$$
\frac{i_{n}s_{i}}{n F(c_{\infty} - c_{0})\sqrt{\nu\Omega}} = \frac{1}{Sc} \Theta'(0), \tag{17.13}
$$

式中撇号表示对 $\zeta$ 的导数，而

$$
\frac{1}{Sc} \Theta'(0) = \frac{1}{Sc\int_{0}^{\infty}\exp \left[ Sc\int_{0}^{\eta} H(\zeta)d\zeta \right] d\eta} . \tag{17.14}
$$

方程 17.14 中的无量纲传质速率只依赖于施密特数 Sc $= v/D_{i}$，已绘于图 17.3（见 Sparrow 与 Gregg[11]）。若已知质量通量或电流密度，则纵坐标与扩散系数无关（见方程 17.13）。因此，这种作图方式有利于用旋转圆盘法测定扩散系数。由极限电流密度可直接算出纵坐标，进而由图读出施密特数，无需试差计算，扩散系数即由 $D_{i} =$ v/Sc 求出。

大施密特数下的渐近式最早由 Levich 于 1942 年导出。此时扩散系数 $D_{i}$ 很小，浓度变化只发生在非常靠近圆盘表面的区域（即图 15.2 中 $\zeta$ 较小处）。因此，在方程 17.14 中采用方程 15.29 给出的 $\zeta$ 较小时速度分布的第一项是合适的。大施密特数下的行为对液体中的扩散尤为重要，因为液体的施密特数约为 1000。对该渐近式的校正可由大施密特数下传质速率的展开得到，结果为[12]

$$
\frac{1}{Sc} \Theta'(0) = \frac{0.62045Sc^{-2/3}}{1 + 0.2980Sc^{-1/3} + 0.14514Sc^{-2/3} + O(Sc^{-1})} . \tag{17.15}
$$

![Figure 17.3: Dimensionless mass-transfer rates for a rotating disk. Source: Newman.[13] Copyright 1967. Reprinted with permission from John Wiley & Sons, Inc.](images/Figure_17_3.png)

该式能很好地表示图 17.3 中 Sc $> 100$ 的曲线（在此范围内最大误差约为 0.1%）。另见文献[14]。

另一方面，当施密特数很低时，扩散层从圆盘向外延伸得很远，此时宜采用方程 15.31 的速度分布。在极低的施密特数下，方程 17.14 变为

$$
\frac{1}{Sc} \Theta'(0) = 0.88447e^{-1.611Sc}[1 + 1.961Sc^{2} + O(Sc^{3})]. \tag{17.16}
$$

方程 17.16 的第一项表明，当扩散系数很大时，到达圆盘的最大通量完全由从无穷远处对流输运物质的速率决定：

$$
N_{imax} = -(c_{\infty} - c_{0})\sqrt{\nu\Omega}H(\infty) = 0.88447(c_{\infty} - c_{0})\sqrt{\nu\Omega}. \tag{17.17}
$$

由于流体运动有明确的描述，旋转圆盘电极已被广泛用于测定扩散系数和电极动力学参数。它也可用于电解质溶液的定量分析（极谱法）。旋转圆盘的边缘效应见文献[15]。

旋转环-盘体系之所以广受欢迎，是因为盘电极上生成的活性中间体可由环电极检测。[16,17] 由此测得的量可与该体系的理论收集效率[18,19]比较。

## 17.3 Graetz 问题

一个很早就得到解析处理的重要问题，是当管内假定为 Poiseuille 流时向管壁的传质：

$$
v_{z} = 2⟨ v_{z}⟩ (1 - \frac{r^{2}}{R^{2}} ), \tag{17.18}
$$

$$
v_{r} = v_{\theta} = 0. \tag{17.19}
$$

这里 $r, \theta$ 和 $z$ 表示圆柱坐标，$z$ 沿管轴量度，$r$ 为到管中心的径向距离。尽管在流动变为湍流之前雷诺数可达 2000，但这并不是边界层流动。

对流扩散方程为

$$
v_{z} \frac{\partial c_{i}}{\partial z} = D_{i}[ \frac{1}{r} \frac{\partial}{\partial r} (r \frac{\partial c_{i}}{\partial r} ) + \frac{\partial^{2}c_{i}}{\partial z^{2}} ]. \tag{17.20}
$$

我们处理向壁面浓度恒定的管段的传质，

$$
c_{i} = c_{0} \quad\quad\text{at}\quad r = R, \tag{17.21}
$$

该管段从 Poiseuille 流充分发展之后的 $z = 0$ 处开始。在极限电流下，$c_{0} = 0$。对于其他边界条件，可写成

$$
c_{i} = c_{b} \quad\quad\text{at}\quad z = 0 \quad\quad\text{and}\quad \frac{\partial c_{i}}{\partial r} = 0 \quad\quad\text{at}\quad r = 0. \tag{17.22}
$$

进口浓度为 $c_{b}$，对称性要求导数在管中心处为零。只有在推导方程 17.26 时忽略轴向扩散之后，$z = 0$ 处的条件才适用。

引入无量纲变量

$$
\xi = \frac{r}{R} , \Theta = \frac{c_{i} - c_{0}}{c_{b} - c_{0}} , \zeta = \frac{z D_{i}}{2⟨ v_{z}⟩ R^{2}} . \tag{17.23}
$$

对流扩散方程变为

$$
(1 - \xi^{2}) \frac{\partial\Theta}{\partial\zeta} = \frac{1}{\xi} \frac{\partial}{\partial\xi} (\xi \frac{\partial\Theta}{\partial\xi} ) + \frac{1}{Pe^{2}} \frac{\partial^{2}\Theta}{\partial\zeta^{2}} , \tag{17.24}
$$

式中

$$
Pe = Re\cdot Sc = \frac{2R⟨ v_{z}⟩}{D_{i}} = \frac{2R⟨ v_{z}⟩}{\nu} \frac{\nu}{D_{i}} \tag{17.25}
$$

为 Péclet 数。假设 Péclet 数很大，可以舍弃对 $\zeta$ 的二阶导数：

$$
\begin{aligned}
(1 - \xi^{2})\frac{\partial\Theta}{\partial\zeta} &= \frac{\partial^{2}\Theta}{\partial\xi^{2}} + \frac{1}{\xi}\frac{\partial\Theta}{\partial\xi}, \\
\Theta &= 1 \quad\quad\text{at}\quad \zeta = 0, \\
\Theta &= 0 \quad\quad\text{at}\quad \xi = 1, \\
\frac{\partial\Theta}{\partial\xi} &= 0 \quad\quad\text{at}\quad \xi = 0.
\end{aligned} \tag{17.26}
$$

长度为 $z$ 的管段内向壁面传递的物料总量为

$$
J = -\int_{0}^{z}D_{i} \frac{\partial c_{i}}{\partial r} |_{r=R}2\pi R d z \tag{17.27}
$$

或者

$$
\frac{J}{\pi R^{2}(c_{b} - c_{0})⟨ v_{z}⟩} = 2 \frac{Nu_{avg}}{Pe} \frac{z}{R} = -4\int_{0}^{\zeta} \frac{\partial\Theta}{\partial\xi} |_{\xi=1}d\zeta, \tag{17.28}
$$

其中 $Nu_{avg}$ 是基于入口处浓度差的平均 Nusselt 数。

Nusselt 数是一个无量纲的传质速率：

$$
Nu = - \frac{N_{in}2R}{D_{i}\Delta c_{i}} , \tag{17.29}
$$

其中通量 $N_{i}$ 用特征长度（此处为 2R）、扩散系数 $D_{i}$ 和浓度差 $\Delta c_{i}$ 无量纲化，该浓度差取进口处的值 $c_{b} - c_{0}$。对局部 Nusselt 数采用局部通量，对平均 Nusselt 数采用平均通量。在离子迁移贡献可忽略的对流输运问题中，通量与壁面处的浓度导数有关。对于按方程 16.7 进行的单个电极反应，方程 16.8 使局部 Nusselt 数可与电流密度相关联：

$$
Nu = \frac{s_{i}2R}{D_{i}\Delta c_{i}} \frac{i_{n}}{n F} . \tag{17.30}
$$

分离变量法求解——Graetz[20] 及其后的 Nusselt[21] 都用分离变量法处理了这一问题：

$$
\Theta = \sum_{k=1}^{\infty}C_{k}e^{-\lambda_{k}^{2}\zeta}R_{k}(\xi), \tag{17.31}
$$

其中， $R_{k}$ 满足该方程

$$
\frac{1}{\xi} \frac{d}{d\xi} (\xi \frac{d R_{k}}{d\xi} ) + \lambda_{k}^{2}(1 - \xi^{2})R_{k} = 0, \tag{17.32}
$$

边界条件为

$$
\begin{aligned}
R_{k} &= 0 \quad\quad\text{at}\quad \xi = 1. \\
R_{k} &= 1, \frac{d R_{k}}{d\xi} = 0 \quad\quad\text{at}\quad \xi = 0.
\end{aligned} \tag{17.33}
$$

该 Sturm-Liouville 系统的解已经算出，$R_{1}, R_{2}$ 和 $R_{3}$ 重绘于图 17.4。

向壁面传递的物料总量可由下式计算：

$$
1 - \frac{J}{\pi R^{2}(c_{b} - c_{0})⟨ v_{z}⟩} = \sum_{k=1}^{\infty}4C_{k}e^{-\lambda_{k}^{2}\zeta}\int_{0}^{1}\xi(1 - \xi^{2})R_{k}(\xi)d\xi
$$

$$
= \sum_{k=1}^{\infty}M_{k}e^{-\lambda_{k}^{2}\zeta}, \tag{17.34}
$$

![Figure 17.4: Graetz functions.](images/Figure_17_4.png)

Table 17.1 Eigenvalues and coefficients for the Graetz series

| $k$ | $\lambda_{k}$ | $M_{k}$ |
| :---: | :---: | :---: |
| 1 | 2.7043644 | 0.8190504 |
| 2 | 6.6790315 | 0.0975269 |
| 3 | 10.6733795 | 0.0325040 |
| 4 | 14.6710785 | 0.0154402 |
| 5 | 18.6698719 | 0.0087885 |
| 6 | 22.6691434 | 0.0055838 |
| 7 | 26.6686620 | 0.0038202 |
| 8 | 30.6683233 | 0.0027564 |
| 9 | 34.6680738 | 0.0020702 |
| 10 | 38.6678834 | 0.0016043 |

其中 $M_{k}$ 和 $\lambda_{k}$ 的前 10 项数值列于表 17.1（见 Brown[22]）。

极短距离下的解——当 $\zeta$ 很小时，Lévêque[23] 注意到壁面附近存在扩散层，对 $\xi$ 的导数变得很大。在扩散层内可采用以下近似：

$$
1 - \xi^{2} = (1 - \xi)(1 + \xi) \approx 2(1 - \xi) \tag{17.35}
$$

和

$$
\frac{1}{\xi} \frac{\partial\Theta}{\partial\xi} \ll \frac{\partial^{2}\Theta}{\partial\xi^{2}} , \tag{17.36}
$$

于是，扩散方程变为

$$
2(1 - \xi) \frac{\partial\Theta}{\partial\zeta} = \frac{\partial^{2}\Theta}{\partial\xi^{2}} \tag{17.37}
$$

边界条件为

$$
\Theta = 0 \quad\quad\text{at}\quad \xi = 1 \quad\quad\text{and}\quad \Theta = 1 \quad\quad\text{at}\quad \zeta = 0. \tag{17.38}
$$

此外， $\Theta$ 在扩散层外接近 1。

相似变换

$$
\eta = (1 - \xi)(2/9\zeta)^{1/3} \tag{17.39}
$$

将扩散方程约化为常微分方程

$$
\Theta^{''} + 3\eta^{2}\Theta' = 0, \tag{17.40}
$$

其解为

$$
\Theta = \frac{1}{\Gamma(4/3)} \int_{0}^{\eta} e^{-x^{3}}d x. \tag{17.41}
$$

就物理变量而言，相似性变量 $\eta$ 为

$$
\eta = y( \frac{4⟨ v_{z}⟩}{9z D_{i}R} )^{1/3}, \tag{17.42}
$$

其中

$$
y = R - r \tag{17.43}
$$

是距壁面的距离。方程 17.41 给出的函数如图 17.1 所示，其中 $\eta$ 在横坐标上表示为 $\xi$。

传递到壁面的物质总量由下式给出：

$$
\frac{J}{\pi R^{2}(c_{b} - c_{0})⟨ v_{z}⟩} = \frac{(48)^{1/3}}{\Gamma(4/3)} \zeta^{2/3} = 4.070\zeta^{2/3}. \tag{17.44}
$$

该结果比 Graetz 级数更清楚地表明，传质速率在传质段起始处附近如何趋于无限大。

Lévêque 解的扩展：借助短距离的近似解，应当可以[24]得到校正项，以计入近似式 17.35 和 17.36 的影响并论证其有效性。在此基础上，以入口处浓度差为基准的平均Nusselt 数可表示为

$$
\begin{aligned}
Nu_{avg} &= 1.6151( \frac{ScRe}{z/2R} )^{1/3} - 1.2 \\
&\quad - 0.28057( \frac{z/2R}{ScRe} )^{1/3} + O( \frac{z/2R}{ScRe} )^{2/3},
\end{aligned} \tag{17.45}
$$

而局部Nusselt 数为

$$
\begin{aligned}
Nu(\zeta) &= -2 \frac{\partial\Theta}{\partial\xi} |_{\xi=1} \\
&= 1.3566\zeta^{-1/3} - 1.2 - 0.296919\zeta^{1/3} + O(\zeta^{2/3}).
\end{aligned} \tag{17.46}
$$

与 Graetz 级数不同，Lévêque 级数不能指望对 $z$ 的所有值都收敛。它适用于 $z$ 较小的情形。

图 17.5 给出了局部Nusselt 数除以 Lévêque 级数首项后的结果，这样当 $\zeta$ 趋于零时该比值趋于 1。虚线表示 Lévêque 级数对精确解的近似程度。无量纲杯混浓度差 $\Theta_{m}$ 与平均Nusselt 数的关系为

$$
\Theta_{m} = 1 - 2 \frac{Nu_{avg}}{Pe} \frac{z}{R} , \tag{17.47}
$$

也一并示出。

有时人们认为，Lévêque 解在 $\zeta < 0.01$ 时应当足够准确。在这一 $\zeta$ 值下，可能发生的传质已有 16%，而 Lévêque 解给出的平均传质速率偏高 15.4%，三项 Lévêque 级数的精度则达到 0.1%。

关于 Graetz 问题的更详细讨论，参见参考文献 [25]。

![Figure 17.5: Dimensionless cup-mixing concentration difference Thetam and the local Nusselt number (divided by Lévêque’s solution). For comparison with the latter, the corresponding form of the Lévêque series is shown for two and three terms.](images/Figure_17_5.png)

## 17.4 环形通道

两个同心圆柱之间环形空间内的轴向流动，为传质的实验研究提供了便利条件。在 Lin 等人的工作[26]中，所研究的电极构成内圆柱的一部分，外圆柱则构成对电极。然而，他们的实验结果和理论处理受到了 Friend 和 Metzner 的严厉批评[27]。Ross 和 Wragg[28] 评述了这一问题，并用类似的装置补充了实验。不带内圆柱的圆管是环形几何的极限情形，Van Shaw 等人[29] 已对其进行过研究。这种几何形状在层流下的理论处理即 Graetz 问题（见第 17.3 节）。Tobias 和 Hickman[30] 研究过的另一种极限情形是两平面电极之间的流动。

设外圆柱的半径为 $R$ ，内圆柱的半径为 $\kappa R$ 。所研究的电极长度为 $L$ ，且在环形通道中位于足够远的下游，使得到达该电极之前速度分布已充分发展。当反应物浓度在整个表面上降至零时，该电极上即达到极限电流。

对于环形通道中的层流，局部极限电流密度应符合理论表达式。

$$
i_{n} = 0.8546 \frac{n F D_{i}c_{\infty}}{s_{i}} [ \frac{⟨ v⟩ \phi}{(1 - \kappa)R D_{i}x} ]^{1/3}, \tag{17.48}
$$

其中 $c_{\infty}$ 为本体浓度， $⟨ v⟩$ 为环形通道内的平均速度， $x$ 为距电极上游边缘的距离， $\phi^{1/3}$ 是几何参数 $\kappa$ 的函数，图 17.6 给出了内电极和外电极两种情况下的取值[27,28]。

环形通道中层流下的传质与第 17.3 节讨论的经典 Graetz 问题十分相似。方程 17.48 与 Lévêque 解类似，适用于 L/2R $\ll$ Sc $\cdot$ Re 的电极长度。这一条件通常覆盖了整个所关心的范围，对于施密特数很大的电解质溶液尤其如此。只要用环形通道壁面处的速度导数代替圆管的速度导数，就可以把 Lévêque 方法直接用于环形空间中的传质。于是，

![Figure 17.6: Coefficient for mass transfer in annuli.](images/Figure_17_6.png)

$$
\phi_{0} = \frac{1 - \kappa}{2} \frac{1 - \kappa^{2} - 2\ln (1/\kappa)}{1 - \kappa^{2} - (1 + \kappa^{2})\ln (1/\kappa)} \tag{17.49}
$$

对于外电极；而

$$
\phi_{i} = \frac{\kappa - 1}{2\kappa} \frac{1 - \kappa^{2} - 2\kappa^{2}\ln (1/\kappa)}{1 - \kappa^{2} - (1 + \kappa^{2})\ln (1/\kappa)} \tag{17.50}
$$

对于内电极（另见习题 17.1）。

据估计[28]，方程 17.48 在下列条件下成立：

$$
x < 0.005ReScd_{e}, \tag{17.51}
$$

其中 $d_{e} = 2(1 - \kappa)R$ 为环形通道的当量直径，Re $= d_{e}⟨ v⟩ /v$ 为雷诺数，Sc $= v/D_{i}$ 为施密特数（见方程 17.47 下方的说明）。对于 Sc $= 2000$ 和 Re $= 500$ ，此条件给出

$$
x < 5000d_{e}, \tag{17.52}
$$

并且通常在实验中得到满足。

为便于比较不同系统的结果，并与传热和传质的标准关联式相对照，方程 17.48 常写成无量纲形式：

$$
Nu(x) = 1.0767( \frac{\phi ReScd_{e}}{x} )^{1/3}, \tag{17.53}
$$

其中Nusselt 数是一个无量纲的传质速率：

$$
Nu(x) = - \frac{N_{i}d_{e}}{c_{\infty}D_{i}} . \tag{17.54}
$$

与长度 $L$ 上的平均传质速率相应的Nusselt 数平均值为

$$
Nu_{avg} = 1.6151( \frac{\phi ReScd_{e}}{L} )^{1/3}. \tag{17.55}
$$

当 $\kappa \rightarrow 1$ 时，这些结果适用于两平行平板之间的流动，平板的一部分即构成平面电极。此时 $\phi = 1.5$ ，方程 17.48、17.53 和 17.55 变为

$$
i_{n} = 0.9783 \frac{n F D_{i}c_{\infty}}{s_{i}} ( \frac{⟨ v⟩}{h D_{i}x} )^{1/3}, \tag{17.56}
$$

其中， $h = (1 - \kappa)R$ 为两平面之间的距离，

$$
Nu(x) = 1.2325( \frac{ReScd_{e}}{x} )^{1/3}, \tag{17.57}
$$

$$
Nu_{avg} = 1.8488( \frac{ReScd_{e}}{L} ) . \tag{17.58}
$$

图 17.7 中标有“受对流和扩散限制”的曲线，给出了局部电流密度沿电极位置的变化。图 17.8 示出了几何布置、电极以及阴极附近的扩散层。在电极的上游边缘，新鲜溶液刚与电极接触，传质速率为无限大。随着 $x$ 增大，电流减小，因为扩散层中的溶液已被更上游的电极反应消耗。后面将会看到，把这一电流分布与溶液中欧姆电位降起控制作用时所得的电流分布进行比较，是很有启发的。

![Figure 17.7: Current distribution on planar electrodes.](images/Figure_17_7.png)

![Figure 17.8: Plane electrodes in the walls of a flow channel.](images/Figure_17_8.png)

Lin 等人[26] 关于层流的结果比方程 17.55 的预测值低约 17%。这一偏差部分可归因于某些扩散系数是通过将实验结果拟合到一个错误的方程而确定的。Ross 和 Wragg[28] 的层流结果比预测值低 9% 至 13%，而 Tobias 和 Hickman[30] 的结果则落在方程 17.58 预测值的 7% 偏差范围之内。

湍流流动的特征是速度与压力在其平均值附近发生快速而看似随机的波动。离固体壁面越远，湍流越强；随着壁面临近，波动逐渐趋于零。速度的波动引起浓度波动，同时也使传质速率增大。在壁面附近波动趋于零，壁面处的传质靠扩散实现。在壁面附近区域，扩散与湍流输运对传质速率的贡献大致相当，因此该区域内波动性质的细节十分重要。

在湍流流动的传质入口段，Van Shaw 等人[29] 认为圆管内的平均Nusselt 数可表示为

$$
Nu_{avg} = 0.276Re^{0.58}Sc^{1/3}( \frac{d_{e}}{L} )^{1/3}. \tag{17.59}
$$

实验结果比这些值低 7%，但对雷诺数和电极长度的依赖关系相同。Ross 和 Wragg[28] 关于 $\kappa = 0.5$ 的环形通道内圆柱的数据可用方程 17.59 关联。不过，在这一几何条件下，这两位作者预计系数应高出 9%。

方程 17.59 适用的传质入口段在湍流中比在层流中短得多。Van Shaw 等人[29] 的结果表明，当雷诺数从 5000 增大到 75000 时，该长度由 2 个直径减小到 0.5 个直径。

在这一很短的入口段之后，Nusselt 数迅速趋近于一个恒定值，对应于充分发展的传质。令人惊讶的是，充分发展的传质尚未在电化学系统中得到更广泛的研究。Lin 等人[26] 的结果与 Chilton 和 Colburn[31] 的传热方程吻合良好：

$$
Nu_{avg} = 0.023Re^{0.8}Sc^{1/3}. \tag{17.60}
$$

Friend 和 Metzner[27] 批判性地讨论了当施密特数高达电化学系统中所遇到的数值时，这种方程是否适用。不过，Hubbard 和 Lightfoot[32] 也得到了与该方程一致的结果。用于该平均Nusselt 数的浓度差 $\Delta c_{i}$ （见方程 17.29 或 17.30）取对数平均值，而不是入口处的值。

## 17.5 层流强制对流中的二维扩散层

1942 年，Levich[9] 在处理向旋转圆盘的电解传质时指出，在扩散尤其离子扩散的情形下，施密特数可达数千。“因此，在这种情况下，我们面对的是流体力学的一个特殊极限情形，可以称之为 Prandtl（或 Schmidt）大数的流体力学。” Lighthill[33] 提出了一种解法，适用于温度变化区域比速度变化区域薄时的传热速率。Acrivos[34] 认识到，当施密特数很大时，这一方法适用于广泛的问题。因此，对于施密特数通常很大的电化学系统，只要事先已知电极附近的速度分布，往往就能求得稳态问题的浓度分布和传质速率。许多关于电解传质的结果都可以看作这一方法应用的特例。

电极附近薄扩散层中的浓度分布由以下方程决定：

$$
v_{x} \frac{\partial c_{i}}{\partial x} + v_{y} \frac{\partial c_{i}}{\partial y} = D_{i} \frac{\partial^{2}c_{i}}{\partial y^{2}} . \tag{17.61}
$$

该方程适用于绕过电极的二维流动，其中 $x$ 沿电极自其上游端量起， $y$ 自表面垂直指向溶液方向量起。

由于扩散层与速度变化区域相比很薄，可以用速度分量在离壁面距离 $y$ 的 Taylor 展开中的首项来近似速度分量：

$$
v_{x} = y\beta(x) \quad\quad\text{and}\quad v_{y} = - \frac{1}{2} y^{2}\beta'(x), \tag{17.62}
$$

其中 $\beta(x)$ 为在壁面（ $y = 0$ ）处取值的速度导数 $\partial v_{x}/\partial y$ 。因此，这些速度表达式满足方程 16.6 的适用形式：

$$
\frac{\partial v_{x}}{\partial x} + \frac{\partial v_{y}}{\partial y} = 0, \tag{17.63}
$$

同时也满足 $y = 0$ 处的边界条件 $v_{x} = v_{y} = 0$ 。采用这一近似后，方程 17.61 变为

$$
y\beta \frac{\partial c_{i}}{\partial x} - \frac{1}{2} y^{2}\beta' \frac{\partial c_{i}}{\partial y} = D_{i} \frac{\partial^{2}c_{i}}{\partial y^{2}} . \tag{17.64}
$$

如果表面浓度恒为 $c_{0}$ ，则不同 $x$ 处的浓度分布彼此相似，且仅取决于组合变量

$$
\xi = \frac{y\sqrt{\beta}}{(9D_{i}\int_{0}^{x}\sqrt{\beta}d x)^{1/3}} . \tag{17.65}
$$

就该相似性变量而言，浓度分布由下式给出

$$
\Theta = \frac{c_{i} - c_{0}}{c_{\infty} - c_{0}} = \frac{1}{\Gamma(4/3)} \int_{0}^{\xi} e^{-x^{3}}d x, \tag{17.66}
$$

其中 $\Gamma(4/3) = 0.89298$ 。该函数绘制在图17.1中，并已制成表格 [35]。

因此，极限电流密度（对于 $c_{0} = 0$ ）为

$$
i_{n} = \frac{n F D_{i}c_{\infty}\sqrt{\beta}/s_{i}\Gamma(4/3)}{(9D_{i}\int_{0}^{x}\sqrt{\beta}d x)^{1/3}} . \tag{17.67}
$$

两平板间流动的方程 17.56 是方程 17.67 的特例，此时 $\beta$ 与 $x$ 无关，其值为 $6⟨ v⟩ /h$ 。若 $\beta$ 已知，方程 17.67 便给出传质速率。

## 17.6 层流强制对流中的轴对称扩散层

方程 17.61 也适用于轴对称扩散层中的稳态传质，即电极构成旋转体一部分的情形。例如前面讨论的环形通道、圆盘电极和球体。坐标 $x$ 和 $y$ 的含义相同： $x$ 沿电极自其上游端量起， $y$ 自表面垂直指向溶液方向量起。此外还需给定表面到对称轴的法向距离 $\mathcal{R}(x)$ 。轴对称体如图 17.9 所示。

此时方程 16.6 的适用形式为[36]

$$
\frac{\partial(\mathcal{R}v_{x})}{\partial x} + \mathcal{R} \frac{\partial v_{y}}{\partial y} = 0. \tag{17.68}
$$

由于扩散层很薄，仍可采用速度分量在 $y$ 的 Taylor 展开中的首项来近似速度分量。不过，考虑到方程 17.68，这些表达式现在取如下形式

$$
v_{x} = y\beta(x) \quad\quad\text{and}\quad v_{y} = - \frac{1}{2} y^{2} \frac{(\mathcal{R}\beta)'}{\mathcal{R}} , \tag{17.69}
$$

方程 17.61 变成

$$
y\beta \frac{\partial c_{i}}{\partial x} - \frac{1}{2} y^{2} \frac{(\mathcal{R}\beta)'}{\mathcal{R}} \frac{\partial c_{i}}{\partial y} = D_{i} \frac{\partial^{2}c_{i}}{\partial y^{2}} . \tag{17.70}
$$

浓度分布仍由方程 17.66 给出，只是相似变量改为

$$
\xi = \frac{y\sqrt{\mathcal{R}\beta}}{(9D_{i}\int_{0}^{x}\sqrt{\mathcal{R}\beta}d x)^{1/3}} , \tag{17.71}
$$

极限电流密度为

$$
i_{n} = \frac{\frac{n F D_{i}c_{\infty}\sqrt{\mathcal{R}\beta}}{s_{i}\Gamma(4/3)}}{(9D_{i}\int_{0}^{x}\mathcal{R}\sqrt{\mathcal{R}\beta}d x)^{1/3}} . \tag{17.72}
$$

第 17.3 节中圆管的 Lévêque 解是应用这种相似变换的一个例子，而环形通道的方程 17.48 是方程 17.72 的特例，其中 $\mathcal{R}$ 和 $\beta$ 与 $x$ 无关，且 $\beta$ 等于 $4⟨ v⟩ \phi/(1 - \kappa)R$ 。对于第 17.2 节中的旋转圆盘， $\mathcal{R} = r = x$ ，表面处速度导数的值为（见方程 15.29 和方程 15.26 中的第一式）

![Figure 17.9: Electrode on an axisymmetric body with axisymmetric flow.](images/Figure_17_9.png)

$$
\beta = a\Omega x\sqrt{\frac{\Omega}{\nu}}. \tag{17.73}
$$

代入方程 17.72 得到

$$
i_{n} = 0.62045 \frac{n F c_{\infty}}{s_{i}} \sqrt{\Omega\nu}( \frac{D_{i}}{\nu} )^{2/3}, \tag{17.74}
$$

这可以看作是从图 17.3 或方程 17.15 得到的高施密特数极限。

## 17.7 自由流中的平板电极

平行于平板、起始于 $x = 0$ 并沿 $x$ 轴正方向延伸的稳态层流水动力流已得到广泛研究。表面处速度导数的值为[37]。

$$ \beta = 0.33206v_{\infty}\sqrt{\frac{v_{\infty}}{\nu x}} , \tag{17.75} $$

其中 $v_{\infty}$ 是远离平板的 $v_{x}$ 的值。代入方程 17.67 得到

$$
i_{n} = 0.3387 \frac{n F D_{i}c_{\infty}}{s_{i}} ( \frac{v_{\infty}}{\nu x} )^{1/2}( \frac{\nu}{D_{i}} )^{1/3}. \tag{17.76}
$$

长度为 $L$ 的电极的平均Nusselt 数为

$$
Nu_{avg} = \frac{s_{i}Li_{avg}}{n F D_{i}c_{\infty}} = 0.6774Re_{L}^{1/2}Sc^{1/3}, \tag{17.77}
$$

其中 $Re_{L} = L v_{\infty}/v$。这些结果适用于层流。当雷诺数约为 $10^{5}$ 时，流动变为湍流。

这些结果能够直接应用的电化学系统并不常见。遗憾的是，自由流中平板的分析却已被用于环形几何以及两平板之间的流动[38-40]，而这类情形本应遵循方程 17.48 和 17.56。

![Figure 17.10: Sketch of Taylor vortices. Source: After H. Schlichting,[41] with permission of McGraw-Hill Book Company.](images/Figure_17_10.png)

## 17.8 旋转圆柱电极

Eisenberg 等人[42]以及 Arvia 和 Carrozza[43]研究了同心圆柱间的传质，其中内圆柱以角速度 $\Omega$ 旋转。若电极间的流动为切向层流，则它对传质速率没有贡献，因为流速与质量通量垂直。在较高的转速下，流动仍为层流但不再是切向的，并形成所谓的 Taylor 涡旋。在切向运动之上叠加了径向和轴向运动：在某一位置向外，在另一轴向位置向内（见图 17.10 和 17.11）。在更高的转速下，流动变为湍流。若内圆柱而非外圆柱旋转，这种湍流可在较低转速下出现；该湍流流动中的传质已有研究，并在上述文献中作了报道。

由几何构型的性质可知，电流分布是均匀的。结果已用如下方程关联：

$$
i_{n} = 0.0791 \frac{n F D_{i}c_{\infty}}{s_{i}d_{R}} ( \frac{\Omega d_{R}^{3}}{2\nu d_{L}} )^{0.70}( \frac{\nu}{D_{i}} )^{0.356}, \tag{17.78}
$$

或者，以无量纲的形式，

$$
Nu = 0.0791( \frac{R e d_{R}}{d_{L}} )^{0.70}Sc^{0.356}, \tag{17.79}
$$

![Figure 17.11: Photograph of Taylor vortices at a Reynolds number of 143 with r0/ri = 1.144. Source: From Donald Coles,[44] with permission of the author and of Cambridge University Press.](images/Figure_17_11.png)

其中 $d_{R}$ 是内侧旋转圆柱的直径，$d_{L}$ 是出现极限电流的圆柱的直径，Nu $= i_{n}s_{i}d_{R}/n F D_{i}c_{\infty}$ 是 Nusselt 数，Re $= \Omega d_{R}^{2}/2\nu$ 是雷诺数。

在 Eisenberg 等人[42]的工作中，极限电流出现在内侧旋转电极上，且 $d_{R} = d_{L}$。所得结果的雷诺数范围为 112 至 162,000，施密特数范围为 2230 至 3650，与方程 17.78 和 17.79 的符合程度在 8.3% 以内。Arvia 和 Carrozza[43]测量了静止外电极处的极限传质速率。

在第 1 章中，选择旋转圆柱体来说明电化学系统的行为。

界面的行为，尤其是电极动力学，对决定电化学系统的行为十分重要。在选择用于研究电极动力学的系统时，应注意避免与电极动力学无关的复杂因素。

旋转圆盘电极一直广泛用于中等速率电极反应的研究，因为其流体动力学流动有明确的描述，浓度变化可以计算，而且从扩散和对流的角度看表面是均匀可及的（见第 15.4 节和第 17.2 节）。然而，应当认识到一次电流分布并不均匀；对于更快的反应、更大的电流密度和更大的圆盘，这一问题变得更加严重（见第 18.2 节、第 18.3 节和第 21 章）。

也许应当更多地关注采用旋转圆柱电极的可能性。在这类系统中，一次电流分布和受传质限制的电流分布在电极上都是均匀的，而且即使流动为湍流，欧姆电位降和电极处的浓度变化也都能准确计算。但这种系统保持清洁可能比旋转圆盘电极更困难。

研究中等速率电极反应动力学时，避免浓度变化的另一种方法是施加电流阶跃，并在浓度发生显著变化之前的这段时间内跟踪电极电位的变化。Mattsson 和 Bockris[45]用这种方法研究铜的电沉积时使用了小球形电极，其一次电流分布应当是均匀的，且欧姆电位降可以计算。若一次电流分布不均匀，则不应采用电流阶跃法。

## 17.9 生长的汞滴

滴汞电极上的极限扩散电流在电解质溶液的定量分析中有重要应用。设汞以恒定速率从毛细管流向在管端生长的汞滴，使半径按下式增大：

$$
r_{0} = \gamma t^{1/3}. \tag{17.80}
$$

液滴上扩散层的厚度与 √t 成正比。Ilković[46,47]以及 Mac Gillavry 和 Rideal[48]均在假定扩散层厚度远小于液滴半径的条件下处理了这一问题。

对于液滴的径向生长，在没有切向表面运动的情况下，极限扩散电流密度为

$$
i_{n} = \frac{n F c_{\infty}}{s_{i}} ( \frac{7D_{i}}{3\pi t} )^{1/2}(1 + 1.0302 \frac{D_{i}^{1/2}t^{1/6}}{\gamma} ). \tag{17.81}
$$

不含修正项的该方程最早由 Ilković 导出。修正项考虑了扩散层厚度较大的影响，其系数在文献中至少可找到三个不同的取值，而这一修正项最早由 Koutecký[49]正确导出。我们在其基础上稍作推进[50]，用伽马函数表示该系数：

$$
1.0302 = \frac{16}{11} ( \frac{3}{7} )^{1/2} \frac{\Gamma(15/14)}{\Gamma(11/7)} . \tag{17.82}
$$

于是，在液滴寿命 $T$ 内取平均的液滴总电流可表示为

$$
I_{avg} = 3.5723 \frac{n F c_{\infty}}{s_{i}} D_{i}^{1/2}m^{2/3}T^{1/6}[1 + 1.4530( \frac{D_{i}^{3}T}{m^{2}} )^{1/6}], \tag{17.83}
$$

其中 $m$ 是汞的体积流率（$cm^{3}/s$）。

由于不存在切向表面运动时对流流动有明确的描述，滴汞电极常被用于测定扩散系数。

## 17.10 自然对流

自由对流是一种流体动力学流动，在这里感兴趣的情况下，它是由电极附近浓度变化产生的溶液密度变化引起的。垂直平板电极上的自由对流已经得到了广泛的研究。对于金属的沉积，电极附近的溶液密度低于体积，并且在电极附近会发生向上的流动。这种向上的流动提供了反应物到电极扩散层的对流输运。Ibl[51] 已经综述了这个问题的实验工作，并报告了长度为 $L$ 的电极的极限电流密度。

$$
i_{avg} = 0.66 \frac{n F D_{i}c_{\infty}}{s_{i}} [ \frac{g(\rho_{\infty} - \rho_{0})}{\rho_{\infty}D_{i}v L} ]^{1/4} \tag{17.84}
$$

或

$$
Nu_{avg} = \frac{s_{i}Li_{avg}}{n F D_{i}c_{\infty}} = 0.66(ScGr)^{1/4}, \tag{17.85}
$$

其中

$$
Gr = \frac{g(\rho_{\infty} - \rho_{0})L^{3}}{\rho_{\infty}\nu^{2}} \tag{17.86}
$$

式中 Gr 为 Grashof 数。这些结果适用于 $10^{4}$ 与 $10^{12}$ 之间的 ScGr 值。

二元溶液中垂直平板的自由对流问题已在理论上得到处理。方程 17.85 中的系数以施密特数的函数形式列于表 17.2。由于电解质溶液的施密特数约为 1000 量级，因此与方程 17.85 符合良好。

含过量支持电解质的溶液中的自由对流更为复杂，因为支持电解质的浓度在扩散层中同样发生变化，从而也对密度变化有贡献。因此，人们引入了估算 Grashof 数中界面密度差的近似方法，其中 Wilke 等人[52]的方法较为常用。这一问题将在第 19.6 节中进一步讨论。

对于垂直板上的湍流自然对流，Fouad 和 Ibl[53]得到

$$
Nu_{avg} = 0.31(ScGr)^{0.28}, \tag{17.87}
$$

适用范围为 $4 \times 10^{13} <$ ScGr $< 10^{15}$ 。

Schütz[54]实验研究了球体和水平圆柱体的自由对流传质，并得到球体的平均 Nusselt 数

$$
Nu_{avg} = 2 + 0.59(ScGr)^{1/4} \tag{17.88}
$$

在 $2 \times 10^{8} <$ ScGr $< 2 \times 10^{10}$ 范围内，对于圆柱体

$$
Nu_{avg} = 0.53(ScGr)^{1/4} \tag{17.89}
$$

Table 17.2 Coefficient C expressing the rate of mass transfer for free convection at a vertical plate from a binary fluid with a uniform density difference between the vertical surface and the bulk solution

| Sc | C | Sc | C | Sc | C |
| :---: | :---: | :---: | :---: | :---: | :---: |
| 0.003 | 0.1816 | 0.72 | 0.5165 | 10 | 0.6200 |
| 0.01 | 0.2421 | 0.733 | 0.5176 | 100 | 0.6532 |
| 0.03 | 0.3049 | 1 | 0.5347 | 1000 | 0.6649 |
| $\infty$ | 0.670327 |  |  |  |  |

^aSource:Refs.[55-57].

对于 ScGr $< 10^{9}$。在构成这些无量纲数群时，$L = d$ 为球体或圆柱体的直径。Schütz 还采用分段电极技术测量了局部 Nusselt 数。

Acrivos[58]求得了任意二维和轴对称表面在 Sc $\rightarrow \infty$ 渐近极限下层流自由对流边界层方程的解。由于电解质溶液的施密特数很大，这些结果对本章有一定意义。他所预测的二维表面局部极限电流密度为

$$
i_{n} = 0.5029 \frac{n F D_{i}c_{\infty}}{s_{i}} [ \frac{g(\rho_{\infty} - \rho_{0})}{\rho_{\infty}D_{i}\nu} ]^{1/4} \frac{(\sin \epsilon)^{1/3}}{[\int_{0}^{x}(\sin \epsilon^{1/3}d x)]^{1/4}} , \tag{17.90}
$$

从 $x = 0$ 到 $x = L$ 的平均极限电流密度为

$$
i_{avg} = 0.6705 \frac{n F D_{i}c_{\infty}}{L s_{i}} (ScGr)^{1/4}[ \frac{1}{L} \int_{0}^{L}(\sin \epsilon)^{1/3}d x]^{3/4}, \tag{17.91}
$$

其中 $\epsilon(x)$ 是表面法线与竖直方向之间的夹角。对于垂直电极，sin $\epsilon = 1$，方程 17.91 中的系数 0.6705 可直接与方程 17.84 中的实验系数（或表 17.2 中的理论值 0.670327）比较。

对于轴对称曲面，其中 $\mathcal{R}(x)$ 再次是曲面到对称轴的距离，局部极限电流密度为

$$
i_{n} = 0.5029 \frac{n F D_{i}c_{\infty}}{s_{i}} [ \frac{g(\rho_{\infty} - \rho_{0})}{\rho_{\infty}D_{i}\nu} ]^{1/4} \frac{(\mathcal{R}\sin \epsilon)^{1/3}}{[\int_{0}^{x}(\mathcal{R}^{4}\sin \epsilon)^{1/3}d x]^{1/4}} . \tag{17.92}
$$

对称轴应与重力加速度的方向重合，以确保轴对称的速度分布。

根据 Acrivos 的结果，在球体和水平圆柱的平均 Nusselt 数表达式中，$(ScGr)^{1/4}$ 的预测系数分别为 0.58 和 0.50，可与方程 17.88 和 17.89 中的实验系数比较。

水平板上的自由对流与上述情况有本质不同，因为这里不可能形成层流边界层并把新鲜溶液扫过平板。在密度梯度较小的水平电极上，溶液最初保持分层。密度差较大时出现胞状流动；密度差更大时，流动变为湍流。在湍流区，Fenech 和 Tobias[59]提出了如下关系

$$
i_{n} = 0.19 \frac{n F D_{i}c_{\infty}}{s_{i}} [ \frac{g(\rho_{\infty} - \rho_{0})}{\rho_{\infty}\nu D_{i}} ]^{1/3}, \tag{17.93}
$$

对于最小维度大于 $2\,\text{cm}$ 的电极。

## 17.11 自然对流与强制对流的复合对流

当自由对流效应可能叠加在强制对流之上时，情况就变得复杂得多。所幸在传质过程中，看来总是其中一种效应占主导地位，具体取决于雷诺数和 Grashof 数的值。在水平电极上，Tobias 和 Hickman[30]发现自由对流占主导地位、平均传质速率由方程 17.93 给出，若

$$
\frac{L d_{e}g(\rho_{\infty} - \rho_{0})}{⟨ v⟩ \nu\rho_{\infty}} > 923, \tag{17.94}
$$

其中 $L$ 是电极长度，$d_{e}$ 是通道的当量直径。否则，强制对流占主导地位，平均传质速率由方程 17.58 给出。这些结果适用于层流（Re $< 2100$）。对于湍流，Tobias 和 Hickman 发现强制对流占主导地位。

Acrivos[60] 分析了自由对流和强制对流对非水平表面的综合影响，还发现自由对流占优势和强制对流占优势之间的过渡区域通常很窄。

遵循的规则是分别计算自由对流和强制对流的传质速率，并假设适用较高的值。

## 17.12 表面反应的限制

上述工作仅限于极限电流下的过程，此时表面处反应物的浓度恒为零。大多数工业过程都在低于极限电流的条件下运行，表面反应的动力学因而会影响电流分布。本章讨论的是对流输运问题，不考虑欧姆电位降。因此这里必须假定，在所讨论电极的各部分上，欧姆电位降或者可以忽略，或者为常数。于是表面过电位与浓差过电位之和为常数，电流分布由这些过电位的平衡决定。表面处的浓度和电流密度随电极上的位置而变化，它们必须自行调整，使总过电位保持恒定。涉及欧姆电位降的更一般问题将在第 21 章讨论。

在这些条件下，电极上的反应速率可以用表面浓度表示，该问题类似于非电解质体系的催化问题[61-64]。于是，对流输运问题可归结为一个积分方程，它把反应速率与扩散层中上游各点表面浓度的积分联系起来。为计算表面浓度和反应速率随电极位置的变化，还发展了其他近似方法。这些方法（包括积分方程法）也应为处理涉及欧姆电位降的更一般问题提供有用的起点。

基于 Lighthill 变换（见第 17.5 节和第 17.6 节），可以将到达表面的通量表示为（未知的）表面浓度的函数[19]：

$$
\frac{\partial c_{i}}{\partial y} |_{y=0} = - \frac{\sqrt{\mathcal{R}\beta}}{\Gamma(4/3)} \int_{0}^{x} \frac{d c_{0}}{d x} |_{x=x_{0}} \frac{d x_{0}}{(9D_{i}\int_{x_{0}}^{x} \mathcal{R}\sqrt{\mathcal{R}\beta}d x)^{1/3}} \tag{17.95}
$$

$$
c_{0}(x) - c_{\infty} = -\frac{(D_{i}/3)^{1/3}}{\Gamma(2/3)}\int_{0}^{x}( \frac{\partial c_{i}}{\partial y} )_{y=0,\,x=x_{0}}\frac{R(x_{0})dx_{0}}{\left(\int_{x_{0}}^{x}\frac{R}{\sqrt{R\beta}}dx\right)^{2/3}}. \tag{17.96}
$$

在这些方程中，对二维表面可取 $\mathcal{R} = 1$。这些积分包含了扩散层方程 17.64 和 17.70 相应解的重要部分，因为它们把反应速率与表面浓度联系起来。于是，代入速率表达式后得到的积分方程，其求解无需再涉及原始的偏微分方程。

## 17.13 二元溶液与浓溶液

第 11.4 节已表明，即使通电流时，二元电解质的浓度也服从对流扩散方程，此时应采用电解质的扩散系数 $D$（见方程 11.21 和 11.22）。这意味着本章的许多结果应当适用于二元电解质。但有两点差异必须牢记：其一，如上所述，$D$ 出现在对流扩散方程中；其二，即使在极限电流下，电迁移对电流密度仍有相当大的贡献。对于阳离子的沉积，这一点体现在电流密度与电极处浓度导数之间的关系式 11.27 中（另见习题 11.2 和 11.3）。

此外，欧姆电位降在二元溶液中的重要性远大于在含支持电解质的溶液中。这意味着，在电极其余各处达到极限电流之前，溶剂分解可能已在电极上的某一点开始。于是，电流–电位图上的极限电流平台便难以甚至无法分辨。

Levich[9]最早针对二元电解质中阳离子的沉积处理了旋转圆盘问题，其方程为

$$
i_{n} = -0.62 \frac{z_{+}\nu_{+}F c_{\infty}}{1 - t_{+}} \frac{D^{2/3}\Omega^{1/2}}{\nu^{1/6}} . \tag{17.97}
$$

Lingane 和 Kolthoff[65]已将生长汞滴的 Ilković 方程推广到二元电解质，所得结果为

$$
i_{n} = - \frac{z_{+}\nu_{+}F c_{\infty}}{1 - t_{+}} ( \frac{7D}{3\pi t} )^{1/2}, \tag{17.98}
$$

该式同样是针对阳离子的沉积。$^{*}$ 对于自由对流条件下由二元电解质向垂直电极沉积阳离子的情形，平均极限电流密度可由下式给出：

$$
i_{avg} = -C \frac{z_{+}\nu_{+}F D c_{\infty}}{1 - t_{+}} [ \frac{g(\rho_{\infty} - \rho_{0})}{\rho_{\infty}D\nu L} ]^{1/4}, \tag{17.99}
$$

其中 C 取自表 17.2，此时 Sc $= v/D$ 。在所有这些方程中， $c_{\infty}$ 均为电解质的本体浓度， $v_{+}c_{\infty}$ 则为反应阳离子的本体浓度。

适用于稀溶液的输运理论已富有成效地应用于电化学体系。然而应当指出，适用于浓溶液和多组分输运的方程已经具备，并已在第 12 章中导出。单盐溶液的输运理论比较简单，已用于旋转圆盘电极上的电沉积[66, 67]以及从静止溶液中的沉积[68]。此外，这类溶液的输运性质在文献中常可查到（参见第 14 章）。

多组分输运理论可以用于某些简单几何形状，这类情形需要对浓度分布的常微分方程进行数值求解。然而在大多数情况下，所需的全部输运性质数据并不完整[69]，因而无法进行严格处理。

在本章中，溶液的性质（$\rho, v, D_{i}$ 等）在很大程度上按常数处理。由于这些性质与组成有关，上述处理并不完全成立。然而，这种常数性质解仍有可取之处。一旦计入性质的变化，就必须针对每一种具体情况求数值解；这意味着要对每一个电解体系的每一个特定浓度差和温度分别求解。人们可以编纂出一部结果大全，但其普遍意义不大。相比之下，常数性质解要简单得多，行为近似正确，而且能更清楚地显示各种物理现象的后果。它们说明了传热与传质之间的类比关系，并使结果可用于这两个领域。总的来说，从教学的角度看，常数性质解更为可取。对常数性质解所作的经验或理论修正必须相当简单，才可能具有长久价值。（当然，确定并解释性质如何随组成变化，是极受关注的重要课题。）

于是，人们采用具有最佳平均性质的常数性质解。所幸有理由相信，例如用极限电流下的旋转圆盘电极测得的积分扩散系数，尽管扩散层中存在电迁移[70]、且输运性质随扩散层中的组成而变化[34]，也仍然适用于其他几何形状。同样，滴汞极谱法中的积分扩散系数，应当与在静止毛细管末端于极限电流下用相应电极测得的数值相同。这种可能性将在第 14.4 节中讨论。

## 习题

17.1 环隙内层流中传质的对流扩散方程由方程 17.20 给出。以下分析中忽略轴向扩散项。速度分布由 $v_{z} = Cr^{2} + B\ln r + A$ 给出。

可以选择常数 $A$ 和 $B$，使得速度在 $r = \kappa R$ 和 $r = R$ 处为零：

$B = -C R^{2}(\frac{1 - \kappa^{2}}{\ln(1/\kappa)})$，$A = C R^{2}(-1 + \frac{1 - \kappa^{2}}{\ln(1/\kappa)}\ln R)$。

环隙内的平均速度则为 $⟨ v⟩ = \frac{C R^{2}}{2}(\frac{1 - \kappa^{2}}{\ln(1/\kappa)} - 1 - \kappa^{2})$。

(a) 证明外壁 $r = R$ 附近的速度分布可表示为

$$
v_{z} = \beta_{0}y[1 - \gamma_{0}\frac{y}{R} + O(\frac{y^{2}}{R^{2}})],
$$

其中 $y = R - r$ 为距壁面的距离，且

$$
\beta_{0} = \frac{4⟨ v⟩}{(1 - \kappa)R}\phi_{0}, \quad \phi_{0} = \frac{1 - \kappa}{2}\frac{1 - \kappa^{2} - 2\ln(1/\kappa)}{1 - \kappa^{2} - (1 + \kappa^{2})\ln(1/\kappa)}, \quad 2\gamma_{0} = -\frac{1 - \kappa^{2} + 2\ln(1/\kappa)}{1 - \kappa^{2} - 2\ln(1/\kappa)}.
$$

(b) 证明内壁 $r = \kappa R$ 附近的速度分布可表示为

$$
v_{z} = \beta_{i}y[1 - \gamma_{i}\frac{y}{R} + O(\frac{y^{2}}{R^{2}})],
$$

其中 $y = r - \kappa R$ 为距壁面的距离，且

$$
\beta_{i} = \frac{4⟨ v⟩}{(1 - \kappa)R}\phi_{i}, \quad \phi_{i} = \frac{\kappa - 1}{2\kappa}\frac{1 - \kappa^{2} - 2\kappa^{2}\ln(1/\kappa)}{1 - \kappa^{2} - (1 + \kappa^{2})\ln(1/\kappa)}, \quad 2\kappa\gamma_{i} = \frac{1 - \kappa^{2} + 2\kappa^{2}\ln(1/\kappa)}{1 - \kappa^{2} - 2\kappa^{2}\ln(1/\kappa)}.
$$

(c) 通过替换 $\eta = y(\frac{\beta_{i}}{9D_{i}z})^{1/3}$，$Z = (\frac{9z D_{i}}{\beta_{i}R^{3}})^{1/3}$，$\Theta = \frac{c_{i} - c_{0}}{c_{b} - c_{0}}$，将内电极附近扩散层的对流扩散方程转换为 $3\eta[1 - \gamma_{i}\eta Z + O(\eta^{2}Z^{2})](Z\frac{\partial\Theta}{\partial Z} - \eta\frac{\partial\Theta}{\partial\eta}) = \frac{\partial^{2}\Theta}{\partial\eta^{2}} + \frac{Z}{\kappa + \eta Z}\frac{\partial\Theta}{\partial\eta}$。

该方程的边界条件为：$\eta = 0$ 处 $\Theta = 0$，$\eta = \infty$ 处 $\Theta = 1$。

(d) 假设解的形式为 $\Theta = \Theta_{0}(\eta) + Z\Theta_{1}(\eta) + O(Z^{2})$ 。

将这一形式代入 (c) 部分的方程，按 $Z$ 的小值展开，并令 $Z$ 的各次幂的系数为零，即可证明 $\Theta_{0}$ 与 $\Theta_{1}$ 满足方程 $\Theta_{0}^{''} + 3\eta^{2}\Theta_{0}^{′} = 0$。

$\Theta_{1}^{''} + 3\eta^{2}\Theta_{1}^{′} - 3\eta\Theta_{1} = (3\gamma_{i}\eta^{3} - \frac{1}{\kappa})\Theta_{0}^{′}$。

(e) 证明第 (d) 部分方程的适当解为 $\Theta_{0} = \frac{1}{\Gamma(4/3)}\int_{0}^{\eta}e^{-x^{3}}d x$，$\Theta_{1} = \frac{\gamma_{i}/5}{\Gamma(4/3)}\eta^{2}e^{-\eta^{3}} - \frac{2\gamma_{i} - 5/\kappa}{10\Gamma(4/3)}\eta\int_{\eta}^{\infty}e^{-x^{3}}d x$，从而得到 $\Theta_{0}^{′}(0) = \frac{1}{\Gamma(4/3)}$ 和 $\Theta_{1}^{′}(0) = -\frac{2\gamma_{i} - 5/\kappa}{10}$。

(f) 证明内电极的平均 Nusselt 数为

$$
Nu_{avg} = 1.6151(\frac{\phi_{i}ReScd_{e}}{L})^{1/3} - (1 - \kappa)\frac{2\gamma_{i} - 5/\kappa}{5} - O((\frac{L}{d_{e}ReSc})^{1/3}).
$$

(g) 用类似方法证明外电极的平均 Nusselt 数为

$$
Nu_{avg} = 1.6151(\frac{\phi_{0}ReScd_{e}}{L})^{1/3} - (1 - \kappa)\frac{2\gamma_{0} + 5}{5} + O((\frac{L}{d_{e}ReSc})^{1/3}).
$$

(h) 证明当 $\kappa$ 趋近于 1 时，$\gamma_{i}$ 和 $\gamma_{0}$ 都趋近于 $1/(1 - \kappa)$，两平面电极之间流动的平均 Nusselt 数可表示为

$$
Nu_{avg} = 1.8488(\frac{ReScd_{e}}{L})^{1/3} - 0.4 + O((\frac{L}{d_{e}ReSc})^{1/3}).
$$

估计 $L = 0.005ReScd_{e}$ 时方程 17.58 中的误差。

(i) 证明当 $\kappa$ 趋近于零时 $\gamma_{0}$ 趋近于 $1/2$，且圆管内流动的平均 Nusselt 数可表示为

$$
Nu_{avg} = 1.6151(\frac{ReScd_{e}}{L})^{1/3} - 1.2 + O((\frac{L}{d_{e}ReSc})^{1/3}).
$$

（比较方程 17.45。）

(j) 证明当 $\kappa$ 趋近于零时，$\gamma_{i}$ 趋近于 $1/2\kappa$，$\phi_{i}$ 趋近于 $1/2\kappa\ln(1/\kappa)$。

讨论 $\kappa$ 较小时方程 17.55 的误差行为。

17.2 利用靠近圆盘处的速度分布推导方程 17.15。注意 $\Gamma(4/3) = 0.89298$ 和 $\Gamma(5/3) = 0.90275$ 。

17.3 证明：当无量纲变量 $\xi$ 由 $\xi = z(\frac{a\nu}{3D_{i}})^{1/3}\sqrt{\frac{\Omega}{\nu}} = \zeta(\frac{a S c}{3})^{1/3}$ 给出时，高 Schmidt 数下旋转圆盘附近扩散层中的浓度分布如图 17.1 所示。

图 17.1 给出方程 17.66 的曲线。

17.4 第 11.4 节已表明，二元电解质同样遵循以电解质扩散系数 $D$ 表示的对流扩散方程。证明：若纵坐标取为 $\frac{-i_{n}t_{-}}{z_{+}\nu_{+}F(c_{\infty} - c_{0})\sqrt{\nu\Omega}}$，横坐标取为 $v/D$，则图 17.3 适用于由这种溶液在旋转圆盘上沉积金属离子（见方程 11.27）。电解质的浓度 $c$ 在电极表面取为 $c_{0}$，在本体溶液中取为 $c_{\infty}$。

17.5 利用第 17.6 节的推导，证明嵌入旋转绝缘圆盘内、内半径为 $r_{1}$ 的环形电极，其极限电流密度为 $i_{n} = 0.62045\frac{n F c_{\infty}}{s_{i}}\sqrt{\Omega\nu}(\frac{D_{i}}{\nu})^{2/3}\frac{r}{(r^{3} - r_{1}^{3})^{1/3}}$。

17.6 (a) 证明长度为 $L$ 且服从方程 17.67 的二维电极的平均电流密度为 $i_{avg} = \frac{n F c_{\infty}}{6L s_{i}\Gamma(4/3)}[9D_{i}\int_{0}^{L}\sqrt{\beta}d x]^{2/3}$。

使用该式以及 $\beta = 6⟨ v⟩/h$ 得到方程 17.58。

(b) 证明服从方程 17.72 的轴对称电极的总电流为

$$ I = \frac{n F c_{\infty}}{s_{i}\Gamma(4/3)}\frac{\pi}{3}[9D_{i}\int_{0}^{L}\mathcal{R}\sqrt{\mathcal{R}\beta}d x]^{2/3}. $$

(c) 证明服从方程 17.92 的轴对称电极的总电流为

$$ I = 1.341\frac{n F D_{i}c_{\infty}}{s_{i}}[\frac{g(\rho_{\infty} - \rho_{0})}{\rho_{\infty}D_{i}\nu}]^{1/4}\pi[\int_{0}^{L}(\mathcal{R}^{4}\sin\epsilon)^{1/3}d x]^{3/4}. $$

17.7 写出 $y = 0$ 处的 $(1/c_{\infty})\partial c_{i}/\partial y$，即可由支持电解质溶液的结果推出二元电解质的极限电流表达式。将 $D_{i}$ 换为 $D$ 后，同一表达式必定适用于二元电解质在 $y = 0$ 处的 $(1/c_{\infty})\partial c/\partial y$。按此做法，可以证明方程 17.99 是二元电解质向垂直电极自由对流的正确表达式，并可证明旋转圆柱体系中二元电解质阳离子沉积的极限电流密度为

$$ i_{n} = -\frac{z_{+}\nu_{+}F D c_{\infty}}{1 - t_{+}}\frac{0.0791}{d_{R}}(\frac{\Omega d_{R}^{3}}{2\nu d_{L}})^{0.70}(\frac{\nu}{D})^{0.356}. $$

17.8 方程 17.95 涉及 Stieltjes 积分，或许应写成

$$ \frac{\partial c_{i}}{\partial y}|_{y=0} = -\frac{\sqrt{\mathcal{R}\beta}}{\Gamma(4/3)}\int_{x_{0}=0}^{x_{0}=x}\frac{d c_{0}}{(9D_{i}\int_{x_{0}}^{x}\mathcal{R}\sqrt{\mathcal{R}\beta}d x)^{1/3}}. $$

假设 $c_{0}$ 在 $r = 0$ 处由 $c_{\infty}$ 不连续地降为 0，据此推导旋转圆盘的 Levich 公式。（对于旋转圆盘，$\mathcal{R} = r$ 且 $\beta = a\Omega r\sqrt{\Omega/\nu}$。）假设 $c_{0}$ 在 $r = r_{1}$ 处由 $c_{\infty}$ 不连续地降为 0，而在其他位置 $d c_{0}/d x = 0$，据此推导习题 17.5 的结果。

17.9 平桨叶轮用于搅拌静止平面上方的溶液，从而形成旋流。该流动在平面上方一定距离处旋转，因而具有径向（离心）压力梯度，中心处压力较低。紧邻静止平面的流体无法以同样快的速度旋转，于是压力梯度驱使流体在平面附近向内流动。径向流动还在远离静止平面处产生轴向流动。平面表面的速度导数可表示为 $\frac{\partial v_{r}}{\partial z}|_{z=0} = -Ar$，$\frac{\partial v_{\theta}}{\partial z}|_{z=0} = Br$，其中 $A$ 为正的常数，与平面上方流体的运动黏度和转速有关。半径为 $r_{0}$ 的圆盘电极嵌入该平面，并与上述离心流动同心。静止平面的其余部分为绝缘面。

我们希望研究在圆盘电极上反应的一种物种的极限电流分布。

(a) 写出电解液中圆盘电极上扩散层所需求解的控制微分方程。务必说明所用的坐标系，并对速度分布作相应的代换。

(b) 对 (a) 部分的微分方程应施加哪些边界条件？

(c) 求出圆盘电极上极限电流密度分布的定量表达式。

(d) 定性描述圆盘电极上极限电流密度的分布。它是均匀的还是不均匀的？

17.10 关于图 17.3 曾指出，扩散系数可由旋转圆盘电极上的极限电流密度通过作图求得，而无需试错计算。按照 Bruckenstein 的做法[71]，证明当方程 17.15（适用于高 Schmidt 数）适用时，如何由极限电流密度解析地求得扩散系数。

17.11 拟在极限电流下于内径为 $0.05\,\text{cm}$ 的管子内壁上电沉积，从氯化钠溶液中除去少量汞离子。汞浓度将从 5 ppm 降至 0.002 ppm。每个管中的平均流速为 $0.15\,\text{cm/s}$ ，对电极位于管状电极的上游。汞的摩尔质量为 $200.59\,\text{g/mol}$ 。

(a) 在本情形下，管内是否会出现充分发展的层流？

(b) 为满足设计要求，管子应有多长？汞离子的扩散系数可取为 $8.5 \times 10^{-6} cm^{2}/s$ 。

(c) 假设不发生副反应，流入每个管道的电流是多少？管道单位截面积上的电流密度又是多少？原则上，要回答第 (c) 部分，是否需要知道第 (b) 部分的答案？

(d) 讨论这个电极中发生副反应的可能性。

17.12 在脉冲电镀装置中，扩散层可近似为厚度为 $\delta$ 的静止区域。反应物在该区域内仅靠扩散传质（电迁移可忽略）。

持续时间为 $\tau_{1} = 1$ s 的无电流时段与持续时间为 $\tau_{2} = 0.1$ s、其间在极限电流条件下进行电镀的时段交替出现。画出你所预期的电流密度随时间的变化，并在草图上标出若电极始终维持在极限电流下所能达到的稳定极限电流密度的大小。为该稳定极限电流密度提出一个公式。在脉冲电镀条件下，将按全部时间平均的极限电流密度与稳定极限电流密度作比较；再将按脉冲的 $\tau_{2}$ 时间平均的极限电流密度与稳定极限电流密度作比较。（仅作定性比较。）

17.13 某水溶液含 $0.02\,\text{M}$ 铁氰化钾和 $0.05\,\text{M}$ 亚铁氰化钾 $K_{4}Fe(C N)_{6}$，支持电解质为 $1\,\text{M}$ 氢氧化钠。

(a) 估计在该溶液中以 $600\,\text{rpm}$（$10\,\text{Hz}$）旋转的圆盘电极上，铁氰根离子阴极还原的极限电流密度。

(b) 在 (a) 部分的极限电流条件下，估算电极表面处亚铁氰根离子的浓度。

本题假设稀溶液理论适用，温度为 $25^\circ\text{C}$，溶液的运动黏度为 $0.01\,\text{cm}^{2}$/s。

17.14 描述估计在氧饱和海水中旋转的铜圆盘的腐蚀速率所依据的原理和方法。

## 符号说明

- a 0.51023

- $c_{i}$ 物种 $i$ 的浓度，$mol/cm^{3}$

- $d_{e}$ 环形间隙的当量直径，$\text{cm}$

- $D$ 电解质的扩散系数， $cm^{2}/s$

- $D_{i}$ 物种 $i$ 的扩散系数，$cm^{2}/s$

- $F$ 法拉第常数，$96,487\,\text{C/mol}$

- $g$ 重力加速度， $cm/s^{2}$

- Gr 格拉斯霍夫数

- $h$ 流道壁之间的距离，$\text{cm}$

- $H$ 旋转圆盘的无量纲法向速度

- $i_{n}$ 电极上电流密度的法向分量，$A/cm^{2}$

- J 转移到壁面的物质的量，$\text{mol/s}$

- $L$ 电极长度，$\text{cm}$

- $m$ 汞的体积流率，$cm^{3}/s$

- $M_{k}$ 格拉茨级数中的系数

- $n$ 电极反应中转移的电子数

- $N_{i}$ 物种 $i$ 的通量密度，$mol/cm^{2}\cdot s$

- Nu Nusselt 数

- O 数量级

- Pe Péclet 数

- $r$ 径向位置坐标，$\text{cm}$

- $r_{0}$ 生长中汞滴的半径，$\text{cm}$

- $R$ 外圆柱形电极的半径，$\text{cm}$

- $R_{k}$ Graetz 函数

- Re 雷诺数

- $\mathcal{R}$ 确定轴对称物体表面位置的量，$\text{cm}$

- $s_{i}$ 电极反应中物种 $i$ 的化学计量系数

- Sc 施密特数

- $t$ 时间， $s$

- $t_{+}$ 阳离子迁移数

- $T$ 汞滴寿命，$s$

- $v$ 流体速度，$\text{cm/s}$

- $⟨ v⟩$ 平均速度，$\text{cm/s}$

- $x$ 沿电极表面测量的距离，$\text{cm}$

- $y$ 距表面的法向距离，$\text{cm}$

- $z$ 圆柱坐标系中的轴向距离，$\text{cm}$

- $z_{i}$ 物种 $i$ 的电荷数

- $\beta$ 固体电极处的速度导数，$s^{-1}$

- $\gamma$ 汞滴生长速率常数，$cm/s^{1/3}$

- $\Gamma(4/3)$ 0.89298，即 $4/3$ 的伽马函数

- $\epsilon$ 表面法线与竖直方向之间的夹角，$\text{rad}$

- $\zeta$ 旋转圆盘或 Graetz 问题的无量纲轴向距离（见方程 15.25 或

17.23）

- $\eta$ Lévêque 解的相似变量

- $\Theta$ 无量纲浓度

- $\kappa$ 内圆柱与外圆柱的半径比

- $\lambda_{k}$ 格拉茨问题的特征值

- $v$ 运动黏度，$cm^{2}/s$

- $v_{+}$ 一个电解质分子解离所产生的阳离子数

- $\xi$ 无量纲径向距离

- $\xi$ 无量纲相似变量（见方程 17.65 和 17.71）

- $\rho$ 密度， $g/cm^{3}$

- $\phi$ 表面的无量纲速度导数

- $\Omega$ 旋转速度， $\text{rad/s}$

- 下标

- avg 平均值

- $b$ 入口

- 0 在电极表面处

- $\infty$ 在本体溶液中

## 参考文献

1. $R$. Byron Bird, Warren $E$ Stewart, and Edwin $N$. Lightfoot, Transport Phenomena, 2nd edition (New York: John Wiley, 2002).

2. W. $M$. Kays, Convective Heat and Mass Transfer (New York: McGraw-Hill, 1966).

3. Veniamin $G$. Levich, Physicochemical Hydrodynamics (Englewood Cliffs, NJ: Prentice-Hall, 1962).

4. Hermann Schlichting, Boundary-Layer Theory (New York: McGraw-Hill, 1979).

5. C. W. Tobias, $M$. Eisenberg, and C. $R$. Wilke, “Diffusion and Convection in Electrolysis: a Theoretical Review,” Journal of the Electrochemical Society, 99 (1952), 359C-365C.

6. Wolf Vielstich, “Der Zusammenhang zwischen Nernstscher Diffusionsschicht und Prandtischer Strömungsgrenzschicht,” Zeitschrift für Elektrochemie, 57 (1953), 646-655.

7. $N$. Ibl, “Probleme des Stofftransportes in der angewandten Elektrochemie,” Chemieingenieur-Technik, 35 (1963), 353-361.

8. A. C. Riddiford, “The Rotating Disk System,” Advances in Electrochemistry and Electrochemical Engineering, 4 (1966), 47-116.

9. $B$. Levich “The Theory of Concentration Polarization,” Acta Physicochimica URSS, 17 (1942), 257-307.

10. Carl Wagner, “Heat Transfer from a Rotating Disk to Ambient Air,” Journal of Applied Physics, 19 (1948), 837-839.

11. $E. M$. Sparrow and J. $L$. Gregg, “Heat Transfer from a Rotating Disk to Fluids of Any Prandtl Number,” Journal of Heat Transfer, 81C (1959), 249-251.

12. John Newman, “Schmidt Number Correction for the Rotating Disk,” Journal of Physical Chemistry, 70 (1966), 1327-1328.

13. J. Newman, “Transport Processes in Electrolytic Solutions,” in C. W. Tobias, ed., Advances in Electrochemistry and Electrochemical Engineering, Vol. 5 (Wiley, 1967).

14. $D$. P. Gregory and A. C. Riddiford, “Transport to the Surface of a Rotating Disc,” Journal of the Chemical Society (1956), 3756-3764.

15. William $H$. Smyrl and John Newman, “Limiting Current on a Rotating Disk with Radial Diffusion,” Journal of the Electrochemical Society, 118 (1971), 1079-1081.

16. A. $N$. Frumkin and $L. I$. Nekrasov, “O kol’tsevom Diskovom Elektrode,” Doklady Akademii Nauk SSSR, 126 (1959), 115-118.

17. Yu. $B$. Ivanov and $V. G$. Levich, “Izuchenie nestoˇıkikh promezhutochnykh produktov elektrodnykh reaktsiˇı $s$ pomoshch’yu vrashchayushchegosya diskovogo elektroda,” Doklady Akademii Nauk SSSR, 726 (1959), 1029-1032.

18. W. J. Albery and $S$. Bruckenstein, “Ring-Disc Electrodes. Part 2. Theoretical and Experimental Collection Efficiences,” Transactions of the Faraday Society, 62 (1966), 1920-1931.

19. William $H$. Smyrl and John Newman. “Ring-Disk and Sectioned Disk Electrodes,” Journal of the Electrochemical Society, 119 (1972), 212-219.

20. $L$. Graetz, “Ueber die Wärmeleitungsfahigkeit von Flüssigkeiten,” Annalen der Physik und Chemie, 18 (1883), 79-94, 25 (1885), 337-357.

21. Wilhelm Nusselt, “Die Abhängigkeit der Wärmeübergangszahl von der Rohrlänge,” Zeitschrift des Vereines deutscher Ingenieure, 54 (1910), 1154-1158.

22. George Martin Brown, “Heat or Mass Transfer in a Fluid in Laminar Flow in a Circular or Flat Conduit,” AIChE Journal, 6 (1960), 179-183.

23. $M$. A. Lévêque, “Les Lois de la Transmission de Chaleur par Convection,” Annales des Mines, Memoires, ser. 12, 13 (1928), 201-299, 305-362, 381-415.

24. John Newman, “Extension of the Lévêque Solution,” Journal of Heat Transfer, 91C (1969), 177-178.

25. John Newman, “The Fundamental Principles of Current Distribution and Mass Transport in Electrochemical Cells,” in Allen J. Bard, ed., Electroanalytical Chemistry, Vol. 6 (New York: Marcel Dekker, 1973), pp. 187-352.

26. C. $S$. Lin, $E. B$. Denton, $H. S$. Gaskill, and $G. L$. Putnam, “Diffusion-Controlled Electrode Reactions,” Industrial and Engineering Chemistry, 43 (1951), 2136-2143.

27. W. $L$. Friend and A. $B$. Metzner, “Turbulent Heat Transfer Inside Tubes and the Analogy Among Heat, Mass, and Momentum Transfer,” AIChE Journal, 4 (1958), 393-402.

28. $T. K$. Ross and A. A. Wragg, “Electrochemical Mass Transfer Studies in Annuli,” Electrochimica Acta, 70 (1965), 1093-1106.

29. P. Van Shaw, $L$. Philip Reiss, and Thomas J. Hanratty, “Rates of Turbulent Transfer to a Pipe Wall in the Mass Transfer Entry Region,” AIChE Journal, 9 (1963), 362-364.

30. Ch. W. Tobias and $R. G$. Hickman, “Ionic Mass Transport by Combined Free and Forced Convection,” Zeitschrift für physikalische Chemie (Leipzig), 229 (1965), 145-166.

31. $T. H$. Chilton and A. P. Colburn, “Mass Transfer (Absorption) Coefficients. Prediction from Data on Heat Transfer and Fluid Friction,” Industrial and Engineering Chemistry, 26 (1934), 1183-1187.

32. Davis W. Hubbard and $E. N$. Lightfoot, “Correlation of Heat and Mass Transfer Data for High Schmidt and Reynolds Numbers,” Industrial and Engineering Chemistry Fundamentals, 5 (1966), 370-379.

33. $M$. J. Lighthill, “Contributions to the Theory of Heat Transfer through a Laminar Boundary Layer,” Proceedings of the Royal Society, A202 (1950), 359-377.

34. Andreas Acrivos, “Solution of the Laminar Boundary Layer Energy Equation at High Prandtl Numbers,” Physics of Fluids, 3 (1960), 657-658.

35. Milton Abramowitz and Irene A. Stegun, eds., Handbook of Mathematical Functions, (Washington, D.C.: National Bureau of Standards, 1964), $p$. 320.

36. Schlichting, op. cit., $p$. 235.

37. Ibid., $p$. 139.

38. J. C. Bazán and A. J. Arvía, “Ionic Mass Transfer in the Electrolysis of Flowing Solutions: the Electrodeposition of Copper under Mass-Transfer Control on Tubular Electrodes,” Electrochimica Acta, 9 (1964), 17-30.

39. J. C. Bazán and A. J. Arvía, “Ionic Mass Transfer in Flowing Solutions: Electrochemical Reactions under Ionic Mass-Transfer Rate Control on Cylindrical Electrodes,” Electrochimica Acta, 9 (1964), 667-684.

40. $G$. Wranglén and O. Nilsson, “Mass Transfer under Forced Laminar and Turbulent Convection at Horizontal Plane Plate Electrodes,” Electrochimica Acta, 7 (1962), 121-137.

41. $H$. Schlichting, Boundary-Layer Theory, 1968, $p$. 501.

42. $M$. Eisenberg, C. W. Tobias, and C. $R$. Wilke, “Ionic Mass Transfer and Concentration Polarization at Rotating Electrodes,” Journal of the Electrochemical Society, 101 (1954), 306-319.

43. A. J. Arvia and J. $S$. W. Carrozza, “Mass Transfer in the Electrolysis of $CuSO_{4}-H_{2}S O_{4}$ in Aqueous Solutions under Limiting Current and Forced Convection Employing a Cylindrical Cell with Rotating Electrodes,” Electrochimica Acta, 7 (1962), 65-78.

44. Donald Coles, “Transition in Circular Couette Flow,” Journal of Fluid Mechanics, 21 (1965), 385-425.

45. $E$. Mattsson and J. O’M Bockris, “Galvanostatic Studies of the Kinetics of Deposition and Dissolution in the Copper $+$ Copper Sulphate System,” Transactions of the Faraday Society, 55 (1959), 1586-1601.

46. $D$. Ilkovicˇ, “Polarographie Studies with the Dropping Mercury Kathode. Part XLIV. The Dependence of Limiting Currents on the Diffusion Constant, on the Rate of Dropping and on the Size of Drops,” Collection of Czechoslovak Chemical Communications, 6 (1934), 498-513.

47. $D$. Ilkovicˇ, “Sur la valeur des courants de diffusion observés dans l’électrolyse à l’aide de l’électrode a gouttes des mercure: Étude polarographique,” Journal de Chimie Physique, 55 (1938), 129-135.

48. $D$. Mac Gillavry and $E. K$. Rideal, “On the Theory of Limiting Currents. $I$. Polarographie Limiting Currents,” Recueil des Travaux Chimiques des Pays-Bas, 56 (1937), 1013-1021.

49. Jaroslav Koutecký, “Correction for Spherical Diffusion to the Ilkovicˇ Equation,” Czechoslovak Journal of Physics, 2 (1953), 50-55.

50. John Newman, “The Koutecký Correction to the Ilkovicˇ Equation,” Journal of Electroanalytical Chemistry and Interfacial Electrochemistry, 15 (1967), 309-312.

51. $N$. Ibl, “The Use of Dimensionless Groups in Electrochemistry,” Electrochimica Acta, 1 (1959), 117-129.

52. C. $R$. Wilke, $M$. Eisenberg, and C. W. Tobias, “Correlation of Limiting Currents under Free Convection Conditions ,” Journal of the Electrochemical Society, 100 (1953), 513-523.

53. $M. G$. Fouad and $N$. Ibl, “Natural Convection Mass Transfer at Vertical Electrodes under Turbulent Flow Conditions,” Electrochimica Acta, 3 (1960), 233-243.

54. $G$. Schütz, “Natural Convection Mass-transfer Measurements on Spheres and Horizontal Cylinders by an Electrochemical Method,” International Journal of Heat and Mass Transfer, 6 (1963), 873-879.

55. Simon Ostrach, “An Analysis of Laminar Free-Convection Flow and Heat Transfer about a Flat Plate Parallel to the Direction of the Generating Body Force,” , Report 1111. Thirty-Ninth Annual Report of the National Advisory Commitee for Aeronautics, 1953, including Technical Reports Nos. 1111 to 1157 (Washington, DC: US Government Printing Office, 1955).

56. $E. M$. Sparrow and J. $L$. Gregg, “Details of Exact Low Prandlt Number Boundary Layer Solutions for Forced and for Free Convection,” NASA Memo 2-27-59E (1959).

57. $E$. J. LeFevre, “Laminar Free Convection from a Vertical Plane Surface,” Actes, IX Congrès International de Mécanique Appliquée (Brussels), 4 (1957), 168-174.

58. Andreas Acrivos, “A Theoretical Analysis of Laminar Natural Convection Heat Transfer to Non-Newtonian Fluids,” A.l.Ch.E. Journal, 6 (1960), 584-590.

59. $E$. J. Fenech and C. W. Tobias, “Mass Transfer by Free Convection at Horizontal Electrodes,” Electrochimica Acta, 2 (1960), 311-325.

60. Andreas Acrivos, “On the combined effect of forced and free convection heat transfer in laminar boundary layer flows,” Chemical Engineering Science, 21 (1966), 343-352.

61. $D$. A. Frank-Kamenetskiˇı, Diffusion and Heat Exchange in Chemical Kinetics, translated by $N$. Thon (Princeton, NJ: Princeton University Press, 1955).

62. Andreas Acrivos and Paul $L$. Chambré, “Laminar Boundary Layer Flows with Surface Reactions,” Industrial and Engineering Chemistry, 49 (1957), 1025-1029.

63. Daniel $E$. Rosner, “Reaction Rates on Partially Blocked Rotating Disks-Effect of Chemical Kinetic Limitations,” Journal of the Electrochemical Society, 113 (1966), 624-625.

64. Daniel $E$. Rosner, “Effects of convective diffusion on the apparent kinetics of zeroth order surface-catalysed chemical reactions,” Chemical Engineering Science, 21 (1966), 223-239.

65. James J. Lingane and $I. M$. Kolthoff, “Fundamental Studies with the Dropping Mercury Electrode. II. The Migration Current,” Journal of the American Chemical Society, 61 (1939), 1045-1051.

66. J. Newman and $L$. Hsueh, “The Effect of Variable Transport Properties on Mass Transfer to a Rotating Disk,” Electrochimica Acta, 12 (1967), 417-427.

67. $L$. Hsueh and J. Newman, “Mass Transfer and Polarization at a Rotating Disk Electrode,” Electrochimica Acta, 12 (1967), 429-438.

68. $L$. Hsueh and J. Newman, “Concentration Profile at the Limiting Current in a Stagnant Diffusion Cell,” Electrochimica Acta, 16 (1971), 479-485.

69. Donald $G$. Miller, “Application of Irreversible Thermodynamics to Electrolyte Solutions. II. Ionic Coefficients $l_{i j}$ for Isothermal Vector Transport Processes in Ternary Systems,” Journal of Physical Chemistry, 71 (1967), 616-632.

70. John Newman, “The Effect of Migration in Laminar Diffusion Layers,” International Journal of Heat and Mass Transfer, 10 (1967), 983-997.

71. $S$. Bruckenstein, “Calculation of Diffusion Coefficients from Rotating Disk Electrode Data,” Journal of the Electrochemical Society, 122 (1975), 1215.
