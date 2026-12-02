# 第 15 章：流体力学

由于扩散通量和电迁移通量均相对于流体的平均速度表示，故传质计算需要预先或同时确定速度。在许多系统中，速度分布由动量方面的考虑决定。本章简要介绍流体的力学行为，更详细的内容可参阅文献。[1,2] 各种具体系统的速度分布将作为确定 $D$ 部分传质速率的依据。

## 15.1 质量与动量衡算

质量平均速度定义为

$$
\mathbf{v} = \frac{1}{\rho} \sum_{i}c_{i}M_{i}\mathbf{v}_{i}, \tag{15.1}
$$

其中 $c_{i}v_{i}$ 是组分 $i$ 的摩尔通量密度，$M_{i}$ 是摩尔质量，$\rho$ 是介质的密度。质量平均速度在流体力学中很有用，因为 $\rho v$ 既是流体中的质量通量密度，又是动量密度。质量守恒定律可写成如下微分形式

$$
\frac{\partial\rho}{\partial t} = -\nabla \cdot (\rho\mathbf{v}). \tag{15.2}
$$

将组分物料衡算方程 11.3 乘以摩尔质量 $M_{i}$ 并对所有组分求和，即可得到此方程。当密度在空间和时间上恒定时，方程 15.2 简化为

$$
\nabla \cdot \mathbf{v} = 0. \tag{15.3}
$$

对于稀的液体溶液，这通常是足够好的近似。

动量守恒定律可以用微分形式表示为

$$
\frac{\partial\rho\mathbf{v}}{\partial t} + \nabla \cdot (\rho\mathbf{v}\mathbf{v}) = \rho( \frac{\partial\mathbf{v}}{\partial t} + \mathbf{v} \cdot \nabla\mathbf{v}) = -\nabla p - \nabla \cdot \tau + \rho\mathbf{g}, \tag{15.4}
$$

其中 $p$ 是热力学压力，$\tau$ 是应力张量，$g$ 是重力加速度。此方程是牛顿第二运动定律的表述：流体微元的动量变化率等于所受的力。这里的力为压力梯度、流体中的应力和重力。应力散度之所以出现，是因为需要求净力，即流体微元两侧受力之差（参见图 11.1）。应力张量将在下一节讨论。

也可将其他力纳入动量平衡。若流体非电中性，则应在方程 15.4 右侧加上电场力

$$
\rho_{e}\mathbf{E} = \epsilon(\nabla \cdot \mathbf{E})\mathbf{E} = \epsilon(\nabla^{2}\Phi)\nabla\Phi. \tag{15.5}
$$

这一项通常被略去，因为电解质溶液可以极好地近似为电中性。然而，该结论是基于电场力量级很大这一事实得出的，并不能立即看出可以从动量平衡中略去电场力。这个问题将在第 15.5 节中重新讨论。在某些电化学系统中，磁力 $\mathbf{i} \times \mathbf{B}$ 也应包含在方程 15.4 的右侧。此处 $\mathbf{i}$ 是溶液中的电流密度，$\mathbf{B}$ 是磁感应强度（$Wb/m^{2}$）。磁场本身也可能源于系统中电流的流动。

对于密度恒定的流体，定义动态压力 $\mathcal{P}$ 可能更为方便

$$
\nabla \mathcal{P} = \nabla p - \rho\mathbf{g}. \tag{15.6}
$$

本质上，这个方程是从热力学压力中减去静水压力而得到动态压力，其变化与流体运动直接相关。

## 15.2 牛顿流体中的应力

应力 $\tau$ 与流体中的速度梯度有关。对于牛顿流体（大多数电解质溶液属于此类），其适当表达式为

$$
\tau = -\mu[\nabla\mathbf{v} + (\nabla\mathbf{v})^{*}] + \frac{2}{3} \mu\mathbf{I}\nabla \cdot \mathbf{v}, \tag{15.7}
$$

其中 $I$ 是单位张量，$\mu$ 是黏度，它是一种依赖于温度、压力和组成的输运性质。基本物理定律要求应力是对称的，而方程 15.7 中速度梯度的转置 $(\nabla v)^{*}$ 的存在正好保证了这一点。

具体而言，应力的一个对角元可写为

$$
\tau_{xx} = -2\mu \frac{\partial v_{x}}{\partial x} + \frac{2}{3} \mu\nabla \cdot \mathbf{v}, \tag{15.8}
$$

而非对角元则写为

$$
\tau_{xy} = \tau_{yx} = -\mu( \frac{\partial v_{x}}{\partial y} + \frac{\partial v_{y}}{\partial x} ). \tag{15.9}
$$

对于密度和黏度恒定的流体，将方程 15.7 代入方程 15.4，可得

$$
\frac{\partial\mathbf{v}}{\partial t} + \mathbf{v} \cdot \nabla\mathbf{v} = - \frac{1}{\rho} \nabla p + \nu\nabla^{2}\mathbf{v} + \mathbf{g}, \tag{15.10}
$$

其中 $\nu = \mu/\rho$ 是流体的运动黏度。这个方程被称为 Navier-Stokes 方程，在附录 $B$ 中用直角坐标系表示，在第 15.4 节中用圆柱坐标系表示。

## 15.3 边界条件

在固体表面上速度 $v$ 为零，更一般地说，界面处速度是连续的。电动现象（见第 9.1 节）中会出现例外，此时速度的不连续性与切向电场有关。不过，这一结论是在考虑分散双电层行为之后得到的；在详细分析中，速度仍是连续的。并非所有过程都需要考虑电动现象。

对于流体-流体界面，界面处的速度可能无法预先知道，此时必须考虑两相中切应力之间的关系。如果界面的质量可以忽略不计（见方程 7.6 下方的说明），则界面处的力必须平衡。在最简单的情形下，这意味着切向（剪切）应力是连续的。

设两相分别以上标 $\alpha$ 和 $\beta$ 表示，它们对界面施加的单位面积力分别为 $f^{\alpha}$ 和 $f^{\beta}$。这些力 $f$ 等于应力 $\tau$ 与界面单位法向量的乘积：

$$
\mathbf{f}^{\alpha} = \mathbf{n} \cdot \tau^{\alpha} + \mathbf{n}p^{\alpha} \tag{15.11}
$$

以及

$$
\mathbf{f}^{\beta} = -\mathbf{n} \cdot \tau^{\beta} - \mathbf{n}p^{\beta}, \tag{15.12}
$$

其中 $n$ 指向 $\beta$ 相。（应力 $\tau$ 在文献 [2] 中以各种坐标系给出。）

图 15.1 表示一个位于纸面内的面元。在 $x$ 方向上作力平衡可得

$$
(f_{x}^{\alpha} + f_{x}^{\beta})\Delta x\Delta z + \Delta z(\sigma|_{x+\Delta x} - \sigma|_{x}) = 0, \tag{15.13}
$$

其中 $\sigma$ 是界面张力（mN/m）。将上式除以 $\Delta x \Delta z$ 并令 $\Delta x$ 趋于零，可得

$$
f_{x}^{\alpha} + f_{x}^{\beta} + \frac{\partial\sigma}{\partial x} = 0. \tag{15.14}
$$

类似的方程也适用于 $z$ 方向。将两式合并，可得

$$
\mathbf{f}_{s}^{\alpha} + \mathbf{f}_{s}^{\beta} + \nabla_{s}\sigma = 0, \tag{15.15}
$$

其中 $\mathbf{f}_{s}^{\alpha}$ 和 $\mathbf{f}_{s}^{\beta}$ 表示 $f^{\alpha}$ 和 $f^{\beta}$ 在界面内的分量，$\nabla_{s}$ 表示表面梯度。

![Figure 15.1: Tangential forces on an interfacial element lying in the x, z plane. Source: Newman.[3] Copyright 1967. Reprinted with permission from John Wiley & Sons, Inc.](images/Figure_15_1.png)

力 $f^{\alpha}$ 和 $f^{\beta}$ 的切向部分本质上是粘性的；若界面张力与界面上的位置无关，则方程 15.15 表明切向粘性应力是连续的。

对于力平衡的法向分量，有

$$
f_{n}^{\alpha} + f_{n}^{\beta} = \sigma( \frac{1}{r_{1}} + \frac{1}{r_{2}} ), \tag{15.16}
$$

其中 $r_{1}$ 和 $r_{2}$ 是曲面的主曲率半径。法向分量 $f_{n}^{\alpha}$ 和 $f_{n}^{\beta}$ 既包括热力学压力 $p$，也包括法向粘性应力。方程 15.16 中曲率半径的符号应取得使液滴或气泡内部的压力大于外部压力。

表面动力学的这些内容将用于电毛细现象的处理（见第 10 章）。

方程 15.4 或 15.10 中只出现压力的梯度。因此，有时可以只用这一梯度求解问题，而始终无需压力本身；此时只需给定一个点的压力即可。

## 15.4 向旋转圆盘的流体流动

旋转圆盘电极在电化学研究中应用十分广泛，部分原因是其流体动力学条件已知，部分原因是实验装置小巧简单。旋转圆盘也是少数能够求得流体力学方程非平凡解的系统之一。

考察大圆盘绕通过其中心的轴旋转所引起的不可压缩流体的定常流动。为此采用圆柱坐标系 $r, \theta$ 和 $z$，其中 $z$ 为到圆盘的垂直距离，$r$ 为到旋转轴的径向距离。圆盘表面的速度为

$$
v_{r} = 0, v_{z} = 0, v_{\theta} = r\Omega. \tag{15.17}
$$

最后一个条件表明，旋转圆盘以角速度 $\Omega$（rad/s）带动邻近的流体一起转动。

由于旋转，存在离心效应，使流体有沿径向甩出的趋势。这会使速度的径向分量在表面处为零，在表面附近达到最大值，然后在离圆盘较远处又趋于零。为了补充沿径向流出的液体，速度必须有一个 $z$ 分量，把远处的流体带向圆盘。由此可得到流场的定性图像：其中没有任何一个速度分量为零。

在圆柱坐标系中，连续性方程 15.3 为[2]

$$
\frac{1}{r} \frac{\partial}{\partial r} (r v_{r}) + \frac{1}{r} \frac{\partial v_{\theta}}{\partial\theta} + \frac{\partial v_{z}}{\partial z} = 0, \tag{15.18}
$$

而运动方程 15.10 的各分量为[2]（$r$ 分量）

$$
\begin{aligned}
&\quad \frac{\partial v_{r}}{\partial t} + v_{r} \frac{\partial v_{r}}{\partial r} + \frac{v_{\theta}}{r} \frac{\partial v_{r}}{\partial\theta} - \frac{v_{\theta}^{2}}{r} + v_{z} \frac{\partial v_{r}}{\partial z} \\
&= - \frac{1}{\rho} \frac{\partial \mathcal{P}}{\partial r} + \nu[ \frac{\partial}{\partial r} ( \frac{1}{r} \frac{\partial}{\partial r} (r v_{r})) + \frac{1}{r^{2}} \frac{\partial^{2}v_{r}}{\partial\theta^{2}} - \frac{2}{r^{2}} \frac{\partial v_{\theta}}{\partial\theta} + \frac{\partial^{2}v_{r}}{\partial z^{2}} ],
\end{aligned} \tag{15.19}
$$

（$\theta$ 分量）

$$
\begin{aligned}
&\quad \frac{\partial v_{\theta}}{\partial t} + v_{r} \frac{\partial v_{\theta}}{\partial r} + \frac{v_{\theta}}{r} \frac{\partial v_{\theta}}{\partial\theta} + \frac{v_{r}v_{\theta}}{r} + v_{z} \frac{\partial v_{\theta}}{\partial z} \\
&= - \frac{1}{\rho} \frac{\partial \mathcal{P}}{\partial\theta} + \nu[ \frac{\partial}{\partial r} ( \frac{1}{r} \frac{\partial}{\partial r} (r v_{\theta})) + \frac{1}{r^{2}} \frac{\partial^{2}v_{\theta}}{\partial\theta^{2}} + \frac{2}{r^{2}} \frac{\partial v_{r}}{\partial\theta} + \frac{\partial^{2}v_{\theta}}{\partial z^{2}} ],
\end{aligned} \tag{15.20}
$$

（$z$ 分量）

$$
\begin{aligned}
&\quad \frac{\partial v_{z}}{\partial t} + v_{r} \frac{\partial v_{z}}{\partial r} + \frac{v_{\theta}}{r} \frac{\partial v_{z}}{\partial\theta} + v_{z} \frac{\partial v_{z}}{\partial z} \\
&= - \frac{1}{\rho} \frac{\partial \mathcal{P}}{\partial z} + \nu[ \frac{1}{r} \frac{\partial}{\partial r} (r \frac{\partial v_{z}}{\partial r} ) + \frac{1}{r^{2}} \frac{\partial^{2}v_{z}}{\partial\theta^{2}} + \frac{\partial^{2}v_{z}}{\partial z^{2}} ],
\end{aligned} \tag{15.21}
$$

其中采用了方程 15.6 中引入的动态压力 $\mathcal{P}$。在本题的轴对称定常流动条件下，这些方程中对 $t$ 和 $\theta$ 的导数均为零。

1921 年，von Kármán[4] 指出，通过寻求如下形式的解，可将这些偏微分方程化为常微分方程

$$
v_{\theta} = r g(z), v_{r} = r f(z), v_{z} = h(z), \mathcal{P} = \mathcal{P}(z), \tag{15.22}
$$

这是一种分离变量。将这些表达式代入方程 15.18 至 15.21，可得

$$
\begin{aligned}
2f + h' &= 0, \\
f^{2} - g^{2} + h f' &= \nu f'', \\
2 f g + h g' &= \nu g'', \\
\rho h h' + \mathcal{P}' &= \mu h'',
\end{aligned} \tag{15.23}
$$

其中撇号表示对 $z$ 求导。

边界条件为

$$
\begin{aligned}
h = f = 0, \quad g = \Omega \quad\quad\quad\text{at}\quad\quad z = 0. \\
f = g = 0 \quad\quad\quad\text{at}\quad\quad z = \infty.
\end{aligned} \tag{15.24}
$$

此外，需要在某一点指定 $\mathcal{P}$ 的值。

von Kármán 变换成功地将问题化为常微分方程。然而应当指出，该解并未考虑圆盘半径可能有限这一事实。实际上，这些边缘效应通常可以忽略，所得的解相当有用。[5]

剩余的参数 $v, \rho, \Omega$ 可以通过引入无量纲距离、无量纲速度和无量纲压力来消除，如下所示：

$$
\begin{aligned}
\zeta &= z\sqrt{\frac{\Omega}{\nu}} , \mathcal{P} = \mu\Omega \mathcal{P}, v_{\theta} = r\Omega G, \\
v_{r} &= r\Omega F, v_{z} = \sqrt{\nu\Omega}H.
\end{aligned} \tag{15.25}
$$

微分方程 15.23 化为

$$
\begin{aligned}
2F + H' &= 0, \\
F^{2} - G^{2} + H F' &= F'', \\
2 F G + H G' &= G'', \\
H H' + \mathcal{P}' &= H'',
\end{aligned} \tag{15.26}
$$

其中撇号现在表示对 $\zeta$ 求导。边界条件为

$$
\begin{aligned}
H = F = 0, \quad G = 1 \quad\quad\quad\text{at}\quad\quad \zeta = 0. \\
F = G = 0 \quad\quad\quad\text{at}\quad\quad \zeta = \infty.
\end{aligned} \tag{15.27}
$$

由于这些方程是非线性的，因此看来有必要用数值方法求解。Cochran[6] 最初对 $\zeta$ 的小值和 $\zeta$ 的大值分别作级数展开来求解这些方程，然后调整级数中的未知系数，直到两组级数在某个中间的 $\zeta$ 值处相互吻合。然而，用直接数值方法求解耦合的非线性常微分方程相当简单（见附录 C）。方程 15.26 在条件 15.27 下的解如图 15.2 所示。确定速度分布后，对式 15.26 的最后一式积分即可得到压力：

$$
P = P(0) + H' - \frac{1}{2} H^{2}. \tag{15.28}
$$

速度的法向分量 $v_{z}$ 对于计算向旋转圆盘的传质速率十分重要（见第 17.2 节）。在离圆盘较近处，无量纲速度可表示为幂级数：

$$
H = -a\zeta^{2} + \frac{1}{3} \zeta^{3} + \frac{b}{6} \zeta^{4} + · · ·, \tag{15.29}
$$

![Figure 15.2: Velocity profiles for a rotating disk.](images/Figure_15_2.png)

其系数为[6,7]

$$
a = 0.51023 \quad\text{and}\quad b = -0.616. \tag{15.30}
$$

另一方面，对于离圆盘较远的距离，无量纲速度可以表示为

$$
H = -\alpha + \frac{2A}{\alpha} e^{-\alpha\zeta} + · · ·, \tag{15.31}
$$

其中

$$
\alpha = 0.88447 \quad\text{and}\quad A = 0.934. \tag{15.32}
$$

速度的法向分量 $v_{z}$ 只取决于法向距离 $z$，而与径向距离 $r$ 无关，这是旋转圆盘电极深受电化学家青睐的又一个原因。

当雷诺数 Re $= r^{2}\Omega/\nu$ 不超过约 $2 \times 10^{5}$ 时，边界层内的流动保持层流。径向距离更大时，流动转为湍流。

## 15.5 电场力的量级

现在我们把电力（方程 15.5）纳入动量平衡（方程 15.4）中。对于旋转圆盘，由于表面具有均匀可及性（见第 17.2 节），我们起初也许会设想 $E$ 沿 $z$ 方向。于是

$$
\epsilon(\nabla \cdot \mathbf{E})E_{z} = \frac{1}{2} \epsilon \frac{d E_{z}^{2}}{d z} . \tag{15.33}
$$

这一项只进入运动方程的 $z$ 分量；也就是说，方程 15.26 组中的最后一式变为

$$
\begin{aligned}
\frac{d P}{d\zeta} &= \frac{d^{2}H}{d\zeta^{2}} - H \frac{d H}{d\zeta} + \frac{1}{2} \frac{\epsilon}{\mu\Omega} \frac{d E_{z}^{2}}{d\zeta} \\
&= \frac{d}{d\zeta} ( \frac{d H}{d\zeta} - \frac{1}{2} H^{2} + \frac{1}{2} \frac{\epsilon}{\mu\Omega} E_{z}^{2}).
\end{aligned} \tag{15.34}
$$

对于 $\Omega = 300\,\text{rpm}$、$\epsilon = 78.3\epsilon_{0}$ 和 $\mu = 0.8903 mPa\cdot s$，有 $\sqrt{\mu\Omega/\epsilon} = 63.5\,\text{V/cm}$。这为我们评估电力的相对重要性提供了依据，因为例如 $H^{2}$ 的量级为 1。取 $i = 0.1\,\text{A/cm}^{2}$ 和 $\kappa = 0.01\,\text{S/cm}$，可以预期电场的量级为 $i/\kappa = 10\,\text{V/cm}$。如果场的变化与 $\sqrt{\mu\Omega/\epsilon}$ 相比很小，我们就完全可以忽略电力。

从方程 11.5 可以将电场表示为

$$
\mathbf{E} = \frac{\mathbf{i}}{\kappa} + \frac{F}{\kappa} \sum_{i}z_{i}D_{i}\nabla c_{i}, \tag{15.35}
$$

因此，电荷密度为

$$
\frac{\rho_{e}}{\epsilon} = -(\mathbf{i} + F\sum_{i}z_{i}D_{i}\nabla c_{i}) \cdot \frac{\nabla\kappa}{\kappa^{2}} + \frac{F}{\kappa} \sum_{i}z_{i}D_{i}\nabla^{2}c_{i}. \tag{15.36}
$$

由这些方程可以得出几点认识。电荷密度只在电极附近的薄扩散层中不为零，因为只有在这些区域内浓度和电导率才发生变化。由于 $\epsilon$ 很小，此处的电荷密度仍然很小（见第 11.8 节），但在这些区域之外它恒为零。电效应在二元电解质中也会最大，因为若存在支持电解质，$\kappa$ 会比 $\kappa$ 的变化量大得多。

此外，方程 15.35 表明，在 $\rho_{e}$ 不为零的扩散层内，$E$ 主要沿垂直于电极的方向。这意味着电力最主要地进入运动方程的法向分量，在那里它影响压力分布而不改变速度分布。由于决定传质速率的是速度分布，所以这种影响相对并不重要。在旋转圆盘的情形中可以清楚地看到这一点：如上所述，整个电效应都能并入动压 P 的变化之中，而速度分布完全不受影响。

凡是能表示为某个量的梯度的 $\rho_{e}E$ 部分，一般都可以并入 P。这部分正是 $\rho_{e}E$ 中旋度为零的部分。

$$
\nabla \times \rho_{e}\mathbf{E} = \rho_{e}\nabla \times \mathbf{E} + (\nabla\rho_{e}) \times \mathbf{E} = (\nabla\rho_{e}) \times \mathbf{E}. \tag{15.37}
$$

$E$ 的旋度为零，因为 $E$ 等于电位梯度的负值（参见表 B.1 第 5b 条）。由此我们得出结论：影响速度分布的正是方程 15.37 中的那个量。如上所述，$\rho_{e}$ 只在扩散层内不为零，而在该处可以预期 $E$ 与 $\nabla\rho_{e}$ 几乎彼此平行，因而它们的叉积很小。这进一步支持了下述结论：电力的大部分作用体现在压力上，对速度的作用则较小。

此外，在高施密特数下，扩散层比流体力学边界层薄得多。此处粘性力很重要，而电力若作用在这里，其对速度剖面的影响预计要小于作用在离壁面较远处的情形。另一方面，这里的速度小得多，而速度对于确定传质速率又很重要。因此，电力的影响仍可能相当重要。

要确定电力对速度剖面的影响而排除其对动压的影响，办法是对运动方程 15.10 取旋度，这样压力项即被消去。我们假定 von Kármán 变换 15.25 仍然成立，并考察被忽略的电力的大小。现在对运动方程取旋度可得

$$
2 F G + H \frac{\partial G}{\partial\zeta} = \frac{\partial^{2}G}{\partial\zeta^{2}} , \tag{15.38}
$$

$$
\frac{d}{d\zeta} (F^{2} - G^{2} + H \frac{d F}{d\zeta} - \frac{d^{2}F}{d\zeta^{2}} )r\Omega^{2} = \frac{E_{r}}{\rho} \frac{\partial\rho_{e}}{\partial\zeta} - \frac{E_{z}}{\rho} \sqrt{\frac{\nu}{\Omega}} \frac{\partial\rho_{e}}{\partial r} , \tag{15.39}
$$

连续性方程 15.3 变成

$$
2F + \frac{d H}{d\zeta} = 0. \tag{15.40}
$$

方程 15.39 右端的项来自 $\nabla\rho_{e}$ 与 $E$ 的叉积（见方程 15.37）。如前所述，$E_{r}$ 应远小于 $E_{z}$，$\partial\rho_{e}/\partial r$ 也应远小于 $\partial\rho_{e}/\partial z$。这使得这些项的量级难以估计。为继续分析，我们取 $\rho_{e}$ 与 $r$ 无关，并取 $E_{r}$ 在扩散层内与 $\zeta$ 无关，且由下式给出

$$
E_{r} = A \frac{i r}{\kappa_{\infty}r_{0}} , \tag{15.41}
$$

其中 A 约等于 0.73。当均匀电流密度 $i$ 遍布嵌于绝缘平面中的圆盘电极表面时，该式近似给出扩散层外侧紧邻处切向电场沿径向的变化关系（见图 18.8）。此处切向电场的重要性，可与第 9 章所讨论的动电现象相类比。

现在对方程 15.39 积分，可得

$$
F^{2} - G^{2} + H \frac{d F}{d\zeta} = \frac{d^{2}F}{d\zeta^{2}} + \frac{A i\rho_{e}}{\rho\kappa_{\infty}r_{0}\Omega^{2}} , \tag{15.42}
$$

积分常数为零，因为当 $\zeta$ 趋于无穷大时，$F, G$ 与 $\rho_{e}$ 都趋于零。

对于二元电解质，方程 15.36 变为

$$
\frac{\rho_{e}}{\epsilon} = - \frac{\mathbf{i} \cdot \nabla c}{z_{+}\nu_{+}\Lambda c^{2}} + \frac{R T}{F} ( \frac{t_{+}}{z_{+}} + \frac{t_{-}}{z_{-}} )\nabla^{2}\ln c, \tag{15.43}
$$

其中 $\Lambda$ 是当量电导（见方程 11.48），并视为常数。我们可以把对流扩散方程 11.21 的解取为

$$
c = c_{0} + \frac{c_{\infty} - c_{0}}{\Gamma(4/3)} \int_{0}^{\xi} e^{-x^{3}}d x, \tag{15.44}
$$

其中

$$
\xi = ( \frac{a\nu}{3D} )^{1/3}\zeta \tag{15.45}
$$

a 由方程 15.30 给出。在高施密特数 $\nu/D$ 下，这是方程 17.10 的适当形式，其中 $c_{0}$ 和 $c_{\infty}$ 分别为电极表面和本体溶液中的浓度。以下只讨论金属沉积反应，其电流密度由方程 11.27 给出。

在这些假设下，方程 15.42 中的最后一项变为

$$
\begin{aligned}
\frac{A i\rho_{e}}{\rho\kappa_{\infty}r_{0}\Omega^{2}} &= \frac{A i\epsilon}{r_{0}\kappa_{\infty}\mu\Omega} \frac{R T}{-z_{+}z_{-}F} ( \frac{a\nu}{3D} )^{2/3}[ \frac{c_{\infty} - c_{0}}{c\Gamma(4/3)} ]^{2}e^{-\xi^{3}} \\
&\quad \times {z_{+} - (z_{+}t_{-} + z_{-}t_{+})[1 + e^{-\xi^{3}} + 3\xi^{2} \frac{c\Gamma(4/3)}{c_{\infty} - c_{0}} ]}.
\end{aligned} \tag{15.46}
$$

这个表达式中的系数可以估计为

$$
\frac{A i\epsilon}{r_{0}\kappa_{\infty}\mu\Omega} \frac{R T}{F} ( \frac{a\nu}{3D} )^{2/3} = 0.0057, \tag{15.47}
$$

其中除方程 15.34 下方给出的数值外，我们还取电极半径 $r_{0} = 0.25\,\text{cm}$，并取施密特数 Sc $= \nu/D = 1000$。

方程 15.46 或 15.47 中的因子 $(a\nu/3D)^{2/3}$ 反映了这样一个事实：电力只在扩散层内起作用，而扩散层比流体力学边界层薄得多。方程 15.47 中的系数表明，被忽略的电力仅为方程 15.42 在第 15.4 节求解时所保留各项的 0.6%（保留项 $G^{2}$ 在 $\zeta = 0$ 处等于 1）。方程 15.46 中涉及 $(c_{\infty} - c_{0})/c$ 的因子表明，由于 $c$ 在电极处趋于零，电效应在极限电流附近相对变得更为重要。（当然，若存在支持电解质，这一说法并不适用。）

## 15.6 湍流

湍流的特点是速度、压力和浓度在其平均值附近发生快速而表面看来无规的脉动。人们通常只从统计意义上关心这些脉动。因此，研究湍流的第一步通常是对假定能够描述该流动的方程取平均。这样得到的是某些平均量的微分方程，但其中含有更高阶的平均量。因此，这一做法并不能给出直接计算任何平均量的途径。该问题与气体分子运动论极为类似：那里人们关心的不是分子随机运动的细节，而只是某些可测量的平均量。

在许多情况下，能够找到运动方程 15.10 的简单层流解，但实际观察到的流动却是湍流。这促使人们去研究层流的稳定性：若流动受到无限小的扰动，该扰动是会随时间或距离增长，还是会逐渐衰减从而使流动仍保持层流？这类分析通常是在基本层流解附近将问题线性化。有时所得结果与实验观察到的向湍流或更复杂层流转变的条件相符，例如旋转圆柱间流动中的 Taylor 涡（见第 17.8 节）；但有时也存在相当大的偏差，例如圆管中的 Poiseuille 流。

湍流中的平均值可以用时间平均来定义，例如：

$$
\bar{v}_{z} = \frac{1}{t_{0}} \int_{t}^{t+t_{0}} v_{z} d t. \tag{15.48}
$$

取平均所覆盖的时间 $t_{0}$ 应当远长于脉动的周期，后者估计约为 $0.01\,\text{s}$。

在层流中，应力由牛顿粘性定律 (方程 15.7) 给出。然而，在湍流中存在一种额外的动量传递机制。速度的随机波动倾向于将动量传递到动量较低的区域。因此，总平均应力或动量通量是粘性应力和湍流动量通量的和：

$$
\bar{\tau} = \bar{\tau}^{(l)} + \bar{\tau}^{(t)}, \tag{15.49}
$$

其中粘性动量通量 $\bar{\tau}^{(l)}$ 由方程 15.7 的时间平均给出，而湍流动量通量 $\bar{\tau}^{(t)}$ 将在本节后文导出。

远离固体壁面时，湍流机制的动量传递占主导。但在固体壁面附近，湍流脉动受到抑制，粘性动量传递占主导，因此壁面处的剪切应力仍由下式给出

$$
\tau_{0} = -\mu \frac{\partial \bar{v}_{z}}{\partial r} |_{r=R} \tag{15.50}
$$

对于半径为 $R$ 的圆管内的流动，由于流体不能穿透壁面，湍流脉动在壁面附近受到抑制似乎是合理的。

通过取运动方程 15.4 的时间平均，揭示了湍流动量通量的起源。

$$
\frac{\partial \rho \mathbf{\bar{v}}}{\partial t} = -\nabla \cdot (\rho \mathbf{\bar{v}} \mathbf{\bar{v}}) - \nabla \bar{p} - \nabla \cdot \bar{\tau}^{(l)} + \rho\mathbf{g}. \tag{15.51}
$$

这里 $\bar{\tau}^{(l)}$ 指的是先前称为 $\tau$ 的同一个应力张量；对于牛顿流体，它由方程 15.7 给出。

对于速度和压力，流动量对其时间平均值的偏差定义如下：

$$
\begin{aligned}
\mathbf{v} &= \mathbf{\bar{v}} + \mathbf{v}'. \\
p &= \bar{p} + p'.
\end{aligned} \tag{15.52}
$$

我们称 $v'$ 为速度脉动，或速度的脉动部分。由定义 15.48 可直接得出若干时间平均的规则。和的时间平均等于时间平均之和：

$\bar{A + B} = \bar{A} + \bar{B}$。

导数的时间平均等于时间平均的导数：$\bar{d A/d x} = \bar{d A/d x}$。一般而言，非线性项的时间平均会给出不止一项。例如，$\bar{AB} = \bar{A}\bar{B} + \bar{A}'\bar{B}'$。当然，脉动的时间平均为零，即 $A' = 0$。

本讨论中假定流体物性恒定（$\rho, \mu$ 等），因为即使作了这一假定，湍流问题仍然难以处理，而且不可压缩流体确实会出现湍流。事实上，可压缩的层流边界层也许比不可压缩的层流边界层更稳定。在此假定下，对方程 15.51 取时间平均可得

$$
\frac{\partial \rho \mathbf{\bar{v}}}{\partial t} = -\nabla \cdot (\rho \mathbf{\bar{v}} \mathbf{\bar{v}}) - \nabla \bar{p} - \nabla \cdot (\bar{\tau}^{(l)} + \rho\mathbf{v}'\mathbf{v}') + \rho\mathbf{g}. \tag{15.53}
$$

时间平均连续性方程 15.3 是

$$
\nabla \cdot \mathbf{\bar{v}} = 0. \tag{15.54}
$$

平均粘性应力由方程 15.7 的时间平均给出：

$$
\bar{\tau}^{(l)} = -\mu[\nabla \mathbf{\bar{v}} + (\nabla \mathbf{\bar{v}})^{*}]. \tag{15.55}
$$

这些方程与平均之前的方程相同，只是在运动方程 15.53 中出现了 $-\nabla \cdot (\rho\mathbf{v}'\mathbf{v}')$ 项。如果我们将湍流动量通量确定为

$$
\bar{\tau}^{(t)} = \rho \mathbf{\bar{v}}'\mathbf{\bar{v}}' \tag{15.56}
$$

并根据方程 15.49 写出总平均应力，那么运动方程就变成

$$
\frac{\partial \rho \mathbf{\bar{v}}}{\partial t} = -\nabla \cdot (\rho \mathbf{\bar{v}} \mathbf{\bar{v}}) - \nabla \bar{p} - \nabla \cdot \bar{\tau} + \rho\mathbf{g} \tag{15.57}
$$

并且与平均前的方程有很强的相似性。

这些运算说明了由方程 15.56 给出的湍流动量通量即所谓雷诺应力的来源。动量传递的湍流机制与气体中的分子机制有几分相似：前者源于分子的随机运动，后者源于较大的、成团的分子聚集体的随机运动。

平均化过程并不能提供预测雷诺应力的可靠途径。由于缺乏基本理论，许多人写下了 $\tau$ 的经验表达式，取得的成功程度各不相同。也许应当强调，湍流应力与速度导数之间并不存在牛顿流体中粘性应力那样的简单关系，后者中的 $\mu$ 是只取决于温度、压力和组成的状态性质。

湍流的许多实际问题都涉及固体壁面附近的区域，因为从某种意义上说这里是湍流的发源地，而且我们正想在该区域计算剪切应力和传质速率。为了对湍流输运项（即由运动方程和对流扩散方程取平均所得的高阶平均量，如雷诺应力）在壁面附近的行为作出某种概括，人们已对实验数据进行了广泛研究。这种概括以壁面附近速度分布的普适定律的形式出现，其结果也可以用涡旋黏度和涡旋运动黏度系数来表示，这类系数把湍流输运项与速度梯度联系起来。这些系数随离壁距离强烈变化，因而不是基本的流体物性。这类信息通常由充分发展的管流或某些简单边界层的研究得到。

在研究壁面附近的湍流时可以发现，若把平均切向速度对离壁距离作图，就会得到一条称为普适速度剖面的关联曲线，如图 15.3 所示。它描述光滑壁面附近充分发展的湍流，既适用于管流，也适用于湍流边界层。这些信息借助壁面处的剪切应力 $\tau_{0}$ 加以关联：

$$
v^{+} = \frac{\bar{v}_{x}}{v_{*}} , y^{+} = \frac{y v_{*}}{\nu} , v_{*} = \sqrt{\frac{\tau_{0}}{\rho}} . \tag{15.58}
$$

![Figure 15.3: Universal velocity profile for fully developed turbulent flow.](images/Figure_15_3.png)

注意，远离壁面处平均速度与距离的对数呈线性关系，而在壁面附近它随距离线性增大。该曲线的基本特征可用如下粗略近似式表示

$$
v^{+} \approx y^{+} for y^{+} < 20 \tag{15.59}
$$

以及

$$
v^{+} \approx 2.5\ln y^{+} + 5.5 for y^{+} > 20. \tag{15.60}
$$

在对数区域中，

$$
v_{x} = 2.5\sqrt{\frac{\tau_{0}}{\rho}} \ln y + (2.5\ln \frac{\sqrt{\tau_{0}/\rho}}{\nu} + 5.5)\sqrt{\frac{\tau_{0}}{\rho}} . \tag{15.61}
$$

这里，反映速度剖面随 $y$ 变化的项与黏度无关；流体的黏度只出现在相加常数中。

从图 15.3 汇总的数据可以明显看出，雷诺应力强烈依赖于离壁面的距离。表述这一点的一种常见做法，是通过下述关系引入涡旋黏度 $\mu^{(t)}$

$$
\tau_{xy}^{(t)} = -\mu^{(t)} \frac{\partial v_{x}}{\partial y} . \tag{15.62}
$$

于是，$\tau_{xy}$ 的经验结果便用涡旋黏度来表示。由于壁面附近的湍流剪切流不应期望是各向同性的，雷诺应力的其他分量可能需要不同的涡旋黏度值，即使它们位于离壁面相同的距离处。

图 15.3 的普适速度剖面可能只适用于壁面附近剪切应力基本恒定的区域，而不适用于例如管道中心附近应力趋于零的区域。若假定剪切应力在普适速度剖面适用的区域内保持恒定，就可以大致了解 $\mu^{(t)}$ 随离壁距离的变化。

![Figure 15.4: Representation of the eddy viscosity as a “universal” function of the distance from the wall.](images/Figure_15_4.png)

$\bar{\tau}_{xy} \approx -\tau_{0} = -(\mu + \mu^{(t)}) \frac{\partial \bar{v}_{x}}{\partial y} = -\frac{\mu + \mu^{(t)}}{\mu} \tau_{0} \frac{\partial v^{+}}{\partial y^{+}}$ 或

$$
1 = [1 + \frac{\mu^{(t)}}{\mu} ] \frac{\partial v^{+}}{d y^{+}} . \tag{15.63}
$$

这一结果表明，比值 $\mu^{(t)}/\mu$ 也应是壁面变量 $y^{+}$ 的普适函数。图 15.4 是对图 15.3 的普适速度剖面作微分得到的。在壁面附近用这种方法无法得到准确值，因为该区域内 $\mu^{(t)} \ll \mu$。不过，这一问题暂时不必担心，因为流体力学问题中出现的是二者之和 $\mu + \mu^{(t)}$。

普适速度剖面是湍流剪切流中少数几种可能的推广之一，并被广泛用于分析缺乏实验观测的问题。因此，它是湍流半经验理论的基础，该理论可用于湍流边界层的流体动力学、湍流边界层中的传质，以及完全发展管流中传质段的起始部分。

## 15.7 湍流中的传质

对于湍流中的传质，可以对对流扩散方程 11.31 取平均。非线性项 $v\cdot\nabla c_{i}$ 在平均后的方程中再次给出一个新项：

$$
\frac{\partial c_{i}}{\partial t} + \mathbf{v} \cdot \nabla c_{i} = D_{i}\nabla^{2}c_{i} - \nabla \cdot \mathbf{J}_{i}^{(t)}, \tag{15.64}
$$

其中

$$
\mathbf{J}_{i}^{(t)} = \mathbf{v}'c_{i}' \tag{15.65}
$$

表示由于浓度和速度围绕其平均值的波动而产生的平均湍流质量通量。

接下来，可以考虑湍流中传质速率的估算问题，但应尽可能少地引入额外信息。通常首先假设涡旋扩散率 $D^{(t)}$ 由下述关系式定义：

$$
\mathbf{J}_{iy}^{(t)} = c_{i}'v_{y}' = -D^{(t)} \frac{\partial c_{i}}{\partial y} , \tag{15.66}
$$

与涡旋运动黏度相关，或与之相等

$$
D^{(t)} = \nu^{(t)} = \frac{\mu^{(t)}}{\rho} , \tag{15.67}
$$

尽管这种简单的关系尚有争议。它基于这样的认识：动量和质量的传递是相似的，无论通过分子机制还是湍流机制。因此，图 15.4 可用于获得充分发展的近壁湍流中涡旋扩散率变化的信息。如前所述，在非常靠近壁面处， $\nu^{(t)}$ 远小于 $\nu$ ，图 15.4 对此未给出任何信息。但对于大施密特数下的传质，需要知道更靠近壁面处的 $D^{(t)}$ 。因此，即使 $\nu^{(t)} = D^{(t)}$ ，只要 Sc $= \nu/D_{i}$ 很大，即使在 $\nu^{(t)} \ll \nu$ 的位置上，仍可能在某距离处有 $D^{(t)} \gg D_{i}$ 。

因此，我们关于近壁处 $D^{(t)}$ 以及可能关于 $\nu^{(t)}$ 的大部分信息都来自传质实验。实际上，这些信息更多地来自对壁面处平均传质速率的拟合，而不是来自对实际浓度分布的细致考察。如果对于管内的传质，我们用斯坦顿数来度量传质速率：

$$
St = \frac{D_{i}}{⟨ v_{z}⟩ \Delta c_{i}} \frac{\partial c_{i}}{\partial r} |_{r=R}, \tag{15.68}
$$

那么在施密特数较大时，斯坦顿数对施密特数的依赖关系由近壁处涡旋扩散率的变化决定，具体如下：

近壁处 $D^{(t)}$ 与大 Sc 下 St 的对应关系为：$D^{(t)} \propto y^{2}$ 对应 St $\propto Sc^{-1/2}$ ；$D^{(t)} \propto y^{3}$ 对应 St $\propto Sc^{-2/3}$ ；$D^{(t)} \propto y^{4}$ 对应 St $\propto Sc^{-3/4}$ 。很容易证明， $\nu^{(t)}$ 必须按 $y^{3}$ 或 $y$ 的更高次幂趋于零，而不能按 $y^{2}$ 变化。若将 $v_{x}'$ 和 $v_{y}'$ 在近壁处展开为幂级数，则 $v_{x}'$ 正比于 $y$ ，且由连续性方程知 $v_{y}'$ 正比于 $y^{2}$ 。因此， $\tau_{xy} = \rho v_{x}'v_{y}'$ 正比于 $y^{3}$ ， $\nu^{(t)}$ 也必然如此。 $y^{3}$ 与 $y^{4}$ 之争仍未解决。Levich[8] 曾取 $D^{(t)}$ 正比于 $y^{3}$ ，但后来 [9] 将其改为 $y^{4}$ 。Murphee[10] 比 Levich 早十年，并主张 $y^{3}$ 依赖关系。

Sherwood[11] 综述了描述 $D^{(t)}$ 的各种尝试。这类工作的目标是确定涡旋扩散率如何依赖于离壁距离，即把 $D^{(t)}/v$ 与 $y^{+}$ （到壁面的无量纲距离）联系起来。这一做法基于普适速度剖面，以及从传质实验中获得的资料。仿照 Wasan 等人 [12]，我们写出

$$
\begin{aligned}
v^{+} &= y^{+} - A_{1}(y^{+})^{4} + A_{2}(y^{+})^{5} \quad for y^{+} \leq 20, \\
v^{+} &= 2.5\ln y^{+} + 5.5 \quad for y^{+} \geq 20.
\end{aligned} \tag{15.69}
$$

选择常数 $A_{1}$ 和 $A_{2}$ ，以使 $v^{+}$ 及其导数在 $y^{+} = 20$ 处连续:

$$
A_{1} = 1.0972 \times 10^{-4} \quad\text{and}\quad A_{2} = 3.295 \times 10^{-6}. \tag{15.70}
$$

涡旋扩散率的相应表达式是

$$
\begin{aligned}
\frac{D^{(t)}}{\nu} &= \frac{4A_{1}(y^{+})^{3} - 5A_{2}(y^{+})^{4}}{1 - 4A_{1}(y^{+})^{3} + 5A_{2}(y^{+})^{4}} for y^{+} \leq 20, \\
\frac{D^{(t)}}{\nu} &= \frac{y^{+}}{2.5} - 1 for y^{+} \geq 20.
\end{aligned} \tag{15.71}
$$

普适速度剖面的概念，以及图 15.5 所示的涡旋扩散率随离壁距离的变化，构成了一种半经验理论的基础；该理论被广泛用于计算湍流边界层中的传质速率、管内传质段起始附近的传质速率以及类似问题（参见，例如，文献 [13]）。

## 15.8 管内湍流的耗散定理

据文献 [14] 提出，某些局部统计湍流量，如雷诺应力、涡旋黏度、湍流能和体积耗散，彼此之间存在关联。我们需要由实验观测找出这些关系。体积耗散 $\mathcal{D}_{V}$ 在这方面很有吸引力，因为它可以与涡旋黏度关联，并且直接与系统中的损失有关，例如旋转圆柱所受的扭矩和管流中的压降。 $\mathcal{D}_{V}$ 定义为

![Figure 15.5: Variation of the eddy diffusivity near a wall for fully developed turbulent flow.](images/Figure_15_5.png)

$$
\mathcal{D}_{V} = -\tau ∶ \nabla\mathbf{v}, \tag{15.72}
$$

它一般描述机械能向热能的转化。只需很少的近似，即可将其写成

$$
\mathcal{D}_{V} \approx -\tau ∶ \nabla\mathbf{v} = \tau^{2}/(\mu + \mu^{(t)}) = (\mu + \mu^{(t)})(\nabla\mathbf{v})^{2}. \tag{15.73}
$$

这提供了 $\mathcal{D}_{V}$ 和 $\nu^{(t)}$ 之间的一种关系。

假设 [14] $\mathcal{D}_{V}$ 服从如下方程：

$$
\frac{\partial\mathcal{D}_{V}}{\partial t} + \mathbf{v} \cdot \nabla\mathcal{D}_{V} = \nabla \cdot [(\nu + \nu^{(t)})\nabla\mathcal{D}_{V}] - Decay, \tag{15.74}
$$

也就是说， $\mathcal{D}_{V}$ 在某点的变化率与对流、扩散（扩散系数为 $\nu + \nu^{(t)}$ ）以及衰减有关，后者是指湍流若不受扰动最终会消失。衰减项的一种可能形式为

$$
Decay = k(\mathcal{D}_{V}^{2} + \epsilon\mathcal{D}_{V}), \tag{15.75}
$$

即：在高耗散值下衰减为二次式，而在低耗散水平下衰减对 $\mathcal{D}_{V}$ 呈线性。 $k$ 和 $\epsilon$ 为常数。

方程 15.74 缺乏坚实的基础，需要通过实验研究若干系统来确定经验系数，必要时甚至要修改其形式。有几个系统因其简单性以及关于摩擦和传质均有丰富可用的信息而颇具吸引力。这些系统包括圆盘和圆筒的稳态旋转、管流，以及零攻角下均匀来流绕半无限平板的流动。所有这些系统都在稳态下运行，但其中两个涉及沿平板或旋转圆盘发展的流动。

Nikuradse[15] 给出了管流中 16 个雷诺数（4000 到 $3.2 \times 10^{6}$ ）下涡旋黏度的详细实验分布。这些分布显示出极高雷诺数下的极限形式。图 15.6 给出了四个最低雷诺数的数据点，并以虚线给出高雷诺数下的极限分布。在低雷诺数下，数据点略高于极限曲线，但随着 Re 增大而逐渐趋近极限曲线。为了突显这一行为，将 $\nu^{(t)}/\nu$ 除以 $R^{+}$ ，后者是一个取决于壁面剪切应力的独立参数。

$$
R^{+} = \frac{R}{\nu} \sqrt{\frac{\tau_{0}}{\rho}} , \tag{15.76}
$$

其中 $R$ 是管道的内半径， $\tau_{0}$ 是管壁的剪切应力。在这个几何结构中，应力 $\tau$ 从 $r = R$ 处的 $\tau = \tau_{0}$ 线性减小到 $r = 0$ 处的 $\tau = 0$ 。

已知 $\nu^{(t)}$ 后，即可借助第 15.6 节中的方程、动量方程 15.57 与连续性方程 15.54 以及适当的边界条件，算出速度剖面和大部分流动特性。摩擦因子 $f$ 可按下式计算 [16]：

$$
\sqrt{\frac{2}{f}} = R^{+}\int_{0}^{1} \frac{\xi^{3}d\xi}{1 + R^{+}M(\xi)} , \tag{15.77}
$$

![Figure 15.6: The eddy-viscosity profiles of Nikuradse for his lowest 4 Reynolds numbers. The dashed line is the limit curve for large Reynolds numbers. Points for the lower Reynolds numbers generally lie slightly higher than the limit curve. Here, the Reynolds numbers are 4000, 6100, 9200, and 16,700.](images/Figure_15_6.png)

其中

$$
f = \frac{2\tau_{o}}{\rho⟨ v_{z}^{2}⟩} , \xi = r/R, \quad\text{and}\quad M = \frac{\nu^{(t)}}{\nu R^{+}} . \tag{15.78}
$$

$M$ 是图 15.6 中绘制的量。

耗散定理（方程 15.74）提供了一种反演涡旋运动黏度的途径。于是，若将衰减项改写为如下形式，即可重现图 15.6 中的极限曲线：

$$
\underset{\text{衰减}}{\frac{\rho R^{2}}{\tau_{0}^{2}}} = \underset{\text{无量纲衰减}}{\frac{\Lambda(D^{2} + \epsilon D/R^{+})}{\xi^{2}(R^{+})^{2}}}, \tag{15.79}
$$

其中 $\Lambda = 0.17, \epsilon = 0.3$ 和 $D = \mu\mathcal{D}_{V} /\tau_{0}^{2}$ 。

Eisenberg[17] 给出了五种不同 $\kappa = R_{i}/R_{o}$ 值（即内旋转圆筒半径与外静止圆筒半径之比）的旋转圆筒系统在高 Sc 下的传质数据。Mohr[18] 补充了四个较窄间隙、 $\kappa$ 更接近 1 的传质数据。Eisenberg 的部分数据已由方程 17.78 涵盖。本应能够提取更多信息，但 Eisenberg 与 Mohr 的结果并不十分吻合。[14,19]

## 习题

15.1 证明方程 15.6 意味着 $\nabla \times \mathbf{g} = 0$ 。

大多数重力场都满足这个条件。

## 符号说明

- a 常数 $= 0.51023$

- A 常数

- $B$ 磁感应， $Wb/m^{2}$

- $c$ 单一电解质的摩尔浓度， $mol/cm^{3}$

- $c_{i}$ 物种 $i$ 的浓度， $mol/cm^{3}$

- $D$ 电解质的扩散系数， $cm^{2}/s$

- $D$ 无因次体积耗散

- $D^{(t)}$ 涡旋扩散率， $cm^{2}/s$

- $D_{i}$ 物种 $i$ 的扩散系数， $cm^{2}/s$

- $\mathcal{D}_{V}$ 体积耗散， $J/cm^{3}\cdot s$

- $E$ 电场， $\text{V/cm}$

- $f$ 摩擦系数

- $f$ 径向速度函数， $s^{-1}$

- $f$ 单位面积力， $N/cm^{2}$

- $F$ 无因次径向速度

- $F$ 法拉第常数， $96,487\,\text{C/mol}$

- $g$ $\theta$ 方向上的速度函数， $s^{-1}$

- $g$ 重力加速度， $cm/s^{2}$

- $G$ 在 $\theta$ 方向上的无量纲速度

- $h$ 轴向速度， $\text{cm/s}$

- $H$ 无量纲轴向速度

- $i$ 圆盘电极上的均匀电流密度， $A/cm^{2}$

- $i$ 电流密度， $A/cm^{2}$

- $I$ 单位张量

- $\mathbf{J}_{i}$ 物种 $i$ 的平均湍流质量通量， $mol/cm^{2}\cdot s$

- $k$ 衰减参数， $cm^{3}/J$

- $M$ $v^{(t)}/vR^{+}$

- $M_{i}$ 物种 $i$ 的摩尔质量， $\text{g/mol}$

- $n$ 垂直于表面的单位向量

- $p$ 压力， $N/cm^{2}$

- P 无量纲动压

- P 动压， $N/cm^{2}$

- $r$ 径向距离， $\text{cm}$

- $r_{0}$ 圆盘电极半径， $\text{cm}$

- $r_{1}, r_{2}$ 表面的两个主曲率半径， $\text{cm}$

- $R$ 通用气体常数， $8.3143\,\text{J/mol}\cdot\text{K}$

- $R^{+}$ 应力参数

- Re 雷诺数

- Sc 施密特数

- St 斯坦顿数

- $t$ 时间， $s$

- $t_{0}$ 各量取平均所用的时间， $s$

- $t_{i}$ 物种 $i$ 的迁移数

- $T$ 绝对温度， $K$

- $v$ 质量平均速度， $\text{cm/s}$

- $v_{i}$ 物种 $i$ 的速度， $\text{cm/s}$

- $⟨ v_{z}⟩$ 管道中的平均速度， $\text{cm/s}$

- $x$ 切向距离， $\text{cm}$

- $y$ 与表面的距离， $\text{cm}$

- $z$ 轴向距离， $\text{cm}$

- $z_{i}$ 物种 $i$ 的电荷数

- $\Gamma(4/3) = 0.89298$，即 $4/3$ 的伽马函数

- $\epsilon$ 介电常数， $\text{F/cm}$

- $\epsilon$ 衰减参数

- $\epsilon$ 湍流衰减公式中的参数

- $\epsilon_{0}$ 真空介电常数， $8.8542 \times 10^{-14}$ F/cm

- $\zeta$ 距圆盘的无量纲轴向距离

- $\theta$ 圆柱坐标中的角度， $\text{rad}$

- $\kappa$ 圆柱半径比

- $\kappa$ 电导率， $\text{S/cm}$

- $\Lambda$ 二元电解质的当量电导， $S\cdot cm^{2}/mol$

- $\Lambda$ 湍流衰减参数

- $\mu$ 黏度， $mPa\cdot s$

- $\mu^{(t)}$ 涡旋黏度， $mPa\cdot s$

- $\nu$ 运动黏度， $cm^{2}/s$

- $\nu^{(t)}$ 涡旋运动黏度， $cm^{2}/s$

- $\nu_{+}, \nu_{-}$ 电解质分子离解成的阳离子和阴离子的数量

- $\xi$ 距圆盘的无量纲轴向距离

- $\xi r/R$

- $\rho$ 密度， $g/cm^{3}$

- $\rho_{e}$ 电荷密度， $C/cm^{3}$

- $\sigma$ 界面张力， $\text{mN/m}$

- $\tau$ 应力， $N/cm^{2}$

- $\Phi$ 电位， $V$

- $\Omega$ 圆盘的转速， $\text{rad/s}$

- 下标

- 0 电极表面处

- $\infty$ 本体溶液中

- $s$ 表面处

- 上标

- ' 波动或导数

- (l) 粘性

- (t) 湍流

- $+$ 与通用速度分布相关

- 上划线表示时间平均

## 参考文献

1. Hermann Schlichting, Boundary-Layer Theory (New York: McGraw-Hill, 1979).

2. $R$. Byron Bird, Warren $E$ Stewart, and Edwin $N$. Lightfoot, Transport Phenomena, 2nd edition (New York: Wiley, 2002).

3. J. Newman, “Transport Processes in Electrolytic Solutions,” in C. W. Tobias, ed., Advances in Electrochemistry and Electrochemical Engineering, Vol. 5 (Wiley, 1967).

4. Th. $v$. Kármán, “Über laminare und turbulente Reibung,” Zeitschrift für angewandte Mathematik und Mechanik, 1 (1921), 233-252.

5. A. C. Riddiford, “The Rotating Disk System,” Advances in Electrochemistry and Electrochemical Engineering, 4 (1966), 47-116.

6. W. $G$. Cochran, “The Flow Due to a Rotating Disc,” Proceedings of the Cambridge Philosophical Society, 30 (1934), 365-375.

7. $M. H$. Rogers and $G. N$. Lance, “The Rotationally Symmetric Flow of a Viscous Fluid in the Presence of an Infinite Rotating Disk,” Journal of Fluid Mechanics, 7 (1960), 617-631.

8. $B$. Levich, “The Theory of Concentration Polarization, I,” Acta Physicochimica U.R.S.S., 17 (1942), 257-307.

9. $B$. Levich, “The Theory of Concentration Polarization, II,” Acta Physicochimica U.R.S.S., 19 (1944), 117-132.

10. $E. V$. Murphee, “Relation between Heat Transfer and Fluid Friction,” Industrial and Engineering Chemistry, 24 (1932), 726-736.

11. $T. K$. Sherwood, “Mass, Heat, and Momentum Transfer between Phases,” Chemical Engineering Progress Symposium Series, no. 25, 55 (1959), 71-85.

12. $D. T$. Wasan, C. $L$. Tien, and C. $R$. Wilke, “Theoretical Correlation of Velocity and Eddy Viscosity for Flow Close to a Pipe Wall,” AIChE Journal, 9 (1963), 567-568.

13. $B. T$. Ellison and $I$. Comet, “Mass Transfer to a Rotating Disk,” Journal of the Electrochemical Society, 118 (1971), 68-72.

14. John Newman, “Theoretical Analysis of Turbulent Mass Transfer with Rotating Cylinders,” Journal of the Electrochemical Society, 163 (2016), E191-E198.

15. J. Nikuradse, “Gesetzmässigkeiten der turbulenten Strömung in glatten Rohren,” Forschungsheft 356, Beilage zu Forschung auf dem Gebiete des Ingenieurwesens, Edition $B$, Volume 3, September/October, 1932 (Berlin NW7: VDI-Verlag GMBH, 1932),” Laws of Turbulent Flow in Smooth Pipes, NASA TT F-10, 359 (Washington: National Aeronautics and Space Administration, October 1966).

16. John Newman, “Further Thoughts on Turbulent Flow in a Pipe,” Russian Journal of Electrochemistry, 55 (2019), 33-43.

17. Morris Eisenberg, Studies of Rates of Solid Dissolution and of Electrode Reactions at Rotating Cylindrical Bodies, dissertation, Berkeley: University of California, 1953.

18. Charles Milton Mohr, Jr., Mass Transfer in Rotating Electrode Systems, dissertation, Berkeley: University of California, 1975.

19. John Newman, Turbulent Flow with the Inner Cylinder Rotating, Russian Journal of Electrochemistry, 55 (2018), 44-51.

## 第四部分：电流分布与传质问题

电化学系统具有广泛的技术应用。工业电解过程包括电镀与精炼、电抛光与机械加工，以及氯、苛性钠、铝等产品的电化学生产。燃料电池以及一次电池和二次电池中的能量转换日益受到重视。电化学腐蚀也不容忽视，某些水的脱盐系统涉及电化学过程。电化学方法用于定性和定量分析。对于传质过程、电极反应机理的研究以及输运性质基本数据的测定，理想化的电化学体系同样具有重要意义。

电化学系统的工程设计方法，尚未像精馏等传质操作那样得到充分发展。尽管如此，支配电化学系统的基本定律是已知的，并已在本书第 A、$B$、C 部分中加以阐述。第 $D$ 部分的目的是结合这些基本定律评述某些电化学系统的分析。分析中或多或少会涉及流体流动形态、溶液中的欧姆电位降、受限制的传质速率以及电极反应动力学。具体化学体系的多样性也使情况更为复杂。这些实例提供了电化学工程师所使用的一些主要工具。

基本定律的应用主要沿两条途径展开。有些系统中，欧姆电位降可以忽略不计，此时电流分布由与传热及非电解质传质相同的原理确定。这通常涉及在支持电解质过量、于极限电流下操作的系统，因为在极限电流以下，忽略欧姆电位降通常并不合理；而支持电解质的存在又使扩散层中离子电迁移的影响可以被忽略。此外，极限反应物在电极表面的浓度为零，处理因而得到简化。我们称这类问题为对流输运问题，它们将在第 17 章中讨论。

当电流远低于极限电流时，电极附近的浓度变化可以忽略。此时电流分布由溶液中的欧姆电位降和电极过电位决定。从数学上说，这意味着电位满足拉普拉斯方程，静电学、无粘性流体流动和固体稳态热传导中发展起来的位势理论的许多结果都可直接应用。我们称这类问题为位势理论问题，它们将在第 18 章中讨论。电极动力学所提供的边界条件，通常不同于位势理论在其他应用中所遇到的边界条件。

这里评述了电化学系统中电流分布与传质的已有工作，重点在于各项研究如何与对流输运问题的这些极限情形以及位势理论的应用相关联。这一框架可与 Wagner [1] 关于电化学工程范围的讨论相比拟。许多工作或者属于这些极端情形，或者考虑了极端情形中被忽略的现象。

我们还将讨论不属于上述两类的问题。有些问题可视为对流输运问题的扩展。在极限电流下，溶液本体中的欧姆电位降可能仍可忽略，但电极附近扩散层中的电场可能使极限电流增大。此时电流密度沿电极的分布方式与忽略电迁移时相同，但各点电流密度的大小都按一个取决于溶液本体组成的恒定因子增大或减小（见第 19 章）。含支持电解质的电解液中的自然对流也涉及这种电迁移效应。此外，所加电解质浓度的不均匀会影响密度分布，从而影响体系中的速度分布。这一效应即使支持电解质大量过量也不会消失，将在第 19 章最后一节中讨论。

当电流低于极限电流、但仍达到其可观份额时，扩散与对流输运都是必不可少的，而电极附近的浓度变化和本体溶液中的欧姆电位降通常也都不能忽略。这些问题之所以复杂，是因为所有因素同时起作用。它们横跨对流输运问题的极限情形与位势理论的应用，将在第 21 章中讨论。在此之前，第 20 章将进一步发展浓差过电位的概念。

在工业电化学系统中，欧姆电位降十分重要，位势理论问题在此也有应用。然而，在工业操作中，电极附近的浓度变化常常限制反应速率和电流效率。鉴于同时处理浓度变化与欧姆电位降的复杂性，在一段时期内可能只能对这些概念作定性或半定量的应用。因此，第 21 章只能讨论少数几个系统。

燃料电池以及一次电池和二次电池中的许多电极是多孔的，以便为电化学反应提供很大的表面积。在这类电极中可能不存在对流，但通常必须考虑欧姆电位降、浓度变化和电极动力学。大多数处理采用宏观模型，不考虑多孔结构细致的随机几何形状。此时由于拉普拉斯方程不再成立，位势理论的结果不再适用。因此，多孔电极问题不属于对流输运问题与位势理论应用的范畴。充满电解液的多孔电极将在第 22 章中讨论。

第 23 章讨论半导体电极（包括太阳能的转换），其论述方式运用了本书前面已建立的基本原理。这里涉及的是电中性不成立的宏观区域。

阻抗法涉及对电化学系统施加交流电流或交流电位，其重要性在于提供了一种无损诊断手段，以及理解相关物理与化学过程的又一途径。第 24 章给出了电化学阻抗建模的具体实例，这些实例运用了全书所讨论的各主题，从而超越了等效电路的范畴。

关于电化学系统中电流分布与传质的早期评述见文献 [2-6]。文献 [7] 中的数学推导比本书此处所包含的更为详尽。

第 22 章的相当一部分内容取自 Newman 与 Tiedemann [8]，经美国化学工程师协会许可转载。

## 参考文献

1. Carl Wagner, “The Scope of Electrochemical Engineering,” in Charles W. Tobias, ed., Advances in Electrochemistry and Electrochemical Engineering, 2 (1962), 1-14.

2. John Newman, “Engineering Design of Electrochemical Systems,” Industrial and Engineering Chemistry, 60 (1968), 12-27.

3. C. W. Tobias, $M$. Eisenberg, and C. $R$. Wilke, “Diffusion and Convection in Electrolysis: A Theoretical Review,” Journal of the Electrochemical Society, 99 (1952), 359C-365C.

4. Wolf Vielstich, “Der Zusammenhang zwischen Nernstscher Diffusionsschicht und Prandtlscher Strömungsgrenzschicht,” Zeitschrift für Elektrochemie, 57 (1953), 646-655.

5. $N$. Ibl, “Probleme des Stofftransportes in der angewandten Elektrochemie,” ChemieIngenieur-Technik, 35 (1963), 353-361.

6. $N$. Ibl, “Current Distribution,” in Ernest Yeager, J. O.’M. Bockris, Brian $E$. Conway, and $S$. Sarangapani, eds., Comprehensive Treatise of Electrochemistry (New York: Plenum, 1963), Vol. 6, pp. 239-315.

7. John Newman, “The Fundamental Principles of Current Distribution and Mass Transport in Electrochemical Cells,” in Allen J. Bard, ed., Electroanalytical Chemistry (New York: Marcel Dekker 1973), Vol. 6, pp. 187-352.

8. John Newman and William Tiedemann, “Porous-electrode Theory with Battery Applications,” AIChE Journal, 21 (1975), 25-41.
