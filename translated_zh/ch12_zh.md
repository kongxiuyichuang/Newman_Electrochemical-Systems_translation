# 第 12 章：浓溶液

尽管第 11 章的材料在电化学问题的分析中运用得相当成功，但本章希望建立一种更普遍适用的输运过程描述。

## 12.1 输运定律

电解质溶液中的传质需要描述可移动离子物种的运动（方程 11.1 或 11.65）、物质平衡（方程 11.3）、电流流动（方程 11.2）、电中性（方程 11.4）以及流体力学（见第 15 章）。第 11.1 节给出的物质平衡、电流流动和电中性方程对浓溶液仍然成立，但通量方程需要修改。

前面讨论的通量方程即使在非电解质的三元溶液中也不成立，因为这类溶液中有两个独立的浓度梯度，每种物种的扩散通量都会受到这两个浓度梯度的影响。

为避免第 11.1 节提到的困难，可以用多组分扩散方程代替方程 11.1。

$$
c_{i}\nabla\mu_{i} = \sum_{j}K_{i j}(\mathbf{v}_{j} - \mathbf{v}_{i}) = R T \sum_{j} \frac{c_{i}c_{j}}{c_{T}\mathcal{D}_{i j}} (\mathbf{v}_{j} - \mathbf{v}_{i}), \tag{12.1}
$$

其中 $\mu_{i}$ 是物种 $i$ 的电化学势， $K_{i j}$ 是摩擦系数或相互作用系数， $v_{i}$ 是物种 $i$ 的速度，它是该物种的平均速度，而不是单个分子的速度。因此，物种 $i$ 的通量密度为 $N_{i} = c_{i}v_{i}$ 。总浓度为

$$
c_{T} = \sum_{i}c_{i}, \tag{12.2}
$$

其中求和包括溶剂。 $\mathcal{D}_{i j}$ 是描述物种 $i$ 与 $j$ 相互作用的扩散系数。就目前而言，这些扩散系数只是可以代替阻力系数 $K_{i j}$ 的参数。

$$
K_{i j} = \frac{RTc_{i}c_{j}}{c_{T}\mathcal{D}_{i j}} . \tag{12.3}
$$

方程 12.1 中的项 $-c_{i} \nabla \mu_{i}$ 可视为作用在物种 $i$ 上、使其相对于周围流体运动的单位体积驱动力。物种 $j$ 因相对运动而施加在物种 $i$ 上的单位体积力表示为 $K_{i j}(v_{j} - v_{i})$ ，即与两物种的速度差成正比。由牛顿第三运动定律（作用力等于反作用力）可得 $K_{i j} = K_{j i}$ ，或

$$
\mathcal{D}_{i j} = \mathcal{D}_{j i}. \tag{12.4}
$$

因此，方程 12.1 表示了驱动力与其他物种施加的总阻力之间的平衡。

形式如方程 12.1 的独立方程数目比物种数少一个。将方程 12.1 对 $i$ 求和，得到

$$
\sum_{i}c_{i}\nabla\mu_{i} = \sum_{i}\sum_{j}K_{i j}(\mathbf{v}_{j} - \mathbf{v}_{i}). \tag{12.5}
$$

根据 Gibbs-Duhem 关系 (在恒定温度和压力下)，左边为零，而根据 $K_{i j} = K_{j i}$ ，右边也为零。

方程 12.1 避免了第 11.1 节指出的通量方程 11.1 的困难。如第 11.9 节所述，这里以电化学势的梯度作为扩散和电迁移的驱动力。这就解决了单个离子的电位与活度系数问题。方程 12.1 采用速度差 $v_{j} - v_{i}$ ，避免或推迟了扩散通量和电迁移通量的参考速度或平均速度问题。多组分扩散方程比方程 11.1 更具普遍性，因为它把驱动力与各阻力的线性组合联系起来，而不只是与溶剂这一种阻力相联系。方程 12.1 所定义的输运性质 $\mathcal{D}_{i j}$ 的数目为 $\frac{1}{2}n(n - 1)$ ，其中 $n$ 是体系中存在的物种数，因为 $\mathcal{D}_{i j} = \mathcal{D}_{j i}$ 而 $\mathcal{D}_{ii}$ 未定义。这与方程 11.1 所定义的输运性质 $u_{i}$ 和 $D_{i}$ 的数目不同，无论是否使用 Nernst-Einstein 关系 11.41。因此，对于三种物种（例如两种离子和一种溶剂），方程 12.1 定义三种输运性质；对于四种物种（例如三种离子和一种溶剂），则有六种输运性质。

方程 12.1 与 Stefan-Maxwell 方程类似（见参考文献 [1]，第 570 页），并与 Onsager 提出的方程等价（见参考文献 [2]，第 245 页，方程 14）。Stefan-Maxwell 方程适用于稀薄气体混合物中的扩散，它把驱动力表示为摩尔分数梯度或分压梯度，而不是电化学势梯度。方程 12.4 等价于 Onsager 倒易关系。各 $\mathcal{D}_{i j}$ 的倒数可看作摩擦系数，与 Laity[3,4]、Klemm[5,6] 用来描述离子溶液和熔体中输运的摩擦系数类似。Burgers[7] 也曾用这一概念处理电离气体的电导率，Lightfoot 等人[8] 则把方程 12.1 应用于液体溶液。Truesdell[9] 讨论了 $K_{i j} = K_{j i}$ 这一论证的有效性（另见 Lamm[10]）。方程 12.1 用于非等温介质时的修正见第 13.1 节。

## 12.2 二元电解质

方程 12.1 以物种速度 $v_{i}$ 或物种通量 $c_{i}v_{i}$ 表示驱动力。为了用于物质平衡方程 11.3，需要反演方程组 12.1，把物种通量密度表示为驱动力的函数。由于这些方程是线性代数方程，反演虽然直接却很冗长。一般步骤见第 12.7 节。

对于由阴离子、阳离子和溶剂组成的二元电解质溶液，方程 12.1 给出两个独立的方程：

$$
c_{+}\nabla\mu_{+} = K_{0+}(\mathbf{v}_{0} - \mathbf{v}_{+}) + K_{+-}(\mathbf{v}_{-} - \mathbf{v}_{+}), \tag{12.6}
$$

$$
c_{-}\nabla\mu_{-} = K_{0-}(\mathbf{v}_{0} - \mathbf{v}_{-}) + K_{+-}(\mathbf{v}_{+} - \mathbf{v}_{-}). \tag{12.7}
$$

引入方程 11.2 的电流密度后，可将这些方程重新整理为

$$
\mathbf{N}_{+} = c_{+}\mathbf{v}_{+} = - \frac{\nu_{+}\mathcal{D}}{\nu R T} \frac{c_{T}}{c_{0}} c\nabla\mu_{e} + \frac{\mathbf{i}t_{+}^{0}}{z_{+}F} + c_{+}\mathbf{v}_{0}, \tag{12.8}
$$

$$
\mathbf{N}_{-} = c_{-}\mathbf{v}_{-} = - \frac{\nu_{-}\mathcal{D}}{\nu R T} \frac{c_{T}}{c_{0}} c\nabla\mu_{e} + \frac{\mathbf{i}t_{-}^{0}}{z_{-}F} + c_{-}\mathbf{v}_{0}, \tag{12.9}
$$

其中 $\nu = \nu_{+} + \nu_{-}$ （见第 11.4 节）， $\mu_{e} = \nu_{+}\mu_{+} + \nu_{-}\mu_{-} = \nu R T ln(cf_{+-}a_{+-}^{\theta})$ 。这里 $f_{+-}$ 是电解质的平均摩尔活度系数（见方程 2.32）。以热力学驱动力为基础，电解质的扩散系数为

$$
\mathcal{D} = \frac{\mathcal{D}_{0+}\mathcal{D}_{0-}(z_{+} - z_{-})}{z_{+}\mathcal{D}_{0+} - z_{-}\mathcal{D}_{0-}} . \tag{12.10}
$$

迁移数 (相对于溶剂速度) 为

$$
t_{+}^{0} = 1 - t_{-}^{0} = \frac{z_{+}\mathcal{D}_{0+}}{z_{+}\mathcal{D}_{0+} - z_{-}\mathcal{D}_{0-}} . \tag{12.11}
$$

方程 12.8 和 12.9 所用的扩散驱动力是溶液中电解质化学势 $\mu_{e}$ 的梯度。该化学势易于测量，无需涉及单个离子的活度系数。通常测量的盐的扩散系数 $D$ 以浓度梯度为基础，它与 $\mathcal{D}$ 的关系见文献 [11,12]。

$$
D = \mathcal{D} \frac{c_{T}}{c_{0}} (1 + \frac{d\ln \gamma_{+-}}{d\ln m} ), \tag{12.12}
$$

其中 $\gamma_{+-}$ 是平均质量摩尔活度系数， $m$ 是质量摩尔浓度（每千克溶剂中电解质的摩尔数）。化学势的梯度可以用浓度梯度表示：

$$
\frac{\mathcal{D}}{\nu R T} \frac{c_{T}}{c_{0}} c\nabla\mu_{e} = D(1 - \frac{d\ln c_{0}}{d\ln c} )\nabla c. \tag{12.13}
$$

将方程 12.8 和 12.13 代入物质平衡方程 11.3，得到

$$
\frac{\partial c}{\partial t} + \nabla \cdot (c\mathbf{v}_{0}) = \nabla \cdot [D(1 - \frac{d\ln c_{0}}{d\ln c} )\nabla c] - \frac{\mathbf{i} \cdot \nabla t_{+}^{0}}{z_{+}\nu_{+}F} , \tag{12.14}
$$

这与方程 11.29 十分相似。第二项之所以不同，是因为我们未假设 $\nabla\cdot v_{0} = 0$ 。

## 12.3 参考速度

扩散可定义为：由于热力学势不均匀，各组分相对于本体流体运动而产生的运动。为避免歧义，必须明确指定表征本体运动的速度，并以该速度作为扩散速度的参考。

第 12.2 节、特别是方程 12.8 和 12.9 中，选用溶剂速度作为参考速度。另外两种可供选择的参考速度是质量平均速度 $\mathbf{v}$ 和摩尔平均速度 $\mathbf{v}^{*}$，其定义为

$$
\mathbf{v} = \frac{1}{\rho} \sum_{i}\rho_{i}\mathbf{v}_{i} \text{与} \mathbf{v}^{*} = \frac{1}{c_{T}} \sum_{i}c_{i}\mathbf{v}_{i}, \tag{12.15}
$$

其中 $\rho_{i}$ 是单位体积中物种 $i$ 的质量（ $\rho_{i} = M_{i}c_{i}$ ）。选用哪一种参考速度是任意的，而且在足够稀的溶液中这种区别并不重要，因为三种速度趋于一致。

在特定情况下，某一种参考速度可能比另一种更为有利。在浓混合物中溶剂速度已不那么重要，在纯熔盐中则极为不便。质量平均速度很有用，因为流体力学方程（见第 15 章）总是以 $\mathbf{v}$ 表述。另一方面，平均速度并不总是由动量关系确定，有时仅由化学计量关系确定（例如在某些多孔电极中）。在这种情况下，摩尔平均速度可能更为方便。此外，化学家通常更习惯使用摩尔单位而非质量单位。

对于二元电解质溶液，物质平衡方程 12.14 可以写成如下等价形式

$$
c_{T} ( \frac{\partial x_{e}}{\partial t} + \mathbf{v}^{*} \cdot \nabla x_{e}) = \nabla \cdot (c_{T}D\nabla x_{e}) - \frac{\mathbf{i} \cdot \nabla t_{+}^{*}}{z_{+}\nu_{+}F} , \tag{12.16}
$$

以及

$$
\rho( \frac{\partial\omega_{e}}{\partial t} + \mathbf{v} \cdot \nabla\omega_{e}) = \nabla \cdot (\rho D\nabla\omega_{e}) - \frac{M_{e}\mathbf{i} \cdot \nabla t_{+}}{z_{+}\nu_{+}F} , \tag{12.17}
$$

其中 $M_{e} = \nu_{+}M_{+} + \nu_{-}M_{-}$ 是电解质的摩尔质量， $x_{e} = c/c_{T}$ 是盐的摩尔分数（见方程 2.17 下面的说明）， $\omega_{e} = (\rho_{+} + \rho_{-})/\rho$ 是盐的质量分数， $t_{+}^{*} = (c_{-} + c_{0}t_{+}^{0})/c_{T}$ 是相对摩尔平均速度的阳离子迁移数， $t_{+} = (\rho_{-} + \rho_{0}t_{+}^{0})/\rho$ 是相对质量平均速度的阳离子迁移数。方程 12.16 涉及摩尔平均速度，方程 12.17 涉及质量平均速度。这些方程可与非电解质二元溶液的相应形式比较（见参考文献 [1]，第 584 页）。

参考摩尔平均速度的阳离子通量密度为

$$
\mathbf{N}_{+} = -\nu_{+}c_{T}D\nabla x_{e} + \frac{\mathbf{i}t_{+}^{*}}{z_{+}F} + c_{+}\mathbf{v}^{*}, \tag{12.18}
$$

参考质量平均速度的阳离子通量密度为

$$
\mathbf{N}_{+} = -\nu_{+} \frac{\rho D}{M_{e}} \nabla\omega_{e} + \frac{\mathbf{i}t_{+}}{z_{+}F} + c_{+}\mathbf{v}. \tag{12.19}
$$

类似的方程也适用于阴离子。

文献 [13] 已将方程 12.17 和 12.19 用于计算二元电解质溶液向旋转圆盘电极的传质。

Newman 和 Chapman[12] 建立了适用于体积平均速度的相应方程。三种离子的情形几乎与两种离子加一种溶剂的情形同样简单。Pollard 和 Newman[14] 用与第 12.1～12.5 节平行的推导处理了这类熔盐体系。

## 12.4 溶液中的电位

现在我们要在溶液中引入一个电位，作为电流的驱动力。第 3.5 节讨论了可担当这一角色的各种候选量。此处我们只限于二元电解质。

为确保所引入的电位可以测量，先取溶液中某一点处一个合适参比电极的电位 $\Phi$ ，它是相对于溶液中固定点处同类参比电极测量的。这里指的是实际电极，而不是用充有电解质溶液的毛细管与被考察点相连的参比半电池。当然，电极平衡必须涉及阴离子或阳离子，可能还涉及溶剂。该电极反应一般可写为

$$
s_{-}M_{-}^{z-} + s_{+}M_{+}^{z+} + s_{0}M_{0} \rightleftharpoons ne^{-}, \tag{12.20}
$$

其中 $M_{i}$ 是表示物种 $i$ 化学式的符号， $s_{i}$ 是物种 $i$ 的化学计量系数。

在实际实验情形中，可能要用参比半电池代替参比电极。对于 KOH 溶液中的 Hg-HgO 之类参比半电池，若外部电解质也是 KOH，则由此引入的附加扩散电位可精确计算；若为 KCl 则不能计算（见第 2 章和第 6 章）。

将热力学原理应用于遵循方程 12.20 的参比电极，得到

$$
s_{-}\nabla\mu_{-} + s_{+}\nabla\mu_{+} + s_{0}\nabla\mu_{0} = -n F\nabla\Phi. \tag{12.21}
$$

可将该方程重新整理，用电流密度和电解质的化学势代替电化学势。将方程 12.8 和 12.9 代入方程 12.1，可得

$$
\frac{1}{z_{-}} \nabla\mu_{-} = - \frac{F}{\kappa} \mathbf{i} - \frac{t_{+}^{0}}{z_{+}\nu_{+}} \nabla\mu_{e}, \tag{12.22}
$$

其中 $\kappa$ 是溶液的电导率，其倒数由

$$
\frac{1}{\kappa} = \frac{-R T}{c_{T}z_{+}z_{-}F^{2}} ( \frac{1}{\mathcal{D}_{+-}} + \frac{c_{0}t_{-}^{0}}{c_{+}\mathcal{D}_{0-}} ). \tag{12.23}
$$

方程 12.22 可以与方程 2.68 进行比较。

由方程 12.21，可用 Gibbs-Duhem 方程消去 $\nabla\mu_{0}$ ，并把含离子电化学势梯度的项合并，得到

$$
s_{+}\nabla\mu_{+} + s_{-}\nabla\mu_{-} = \frac{s_{+}}{\nu_{+}} \nabla\mu_{e} - \frac{n}{z_{-}} \nabla\mu_{-}, \tag{12.24}
$$

因为

$$
s_{+}z_{+} + s_{-}z_{-} = -n. \tag{12.25}
$$

方程 12.21 变为

$$
-F\nabla\Phi = ( \frac{s_{+}}{n\nu_{+}} - \frac{s_{0}c}{nc_{0}} )\nabla\mu_{e} - \frac{1}{z_{-}} \nabla\mu_{-}. \tag{12.26}
$$

最后，用方程 12.22 消去 $\nabla\mu_{-}$ ，得到所要的关系

$$
\mathbf{i} = -\kappa\nabla\Phi - \frac{\kappa}{F} ( \frac{s_{+}}{n\nu_{+}} + \frac{t_{+}^{0}}{z_{+}\nu_{+}} - \frac{s_{0}c}{nc_{0}} )\nabla\mu_{e}. \tag{12.27}
$$

这一结果与方程 11.23 类似，但这里所用的电位与前面所用的静电电位有很大不同。新的定义避开了关于溶液中电位的那些可疑概念。当组成均匀时，两种电位相近；但即使存在浓度梯度，参比电极电位仍具有明确定义的物理意义。方程 12.27 可直接与方程 2.84 比较。

避免关于溶液中电位的那些可疑概念的另一途径是采用准静电电位。在更一般的框架下，这最终导致方程 12.67，此处不再深入讨论。

图 12.1 给出无电流通过时三种电极的电位随硫酸水溶液质量摩尔浓度的变化（ $25^\circ\text{C}$ ）。在给定组成下，各曲线间的垂直距离代表按第 2.4 节方法算出的这些电极之间的开路电位差，即针对溶液组成基本均匀的电池而言。同一曲线上组成不同的两点之间的电位差，代表按第 2.6 节方法算出的开路电位差，即针对电极相同但单一电解质组成不同的电池而言。注意，这类接界的电位差与接界的形成方式无关，但确实取决于输运性质以及活度系数随组成的变化。不同曲线上不同组成的两点之间的电位差，仍是与接界中组成分布无关的有意义数值。（比较习题 6.12 至 6.16。）

在考察铅酸电池不同部位的溶液时，可以设想用三种参比电极中的任何一种测量 $\Phi$ 。注意 $PbO_{2}$ 电极的组成依赖关系正好相反。若计算并绘出准静电电位，可以预计其组成依赖性要小得多，且只微弱地取决于参考离子 $n$ 的选择（见第 6.7 节）。在实际应用中（见第 22 章），可设想用 Pb 参比电极测量电池多孔 Pb 负极中的溶液，用 $PbO_{2}$ 参比电极测量电池多孔 $PbO_{2}$ 正极中的溶液。总电极电位则可相对于电池外盛有固定组成溶液的容器中的另一支 $Hg/Hg_{2}SO_{4}$ 参比电极（如图中所用的 $1\,\text{mol/kg}$ 参考）来测量。

![Figure 12.1: Potentials of Pb, PbO2, and Hg/Hg2SO4 electrodes versus the molality of sulfuric acid, plotted in such a way that vertical distances give the potenial differences between electrodes even if the composition is different.](images/Figure_12_1.png)

用本节定义的 $\Phi$ （由浸入体系中的参比电极测得）可以简便地分析含二元电解质的体系，因为接界中的组成分布总是产生相同的影响（如图 12.1 所示），且组成不同的两点之间测得的电位具有明确含义。使用电解质不同的参比电极只会带来复杂性和不确定性。然而必须强调，这一电位 $\Phi$ 与准静电电位在性质和行为上并不相同。

钠/硫电池体系可以作出与图 12.1 类似的图。电解质是组成可变的多硫化钠熔体。“硫”电极可涉及不同多硫化物物种 $S_{y}^{2-}$ 在碳或钼等惰性电极上的反应。“钠”电极可由熔融钠构成，熔融钠通过钠离子导电膜（如 $\beta^{''} -Al_{2}O_{3}$ 或某些玻璃）与多硫化物熔体隔开。若用钠电极而非硫电极测量，不同多硫化物组成两点间的开路电位差将小得多。

## 12.5 与稀溶液理论的联系

第 11 章介绍的稀溶液理论有许多有用的内容，更完整的浓溶液理论只对其稍加修正。因此，弄清这两种理论之间的关系很重要。现将方程 12.1 应用于稀溶液中的某一微量组分。此时 $c_{i} \ll c_{0}$ ，右端只有一项是重要的：

$$
c_{i}\nabla\mu_{i} = \frac{R T c_{0}}{c_{T}\mathcal{D}_{0i}} (c_{i}\mathbf{v}_{0} - c_{i}\mathbf{v}_{i}). \tag{12.28}
$$

此外，总浓度 $c_{T}$ 近似等于溶剂浓度 $c_{0}$ ，于是方程 12.28 可改写为

$$
\mathbf{N}_{i} = - \frac{\mathcal{D}_{0i}}{R T} c_{i}\nabla\mu_{i} + c_{i}\mathbf{v}_{0}. \tag{12.29}
$$

方程 12.29 与方程 11.1 仅有细微差别。扩散和电迁移的驱动力都包含在方程 12.29 的电化学势梯度之中，可见 Nernst-Einstein 方程 11.41 的适用性已隐含在该方程中。方程 12.29 的进一步展开见第 11.9 节。

$\mathcal{D}_{0i}$ 对应于稀溶液理论中的 $D_{i}$，但稀溶液理论并未显式计入次要组分彼此之间的相互作用。两种理论所定义的输运性质数目并不相同。

我们已经看到，Nernst–Einstein 关系的有效性主要基于这样的事实：迁移与扩散的驱动力都是电化学势的梯度，而把它分解为浓度项和静电位项并无基本的物理意义。Nernst–Einstein 关系在浓溶液中并没有真正失效；相反，除了 $\mathcal{D}_{0i}$ 之外，还需要其他与组成有关的输运参数才能描述这些过程。即使愿意放宽 Nernst–Einstein 关系，仅让 $D_{i}$ 和 $u_{i}$ 随浓度变化也还不够。

从 Debye–Hückel 离子互吸理论（参见第 4.1 节）和界面处分散层理论（参见第 7.4 节）中，我们可以对 Nernst–Einstein 关系的有效性获得进一步的认识。这两种理论描述的都是离子通量和对流速度为零的平衡情形。在这些条件下，并借助 Nernst–Einstein 关系，方程 11.1 变为

$$
\mathbf{N}_{i} = - \frac{z_{i}D_{i}F}{R T} c_{i}\nabla\Phi - D_{i}\nabla c_{i} = 0. \tag{12.30}
$$

积分可得离子浓度的玻尔兹曼分布：

$$
c_{i} = c_{i\infty}\exp (- \frac{z_{i}F\Phi}{R T} ) \tag{12.31}
$$

（见方程 4.1 和 7.30）。在从输运方程 12.30 过渡到热力学玻尔兹曼分布的过程中，必须借助 Nernst–Einstein 关系才能使输运性质消去。

表 12.1 就二元电解质比较了稀溶液理论与浓溶液理论的结果。为便于比较，在表述第 11.4 节的输运性质时采用了 Nernst–Einstein 关系 11.41。浓溶液理论的三个输运性质 $\mathcal{D}_{0+}, \mathcal{D}_{0-}$、$\mathcal{D}_{+-}$ 可由 $D, \kappa$ 与 $t_{+}^{0}$ 的三组独立测量值计算为浓度的函数（见第 14.2 节）。

Table 12.1 Comparison of results for binary electrolytes

| Dilute-solution theory | Concentrated solutions |
| :---: | :---: |
| Equation 11.1 | Equation 12.1 |
| Equation 11.29 | Equation 12.14 |
| Equation 11.23 | Equation 12.27 |
| $D = D_{+}D_{-}(z_{+} - z_{-})/(z_{+}D_{+} - z_{-}D_{-})$ | $\mathcal{D} = \mathcal{D}_{0+}\mathcal{D}_{0-}(z_{+} - z_{-})/(z_{+}\mathcal{D}_{0+} - z_{-}\mathcal{D}_{0-})$ |
| $t_{+} = z_{+}D_{+}/(z_{+}D_{+} - z_{-}D_{-})$ | $t_{+}^{0} = z_{+}\mathcal{D}_{0+}/(z_{+}\mathcal{D}_{0+} - z_{-}\mathcal{D}_{0-})$ |

Table 12.1 (Continued) Comparison of results for binary electrolytes

| Dilute-solution theory | Concentrated solutions |
| :---: | :---: |
| $1/\kappa = -(R T/c_{0}z_{+}z_{-}F^{2})(c_{0}t_{-}/c_{+}D_{-})$ | $1/\kappa = -(R T/c_{T}z_{+}z_{-}F^{2})(1/\mathcal{D}_{+-} + c_{0}t_{-}^{0}/c_{+}\mathcal{D}_{0-})$ |

## 12.6 应用浓溶液理论的计算示例

我们重新审视第 11.8 节引入的问题：将二元电解质置于电池中，阳离子在阳极溶解进入电解质，并在外加电位下沉积于阴极。该节用稀溶液理论推导了电流、外加电位与电池中盐浓度之间的关系，其中盐浓度是位置和输运参数的函数。现在我们用浓溶液理论来考察这些关系。

我们取阴极处的电位为零，阳极位于 $x = 0$ 处，并取两个电极上的表面过电位均为零。在 $t = 0$ 时刻，沿 $x$ 方向对对称电池通入电流，电池中装有盐 $(M^{z_{+}} )_{v_{+}} (X^{z_{-}} )_{v_{-}}$，两电极为纯金属 $M$。外加电位在溶液中同时产生电位 $\Phi$ 的梯度和盐浓度 $c$ 的梯度。用于测量溶液中任意位置电位的参比电极是方程 12.20 的一个特例：

$$
-M^{z+} + M_{(s)} \rightleftharpoons ne^{-}. \tag{12.32}
$$

我们的模型是一维的，因此电流密度和通量都可以当作标量处理。电流密度 $i$ 与电位 $\Phi$ 之间的关系由方程 12.27 给出；当溶剂和阴离子均不参与参比电极反应时，该式可简化为

$$
i = -\kappa \frac{d\Phi}{d z} - \frac{\kappa}{F} (- \frac{1}{n\nu_{+}} + \frac{t_{+}^{0}}{z_{+}\nu_{+}} ) \frac{d\mu_{e}}{d x} . \tag{12.33}
$$

由于电解质呈电中性，$\mu_{e}$ 仅取决于局部浓度，而与 $\Phi$ 无关。电荷平衡要求 $z_{+} = n$。方程 12.33 既适用于右端两项均有贡献的稳态，也适用于右端第二项为零的初始状态，因为溶液最初的浓度是均匀的。因此，$t = 0$ 时的初始电流为

$$
i_{0} = -\kappa \frac{d\Phi}{d x} , \tag{12.34}
$$

而阳极电位 $\Phi_{A}$ 为

$$
\Phi_{A} = \frac{i_{0}L}{\kappa} , \tag{12.35}
$$

其中 $L$ 是电极之间的距离。

穿过溶液的阴离子通量 $N_{-}$ 与电流密度的关系如下（方程 12.9）：

$$
N_{-} = - \frac{\mathcal{D}c_{T}c v_{-}}{R T c_{0}\nu} \frac{d\mu_{e}}{d x} + \frac{i t_{-}^{0}}{z_{-}F} , \tag{12.36}
$$

其中 $\mathcal{D}$ 是基于热力学驱动力的电解质扩散系数，$\nu$ 为盐解离所产生离子的总摩尔数（$\nu = \nu_{+} + \nu_{-}$），$c_{0}$ 为溶剂浓度，$c$ 为盐浓度（$mol/cm^{3}$），$c_{T}$ 为溶液总浓度（$c_{T} = c_{0} + \nu c$）。在稳态下，阴离子通量对所有 $x$ 均为零。于是由方程 12.36 可得关于稳态电流 $i_{ss}$ 的表达式：

$$
\frac{d\mu_{e}}{d x} = i_{ss} \frac{t_{-}^{0}}{Fz_{-}} \frac{R T c_{0}\nu}{\mathcal{D}c_{T}c\nu_{-}} . \tag{12.37}
$$

联立方程 12.37 和方程 12.12，可得

$$
\frac{d\mu_{e}}{d x} = \frac{v R T}{m} (1 + \frac{d\ln \gamma_{\pm}}{d\ln m} ) \frac{d m}{d x} = i_{ss} \frac{t_{-}^{0}}{Fz_{-}} \frac{R T c_{0}\nu}{\mathcal{D}c_{T}c\nu_{-}} . \tag{12.38}
$$

联立方程 12.38 和方程 12.12，可得

$$
\frac{d m}{d x} = \frac{i_{ss}}{FM_{0}z_{-}\nu_{-}} \frac{t_{-}^{0}}{D c_{0}} . \tag{12.39}
$$

将含质量摩尔浓度的各项归并后进行积分，即可得到浓度分布 m(x) 的隐式表达式：

$$
\int_{m(x=0)}^{m(x)} \frac{D(m)c_{0}(m)}{t_{-}^{0}(m)} d m = \frac{i_{ss}}{FM_{0}z_{-}\nu_{-}} x \tag{12.40}
$$

式中 $m(x=0)$ 与 $i_{ss}$ 为给定值。实验中控制的是电解质的平均盐质量摩尔浓度，它由 $m(x)$ 从 $x = 0$ 积分到 $x = L$ 得到。随后利用方程 2.17 便可由 $m(x)$ 直接求得摩尔盐浓度 $c(x)$ 的空间分布。令

$$
Ne = a \frac{\kappa R T(t_{-}^{0})^{2}}{F^{2}\mathcal{D}c} \frac{c_{0}}{c_{T}} = a \frac{\kappa R T(t_{-}^{0})^{2}}{F^{2}D c} (1 + \frac{d\ln \gamma_{\pm}}{d\ln m} ), \tag{12.41}
$$

其中，参数 $a$ 与盐的化学计量比相关。

$$
a = \frac{\nu}{(\nu_{+}z_{+})^{2}} . \tag{12.42}
$$

因此，在稳态下，方程 12.33 变为：

$$
i_{ss} = -\kappa \frac{d\Phi}{d x} - i_{ss}Ne. \tag{12.43}
$$

对方程 12.43 进行积分，即可得到电位的空间分布[15]。

$$
\Phi(x) - \Phi(x = L) = \Phi(x) = -i_{ss}\int_{m(x=L)}^{m(x)} \frac{1 + Ne(m)}{\kappa(m)} ( \frac{d m}{d x} )^{-1}d m \tag{12.44}
$$

其中 $d m/d x$ 采用上面得到的结果。

如果输运参数的浓度依赖性并不重要，则可利用方程 12.40 和方程 12.17 得到 $c$ 与 $x$ 之间的线性关系，

$$
c(x) - c(x = 0) = \frac{i_{ss}t_{-}^{0}}{F D z_{-}\nu_{-}} x, \tag{12.45}
$$

对单价盐，该式简化为方程 11.56。方程 12.45 适用于稀电解质，也适用于外加电位较小的浓电解质。在此极限下，

$$
\frac{d\Phi}{d x} = - \frac{\Phi_{A}}{L} , \tag{12.46}
$$

将其与方程 12.43 联立，可得

$$
\frac{L i_{ss}}{\Phi_{A}} = \frac{\kappa}{1 + Ne} . \tag{12.47}
$$

这里假设电池内的浓度梯度很小，因而可以忽略 Ne 对浓度的依赖。于是方程 12.35 和方程 12.47 给出

$$
\frac{i_{ss}}{i_{0}} = \frac{1}{1 + Ne} . \tag{12.48}
$$

在小外加电位下测量 $i_{ss}/i_{0}$ 或 $i_{ss}$ 随 $\Phi_{A}$ 的变化，即可确定 Ne；若 $\kappa, D$ 和 $d ln \gamma_{\pm} /d ln m$ 已由独立实验测得，则 Ne 又可用来确定 $t_{-}^{0}$。在稀溶液极限下，用表 12.1 给出的表达式可将方程 12.41 和方程 12.48 简化，从而得到

$$
\frac{i_{ss}}{i_{0}} = t_{+,id}, \tag{12.49}
$$

其中我们利用了在该极限情况下，活度系数与浓度无关这一事实。该方程已被用作测定二元电解质迁移数的近似方法。[16]

第 14 章将回到稳态离子电流，讨论输运性质 $\kappa, D$ 和 $t_{-}^{0}$ 的测量，以及这些性质对施加电场下浓度分布的影响。第 14 章还讨论了输运性质和热力学性质的浓度依赖性如何影响离子输运。

## 12.7 多组分输运

方程 12.1 用物种速度 $v_{i}$ 或物种通量密度 $c_{i}v_{i}$ 表示驱动力。为了将其用于物料衡算方程 11.3，必须将方程组 12.1 求逆，以便用驱动力表示物种通量。这一工作在本节中完成（见参考文献 [17–19]）。

首先应注意，含 $n$ 个物种的溶液中只有 $n - 1$ 个独立的速度差和 $n - 1$ 个独立的电化学势梯度（见方程 12.5）。因此，方程 12.1 可表示为

$$
c_{i}\nabla\mu_{i} = \sum_{j}M_{i j}(\mathbf{v}_{j} - \mathbf{v}_{0}), \tag{12.50}
$$

其中 $v_{0}$ 为其中任一物种的速度，而

$$
\begin{aligned}
M_{i j} &= K_{i j}, i \neq j \\
&= K_{i j} - \sum_{k}K_{i k}, i = j.
\end{aligned} \tag{12.51}
$$

由此还可得 $M_{i j} = M_{j i}$。注意到形如方程 12.50 的独立方程共有 $n - 1$ 个，即可将该方程求逆，得到

$$
\mathbf{v}_{j} - \mathbf{v}_{0} = -\sum_{k\neq0}L_{j k}^{0}c_{k}\nabla\mu_{k}, j \neq 0, \tag{12.52}
$$

其中矩阵 $L^{0}$ 为子矩阵 $M^{0}$ 的逆矩阵的负矩阵，

$$
\mathbf{L}^{0} = -(\mathbf{M}^{0})^{-1}, \tag{12.53}
$$

其中子矩阵 $M^{0}$ 由矩阵 $M$ 删去与物种 0 对应的行和列得到。逆矩阵 $L^{0}$ 也是对称的，即

$$
L_{i j}^{0} = L_{j i}^{0}. \tag{12.54}
$$

$L_{i j}^{0}’s$ 的某些组合与可测量的输运性质有关，在处理含液接的电池时具有特殊意义（参见第 12.8 节）。电流密度通过方程 11.2 与各离子物种的通量相关联，该式可改写为

$$
\mathbf{i} = F\sum_{i}z_{i}c_{i}\mathbf{v}_{i} = F\sum_{i}z_{i}c_{i}(\mathbf{v}_{i} - \mathbf{v}_{0}), \tag{12.55}
$$

后两个表达式的等价性由溶液的电中性保证。代入方程 12.52 可得

$$
\mathbf{i} = -F\sum_{i\neq0}z_{i}c \sum_{i k\neq0}L_{i k}^{0}c_{k}\nabla\mu_{k}. \tag{12.56}
$$

在均匀组成的溶液中，

$$
\nabla\mu_{k} = z_{k}F\nabla\Phi, \tag{12.57}
$$

其中 $\nabla\Phi$ 为电位的梯度。此时方程 12.56 变为

$$
\mathbf{i} = -F^{2}\nabla\Phi\sum_{i\neq0}z_{i}c \sum_{i k\neq0}L_{i k}^{0}z_{k}c_{k}. \tag{12.58}
$$

与同样适用于组成均匀溶液的欧姆定律（见方程 11.6）相比，

$$
\mathbf{i} = -\kappa \nabla\Phi, \tag{12.59}
$$

使我们能够确定电导率

$$
\kappa = F^{2}\sum_{i\neq0k}\sum_{\neq0}L_{i k}^{0}z_{i}c_{i}z_{k}c_{k}. \tag{12.60}
$$

尽管 $L_{i k}^{0}$ 依赖于所选的参考速度，电导率 $\kappa$ 却与该选择无关。

接下来可以确定迁移数。仍考虑组成均匀的溶液，此时方程 12.57 成立，而方程 12.52 化为

$$
\mathbf{v}_{j} - \mathbf{v}_{0} = -F\nabla\Phi\sum_{k\neq0}L_{j k}^{0}z_{k}c_{k}. \tag{12.61}
$$

对于这种组成均匀的情形，物种通量密度与电流密度、迁移数之间的关系式为：

$$
t_{j}^{0}\mathbf{i} = z_{j}Fc_{j}(\mathbf{v}_{j} - \mathbf{v}_{0}) = -t_{j}^{0}\kappa \nabla\Phi. \tag{12.62}
$$

比较方程 12.61 与方程 12.62 可知，物种 $j$ 相对于物种 0 速度的迁移数 $t_{j}^{0}$ 由下式给出

$$
t_{j}^{0} = \frac{z_{j}c_{j}F^{2}}{\kappa} \sum_{k\neq0}L_{j k}^{0}z_{k}c_{k}. \tag{12.63}
$$

需要指出的是，迁移数被定义为均匀组成溶液中某种离子所输运电流的分数。在存在浓度梯度的溶液中，迁移数仍是由方程 12.63 与 $L_{i j}^{0}’s$ 相关联的输运性质，但它不再表示离子所输运电流的分数。（可与第 11.2 节末尾的论述相比较。）参考物种选择不同，$L_{i j}’s$ 也会改变，因而相对于不同参考物种速度的迁移数并不相同（见习题 12.2）。

比较方程 12.63 与方程 12.60，或比较方程 12.62 与方程 12.55，可知迁移数之和为 1：

$$
\sum_{i}t_{i}^{0} = 1. \tag{12.64}
$$

也可以用求逆后的输运方程来描述电解质的扩散。然而这样做颇为繁琐，而且如果试图在求逆过程中消除物种 0 所处的特殊地位，系数的对称性就会变得模糊。本节的主要目的之一，是为下一节导出方程 12.66 作准备。第 2 章和第 6 章即以该方程为基础，处理电化学电池中的不可逆扩散效应。

一般而言，$\frac{1}{2}n(n - 1)$ 个系数 $\mathcal{D}_{i j}$ 在求逆后的公式中给出一个电导率和 $n - 2$ 个迁移数或比值 $t_{i}^{0}/z_{i}$。其余系数则给出各物种中性组合的扩散系数。例如，对于含溶剂以及 $K^{+}, Na^{+}$ 和 $Cl^{-}$ 离子的溶液，描述 NaCl 和 KCl 在溶剂中的扩散需要一个电导率、两个独立的迁移数和三个扩散系数。这六个输运性质对应于该体系的六个系数 $\mathcal{D}_{i j}$，并可由此导出。

多组分扩散方程的求逆可以在数字计算机上完成，以便求解所关心的问题。[20,21] 这类程序能够处理一维体系，其中可包含任意数目的均相与非均相反应、瞬态过程、流体流动，以及物性随组成或温度变化的多组分扩散。值得注意的应用包括膜与熔盐。文献 [13] 和 [20] 在计算速度分布的同时，还正确计入了黏度和密度随位置的变化。在文献 [20] 所处理的气体体系中，温度由表面的 $1200^\circ\text{C}$ 变到本体的 $20^\circ\text{C}$。第 C.6 节给出了一个求解含电迁移的多组分扩散问题的示例。与二元电解质或气体体系不同，多组分扩散所需的物性数据往往不够详尽，因此必须作合理估算，或者将某些关键性质当作拟合参数，在理论与实验比较时加以调整。

## 12.8 液接电位

第 2 章已经表明，许多电化学电池都包含组成不均匀、因而发生扩散的液接区域。要计算这类电池的开路电位，特别是计算此类液接区中离子电化学势的变化，就必须考虑这些输运过程。

方程 12.56 即使在非均匀溶液中仍然适用，现在可以用电导率和迁移数将其重新写出。交换方程 12.56 中的求和次序，可得

$$
\mathbf{i} = -F\sum_{i\neq0}c_{i}\nabla\mu \sum_{i k\neq0}L_{k i}^{0}z_{k}c_{k}, \tag{12.65}
$$

其中我们还重新标记了下标。由于 $L_{i k}^{0} = L_{k i}^{0}$，将方程 12.63 代入方程 12.65 可得

$$
\frac{F}{\kappa} \mathbf{i} = -\sum_{i} \frac{t_{i}^{0}}{z_{i}} \nabla\mu_{i}. \tag{12.66}
$$

正如第 12.7 节已经指出的，参考物种选择不同，迁移数也会改变，但从推导可以看出方程 12.66 仍然成立。然而方程 12.63 表明，即使对中性物种，比值 $t_{j}^{0}/z_{j}$ 也不为零。虽然参考速度可以任意取为任何一种物种（无论带电与否）的速度，但通常取溶剂的速度。此时若不存在其他中性组分便没有问题，因为对参考物种而言比值 $t_{i}^{0}/z_{i}$ 恒为零。

习题 12.7 表明，若采用其他参考速度（如质量平均速度或摩尔平均速度），方程 12.66 仍具有相同的形式。同样需要谨慎，因为此时对中性物种而言比值 $t_{i}/z_{i}$ 并不为零。

方程 12.66 在计算含液接的电池电位时十分有用。第 2.5 节曾对其作过介绍和讨论，第 2 章和第 6 章又将其用于液接问题。在通常关心的情况下，电流密度假定为零，但方程 12.66 也允许估计少量电流通过所产生的影响。一般说来，只有当液接区中的浓度分布已知时，方程 12.66 才有实用价值。而浓度分布并不能由方程 12.66 确定，它取决于扩散定律（方程 12.1 或 12.52）以及液接的形成方式。

将方程 3.19 代入方程 12.66，可得

$$
\begin{aligned}
F\nabla\Phi &= - \frac{F}{\kappa} \mathbf{i} - R T \sum_{i} \frac{t_{i}^{0}}{z_{i}} \nabla \ln c_{i} \\
&\quad - R T \sum_{i} \frac{t_{i}^{0}}{z_{i}} \nabla(\ln f_{i} - \frac{z_{i}}{z_{n}} \ln f_{n}),
\end{aligned} \tag{12.67}
$$

其中 $\Phi$ 是相对于物种 $n$ 的准静电位。该方程曾用于第 6 章，可与方程 11.44 或方程 11.11 相比较，并提供了与稀溶液理论之间的又一联系。这也提示了 Nernst–Einstein 关系的有效性（参见第 12.5 节），因为该关系是推导方程 11.44 时所必需的。

## 习题

12.1 由方程 12.1、12.2、11.2 和 12.3 推导方程 12.8 和 12.9。

12.2 对于组成均匀的溶液，物种相对于速度 $\mathbf{v}$ 的迁移数 $t_{i}$，由下式定义

$$
t_{i}\mathbf{i} = z_{i}Fc_{i}(\mathbf{v}_{i} - \mathbf{v})
$$

该方程表明，物种 $i$ 相对于速度 $\mathbf{v}$ 的通量在电流密度中所占的份额为 $t_{i}$。

(a) 令 $t_{i}'$ 为物种 $i$ 相对于速度 $\mathbf{v}'$ 的迁移数。证明：两个物种 $i$ 和 $j$ 相对于速度 $\mathbf{v}$ 和 $\mathbf{v}'$ 的迁移数满足

$$
\frac{t_{i}' - t_{i}}{z_{i}c_{i}} = \frac{t_{j}' - t_{j}}{z_{j}c_{j}}.
$$

(b) 对于二元电解质，证明

$$
\frac{t_{0}^{+}}{z_{0}} = -\frac{c_{0}t_{+}^{0}}{z_{+}c_{+}},
$$

从而说明对于中性物种，比值 $t_{i}/z_{i}$ 并不总是零。这里 $t_{0}^{+}$ 是溶剂相对于阳离子速度的迁移数。

(c) 对于二元电解质溶液，证明

$$
\mathbf{v} - \mathbf{v}_{0} = \frac{1}{\rho}[-\frac{M_{e}\mathcal{D}}{\nu R T}\frac{c_{T}}{c_{0}}c\nabla\mu_{e} + \frac{\mathbf{i}}{F}(\frac{M_{+}t_{+}^{0}}{z_{+}} + \frac{M_{-}t_{-}^{0}}{z_{-}})],
$$

其中 $v$ 是质量平均速度，并导出下文方程 12.17 给出的 $t_{+}$ 与 $t_{+}^{0}$ 之间的关系。

(d) 以类似的方式，导出下文方程 12.17 给出的 $t_{+}^{*}$ 与 $t_{+}^{0}$ 之间的关系。

12.3 由方程 12.27 推导方程 2.75。

12.4 由方程 12.49 推导方程 12.27，注意 $\Phi$ 在这两个方程中代表不同的量。

12.5 对于二元电解质溶液，

(a) 写出矩阵 $M$ 和 $M^{0}$ 的形式。

(b) 求 $M^{0}$ 的逆，得到 $L^{0}$。

(c) 将 (b) 部分的结果代入方程 12.60 和 12.62，验证关于迁移数的方程 12.11 和关于电导率的方程 12.23。

(d) 将 (b) 部分的结果代入方程 12.52，并利用方程 2.58 消去单个离子的电化学势，导出离子通量的表达式 12.8 和 12.9。

12.6 将第 12.7 节的推演方法用于四组分体系 $0, +, -$ 与 3。设物种 3 带电。在后续应用中，可令 $z_{3} = 0$ 以处理混合溶剂或膜；也可令 $c_{0}$ 为零以处理熔融盐。

12.7 利用习题 12.2(a) 的结果，证明方程 12.66 中的 $t_{i}^{0}$ 可以用相对于任意参考速度的迁移数代替；也就是说，证明

$$
\sum_{i}\frac{t_{i}}{z_{i}}\nabla\mu_{i} = \sum_{i}\frac{t_{i}'}{z_{i}}\nabla\mu_{i}.
$$

12.8 计算扩散速度 $D_{i} \nabla ln c_{i}$ 与电迁移速度 $z_{i}u_{i}F \nabla \Phi$ 的大小，并与典型对流速度的大小作比较。

12.9 除连续性方程

$$
\frac{\partial\rho}{\partial t} + \nabla\cdot(\rho\mathbf{v}) = 0
$$

（见方程 15.2）外，还利用习题 12.2(c) 中 $\mathbf{v} - \mathbf{v}_{0}$ 的表达式，由方程 12.14 导出方程 12.17。

12.10 证明方程 12.13 中出现的 $1 - d\ln c_{0}/d\ln c$ 也可写成

$$
\frac{\rho}{c_{0}M_{0}}(1 - \frac{d\ln\rho}{d\ln c}) = \frac{1}{c_{0}V_{0}}.
$$

此处可参考附录 A（另见习题 2.1）。

12.11 用准静电位而非参比电极电位，建立浓二元电解质欧姆定律的广义形式。可以使用 $f_{i,n}$ 的简写记号，其中 $f_{i,n}$ 由

$$
\ln f_{i,n} = \ln f_{i} - \frac{z_{i}}{z_{n}}\ln f_{n}
$$

定义；但要注意，由于只有两种离子，可能会带来一些简化。

当 $\mathcal{D}_{0+} = \mathcal{D}_{0-}$ 时，是否会出现什么特别的情况？稀溶液理论表明，此时不存在扩散电位。

12.12 根据图 12.1，估计当 $PbO_{2}$ 电极处于 $m_{2} = 2\,\text{mol/kg}$、Pb 电极处于 $m_{1} = 4\,\text{mol/kg}$ 时，铅酸电池中电流中断时的电位差。估计 $H_{2}SO_{4}$ 的 $5\,\text{mol/kg}$ 溶液与 $1\,\text{mol/kg}$ 溶液中的准静电位之差。

## 符号说明

- 与盐的化学计量有关的参数

- $a_{+-}^{\theta}$ 表示二级参考态的性质， $\text{L/mol}$

- $c$ 单一电解质的摩尔浓度， $mol/cm^{3}$

- $c_{i}$ 物种 $i$ 的浓度， $mol/cm^{3}$

- $c_{T}$ 溶液的总浓度， $mol/cm^{3}$

- $D$ 实测的电解质扩散系数， $cm^{2}/s$

- $D_{i}$ 物种 $i$ 的扩散系数， $cm^{2}/s$

- $\mathcal{D}$ 基于热力学驱动力的电解质扩散系数， $cm^{2}/s$

- $\mathcal{D}_{i j}$ 物种 $i$ 与 $j$ 相互作用的扩散系数， $cm^{2}/s$

- $f_{+-}$ 电解质的平均摩尔活度系数

- $F$ 法拉第常数，$96,487\,\text{C/mol}$

- $i$ 电流密度， $A/cm^{2}$

- $i_{ss}$ 稳态电流

- $i_{0}$ 初始电流

- $K_{i j}$ 物种 $i$ 与 $j$ 相互作用的摩擦系数， $J\cdot s/cm^{5}$

- $L$ 两极间的距离

- $L_{i j}^{0}$ 逆输运系数， $cm^{5}/J\cdot s$

- $m$ 单一电解质的质量摩尔浓度， $\text{mol/kg}$

- $M_{e}$ 电解质摩尔质量， $\text{g/mol}$

- $M_{i}$ 物种 $i$ 化学式的符号

- $M_{i}$ 物种 $i$ 的摩尔质量， $\text{g/mol}$

- $M_{i j}$ 修正的摩擦系数， $J\cdot s/cm^{5}$

- $n$ 参与电极反应的电子数量

- $n$ 溶液中存在的物种数量

- Ne Newman 数

- $N_{i}$ 物种 $i$ 的通量， $mol/cm^{2}s$

- $R$ 通用气体常数， $8.3143\,\text{J/mol}$·$K$

- $s_{i}$ 电极反应中物种 $i$ 的化学计量系数

- $t$ 时间， $s$

- $t_{+,id}$ $i_{ss}$ 与 $i_{0}$ 之比

- $t_{i}$ 物种 $i$ 相对于质量平均速度的迁移数

- $t_{i}^{0}$ 物种 $i$ 相对于物种 0 速度的迁移数

- $t_{i}^{*}$ 物种 $i$ 相对于摩尔平均速度的迁移数

- $T$ 绝对温度， $K$

- $u_{i}$ 物种 $i$ 的迁移率， $cm^{2}\cdot mol/J\cdot s$

- $\mathbf{v}$ 质量平均速度， $\text{cm/s}$

- $v_{i}$ 物种 $i$ 的速度， $\text{cm/s}$

- $\mathbf{v}^{*}$ 摩尔平均速度， $\text{cm/s}$

- $x_{e}$ 电解质的摩尔分数 $= c/c_{T}$

- $z_{i}$ 物种 $i$ 的电荷数

- $\gamma_{+-}$ 电解质的平均质量摩尔活度系数

- $\kappa$ 电导率， $\text{S/cm}$

- $\mu_{e}$ 电解质的化学势， $\text{J/mol}$

- $\mu_{i}$ 物种 $i$ 的电化学势， $\text{J/mol}$

- $\nu$ 一摩尔电解质离解成的离子摩尔数

- $\nu_{+}, \nu_{-}$ 一分子电解质解离成的阳离子数和阴离子数

- $\rho$ 密度， $g/cm^{3}$

- $\rho_{i}$ 单位体积内物种 $i$ 的质量， $g/cm^{3}$

- $\Phi$ 电位， $V$

- $\Phi_{A}$ 阳极电位

- $\omega_{e}$ 电解质质量分数

- 下标

- 物种 0，一般为溶剂

## 参考文献

1. $R$. Byron Bird, Warren $E$ Stewart, and Edwin $N$. Lightfoot. Transport Phenomena, 2 (New York: Wiley, 2002).

2. Lars Onsager, “Theories and Problems of Liquid Diffusion,” Annals of the New York Academy of Sciences, 46 (1945), 241-265.

3. Richard W. Laity, “General Approach to the Study of Electrical Conductance and Its Relation to Mass Transport Phenomena,” Journal of Chemical Physics, 30 (1959), 682-691.

4. Richard W. Laity, “An Application of Irreversible Thermodynamics to the Study of Diffusion,” Journal of Physical Chemistry, 63 (1959), 80-83.

5. Alfred Klemm, “Thermodynamik der Transportvorgänge in Ionengemischen und ihre Anwendung auf isotopenhaltige Salze und Metalle,” Zeitschrift für Naturforschung, 8a (1953), 397-400.

6. A. Klemm, “Zur Phanomenologie der isothermen Diffusion in Elektrolyten,” Zeitschrift fur Naturforschung, 17a (1962), 805-807.

7. J. $M$. Burgers, “Some Problems of Magneto-Gasdynamics,” in Sydney Goldstein, ed., Lectures on Fluid Mechanics (London: Interscience, 1960), pp. 271-299.

8. $E. N$. Lightfoot, $E. L$. Cussler, Jr., and $R. L$. Rettig, “Applicability of the Stefan-Maxwell Equations to Multicomponent Diffusion in Liquids,” AIChE Journal, 8(1962), 708-710.

9. C. Truesdell, “Mechanical Basis of Diffusion,” Journal of Chemical Physics, 37 (1962), 2336-2344.

10. Ole Lamm, “Studies in the Kinematics of Isothermal Diffusion: A Macro-Dynamical Theory of Multicomponent Fluid Diffusion,” in $I$. Prigogine, ed., Advances in Chemical Physics, Vol. 6 (New York, Wiley, 1964), pp. 291-313.

11. John Newman, Douglas Bennion, and Charles W. Tobias, “Mass Transfer in Concentrated Binary Electrolytes,” Berichte der Bunsengesellschaft für physikalische Chemie, 69 (1965), 608-612. [For corrections see ibid., 70 (1966), 493.]

12. John Newman and Thomas W. Chapman, “Restricted Diffusion in Binary Solutions,” AIChE Journal, 19 (1973), 343-348.

13. J. Newman and $L$. Hsueh, “The Effect of Variable Transport Properties on Mass Transfer to a Rotating Disk,” Electrochimica Acta, 12 (1967), 417-427.

14. Richard Pollard and John Newman, “Transport Equations for a Mixture of Two Binary Molten Salts in a Porous Electrode,” Journal of the Electrochemical Society, 126 (1979), 1713-1717.

15. $N$. P. Balsara and J. Newman, “Relationship between Steady-State Current in Symmetric Cells and Transference Number of Electrolytes Comprising Univalent and Multivalent Ions,” Journal of The Electrochemical Society, 162 (2015), A2720-A2722.

16. P. $G$. Bruce and C. A. Vincent, “Steady-State Current Flow in Solid Binary Electrolyte Cells”, Journal of Electroanalytical Chemistry, 255 (1987), 1-

17. 17. Richard J. Bearman, “The Onsager Thermodynamics of Galvanic Cells with Liquid-Liquid Junctions,” Journal of Chemical Physics, 22 (1954), 585-587.

18. Richard J. Bearman and John $G$. Kirkwood, “Statistical Mechanics of Transport Processes. XI. Equations of Transport in Multicomponent Systems,” Journal of Chemical Physics, 28 (1958), 136-145.

19. William $H$. Smyrl and John Newman, “Potentials of Cells with Liquid Junctions,” Journal of Physical Chemistry, 72 (1968), 4660-4671.

20. Richard Pollard and John Newman, “Silicon Deposition on a Rotating Disk,” Journal of the Electrochemical Society, 127 (1980), 744-752.

21. Bernard Tribollet and John Newman, “Impedance Model for a Concentrated Solution: Application to the Electrodissolution of Copper in Chloride Solutions,” Journal of the Electrochemical Society, 131 (1984), 2780-2785.
