# 第 7 章：双电层结构

我们对双电层的认识大多来自对汞与电解质溶液接触体系的研究。汞电极适合用于研究双电层的性质，因为它是液体，其表面张力可以直接测量。正如本章将要说明的，表面张力这一额外的可测量为认识界面电荷提供了依据。在相当宽的电位范围内，汞对水溶液的反应性较低，因此不会发生法拉第反应而干扰电容电流的研究。最后，汞滴是重现性很好的表面。

双电层的研究包括两个方面：热力学与微观模型。热力学为表达电位、表面张力与本体溶液组成之间的关系，以及为确定界面上各物种的表面浓度，提供了可靠的基础。双电层分散部分与内层的微观模型，为表面张力、双电层电容等宏观可测量量的行为提供了解释，并给出了双电层详细结构的有用图景。通过将微观模型的预言与电容等热力学性质的测量结果相比较，人们获得了对双电层结构的深入认识。在许多情况下，这种比较表明双电层可能由多个吸附层或取向层构成，因而很难找到能唯一解释这些数据的模型。然而，本章所讨论的简单模型——一个与带电表面相邻的分散区，其中可以含或不含吸附离子——已被证明有助于对电动力学效应和胶体效应作出定性解释，这些效应将在第 9 章和第 10 章中讨论。

## 7.1 双电层的定性描述

为什么会有双电层？界面处之所以出现双电层，首先是因为溶液中的某些物种可能倾向于靠近固体。我们设想一个固体-溶液界面，并假设固体本身不带电荷（见图 7.1）。如果溶液是碘化钾的水溶液，那么可以设想，碘离子比钾离子更倾向于非常靠近界面。这样就形成了一个双电荷层，其分散部分位于溶液中，且其中钾离子多于碘离子。双电层分散部分中过量的钾离子，平衡了紧靠界面处过量的碘离子。

![Figure 7.1: Solid-solution interface with no charge in the solid.](images/Figure_7_1.png)

![Figure 7.2: Excess electric charge density in the diffuse part of the double layer.](images/Figure_7_2.png)

![Figure 7.3: Dipole moment in a water molecule.](images/Figure_7_3.png)

非常靠近界面的碘离子可以看作是通过共价（或特性）力与固体本身结合的。溶液中的过量钾离子受到吸附碘离子的电吸引作用，无法游移到离界面很远的地方。它们究竟能游移多远，取决于电场力与力图使离子游移的热运动之间的平衡。这一距离由 Debye 长度表征（见方程 4.9）：

$$
\lambda = \sqrt{\frac{\epsilon R T}{2z^{2}F^{2}c_{\infty}}} \tag{7.1}
$$

对于价数对称的单一盐（$z_{+} = - z_{-} = z$）。图 7.2 给出了离开固体表面的电荷密度 $\rho_{e}$ 的分布。Debye 长度可达约 $1\,\text{nm}$。

现在考虑一个（仍不带电荷的）固体与纯水之间的界面。设一个水分子如图 7.3 所示，即它具有非零的电偶极矩，换句话说，分子内部存在电荷分离。即使在这种简单的情形下，氧与氢靠近固体表面的倾向也可能不同，因而水分子可能在表面处取向。这同样是界面上的一个双电荷层（见图 7.4）。在任何情况下，整个界面——包括性质从一个体相过渡到另一体相的全部区域——都是电中性的；在这一特例中这一点很容易看出，因为水分子本身是中性的。

![Figure 7.4: Oriented water molecules at an interface with no charge in the solid.](images/Figure_7_4.png)

![Figure 7.5: Metal-solution interfaces arranged so that the charge on the metal can be varied. Now there is a charge in the metal near the interface with the solution.](images/Figure_7_5.png)

![Figure 7.6: Steady potential distribution in a system of ideally polarizable electrodes.](images/Figure_7_6.png)

形成双电层的第二个原因是，我们可以改变界面金属侧的电荷。现在设想两个暴露在溶液中的金属表面（见图 7.5）。再假设我们能在这两块金属之间施加可观的电位差，而稳态下没有可观的电流通过。那么，电位降发生在哪里？由于不存在欧姆电位降，电位降不可能出现在金属相或溶液中，因此必定发生在界面上（见图 7.6）。于是，界面处存在一个可用外部电源调节的电位跃变。这样，我们就能同时改变金属表面处的电荷。

我们可以在不发生电极反应的情况下改变表面金属侧的电荷，同时改变电位，这一思想十分重要。在实践中这或许只能近似做到，但可以近似到足够接近、满足我们需要的程度。这样的电极体系称为理想极化电极。

![Figure 7.7: Structure of the double layer. The charge on the metal side of the interface is q. Specifically adsorbed ions or molecules are located at the inner Helmholtz plane, while solvated adsorbed ions are located beyond (but not quite at) the outer Helmholtz plane. The diffuse layer is like the bulk of the solution except that it is not electrically neutral, but rather has a net charge q2. The diffusion layer is electrically neutral but may have a nonuniform salt concentration.](images/Figure_7_7.png)

双电层模型如图 7.7 所示，其中 $y_{m}$ 是金属的表面，本章假设它是不可穿透的屏障。金属上的电荷 $q$ 可以存在于该表面上。内 Helmholtz 面（IHP）是吸附在表面上的离子或分子中心所在的平面，例如图 7.4 所示的水分子。外 Helmholtz 面（OHP）是溶剂化离子中心处于其最接近表面距离处的位置。溶剂分子使溶剂化离子不能直接接触表面。IHP 处的表面电荷记为 $q_{1}$。紧邻 OHP 的是分散层，这是一个具有净电荷 $q_{2}$ 的区域，由分散在电解质溶液中的溶剂化阴离子和阳离子构成。扩散层含有相同的电解质溶液。扩散层中虽然可能存在盐的浓度梯度，但它与分散层的不同之处在于扩散层是电中性的。整个界面区域是电中性的：

$$
q + q_{1} + q_{2} = 0. \tag{7.2}
$$

3.1 节末尾的例子旨在说明：要在任意可观的距离上实现任何可观的电荷分离，需要极大的电位。习题 7.7 也说明了界面区域中电位变化的幅度。

如果在图 7.5 中两块金属最初都不带电，且都是理想极化电极，那么通入电流会把电荷从一块金属转移到另一块金属，使两者带上等量异号的电荷。电流也会流过溶液，从一个双电层的溶液侧把电荷转移到另一个双电层的溶液侧，使两个双电层中的电荷 $q_{1} + q_{2}$ 等量异号。最后，达到稳态时，整个系统是电中性的，本体金属相和溶液相是电中性的，两个界面区域也各自是电中性的。然而，我们已经在一个约为 $1\,\text{nm}$ 的小距离内，在每个双电层中实现了电荷分离，界面两侧的电荷 $q$ 或 $q_{1} + q_{2}$ 并不为零。

我们更仔细地考察如何了解表面金属侧的电荷。在许多这类情形中，汞是一种有用的电极材料，由它得出的许多概念也被用于固体电极。我们让汞从毛细管末端滴入电解质溶液中（见图 7.8）。首先考虑汞储器不加电荷、而其电位相对于参比电极（例如图 7.11 所示的 Ag/AgCl 电极）进行监测的情形。汞滴下落时会迅速带走汞储器中过剩的电荷，因此很快汞滴就不带电，即 $q = 0$。汞在这种状态下的电位称为零电荷点。

![Figure 7.8: Apparatus for determining the point of zero charge on mercury in an electrolytic solution.](images/Figure_7_8.png)

![Figure 7.9: Apparatus for charging mercury drops in an electrolytic solution.](images/Figure_7_9.png)

如果观察下落过程中的一个汞滴，我们可能会发现，由于碘离子比钾离子更倾向于靠近汞表面，因而形成了双电层。球形对称的吸附碘离子壳层不会引起汞滴内电荷的任何重新分布，因为球形电荷壳层对其内部的电荷不能施加任何电场力。相反，碘离子的吸附壳层由双电层分散部分中过量的钾离子所平衡（见本节前两段）。

现在设想我们改变汞储器的电位，即在金属表面加上电荷（见图 7.9）。每个汞滴下落时，其表面都会带走少量这种电荷。通过测量电流，我们就能知道每个汞滴表面的电荷量。决定电荷 $q$ 的只有电流、汞滴尺寸以及汞滴之间的时间间隔。

这类体系的电荷-电位关系使我们可以定义双电层的电容，其数值约为 $30\,\mu\text{F/cm}^{2}$，是相当大的值。对于相对介电常数为 78.3 的平行板电容器，这相当于约 $2.3\,\text{nm}$ 的极板间距，也印证了前述双电层之薄。

在上述讨论中，我们区分了电场力与共价（或特性）力。尽管这一概念很有用，但实际上很难作出精确的区分。该问题已在第 3 章中讨论过。在界面现象的宏观描述中，应当用参比电极来评估电极相对于溶液的电位；而在微观模型中，则可以借助静电电位的概念。

## 7.2 Gibbs 吸附等温式

界面是两相之间的区域，这里假定两相都是均匀的。界面内存在从一相性质到另一相性质的过渡，界面厚度 $\tau$ 可以从 1 变化到 $10\,\text{nm}$（见图 7.10）。界面的热力学处理通常从考虑一个由界面与相邻两个均匀相组成的系统开始。系统的广延性质必须归属于这三个区域。例如，系统中某物种的摩尔数 $n_{i}$ 可以写成

$$
n_{i} = n_{i}^{\alpha} + n_{i}^{\beta} + n_{i}^{\sigma}. \tag{7.3}
$$

未分配给均相的那些摩尔被分配给界面。

表面浓度 $\Gamma_{i}$ ，可写成

$$
\Gamma_{i} = \frac{n_{i}^{\sigma}}{A} , \tag{7.4}
$$

其中 A 是界面的面积，通常用 $mol/cm^{2}$ 表示。

应当认识到，$\Gamma_{i}$ 的定义存在一定的模糊性，因为界定界面的表面的位置尚未指定。由于界面的详细结构无法直接观测，Gibbs 在其对该问题的经典热力学处理中把界面厚度取为零。这样，只需指定一个表面的位置。在图 7.10 中选取位置 $y = y_{I}$。于是，表面浓度的定义可表示为

$$
\Gamma_{i}^{I} = \int_{-\infty}^{y_{I}}(c_{i} - c_{i}^{\alpha})d y + \int_{y_{I}}^{\infty}(c_{i} - c_{i}^{\beta})d y. \tag{7.5}
$$

式中给 $\Gamma_{i}$ 加上上标 $I$，是为强调所得到的 $\Gamma_{i}$ 值取决于为 Gibbs 表面所选定的位置 $y_{I}$。例如，若选取位置 $y_{II}$，则表面浓度 $\Gamma_{i}^{I}$ 与 $\Gamma_{i}^{II}$ 之间的关系为

$$
\Gamma_{i}^{I} - \Gamma_{i}^{II} = (c_{i}^{\alpha} - c_{i}^{\beta})(y_{II} - y_{I}). \tag{7.6}
$$

![Figure 7.10: Interfacial, nonhomogeneous region of thickness τ between two homogeneous phases.](images/Figure_7_10.png)

因此，只有当物种 $i$ 在两个相邻均匀相中的本体浓度相同时，才能得到 $\Gamma_{i}$ 的明确值。对于某些可吸附在空气-溶液界面上、但基本上不溶于相邻相的有机化合物，这一情形在相当好的近似下成立。

如上定义的表面浓度 $\Gamma_{i}$ 很容易为负值。只要注意考虑到这一点，Gibbs 表面位置选择上的模糊性通常是无害的。可以采用某种约定来固定表面浓度，例如取给定参考物种（通常是溶剂）的 $\Gamma_{i}$ 为零，或取界面的质量为零。另一种做法是使用称为 Gibbs 不变量的量，它们与为 Gibbs 表面所选的位置无关。例如，量 $\frac{\Gamma_{i}}{c_{i}^{\alpha} - c_{i}^{\beta}} - \frac{\Gamma_{j}}{c_{j}^{\alpha} - c_{j}^{\beta}}$ 就是这样的不变量。

强度量在其于相邻的均匀相中取值相同时，才可以归属于界面。例如，温度和达到平衡的物种的化学势对界面是有意义的。

表面张力 $\sigma$ 是界面特有的一种强度性质。它取决于相邻相的温度和组成。表面张力既有力学含义，即体现为作用于界面的力，也有热力学含义，即体现为单位面积的表面能。例如，本节第一段所考虑系统的 Gibbs 函数变化为

$$
d G = -S d T + V d p + \sigma d A + \sum_{i}\mu_{i} d n_{i}. \tag{7.7}
$$

在恒温、恒压和恒定组成下积分，同时让面积和摩尔数由零变到某个非零值，可得

$$
G = \sigma A + \sum_{i}\mu_{i}n_{i}. \tag{7.8}
$$

如果我们也将其表示为

$$
G = G^{\sigma} + G^{\alpha} + G^{\beta} = G^{\sigma} + \sum_{i}\mu_{i}(n_{i}^{\alpha} + n_{i}^{\beta}), \tag{7.9}
$$

我们就可以证明，表面张力是表面的超额 Gibbs 自由能（单位面积）

$$
\sigma = \frac{G^{\sigma}}{A} - \sum_{i}\mu_{i}\Gamma_{i}. \tag{7.10}
$$

顺便指出，由方程 7.8 可以看出，表面张力是 Gibbs 不变量，与 Gibbs 表面位置的选择无关。

将方程 7.8 微分并代入方程 7.7，可得

$$
Ad\sigma = -S d T + V d p - \sum_{i}n_{i} d\mu_{i}. \tag{7.11}
$$

例如，对于 $\alpha$ 和 $\beta$ 相的 Gibbs-Duhem 关系，

$$
0 = -S^{\alpha} d T + V^{\alpha} d p - \sum_{i}n_{i}^{\alpha} d\mu_{i}, \tag{7.12}
$$

我们获得

$$
Ad\sigma = -S^{\sigma} d T + V^{\sigma} d p - \sum_{i}n_{i}^{\sigma} d\mu_{i} \tag{7.13}
$$

或者

$$
d\sigma = -s^{\sigma} d T + \tau d p - \sum_{i}\Gamma_{i} d\mu_{i}, \tag{7.14}
$$

其中

$$
\begin{aligned}
S^{\sigma} &= As^{\sigma} = S - S^{\alpha} - S^{\beta}, \\
V^{\sigma} &= A\tau = V - V^{\alpha} - V^{\beta}.
\end{aligned} \tag{7.15}
$$

方程 7.14 是 Gibbs-Duhem 关系的表面类似式，当 $d T = 0$ 时称为 Gibbs 吸附等温式。按 Gibbs 的约定，分配给界面的体积为零，$\tau$ 也可以取为零。然而，Guggenheim 更愿意认为界面具有非零厚度。无论采用哪种做法，方程 7.14 都适用，且与界定界面的那个或那些表面的位置选择无关。

Gibbs 吸附方程可用于确定表面浓度 $\Gamma_{i}$，因为准确直接测量 $\Gamma_{i}$ 通常比测定表面张力的变化并使用方程 7.14 更困难。

应用 Gibbs 吸附方程时应注意，它适用于处于平衡的两相之间的界面。因此，变化必须在该相平衡的约束下进行，并因此减少一个自由度。对于二组分体系，可以取温度和一个摩尔分数作为独立变量。结合各均匀相的 Gibbs-Duhem 方程，方程 7.14 变为

$$
d\sigma = -(s^{\sigma} - \frac{s^{\alpha} - s^{\beta}}{c_{1}^{\alpha} - c_{1}^{\beta}} \Gamma_{1})d T - (\Gamma_{2} - \frac{c_{2}^{\alpha} - c_{2}^{\beta}}{c_{1}^{\alpha} - c_{1}^{\beta}} \Gamma_{1})d\mu_{2}, \tag{7.16}
$$

其中 $s^{\alpha}$ 和 $s^{\beta}$ 分别是 $\alpha$ 和 $\beta$ 相的单位体积熵。

$$
d\mu_{2} = [\bar{S}_{2}^{\alpha} + \bar{V}_{2}^{\alpha}( \frac{\partial p}{\partial T} )_{x_{2}^{\alpha},sat}]d T + [( \frac{\partial\mu_{2}}{\partial x_{2}^{\alpha}} )_{T,p} + \bar{V}_{2}^{\alpha}( \frac{\partial p}{\partial x_{2}^{\alpha}} )_{T,sat}]d x_{2}^{\alpha}, \tag{7.17}
$$

我们最终得到

$$
\begin{aligned}
d\sigma &= - \lbrace s_{(1)}^{\sigma} + \Gamma_{2(1)}[\bar{S}_{2}^{\alpha} + \bar{V}_{2}^{\alpha}( \frac{\partial p}{\partial T} )_{x_{2}^{\alpha},sat}] \rbrace d T \\
&\quad - \Gamma_{2(1)}[( \frac{\partial\mu_{2}}{\partial x_{2}^{\alpha}} )_{T,p} + \bar{V}_{2}^{\alpha}( \frac{\partial p}{\partial x_{2}^{\alpha}} )_{T,sat}]d x_{2}^{\alpha},
\end{aligned} \tag{7.18}
$$

其中

$$
s_{(1)}^{\sigma} = s^{\sigma} - \frac{s^{\alpha} - s^{\beta}}{c_{1}^{\alpha} - c_{1}^{\beta}} \Gamma_{1} \quad\quad\text{and}\quad \Gamma_{2(1)} = \Gamma_{2} - \frac{c_{2}^{\alpha} - c_{2}^{\beta}}{c_{1}^{\alpha} - c_{1}^{\beta}} \Gamma_{1} \tag{7.19}
$$

分别为界面熵和物种 2 的表面浓度，二者均按使 $\Gamma_{1(1)} = 0$ 的 Gibbs 表面计算。我们看到，在恒定温度下测量表面张力随 $x_{2}^{\alpha}$ 的变化，即可确定 $\Gamma_{2(1)}$；随后在恒定 $x_{2}^{\alpha}$ 下测量表面张力随温度的变化，即可确定表面熵 $s_{(1)}^{\sigma}$。

## 7.3 Lippmann 方程

现在我们希望把 Gibbs 吸附等温式应用于涉及理想极化电极的界面。我们考虑图 7.11 所示的系统。这里用对电极来维持汞的电位，该电位相对于氯化银参比电极测量。后一回路可用下图表示

$$
\overset{\alpha}{\text{Pt}(s)} | \overset{\beta}{\text{Ag}(s)} | \overset{\delta}{\text{AgCl}(s)} | \overset{\epsilon}{\text{KCl in H}_{2}\text{O}} | \overset{\lambda}{\text{Hg}(l)} | \overset{\alpha'}{\text{Pt}(s),} \tag{7.20}
$$

其电位可以用第 2 章的方法表示为

$$
F U = -F(\Phi^{\alpha} - \Phi^{\alpha'}) = \mu_{e^{-}}^{\alpha} - \mu_{e^{-}}^{\alpha'} = \mu_{Cl^{-}}^{\epsilon} - \mu_{e^{-}}^{\lambda} + \mu_{Ag}^{\beta} - \mu_{AgCl}^{\delta}. \tag{7.21}
$$

对于恒温下汞表面张力的变化，Gibbs 吸附等温式（方程 7.14）变为

$$
d\sigma = -\Gamma_{e^{-}} d\mu_{e^{-}}^{\lambda} - \Gamma_{K^{+}} d\mu_{K^{+}}^{\epsilon} - \Gamma_{Cl^{-}} d\mu_{Cl^{-}}^{\epsilon}. \tag{7.22}
$$

我们认为汞相 $\lambda$ 由汞原子和电子组成。由于取 $d\mu_{Hg}^{\lambda} = 0$，方程 7.22 中不出现汞的表面浓度。电子的表面浓度是 Gibbs 不变量，因为电子在均匀相 $\lambda$ 和 $\epsilon$ 的本体中的浓度为零（见方程 7.6）。事实上，$\Gamma_{e^{-}}$ 与 7.1 节中针对理想极化电极讨论的表面电荷密度 $q$ 有关：

![Figure 7.11: System for applying a potential to an ideally polarizable electrode.](images/Figure_7_11.png)

$$
q = -F\Gamma_{e^{-}}. \tag{7.23}
$$

我们认为水相 $\epsilon$ 由钾离子、氯离子和水组成。我们选取的 Gibbs 表面满足 $\Gamma_{H_{2}O} = 0$。

我们以前强调过，界面整体上是电中性的，

$$
\sum_{i}z_{i}\Gamma_{i} = 0. \tag{7.24}
$$

如果我们使用方程 7.24 从方程 7.22 中消除 $\Gamma_{Cl^{-}}$ ，并使用方程 7.23 引入 $q$ ，我们得到 $q$

$$
d\sigma = -\Gamma_{K^{+}} d\mu_{KCl}^{\epsilon} - \frac{q}{F}(d\mu_{Cl^{-}}^{\epsilon} - d\mu_{e^{-}}^{\lambda}). \tag{7.25}
$$

最后，可用方程 7.21 引入电位 $U$：

$$
d\sigma = -\Gamma_{K^{+}} d\mu_{KCl}^{\epsilon} - q d U. \tag{7.26}
$$

这个重要的方程称为 Lippmann 方程。它告诉我们：若测量恒定电位下表面张力随组成的变化，就可得到钾离子的表面浓度；若测量恒定组成下表面张力随电位的变化，就可得到表面电荷 $q$。所有这些都可以在坚实的热力学基础上完成，而无须借助界面的微观模型，尽管要获得准确结果，实验需要付出相当大的努力。请记住，$\Gamma_{K^{+}}$ 是相对于 $\Gamma_{H_{2}O} = 0$ 这一约定而言的。

Lippmann 方程的上述推导与第 2 章中对可逆电极的处理不同之处在于：$\lambda$ 相与 $\epsilon$ 相之间没有达到平衡的物种。或者，即使它们处于平衡，也假定其在某一相中的浓度可以忽略。另一种处理则假定存在一个不可穿透的屏障，任何物种都不能通过，因而没有电流通过。此时表面电荷 $q$ 就是该屏障电极侧的表面电荷密度；同样，屏障两侧都不存在浓度可观的同种物种。两种推导都得到 Lippmann 方程，其基础假设的差异几乎没有实际影响。

双电层电容（按单位面积计）C 是恒定组成下双电层电荷 $q$ 对电位的导数：

$$
C = ( \frac{\partial q}{\partial U} )_{\mu,T}, \tag{7.27}
$$

其中下标 $\mu$ 表示恒定组成。从方程 7.26 中我们可以看到

$$
q = -( \frac{\partial\sigma}{\partial U} )_{\mu,T}. \tag{7.28}
$$

因此，

$$
C = -( \frac{\partial^{2}\sigma}{\partial U^{2}} )_{\mu,T}. \tag{7.29}
$$

理想极化电极的双电层电容可以直接用交流电测量。由于双电层很薄，它对交流电的响应很快。因此，除非涉及长链有机化合物的吸附，交流电容在频率达到约 $10^{6}$ Hz 之前不会开始偏离方程 7.27 所定义的静态电容。

Grahame[1] 报道了对 Lippmann 方程的实验验证，其中电荷作为电位的函数，由三种相互独立的方法确定：

1. 按方程 7.28 对表面张力关于电位求导。

2. 按方程 7.27 对双电层电容关于电位积分。积分常数必须取定，以与另外两种方法的结果一致。

3. 借助图 7.8 所示一类装置直接测量 $q$。

请注意，只有第二种方法能用于固体电极，而此时零电荷点（相当于积分常数）便难以准确确定。

上述 Lippmann 方程的推导经适当修改后，可适用于其他参比电极和多组分溶液，包括涉及中性有机分子吸附的体系。应用热力学原理，可以对作为温度、电位和溶液组成函数的表面张力、表面电荷和双电层电容等各种测量数据进行统一处理。用热力学方法处理这些数据，还可得到表面浓度等感兴趣的导出量。（参见习题 7.2 和 7.3 以及参考文献 [1, 2]。）

汞与几种电解质溶液接触时的表面张力随电位的变化如图 7.12 所示。零电荷电位列于表 7.1（温度为 $25^\circ\text{C}$ 而非 $18^\circ\text{C}$）。由方程 7.28 可知，零电荷对应于表面张力曲线上的最大值。因此，这一零电荷点也称为电毛细极大。图 7.12 中，相对于 KCl 中当量甘汞电极的电位已平移 + $0.48\,\text{V}$，以使 KOH 的电毛细极大出现在约 $0\,\text{V}$ 处（见习题 7.4）。

![Figure 7.12: Interfacial tension of mercury as a function of potential for several electrolytic solutions at 18 C. Potentials relative to a normal calomel electrode are shifted by 0.48V. These are referred to as electrocapillary curves because the surface tension is often measured with a capillary electrometer. Source: Grahame 1947.[1] Reproduced with permission of The American Chemical Society.](images/Figure_7_12.png)

Table 7.1 Potential of zero charge for mercury (relative to a normal calomel electrode in KCl) for various electrolytic solutions at $25^\circ\text{C}$

| Electrolyte | $c$ (M) | Potential (V) | Electrolyte | $c$ (M) | Potential (V) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| LiCl | 1.0 | -0.557 | CsCl | 1.0 | -0.556 |
| 0.1 | -0.5592 | 0.1 | -0.5564 |  |  |
| NaCl | 1.0 | -0.557 | HCl | 0.1 | -0.558 |
| 0.1 | -0.5591 | $\mathrm{NH_{4}Cl}$ | 0.1 | -0.5587 |  |
| KCl | 1.0 | -0.5555 | $\mathrm{CaCl_{2}}$ | 0.1 | -0.5586 |
| 0.7 | -0.5535 | $\mathrm{SrCl_{2}}$ | 0.1 | -0.5588 |  |
| 0.3 | -0.5515 | $\mathrm{BaCl_{2}}$ | 0.1 | -0.5587 |  |
| 0.1 | -0.5589 | $\mathrm{MnCI_{2}}$ | 0.1 | -0.5589 |  |
| 0.01 | -0.5936 | $\mathrm{CoCl_{2}}$ | 0.1 | -0.5585 |  |
| 0.001 | -0.640 | $\mathrm{NiCl_{2}}$ | 0.1 | -0.5588 |  |
| RbCl | 0.1 | -0.5576 | $\mathrm{AlCl_{3}}$ | 0.1 | -0.5585 |
| NaF | 1.0 | -0.472 | $\mathrm{LaCl_{3}}$ | 0.1 | -0.5588 |
| 0.1 | -0.474 | $\mathrm{KCH_{3}COO}$ | 0.1 | -0.4884 |  |
| KF | 0.1 | -0.4714 | $\mathrm{KClO_{4}}$ | 0.1 | -0.5074 |
| $\mathrm{KHCO_{3}}$ | 0.1 | -0.4728 | $\mathrm{KNO_{3}}$ | 0.1 | -0.5166 |
| $\mathrm{K_{2}CO_{3}}$ | 0.05 | -0.4734 | KBr | 0.1 | -0.5741 |
| $\mathrm{K_{2}SO_{4}}$ | 0.05 | -0.4705 | KCNS | 0.1 | -0.626 |
| KOH | 0.1 | -0.4767 | KI | 0.1 | -0.732 |

^aSource: Grahame et al. 1952.[3] Reproduced with permission of The American Chemical Society. See alsoreference[4].

![Figure 7.13: Charge and adsorption of sodium and chloride ions at a mercury interface in contact with 0.3 M NaCl at 25 °C. The surface concentrations of the ions are expressed as $z_{i}F\Gamma_{i}$. Source: Grahame 1947.[1] Reproduced with permission of The American Chemical Society.](images/Figure_7_13.png)

![Figure 7.14: Charge and adsorption of sodium and chloride ions at a mercury interface in contact with a 1M NaCl solution at 25°C. The surface concentrations of the ions are expressed as ziFGammai. Source: Grahame 1947.[1] Reproduced with permission of The American Chemical Society.](images/Figure_7_14.png)

图 7.13 和 7.14 给出了两种 NaCl 浓度下的表面电荷和表面浓度（后者以 $z_{i}F\Gamma_{i}$ 表示）。这里的电位是相对于与理想极化电极处于同一溶液中的甘汞电极测得的，因此不涉及液接电位问题。Lippmann 方程 7.26 所用的正是这种定义明确的电位。

图 7.15 和 7.16 示出了 NaCl 和 NaF 溶液的双电层电容随电位的变化。参考文献 [1] 中可找到更多此类曲线。

## 7.4 双电层的分散部分

前两节针对理想极化电极建立了双电层的热力学。超出这一范围，就必须借助微观模型；第 7.1 节已对这些模型作了定性讨论。

双电层的分散部分被视为电解质溶液的一部分，但该区域的溶液并非电中性。处理这一区域所用的模型本质上与 Debye 和 Hückel 的模型相同，后者用于确定中心离子周围的离子分布，并进而计算其对活度系数的电学贡献（参见第 4.1 节和第 4.2 节）。双电层分散部分的离子浓度假定按 Boltzmann 分布与电位相关（参见方程 4.1）。

![Figure 7.15: Double-layer capacity for mercury in contact with NaCl solutions at 25 C. Potentials are relative to the electrocapillary maximum. Source: Grahame 1947.[1] Reproduced with permission of The American Chemical Society.](images/Figure_7_15.png)

$$
c_{i} = c_{i\infty}\exp (- \frac{z_{i}F\Phi}{R T} ), \tag{7.30}
$$

而 Poisson 方程则将电位的变化与电荷密度联系起来（见方程 4.2）。对于平面电极，该式变为

$$
\frac{d^{2}\Phi}{d y^{2}} = - \frac{F}{\epsilon} \sum_{i}z_{i}c_{i\infty}\exp (- \frac{z_{i}F\Phi}{R T} ), \tag{7.31}
$$

其中 $y$ 是到电极的距离。

该模型的有效性受到与 Debye 和 Hückel 理论类似的限制（见第 4.3 节）。对于平面情形，与第 4.1 节所处理的球形情形不同，可以在不引入 Debye 和 Hückel 的数学近似的情况下更进一步（见方程 4.7）。还应再次指出，上一节中 Lippmann 方程的推导并未引入任何模型。

![Figure 7.16: Double-layer capacity for mercury in contact with NaF solutions at 25 C. Potentials are relative to the normal calomel electrode. Source: Grahame 1954.[5] Reproduced with permission of The American Chemical Society. The calculated capacitance is explained in Section 7.5. At the highest concentration, 0.916M in (a), Grahame has used the measured values C to infer values for C0, the capacitance across the inner part of the double layer, known as CM-2 in Section 7.5. In parts (b-e) of this figure, Grahame has calculated values of C from C0 and the diffuse-layer theory, using two slightly different methods in the case of the most dilute solution, 0.001M in (e).](images/Figure_7_16.png)

方程 7.31 的第一个边界条件是

$$
\Phi \rightarrow 0 as y \rightarrow \infty. \tag{7.32}
$$

由方程 7.30 可见，$c_{i\infty}$ 是远离电极处所趋近的物种 $i$ 的浓度。此外，方程 7.31 的右端为电荷密度除以 $-\epsilon$，因此对该式积分可将 $y_{2}$ 处的电位梯度与双电层分散部分中的表面电荷密度 $q_{2}$ 联系起来：

$$
\frac{d\Phi}{d y} = \frac{q_{2}}{\epsilon} \quad\quad\text{at}\quad y = y_{2}. \tag{7.33}
$$

这构成了方程 7.31 的第二个边界条件。这里 $y_{2}$ 是分散层内边界的位置，即溶剂化离子能够接近电极的最近距离，该距离对所有离子物种都相同。注意 $y_{2}$ 与 Debye 和 Hückel 理论中参数 a 的相似性。

引入电场 $E$：

$$
E = - \frac{d\Phi}{d y} . \tag{7.34}
$$

将方程 7.31 改写为下式，即可确定电场随电位的变化关系

$$
\frac{d^{2}\Phi}{d y^{2}} = - \frac{d E}{d y} = - \frac{d E}{d\Phi} \frac{d\Phi}{d y} = E \frac{d E}{d\Phi} = - \frac{F}{\epsilon} \sum_{i}z_{i}c_{i\infty}\exp (- \frac{z_{i}F\Phi}{R T} ). \tag{7.35}
$$

积分得

$$
\frac{1}{2} E^{2} = \frac{R T}{\epsilon} \sum_{i}c_{i\infty}[\exp (- \frac{z_{i}F\Phi}{R T} ) - 1], \tag{7.36}
$$

积分常数由如下事实确定：当 $y \rightarrow \infty$ 时，$\Phi$ 和 $E$ 均趋近于零。因此，电场可用电位表示为

$$
E = \pm{ \frac{2R T}{\epsilon} \sum_{i}c_{i\infty}[\exp (- \frac{z_{i}F\Phi}{R T} ) - 1]}^{1/2}, \tag{7.37}
$$

当 $\Phi$ 为正时取正号，反之取负号，因为 $E$ 与 $\Phi$ 必须同号。

无需进一步求解该问题，现在即可将分散层中的电荷与 $y_{2}$ 处的电位联系起来，因为引入条件 7.33 可得

$$
q_{2} = \mp{2R T\epsilon\sum_{i}c_{i\infty}[\exp (- \frac{z_{i}F\Phi_{2}}{R T} ) - 1]}^{1/2}, \tag{7.38}
$$

其中 $\Phi_{2}$ 是 $y_{2}$ 处的电位。这一关系在双电层理论中有重要应用。

原则上可以直接确定电位随距离的变化，尽管实际计算可能相当复杂。方程 7.34 给出

$$
y - y_{2} = \int_{\Phi}^{\Phi_{2}} \frac{d\Phi}{E} , \tag{7.39}
$$

其中 $E$ 由方程 7.36 表示为 $\Phi$ 的函数。

虽然通常必须对方程 7.39 作数值积分，但对于各离子电荷大小均相同的特殊情况 $|z_{i}| = z$，分析可以完整进行。下面以无量纲形式展开，其中

$$
x = \frac{y}{\lambda} , \phi = \frac{F\Phi}{R T} , ℰ = \frac{\lambda FE}{R T} , C_{i\infty} = \frac{2c_{i\infty}}{\sum_{j}z_{j}^{2}c_{j\infty}} , \tag{7.40}
$$

$\lambda$ 是由方程 4.9 给出的 Debye 长度。方程 7.37 和 7.39 变为

$$
ℰ = \pm[\sum_{i}C_{i\infty}(e^{-z_{i}\phi} - 1)]^{1/2} \tag{7.41}
$$

和

$$
x - x_{2} = \int_{\phi}^{\phi_{2}} \frac{d\phi}{ℰ} . \tag{7.42}
$$

对于 $|z_{i}| = z$ 的特殊情形，有

$$
zℰ = \pm(e^{z\phi} - 2 + e^{-z\phi})^{1/2} = 2\sinh \frac{z\phi}{2} . \tag{7.43}
$$

对方程 7.42 积分可得

$$
x - x_{2} = \ln \frac{\tanh z\phi_{2}/4}{\tanh z\phi/4} . \tag{7.44}
$$

将这一结果整理可得

$$
\phi = \frac{2}{z} \ln \frac{1 - Ke^{-x+x_{2}}}{1 + Ke^{-x+x_{2}}} , zℰ = \frac{-4Ke^{-x+x_{2}}}{1 - (Ke^{-x+x_{2}})^{2}} , \tag{7.45}
$$

其中 $K$ 为无量纲常数，其值介于 -1 与 +1 之间，并与分散层中的电位 $\phi_{2}$ 和电荷 $q_{2}$ 有如下关系

$$
K = -\tanh \frac{z\phi_{2}}{4} = \frac{Q_{2}}{\sqrt{4 + Q_{2}^{2}} + 2} , \tag{7.46}
$$

其中 $Q_{2} = z\lambda Fq_{2}/R T\epsilon$。

双电层电容 C 由方程 7.27 定义。相应地，将分散层的电容 $C_{d}$ 定义为

$$
C_{d} = -( \frac{\partial q_{2}}{\partial\Phi_{2}} )_{\mu,T}, \tag{7.47}
$$

式中引入负号，是因为 $q_{2}$ 与 $q$ 位于双电层的两侧。由方程 7.38 可得

$$
C_{d} = \frac{\epsilon F}{q_{2}} \sum_{i}z_{i}c_{i\infty}\exp (- \frac{z_{i}F\Phi_{2}}{R T} ), \tag{7.48}
$$

对于各离子电荷大小完全相同的特殊情形，

$$
C_{d} = \frac{\epsilon}{\lambda} \cosh \frac{z F\Phi_{2}}{2R T} . \tag{7.49}
$$

方程 7.49 表明，由于 Debye 长度 $\lambda$ 依赖于组成，分散层电容与离子强度的平方根成正比。对于 $25^\circ\text{C}$、离子强度为 $0.1\,\text{mol}$/L 的水溶液，$\epsilon/\lambda$ 约为 $72\,\mu\text{F/cm}^{2}$。分散层电容还强烈依赖于电位 $\Phi_{2}$。对于 $25^\circ\text{C}$ 的 1-1 电解质，$\Phi_{2} = 0.1\,\text{V}$ 时的分散层电容约为 $\Phi_{2} = 0$ 时的 3.6 倍。

## 7.5 无特定吸附时双电层的电容

第 7.1 节定性讨论了双电层的结构，其中指出物种可在界面处通过特定的作用力发生吸附。一般而言，阳离子不发生特定吸附，亚铊离子是该规律的例外。阳离子未被特定吸附的证据是：图 7.12 的电毛细曲线在负电位一侧的分支上彼此重合。阴离子通常发生特定吸附，例外的是氟离子、羟基离子和硫酸根离子。氯离子发生特定吸附的证据可见于图 7.13，该图表明钠离子在较正的电位下又重新发生吸附。这归因于氯离子的吸附量超过了仅由电极电荷 $q$ 所决定的量。

先考察含电解质（如 NaF）的体系更为简便，其中两种离子都几乎或完全没有特定吸附的倾向。于是可令 $q_{1} = 0$，从而

$$
q_{2} = -q; \tag{7.50}
$$

也就是说，分散层中的电荷由电极上的电荷给出，后者可由热力学方法确定。按照第 7.4 节的论述，分散层的所有性质都仅取决于电荷 $q_{2}$。例如，分散层内边界处的电位 $\Phi_{2}$ 通过方程 7.38 与 $q_{2}$ 相联系，而分散层的电容 $C_{d}$ 由方程 7.48 用 $\Phi_{2}$ 和 $q_{2}$ 表示。在无特定吸附的情况下，离子的表面浓度 $\Gamma_{i}$ 必须全部由分散层来解释，而这些浓度同样可以与 $q_{2}$ 或 $\Phi_{2}$ 相关联（见习题 7.5）。因此，可以用多种方法检验以下假设：NaF 溶液中没有特定吸附，且分散层理论成立。

Grahame[5] 考察了双电层电容 C。由于

$$
U = U - \Phi_{2} + \Phi_{2}, \tag{7.51}
$$

可以写出

$$
( \frac{\partial U}{\partial q} )_{\mu} = ( \frac{\partial(U - \Phi_{2})}{\partial q} )_{\mu} + ( \frac{\partial\Phi_{2}}{\partial q} )_{\mu} \tag{7.52}
$$

或

$$
\frac{1}{C} = \frac{1}{C_{M-2}} + \frac{1}{C_{d}} , \tag{7.53}
$$

其中 $C_{M-2}$ 是金属与 $y = y_{2}$ 处平面之间区域的电容。在推导方程 7.53 时，用到了 $q_{2} =$ -q 的假设、电中性方程 7.24 以及定义 7.47。

在方程 7.53 中，C 可由直接测量得知，而 $C_{d}$ 可依据上述无特定吸附的假设得知，于是便可算出 $C_{M-2}$。反过来，也可以对 $C_{M-2}$ 作各种假设，并利用分散层理论得到 $C_{d}$，从而预测 C。第一个看似合理的假设——$C_{M-2}$ 为常数——完全行不通。因此 Grahame 提出第二个看似合理的假设，即 $C_{M-2}$ 仅取决于 $q$，而与本体浓度无关。他利用浓度约为 $1\,\text{M}$ 的 NaF 溶液的 C 数据，由方程 7.53 算出 $C_{M-2}$ 随 $q$ 的变化。在这些相对较高的浓度下，方程 7.53 中 $C_{d}$ 的贡献很小。基于由此算出的 $C_{M-2}$ 对 $q$ 的依赖关系，Grahame 又对浓度低至 $0.001\,\text{M}$ 的溶液的 C 作了预测（见图 7.16）。结果与实验值吻合得相当好，即使在最低浓度下也是如此。

通过这种方式，Grahame 为分散层理论的适用性以及钠、氟离子不被特定吸附的假设提供了有力证据。尚待解释的是 $C_{M-2}$ 对电荷的依赖关系，这一问题似乎需要对紧邻汞表面的区域建立详细的微观理论。

## 7.6 电极-溶液界面上的特定吸附

特定吸附是指物种受到并非纯库仑性质的力而被吸引到汞表面。通常阴离子发生特定吸附而阳离子不发生。此时，可由热力学方法求得的 $\Gamma_{+}$ 可直接与双电层分散部分中阳离子的表面浓度相关联。于是可用第 7.4 节的理论处理双电层的分散部分，该理论把分散层的所有性质唯一地与其中阳离子的表面浓度联系起来。这样就可以确定 OHP 处的电位 $\Phi_{2}$、分散层中的电荷 $q_{2}$ 以及分散层中阴离子的表面浓度。

由 $\Gamma_{-}$ 的测量值，现在即可确定发生特定吸附的阴离子的表面浓度。这一量可以借助吸附等温线和特定吸附的能量关系从化学上加以解释，并以电极电荷 $q$ 或电极电位作为关联变量。这方面已有大量工作，详细情况须参阅文献 [1,2,6,7]。电毛细现象和双电层效应还将在第 8 至第 10 章中再次出现。

## 习题

7.1 称取一定量的 NaCl 溶液（$n$ 摩尔，摩尔分数 $x_{NaCl}^{i}$），加入面积为 A 的高度多孔碳中。碳沉降后，上清液的摩尔分数变为 $x_{NaCl}^{f}$。吸附的 NaCl 量按 $n(x_{NaCl}^{i} - x_{NaCl}^{f})/A$ 计算。由此算出的 $\Gamma_{NaCl}$ 是什么值？也就是说，它是相对于表面位置的哪一种 Gibbs 约定？

7.2 由 Lippmann 方程 7.26 导出 Maxwell 关系式：

$$
(\frac{\partial\Gamma_{K^{+}}}{\partial U})_{\mu} = (\frac{\partial q}{\partial\mu})_{U}, \quad (\frac{\partial\mu}{\partial U})_{\Gamma_{K^{+}}} = -(\frac{\partial q}{\partial\Gamma_{K^{+}}})_{U},
$$

$$
(\frac{\partial\Gamma_{K^{+}}}{\partial q})_{\mu} = -(\frac{\partial U}{\partial\mu})_{q}, \quad (\frac{\partial\mu}{\partial q})_{\Gamma_{K^{+}}} = (\frac{\partial U}{\partial\Gamma_{K^{+}}})_{q}.
$$

证明

$$
(\frac{\partial q}{\partial\mu})_{U} = -(\frac{\partial q}{\partial U})_{\mu}(\frac{\partial U}{\partial\mu})_{q} = -C(\frac{\partial U}{\partial\mu})_{q}.
$$

7.3 说明如何由双电层电容随电位和 KCl 浓度变化的测量值，求得汞与 KCl 溶液界面的表面浓度 $\Gamma_{K^{+}}$。此外，可假定零电荷点处的电位和表面张力是已知的浓度函数。

7.4 (a) 表 7.1 给出了汞在各种电解质溶液中的零电荷电位。该电位是相对于 KCl 中的当量甘汞电极测得的。假定这一电位应是一个热力学量，即不涉及液接电位的不确定性，试讨论下述建议是否可取：对于界面

$$
\overset{\delta}{\text{0.1 N Na}_{2}\text{SO}_{4}\text{ in H}_{2}\text{O}} | \overset{\beta}{\text{Hg}(l)}
$$

表中数值代表（或应代表）

$$
\frac{-\mu_{e^{-}}^{\beta} - F\Phi^{\delta} + \mu_{Hg}^{0} - \frac{1}{2}\mu_{Hg_{2}Cl_{2}}^{0} + R T\ln c_{Cl^{-}}^{\lambda}}{F},
$$

其中 $\Phi^{\delta}$ 是相 $\delta$ 相对于作为物种 $n$ 的氯离子的准静电位，$c_{Cl^{-}}^{\lambda}$ 是参比电极的 1 N KCl 溶液中氯离子的浓度（见第 5.7 节）。

(b) 若界面

$$
\overset{\delta}{\text{0.3 M NaCl in H}_{2}\text{O}} | \overset{\beta}{\text{Hg}(l)}
$$

的零电荷电位是在同一溶液中相对于甘汞电极测得的，则应如何计算相对于 KCl 中当量甘汞电极的零电荷电位？

(c) 若在涉及液接的系统中，以 $0.3\,\text{N}$ KCl 中的甘汞电极为参比测量第 (b) 部分界面的零电荷电位，应如何估计其相对于 KCl 中当量甘汞电极、并经液接校正后的值？

对于实验参比电极位于 $1\,\text{N}$ KCl 中的情况，重复上述步骤。

(d) 对于第 (a) 部分所述的界面，假定电位已相对于同一溶液中的硫酸铅电极测得，说明如何计算相对于 KCl 中当量甘汞电极的电位。

(e) 若在涉及液接的系统中，第 (a) 部分界面的电位已相对于 $0.1\,\text{N}$ KCl 中的甘汞电极测得，说明如何估计其相对于 KCl 中当量甘汞电极、并经液接校正后的值。

(f) 应如何修改表 7.1 中的数值，以得到相对于 $1\,\text{M}$ HCl 中氢电极的零电荷电位表和相对于 $1\,\text{M}$ $HNO_{3}$ 中氢电极的零电荷电位表？这两个表会不同吗？请推测我们所说的“相对于标准氢电极的电位”可能指什么。

7.5 设分散层中某种离子的表面过剩 $\Gamma_{i,d}$ 定义为

$$
\Gamma_{i,d} = \int_{y_{2}}^{\infty}(c_{i} - c_{i\infty})d y
$$

（比较方程 7.5）。证明：在离子电荷量值均相同、即 $|z_{i}| = z$ 的特殊情形下，分散层理论给出的表达式为

$$
\Gamma_{i,d} = 2\lambda c_{i\infty}(e^{-z_{i}\phi_{2}/2} - 1).
$$

由该结果证明：

$$
(\frac{\partial\Gamma_{i,d}}{\partial q_{2}})_{\mu} = \frac{2/F}{1 + e^{z_{i}\phi_{2}}}\frac{z_{i}c_{i\infty}}{\sum_{j}z_{j}^{2}c_{j\infty}},
$$

并由此可知，在没有特性吸附的情况下，零电荷电位 $U_{z}$ 随组成的变化为

$$
\frac{d U_{z}}{d\mu} = \frac{1}{2z F},
$$

其中 $U_{z}$ 是相对于对阴离子可逆的参比电极测得的。注意，对于排斥性电位，$\Gamma_{i,d}$ 表现为从双电层中排出的极限量，$\Gamma_{i,d} \rightarrow -2\lambda c_{i\infty}$。

7.6 (a) 将 Debye–Hückel 近似（方程 4.7）应用于分散层理论，并证明在该近似下分散层电容为

$$
C_{d} = \frac{\epsilon}{\lambda}.
$$

(b) 由方程 7.37 和 7.39 证明：当 $y$ 趋于无穷大时，分散层中的电位与电场渐近为

$$
\Phi = \lambda Ae^{-y/\lambda} \quad \text{和} \quad E = Ae^{-y/\lambda},
$$

其中 $A$ 为与位置无关的常数。

7.7 对于在界面处完全取向排列的一层水偶极子（如图 7.4 所示），估计该层两侧静电电位差的大小。取水的偶极矩为 $7.85 \times 10^{-30} C\cdot m$ ，每个分子的面积为 $0.16 \times 10^{-18} m^{2}$ ，介电常数取自由空间的值。将所得量值与电化学中常见的电位差（例如表 2.3 或本章各图中的数值）进行比较。

7.8 (a) 对于单盐溶液中的理想极化电极，在无特性吸附的情况下，说明当已知 $C_{M-2}$ 为 $q$ 的函数时，如何将 C、 $U, \Gamma_{+}$ 和 $\sigma$ 计算为 $q$ 与 $\mu$ 的函数。此外，可假定零电荷点的电位与表面张力为浓度的已知函数。

(b) 上述这些信息全都是必要的吗？

7.9 多孔碳材料用作理想极化电极，其双电层电容为 $30\,\mu\text{F/cm}^{2}$，表面积为 $250\,\text{m}^{2}$/g。估算由该材料填充的 1 cm³ 电极的电容。纯固体碳的密度为 $2.25\,\text{g/cm}^{3}$ ，摩尔质量为 $12.00\,\text{g/mol}$ ，填充后多孔材料的孔隙率（空穴体积分数）估计为 0.7。表面电荷密度改变 10 $\mu C/cm^{2}$ 需要多大的外加电位差？如果这一表面电荷密度的改变通过吸附氯离子实现，则每个吸附的氯离子可占据的表面积（以 $nm^{2}$ 表示）是多少？

7.10 (a) 在 $18^\circ\text{C}$ 下测得零电荷点时 NaCl 溶液中汞的表面张力数据如下。试估算零电荷点时 $0.3\,\text{M}$ NaCl 溶液中 NaCl 的表面浓度。

| $c_{NaCl}$ (M) | $\sigma$ (mN/m) |
| :---: | :---: |
| 0 | 425 |
| 1 | 422 |

(b) 对于第 (a) 部分给出的结果，Gibbs 界面的位置采用什么约定？

7.11 清洗散热器零件产生的废液中含有 $20\,\text{mg}$/L 的 $Zn^{2+}$ ，溶液主要成分为 $400\,\text{mg}$/L 的 NaCl。拟在多孔碳电极床上通过电吸附去除锌。交替排列的各层厚 $1\,\text{cm}$ ，并相对于其余层负极化 $0.5\,\text{V}$ 。若多孔碳的双电层电容为 $69\,\text{F/cm}^{3}$ ，则在床层饱和之前可处理多少个床体积的溶液？假设在 $0.25\,\text{V}$ 的电位变化范围内，吸附过程仅涉及二价锌离子。锌的摩尔质量为 $65.37\,\text{g/mol}$ 。

7.12 本体溶液中 NaCl 浓度为 $0.06\,\text{M}$ 、氯化锌浓度为 $0.001\,\text{M}$ ，将其在高表面积碳材料上进行电吸附。假设无特性吸附，估算分散层对锌离子相对于钠离子的选择性。

假设外亥姆霍兹平面（相对于本体溶液）的电位足够小，以致凡出现玻尔兹曼分布表达式之处均可将其线性化。

7.13 习题 2.21 的电池中， $MnO_{2}$ 的表面积估计为 $58\,\text{m}^{2}$/g。若该材料的双电层电容为 $50\,\mu\text{F/cm}^{2}$，且可在 $100\,\text{mV}$ 范围内极化（即在电位上移动），则双电层充电可涉及多少库仑电量？这与放电反应中可通过的库仑量相比如何？（ $MnO_{2}$ 的摩尔质量为 $86.93\,\text{g/mol}$ 。）

## 符号说明

- A 面积， $cm^{2}$

- $c_{i}$ 组分 $i$ 的浓度， $mol/cm^{3}$

- C 双电层电容， $F/cm^{2}$

- $C_{d}$ 分散层电容， $F/cm^{2}$

- $C_{i}$ 无量纲浓度

- $C_{M-2}$ 金属与分散层内极限之间区域的电容， $F/cm^{2}$

- $E$ 电场， $\text{V/cm}$

- ℰ 无量纲电场

- $F$ 法拉第常数，$96,487\,\text{C/mol}$

- $G$ 吉布斯自由能， $\text{J}$

- $K$ 见方程 7.46

- $n_{i}$ 组分 $i$ 的物质的量， $\text{mol}$

- $p$ 压力， $N/cm^{2}$

- $q$ 双电层金属侧的表面电荷密度， $C/cm^{2}$

- $q_{1}$ 特性吸附离子的表面电荷密度， $C/cm^{2}$

- $q_{2}$ 分散层中的表面电荷密度， $C/cm^{2}$

- $Q_{2}$ 见方程 7.46

- $R$ 通用气体常数， $8.3143\,\text{J/mol}$·$K$

- $S$ 熵， $\text{J/K}$

- $T$ 绝对温度， $K$

- $U$ 电极电位， $V$

- $V$ 体积， $cm^{3}$

- $x y/\lambda$

- $x_{i}$ 组分 $i$ 的摩尔分数

- $y$ 与表面的距离， $\text{cm}$

- $y_{2}$ 分散层内极限的位置， $\text{cm}$

- $z_{i}$ 组分 $i$ 的电荷数

- $\Gamma_{i}$ 组分 $i$ 的表面浓度， $mol/cm^{2}$

- $\epsilon$ 介电常数， $\text{F/cm}$

- $\lambda$ Debye 长度， $\text{cm}$

- $\mu_{i}$ 组分 $i$ 的电化学势， $\text{J/mol}$

- $\rho_{e}$ 电荷密度， $C/cm^{3}$

- $\sigma$ 表面张力， $\text{mN/m}$

- $\tau$ 表面厚度， $\text{cm}$

- $\phi$ 无量纲势

- $\Phi$ 电位， $V$

- 上标

- $\alpha, \beta$ 相 $\alpha$ 和 $\beta$

- $\sigma$ 表面

## 参考文献

1. David C Grahame. “The Electrical Double Layer and the Theory of Electrocapillarity,” Chemical Reviews, 41 (1947), 441-501.

2. Paul Delahay, Double Layer and Electrode Kinetics (New York: Interscience, 1965).

3. $D$. C. Grahame, $E. M$. Coffin, J. $I$. Cummings, and $M$. A. Poth, “The Potential of the Electrocapillary Maximum of Mercury. II,” Journal of the American Chemical Society, 74 (1952), 1207-1211.

4. Richard $S$. Perkins and Terrell $N$. Andersen, “Potentials of Zero Charge of Electrodes,” Modern Aspects of Electrochemistry, 5 (1969), 203-290.

5. David C. Grahame, “Differential Capacity of Mercury in Aqueous Sodium Fluoride Solutions. $I$. Effect of Concentration at $25^\circ,”$ Journal of the American Chemical Society, 76 (1954), 4819-4823.

6. Roger Parsons, “Equilibrium Properties of Electrified Interphases,” Modern Aspects of Electrochemistry, $I$ (1954), 103-179.

7. Richard Payne, “The Electrical Double Layer in Nonaqueous Solutions,” Advances in Electrochemistry and Electrochemical Engineering, 7 (1970), 1-76.
