# 第 14 章：输运性质

## 14.1 无限稀释溶液

在无限稀释溶液中，每一种溶质组分都有一个扩散系数 $D_{i}$。这一输运性质描述该组分与溶剂之间的相互作用。水溶液的性质已在第 11.7 节中综述，其中指出迁移率 $u_{i}$ 通过 Nernst–Einstein 关系 11.41 与扩散系数相联系。

## 14.2 单盐溶液

第 12.2 节和第 12.4 节表明，单盐溶液由三种输运性质表征：电导率 $\kappa$、扩散系数 $D$ 和迁移数 $t_{+}^{0}$。正如 Robinson 和 Stokes 所综述的，这些性质可以作为浓度和温度的函数来测量。[1] 电导率通常通过测量置于溶液中的两电极间的交流电阻来测定。测量迁移数的 Hittorf 法涉及在通电流时测定阳极和阴极附近浓度的变化。移动边界法一般被认为比 Hittorf 法更准确，它测量的是通电流时边界（例如 $NH_{4}NO_{3}$ 溶液与 $AgNO_{3}$ 溶液之间的边界）的移动速率。[2] 扩散系数可以通过跟踪多孔玻璃隔膜两侧的浓度变化来测量。此外，若使两种浓度不同的溶液相互接触，用光学方法测量其间发生的浓度变化也可获得准确结果。测量既可在极短的时间内进行——此时初始边界应当是清晰的；也可在极长时间之后进行 [3]，此时扩散在约 $7\,\text{cm}$ 高的受限空间内发生。

多年来，人们已就单盐溶液的输运性质积累了多得惊人的数据。Landolt-Börnstein [4] 是电导率数据的良好来源，Kaimakov 和 Varshavskaya [5] 则检索了有关迁移数的文献。Robinson 和 Stokes [1] 汇编了扩散系数和活度系数的数据，Chapman 和 Newman [6] 收集了若干体系的数据。

电导率、扩散系数和迁移数代表三种很不相同的输运性质。我们希望通过处理方程 12.1 所定义的等效输运系数 $\mathcal{D}_{0+}, \mathcal{D}_{0-}$ 和 $\mathcal{D}_{+-}$，找到一种更为统一的处理方式。这些系数可由 $\kappa, D$ 和 $t_{+}^{0}$ 的实测值通过求解方程 12.10、12.11 和 12.23 得到：

$$
\mathcal{D}_{0-} = \frac{z_{+}}{z_{+} - z_{-}} \frac{\mathcal{D}}{t_{+}^{0}} , \tag{14.1}
$$

$$
\mathcal{D}_{0+} = \frac{-z_{-}}{z_{+} - z_{-}} \frac{\mathcal{D}}{1 - t_{+}^{0}} , \tag{14.2}
$$

$$
\frac{1}{\mathcal{D}_{+-}} = \frac{z_{+}z_{-}c_{T}F^{2}}{R T\kappa} - \frac{z_{+} - z_{-}}{z_{+}\nu_{+}} \frac{c_{0}t_{+}t_{-}^{0}}{c\mathcal{D}} . \tag{14.3}
$$

首先需要根据方程 12.12 由 $D$ 确定 $\mathcal{D}$：

$$
D = \mathcal{D} \frac{c_{T}}{c_{0}} (1 + \frac{d\ln \gamma_{+-}}{d\ln m} ), \tag{14.4}
$$

这需要知道活度系数（见习题 2.1）。

这样的二元体系有 30 多个 [3]，其数据足以支持计算 $\mathcal{D}_{ij}$ 值。图 14.1 给出了 KCl 在水溶液中于 $25^\circ\text{C}$ 时的多组分扩散系数。可以看出，离子与溶剂相互作用的系数相当恒定，而离子–离子相互作用的系数大致呈浓度的平方根依赖关系，这正是稀溶液中离子相互作用的 Debye–Hückel–Onsager 理论的特征。在此基础上，定义函数 $G$：

![Figure 14.1: Multicomponent diffusion coefficients of KC1-H2O at 25 C.](images/Figure_14_1.png)

$$
G = \frac{z_{+}\mathcal{D}_{0+} - z_{-}\mathcal{D}_{0-}}{\mathcal{D}_{+-}} \frac{\sqrt{c}}{c_{0}} \frac{1 + \sqrt{q}}{z_{+}^{2}z_{-}^{2}q} ( \frac{z_{+}\nu_{+}}{z_{+} - z_{-}} )^{1/2}T^{3/2}, \tag{14.5}
$$

其中

$$
q = \frac{-z_{+}z_{-}}{z_{+} - z_{-}} \frac{\lambda_{+}^{0} + \lambda_{-}^{0}}{z_{+}\lambda_{+}^{0} - z_{-}\lambda_{-}^{0}} , \tag{14.6}
$$

$\lambda_{i}^{0}$ 是无限稀释下的离子当量电导。量 $G$ 实质上就是 $\sqrt{c}/\mathcal{D}_{+-}$，其余因子则基于稀溶液理论。图 14.2 给出了若干氯化物体系计算所得的 $G$ 值。对于静电性的离子相互作用，若忽略电泳，稀溶液的极限值约为 2860。可见这一数值更像是浓溶液的特征。

图 14.3 给出了几种氯化物溶液的 $\mathcal{D}_{0-}$ 值，相对于图 14.1 所用的对数标度，它更突出了浓度的依赖性。这种行为显然取决于反离子的性质。人们可能会想到，乘以一个黏度因子会有所帮助（见方程 11.51）。读者可从图 14.4 自行判断。

图 14.5 和 14.6 给出了这些性质对温度的依赖关系。作为一级近似，其温度依赖关系可由 $c$ 趋于零时极限值 $\mathcal{D}_{0i}^{0}$ 的温度依赖关系给出。

![Figure 14.2: Empirical function G for various systems.](images/Figure_14_2.png)

![Figure 14.3: Diffusion coefficient of chloride ion in various aqueous solutions at 25 C.](images/Figure_14_3.png)

## 14.3 聚合物与盐的混合体系

盐能溶解在聚环氧乙烷（PEO）等聚合物中，如第 2.9 节所述。[7,8] 可将盐与 PEO 均聚物混合，得到类似于经典电解质的均匀混合物；也可将盐与嵌段共聚物混合。二嵌段共聚物是这样一种分子：两条化学性质不同的链以共价键相互连接。聚合物彼此通常不相溶。共价键的存在把相分离限制在分子尺度上。嵌段共聚物的一个例子是聚苯乙烯-嵌段-聚环氧乙烷（SEO）共聚物。[9] 若聚苯乙烯（PS）嵌段与 PEO 嵌段的摩尔质量大致相等，则可得到富 PS 与富 PEO 交替排列的片层。将盐混入这类共聚物，得到的是一层不含盐、不导电但机械刚性的富 PS 片层，以及一层含盐的富 PEO 片层。离子输运依靠 PEO 这类柔软的聚合物来实现。在基于 SEO 的电解质中，富 PS 微区提供机械刚性，而富 PEO 片层则为离子输运提供通道。均聚物和嵌段共聚物电解质的示意图见图 14.7。图中还给出了一张嵌段共聚物电解质的电子显微照片。

第 12.2 节和第 12.4 节同样适用于这些混合物，它们也由一个热力学因子和三种输运性质（$\kappa, D$ 和 $t_{+}^{0}$）来表征。我们首先讨论由 PEO（摩尔质量 $= 5\,\text{kg/mol}$）与双（三氟甲磺酰基）亚胺锂（LiTFSI）组成的均相电解质的表征，随后讨论复合电解质（如 SEO 与 LiTFSI 的混合物）的表征。$\kappa$ 和 $D$ 随 $m$ 的变化见图 14.8a 和 $b$。热力学因子和 $t_{+}^{0}$ 通过一组实验组合测量。[10,11] 其中一个实验是把电解质薄膜置于两片锂箔之间，在两箔间施加小的恒定电位 $\Phi_{ss}$，并测量电流密度随时间的变化。由电流密度数据，可用方程 12.49 确定 $t_{+,id}$，即基于理想稀电解质假设的近似迁移数。测得 $t_{+}^{0}, D, t_{+,id}$ 和 $U$ 随 $m$ 的变化关系（$U$ 与 $m$ 的数据见图 2.2），即可用下式确定迁移数，

![Figure 14.4: Diffusion coefficient of chloride ion with a viscosity factor.](images/Figure_14_4.png)

![Figure 14.5: Lithium ion diffusion coefficient in lithium chloride solutions at various temperatures.](images/Figure_14_5.png)

$$
t_{+}^{0} = 1 + ( \frac{1}{t_{+,id}} - 1) \frac{z_{+}\nu_{+}F D c}{\kappa} ( \frac{d\ln m}{d U} ). \tag{14.7}
$$

![Figure 14.6: Chloride ion diffusion coefficient in lithium chloride solutions at various temperatures.](images/Figure_14_6.png)

![Figure 14.7: Chemical formulae and schematic depictions of (a) homopolymer and (b) block copolymer electrolytes. The arrows in (a) and (b) represent one of the possible pathways for salt diffusion in the homopolymer and block copolymer electrolytes, respectively. In the block copolymer, diffusion is limited to the bright phase. (c) An electron micrograph of a block copolymer electrolyte: polystyrene-b-poly(ethylene oxide) with a lithium salt. The conducting domains appear bright in the micrograph.](images/Figure_14_7.png)

方程 14.7 由方程 2.119、12.41、12.48 和 12.49 联立得到。混合物的性质见图 14.8。$t_{+,id}$ 和 $t_{+}^{0}$ 随 $m$ 的变化见图 14.8c。$t_{+}^{0}$ 与 $t_{+,id}$ 之间存在显著差异，表明理想性假设不适用于 PEO/LiTFSI 混合物。$t_{+}^{0}$ 随 $m$ 的变化以两个极大值为特征，其间被一个尖锐的极小值隔开；$t_{+}^{0}$ 在极小值附近甚至为负。相比之下，$t_{+,id}$ 随 $m$ 的变化只表现为一个平缓的极小值，并未出现负值。

已知 $t_{+}^{0}$，便可用下式确定热力学因子：

$$
(1 + \frac{d\ln \gamma_{\pm}}{d\ln m} ) = - \frac{F}{2R T(1 - t_{+}^{0})} ( \frac{d U}{d\ln m} ), \tag{14.8}
$$

![Figure 14.8: Complete characterization of ion transport in a polymer electrolyte (PEO/LiTFSI) at 90 C. (a) Conductivity, κ; (b) salt diffusion coefficient, D; (c) cation transference number, t+0; and (d) the thermodynamic factor as a function of molality, m. The approximate transference number based on the assumption of an ideal](images/Figure_14_8.png)

该近似迁移数 $t_{+,id}$ 也在（c）中给出。

该式由方程 2.119 改写得到。图 14.8d 给出热力学因子随 $m$ 的变化。PEO/LiTFSI 混合物的热力学因子偏离 1，这再次表明该体系是非理想的。

PEO/LiTFSI 的 Stefan–Maxwell 扩散系数 $\mathcal{D}_{ij}$ 可用方程 14.1 至 14.4 由图 14.8 的数据算出，结果见图 14.9。图 14.9 的数据应与图 14.1 中 KCl/水溶液的 $\mathcal{D}_{ij}$–浓度曲线相对照。PEO/LiTFSI 中最简单的 Stefan–Maxwell 扩散系数 $\mathcal{D}_{0+}$ 是盐浓度（或质量摩尔浓度）的衰减函数，这在性质上与 KCl/水混合物中 $\mathcal{D}_{0+}$ 随盐浓度的变化相似。PEO/LiTFSI 的 $\mathcal{D}_{0-}$ 和 $\mathcal{D}_{+-}$ 随 $m$ 的曲线与 KCl/水混合物的相应曲线在性质上不同。特别是，存在一些浓度区间，其中的扩散系数为负，并与扩散系数为正的区间相邻。这些奇点是极点：当 $t_{+}^{0}$ 从一侧趋近 0 时，$\mathcal{D}_{0-}$ 趋于 $+\infty$；当 $t_{+}^{0}$ 从另一侧趋近 0 时，$\mathcal{D}_{0-}$ 趋于 $-\infty$。例如，当盐浓度从 $m = (2.967 - \delta)$ 变到（$2.967 + \delta$）mol/kg 时，$\mathcal{D}_{0-}$ 即由 $+\infty$ 跳到 $-\infty$，其中 $\delta$ 为无穷小量。$\mathcal{D}_{+-}$ 中也出现类似的跳变。当方程 14.1 至 14.3 的分母趋近零时，$\mathcal{D}_{ij}$ 便出现奇点。在奇点附近，当某个 $\mathcal{D}_{ij}$ 很大时，输运由其他相关的 Stefan–Maxwell 扩散系数决定；$\mathcal{D}_{ij}$ 出现在方程 12.1 右端的分母中。例如，在 $m = 2.73\,\text{mol/kg}$ 附近，$\mathcal{D}_{0-}$ 趋于 $+\infty$ 或 $-\infty$，此时阴离子的通量完全由 $\mathcal{D}_{+-}$ 的大小和符号决定。图 14.9d 中绘出了 PEO/LiTFSI 的 $1/\mathcal{D}_{0-}$ 和 $1/\mathcal{D}_{+-}$ 随 $m$ 的变化。这些图比 $\mathcal{D}_{0-}$ 和 $\mathcal{D}_{+-}$ 随 $m$ 的图（图 14.9b 和 c）简单得多。若 $\mathcal{D}_{ij}$ 随盐浓度的曲线出现极点，最好把纵坐标改为 $1/\mathcal{D}_{ij}$。因此，在图 14.9d 中，只有当图 14.8 中的 $t_{+}^{0}$ 过零时，所绘的量才过零。

![Figure 14.9: (a-c) Stefan-Maxwell diffusion coefficients of PEO/LiTFSI electrolytes as a function of molality. (d) Reciprocal of the Stefan-Maxwell diffusion coefficients in (b) and (c) as a function of molality.](images/Figure_14_9.png)

负迁移数的物理含义无法回避：LiTFSI 并非只解离成在施加电场作用下独立迁移的 $Li^{+}$ 和 $TFSI^{-}$ 离子。当 $t_{+}^{0}$ 为负时，意味着对组成均匀的电解质施加电场后，$Li^{+}$ 和 $TFSI^{-}$ 都被驱向正极。这又可能意味着电解质中存在大量带电的簇。例如，若溶液中有三种物种，即 $Li^{+}, TFSI^{-}$ 和 $[Li(TFSI)_{2}]^{-}$，那么当主要可移动的物种是 $TFSI^{-}$ 和 $[Li(TFSI)_{2}]^{-}$ 时，就会出现负的迁移数（由于 PEO 中离子与醚氧之间的特定相互作用，$Li^{+}$ 离子的迁移能力较弱）。Stefan–Maxwell 扩散系数 $\mathcal{D}_{ij}$ 定量描述了电解质中物种 $i$ 与 $j$ 的各种存在形式（包括自由离子和簇）之间的摩擦相互作用。Stefan–Maxwell 表述的一个有力之处在于，它对整个溶液中的相互作用作平均，而不问这些平均行为背后缔合的性质如何。其局限在于，它不能直接提供关于所测平均值背后缔合性质的信息。例如，这些电解质中的负迁移数可能源于 $[Li(TFSI)_{2}]^{-}$、$[Li_{2}(TFSI)_{3}]^{-}$ 或其他带负电的簇。这类信息必须由其他独立实验提供（例如拉曼光谱或核磁共振（NMR）等光谱实验）。（参见第 4.7 节。）

$\kappa, D, t_{+}^{0}$ 以及电解质热力学因子的测量，使图 14.10 至 14.12 所示那类预测成为可能（取自文献 [12]）。考虑稳定电流密度 $i_{ss}$ 通过置于两片锂电极之间、具有给定平均质量摩尔浓度（$m_{av}$）和厚度 $L$ 的 PEO/LiTFSI 电解质的情形，第 12.6 节讨论过这一情形。由于 D(m)、$t_{-}^{0}(m)$ 和 $c_{0}(m)$ 已知，可用方程 12.40 计算电解质中的盐浓度分布 m(x)。同样，由于 Ne(m) 和 $\kappa(m)$ 已知，可用方程 12.44 计算电解质中的电位分布 $\Phi(x)$。需要强调的是，这一电位并非静电电位，而是以电解质中某固定点处的同类电极为参考时，处于开路状态的电极的电位，如第 3.4 节（见图 3.7）和第 12.4 节所述。两个电极上发生相同的反应 $Li_{(s)} \rightleftharpoons Li^{+} + e^{-}$。图 14.10 和 14.11 给出了在若干选定 $m_{av}$ 值下、随 $i_{ss}$ 增大而得到的盐浓度分布和电位分布。在低电流密度下，盐浓度变化很小，输运性质近乎恒定，因此在 $i_{ss}L = 0.001\,\text{mA/cm}$ 时浓度分布和电位分布呈线性也就不足为奇；此时结果与第 11.8 节所述的简单模型相近。在中等电流密度（$i_{ss}L = 0.01\,\text{mA/cm}$）下可以看出偏离线性的情况。在高电流密度（$i_{ss}L = 0.04\,\text{mA/cm}$）下，分布高度非线性。图 14.10c 和 14.11c 中出现的陡峭质量摩尔浓度梯度和电位梯度，发生在 $m = 3$ 至 $4\,\text{mol/kg}$ 的范围内，此处 $t_{+}^{0}$ 为负，$\mathcal{D}_{0-}$ 出现奇点。

对厚度为 $L$ 的 PEO/LiTFSI 电解质，可用恒电位仪很方便地测得维持稳定 $d c$ 电流 $i_{ss}$ 所需的电位差 $\Phi_{ss}$。通常把 $\Phi_{ss}/L$ 视为电位梯度。图 14.11 表明，这仅在小电流极限（$i_{ss}L = 0.001\,\text{mA/cm}$）下成立。在较高电流密度下，电解质中的电位梯度显著偏离 $\Phi_{ss}/L$，如图 14.11b 和 $c$ 所示。在 $500-\mu m$ 厚的 PEO/LiTFSI 电解质中，电流的驱动力 $\Phi_{ss}/L$ 随电解质平均质量摩尔浓度 $m_{av}$ 的变化见图 14.12（质量摩尔浓度在电场下随位置而变）。图 14.12 中的虚线比较了实验数据与理论预测（例如图 14.11）。显然，实验中观察到的 $\Phi_{ss}/L$ 随盐浓度的非单调变化与理论预测大致相符。如果图 14.8 中的曲线能更准确地反映实际数据，符合程度应当更好。

许多实际应用使用复合电解质。在锂离子电池和铅酸电池中，电解质被包含在将两电极隔开的多孔不导电膜中，这种隔膜/电解质体系就是复合电解质的一个例子，其中传导仅通过复合材料的一个相进行。氢燃料电池所用的水合 Nafion 也是一种复合电解质，其中质子输运仅在四氟乙烯基体通过自组装形成的水合通道中进行。图 14.7 所示的 SEO/LiTFSI 电解质是一类似的复合材料，其中传导仅通过富 PEO 片层进行。若复合材料只有一个导电相，则可用第 14.2 节所讨论的同一组参数对它作完整表征。对复合材料中输运的处理可追溯到 Maxwell[13] 和 Brugeman[14]，第 22 章对此有所讨论。

![Figure 14.10: Concentration profiles in PEO/LiTFSI electrolytes predicted using characterization data shown in Figure 14.8. Curves depend on the product of steady-state current density (iss) and electrode separation (L), given at the top of parts a-c. Same scale applies to all figures.](images/Figure_14_10.png)

复合嵌段共聚物电解质的示意图见图 14.13a。在这种情况下，Sax 和 Ottino 的模型[15]是一个有用的起点。该模型中，复合材料的电导率 $\kappa$ 由下式给出

$$
\kappa(m) = \frac{\varepsilon\kappa_{0}(m)}{\tau} , \tag{14.9}
$$

其中 $\varepsilon$ 是导电相的体积分数，$\tau$ 是曲折因子，$\kappa_{0}$ 是纯导电相的电导率。复合电解质中盐浓度的定义方式有很多。在本文的处理中，复合电解质的 $m$ 指导电相中的盐浓度（而不是按整个电解质体积计算的“表观”盐浓度）。对于图 14.13a 的例子，纯导电相是盐质量摩尔浓度为 $m$ 的 PEO/LiTFSI。该模型假定非导电相的存在不改变电解质的性质，诸如两相边界处盐分布变化这类效应被忽略。假定 $\varepsilon$ 和 $\tau$ 均与盐浓度无关。

$\varepsilon$ 和 $\tau$ 两者的重要性，可以通过考察图 14.13b 所示单个取向一致的晶粒中的输运来理解。在平行于片层的方向上，通过单个晶粒的电导率等于 $\varepsilon\kappa_{0}$，因为必须计入绝缘微区的存在；垂直于片层的电导率为零。然而，为了模拟图 14.13a 所示的复合材料，必须考虑离子从一个电极迁移到另一个电极所经历的曲折路径，为此引入曲折因子 $\tau$。对于随机取向的片层，[9,16] $\tau = 3/2$。对许多其他形貌，$\tau$ 是 $\varepsilon$ 的函数。[13,14] 第 22 章将讨论这一点。

![Figure 14.11: Potential profiles in PEO/LiTFSI electrolytes predicted using characterization data shown in Figure 14.8. Curves depend on the product of steady-state current density (iss) and electrode separation (L), given at the top of parts a-c. Same scale applies to all figures. The inset in (a) shows curves on an expanded scale for clarity.](images/Figure_14_11.png)

![Figure 14.12: Characteristics of lithium-polymer-lithium cells with L =500 μm (thickness of the polymer electrolyte) for a constant steady-state current, iss =0.02mA/cm2. The cell potential, phiss, normalized by L, is plotted as a function of average molality, mav. The circles represent experimental measurements. The solid curve represents theoretical predictions based on the characterization data in Figure 14.8 and equations 12.40 and 12.44.](images/Figure_14_12.png)

![Figure 14.13: (a) Schematic of a composite electrolyte with a lamellar morphology with many randomly oriented grains sandwiched between two electrodes. (b) Schematic of a grain showing the salt localized in one of the lamellae.](images/Figure_14_13.png)

考虑图 14.13b 中晶粒内的一个弛豫实验：先施加电场建立盐浓度梯度，再撤去电场使其弛豫。表征这一弛豫过程的扩散系数 $D$ 等于纯导电相中的扩散系数。换言之，$D$ 与 $\varepsilon$ 无关，这与嵌段共聚物电解质的实验结果一致。[17] 然而，盐在含多个晶粒的样品（图 14.13a）中的扩散必定依赖于 $\tau$。于是，复合材料中的盐扩散系数 $D$ 与导电相的盐扩散系数 $D_{0}$ 之间的关系由下式给出：[16]

$$
D(m) = \frac{D_{0}(m)}{\tau} . \tag{14.10}
$$

这构成了复合材料中有效扩散系数 $D$ 的定义。

迁移数是一种离子的迁移率相对于另一种离子迁移率的量度。由于 $\varepsilon$ 和 $\tau$ 对两种离子运动的影响相似，复合电解质中的 $t_{+}^{0}$ 与纯电解质中的 $t_{+,0}^{0}$ 相同。

$$
t_{+}^{0}(m) = t_{+,0}^{0}(m). \tag{14.11}
$$

含复合电解质的电池的开路电位 $U$ 只受紧邻电极的导电微区中离子浓度的影响（见第 6 章）。因此，质量摩尔浓度为 $m$ 的复合电解质的 $U$ 与质量摩尔浓度相同的纯电解质相同。所以，若要测量 $\kappa, D, t_{+,id}$ 和 $U$ 随 $m$ 的变化来表征复合电解质，就必须用对方程 14.7 稍加修正的式子计算复合材料的迁移数，

$$
t_{+}^{0} = 1 + ( \frac{1}{t_{+,id}} - 1) \frac{z_{+}\nu_{+}F D c\varepsilon}{\kappa} ( \frac{d\ln m}{d U} ), \tag{14.12}
$$

而式 14.8 无需改动仍然适用。由于 $\kappa$ 和 $D$ 依赖于 $\varepsilon$，参数 $\varepsilon$ 便进入方程 14.12。注意，方程 14.12 中的参数对应于复合材料。测量 $\kappa, D, t_{+}^{0}$ 以及复合电解质的热力学因子，即可作出图 14.10 至 14.12 所示那类预测。

上述处理针对的是含浓电解质的复合材料。对稀电解质，可用方程 11.49 把电导率与离子扩散系数关联起来。若把稀电解质置于复合材料中，则相应的表达式为：

$$
\kappa = \frac{F^{2}z_{+}c_{+}\varepsilon(z_{+}D_{+} - z_{-}D_{-})}{R T} , \tag{14.13}
$$

其中 $\kappa, D_{+}$ 和 $D_{-}$ 是指复合材料中的电导率和离子扩散系数。

## 14.4 输运性质的类型及其数目

多组分溶液输运性质的完整表征是一项艰巨的任务，因为输运性质为数众多，且随组成和温度以复杂的方式变化。至少应当确保能够把它们数清楚。

我们用热力学独立组分的数目 $n_{C}$ 来表征一个溶液。这意味着不考虑详细的物种构成。在输运现象中我们遵循同样的准则，尽管若考虑均相化学反应，就可能涉及一定的物种构成。

尽管不考虑详细的物种构成，我们通常认为电解质溶液的物种数比热力学独立组分数多一个，后者受电中性约束。例如，二元电解质溶液含有阴离子、阳离子和溶剂。

输运性质的数目由物种数决定。在不考虑热效应时，传质方面有 $\frac{1}{2}n(n-1)$ 种 $\mathcal{D}_{ij}$ 类型的输运性质，其中 $n$ 为物种数。从实用角度，可把这些性质分解为 $\frac{1}{2}n_{C}(n_{C}-1)$ 种表征化学组分相互扩散的输运性质，即使没有电流时也存在。对电解质溶液，另有 $n_{C}$ 种表征电解传导的输运性质；它们可视为一个电导率 $\kappa$ 和 $n_{C}-1$ 个相对于适当参考速度的独立迁移数 $t_{i}^{0}$。由于 $n = n_{C}+1$，传质性质的总数为 $\frac{1}{2}n_{C}(n_{C}-1)+n_{C} = \frac{1}{2}n(n-1)$。

Table 14.1 Transport properties and their number$^a$

| $n_{C}$ | $n$ | Example | $M$ | MD | ME | $T$ | TS | TE | Total |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | 1 | Diamond | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| 1 | 2 | Cu wire | 1 | 0 | 1 | 1 | 0 | 1 | 3 |
| 2 | 2 | Sucrose, $\mathrm{H_{2}O}$ | 1 | 1 | 0 | 1 | 1 | 0 | 3 |
| 2 | 3 | $\mathrm{H_{2}SO_{4}}, \mathrm{H_{2}O}$ | 3 | 1 | 2 | 1 | 1 | 1 | 6 |
| 3 | 3 | Ethanol, sucrose, $\mathrm{H_{2}O}$ | 3 | 3 | 0 | 1 | 2 | 0 | 6 |
| 3 | 4 | $\mathrm{CuSO_{4}}, \mathrm{H_{2}SO_{4}}, \mathrm{H_{2}O}$ | 6 | 3 | 3 | 1 | 2 | 1 | 10 |

^a M = 1/2n(n-1), mass transport; MD = 1/2nC(nC-1), chemical diffusion; ME = nC if n > nC, electrolytic transport; T = 1, thermal conductivity; TS = nC - 1, Soret-type coefficient; TE = 1 if n > nC, thermoelectric coefficient. Source: Newman.[18]

计入热效应会增加 $n$ 种热输运性质：一个热导率 $k$ 和 $n - 1$ 个独立的热扩散系数 $D_{i}^{T}$。后者中有 $n_{C} - 1$ 个属于 Soret 型，描述稳态下的浓度变化。对电解质溶液，还有一个属于热电型，它只能通过与另一种导电材料相比较来测定。

表 14.1 给出了具有不同组分数与物种数的体系示例，以及输运性质的数目与分类。这些材料代表了递增的复杂性：每增加一行就多引入一种物种，并在电中性材料与导电材料之间交替。表中第二项，除铜导线之外，还应提到 NaCl 之类的熔融盐或纯离子液体；在这三种情形中都不存在相互扩散。熔融 NaCl 的阳离子迁移数是 1 还是 0，取决于以阴离子速度还是阳离子速度作为参考，这一数值本身并无实际意义。过去在这方面曾有争议：人们声称能够测量单一熔融盐的迁移数，而实际上所测的是相对于另一介质（例如烧结玻璃片）的迁移数。表中第四项为硫酸溶液；另一个例子是具有共同离子的两种盐或离子液体的熔融混合物，如 NaCl 与 KCl 的混合物[19]。

## 14.5 传质过程中的积分扩散系数

在实践中，我们通常对从多组分溶液到电极的传质感兴趣，例如从硫酸铜和硫酸溶液中沉积铜。然而，这种溶液的所有输运性质可能尚未被完全了解。我们可以测量溶液的哪一性质，从而准确预测该系统的行为？

通常，该过程近似遵循对流扩散方程 11.31，其中的有效扩散系数正是我们希望预测的。之所以称为积分扩散系数，是因为它代表电极附近扩散层中所遇到的行为和性质的平均。由此可以提出这样一个论点：这种扩散系数应在流体力学条件相似的体系中测量。例如，用旋转圆盘电极（见第 17.2 节）测得的积分扩散系数，应适用于环形间隙或管道中的传质（见第 17.4 节）。这种积分扩散系数不同于用隔膜池测得的积分扩散系数。[20] 与此类似，在静止扩散池末端电极上的瞬态传质中测得的积分扩散系数，应适用于生长的汞滴（见第 17.9 节）。后一类扩散系数称为极谱扩散系数。

使用积分扩散系数的有效性受以下因素影响：施密特数 $\nu/D_{i}$ 的大小、非零的界面速度、离子电迁移的影响，以及输运性质随组成的变化。这些效应都已被若干研究者分别处理过，且大多是在非电解质体系中进行的。

在电解质溶液中普遍存在的高施密特数下，传质的处理得以简化（见第 17.5 节和第 17.6 节）。对于施密特数并非无穷大所作的校正，在不同流体力学情形下可能有所差别；校正量通常不超过百分之几。施密特数很高，这为假定其他效应已得到恰当计入提供了依据。

由于传质速率高而产生的非零界面速度的效应，也可表示为无界面速度时传质系数的一个校正因子。该校正因子取决于质量通量比；在大施密特数极限下，已证明它对任意二维边界层 [21] 和旋转圆盘 [20] 都相同。

类似地，扩散层中离子电迁移的效应，也可表示为无电迁移时传质速率的一个校正因子 [22]（另见第 19 章）。在大施密特数下，已证明有一个校正因子适用于任意二维和轴对称扩散层，包括旋转圆盘 [23]；另有一个校正因子适用于生长的汞滴和静止扩散池末端电极的瞬态过程 [22]。

Acrivos[24] 已证明，在高施密特数极限下，即使物理性质在扩散层内随组成变化，对任意边界层流动，单一有效扩散系数仍应适用于给定溶液在极限速率下的传质。

由以上考虑可以得出结论：在层流强制对流中，对任意二维和轴对称扩散层，单一有效（或积分）扩散系数应能描述给定溶液在极限电流下的传质。该积分扩散系数取决于溶液的本体组成。自由对流、湍流或上述瞬态过程可能适用略有不同的积分扩散系数。然而，这些扩散系数彼此之间的接近程度，应高于它们与隔膜池所得值之间的接近程度；隔膜池中的情形与有电流通过时向电极的传质完全不同。

实验传质研究中有两种电极反应特别常用。其一是铜的沉积，

$$
Cu^{2+} + 2e^{-} \rightarrow Cu, \tag{14.14}
$$

即从硫酸铜和硫酸的溶液中沉积；其二是铁氰酸根离子的还原，

$$
Fe(CN)_{6}^{3-} + e^{-} \rightarrow Fe(CN)_{6}^{4-}, \tag{14.15}
$$

即从以 NaOH、KOH 或 $KNO_{3}$ 作支持电解质的溶液中进行。Selman[25] 分析了有关这些溶液的积分扩散系数的现有文献。

## 习题

14.1 最简单的三元离子溶液是只含一种电解质的溶液，其中一种离子以两种同位素形式存在。一个例子是含有稳定钠离子和放射性钠离子的氯化钠溶液。我们假定除放射性离子带标记外，这些离子完全相同。将溶剂记为 0，两种阳离子记为 1 和 2，阴离子记为 3。该体系有六种输运性质：$\mathcal{D}_{01}, \mathcal{D}_{02}, \mathcal{D}_{03}, \mathcal{D}_{12}, \mathcal{D}_{13}$ 和 $\mathcal{D}_{23}$。在不存在同位素效应的假设下，其中五种可由未标记二元溶液的 $\mathcal{D}_{0+}, \mathcal{D}_{0-}$ 和 $\mathcal{D}_{+-}$ 值预测，最后一种则可由自扩散系数 $D_{*}$ 的值求得，该系数描述带标记电解质在总电解质浓度均匀的溶液中的扩散。这就提供了获得 $\mathcal{D}_{12}$ 浓度依赖性的一条途径，该依赖性与同号离子之间的相互作用有关，而这是无法由单盐的二元溶液确定的。以下均假定 $f_{1}^{\nu+}f_{3}^{\nu-} = f_{2}^{\nu+}f_{3}^{\nu-} = f_{+-}^{\nu}$。

(a) 证明 $\mathcal{D}_{01}, \mathcal{D}_{02}, \mathcal{D}_{03}, \mathcal{D}_{12}$ 和 $\mathcal{D}_{13}$ 由 $\mathcal{D}_{13} = \mathcal{D}_{23} = \mathcal{D}_{+-}, \mathcal{D}_{01} = \mathcal{D}_{02} = \mathcal{D}_{0+}$ 和 $\mathcal{D}_{03} = \mathcal{D}_{0-}$ 给出，其中 $\mathcal{D}_{+-}, \mathcal{D}_{0+}$ 和 $\mathcal{D}_{0-}$ 按总电解质浓度 $c = (c_{1} + c_{2})/\nu_{+}$ 取值。

(b) 证明：由 $D_{*}$ 的测量值可按下式求得 $\mathcal{D}_{12}$：

$$
\mathcal{D}_{12} = \frac{c_{+}}{c_{T}/D_{*} - c_{0}/\mathcal{D}_{0+} - c_{-}/\mathcal{D}_{+-}}
$$

(c) 证明当总电解质浓度趋近于零时，$D_{*}$ 趋近于 $\mathcal{D}_{0+}$。

## 符号说明

- $c$ 单个电解质的浓度，$mol/cm^{3}$

- $c_{0}$ 溶剂浓度， $mol/cm^{3}$

- $c_{T}$ 溶液总浓度，$mol/cm^{3}$

- $D$ 电解质的实测扩散系数，$cm^{2}/s$

- $D_{i}$ 物种 $i$ 的扩散系数，$cm^{2}/s$

- $\mathcal{D}$ 基于热力学驱动力的电解质扩散系数，$cm^{2}/s$

- $\mathcal{D}_{ij}$ 物种 $i$ 与 $j$ 相互作用的扩散系数，$cm^{2}/s$

- $F$ 法拉第常数，$96,487\,\text{C/mol}$

- $G$ 与 $\mathcal{D}_{+-}, K^{3/2}\cdot(L/mol)^{1/2}$ 相关的函数

- $m$ 单个电解质的质量摩尔浓度，$\text{mol/kg}$

- $q$ 见方程 14.6

- $R$ 通用气体常数，$8.3143\,\text{J/mol}$·$K$

- $t_{i}^{0}$ 物种 $i$ 相对于溶剂速度的迁移数

- $T$ 绝对温度，$K$

- $u_{i}$ 物种 $i$ 的迁移率，$cm^{2}\cdot mol/J\cdot s$

- $z_{i}$ 物种 $i$ 的电荷数

- $\gamma_{+-}$ 电解质的平均质量摩尔活度系数

- $\kappa$ 电导率，$\text{S/cm}$

- $\lambda_{i}^{0}$ 物种 $i$ 在无限稀释时的当量离子电导，$S\cdot cm^{2}/mol$

- $\mu$ 黏度，$mPa\cdot s$

- $\nu$ 运动黏度，$cm^{2}/s$

- $\nu_{+}$ 一分子电解质解离所生成的阳离子数

## 参考文献

1. $R$. A. Robinson and $R. H$. Stokes, Electrolyte Solutions (London: Butterworths, 1965).

2. Paul Milios and John Newman, “Moving Boundary Measurement of Transference Numbers,” Journal of Physical Chemistry, 73 (1969), 298-303.

3. Thomas W. Chapman, The Transport Properties of Concentrated Electrolytic Solutions, dissertation, University of California, Berkeley, November 1967 (UCRL-17768).

4. A. Eucken, ed., Landolt-Börnstein, Zahlenwerte und Funktionen aus Physik, Chemie, Astronomie, Geophysik und Technik, 6th ed., Vol. 2, part 7 (Berlin: Springer, 1960).

5. $E$. A. Kaimakov and $N. L$. Varshavskaya, “Measurement of Transport Numbers in Aqueous Solutions of Electrolytes,” Uspekhi Khimii, 35 (1966), 201-288.

6. Thomas W. Chapman and John Newman, A Compilation of Selected Thermodynamic and Transport Properties of Binary Electrolytes in Aqueous Solution, Lawrence Radiation Laboratory, University of California, Berkeley, May 1968 (UCRL-17767).

7. $D. E$. Fenton, J. $M$. Parker, and P. $V$. Wright, “Complexes of Alkali-Metal Ions with Poly(Ethylene Oxide),” Polymer, 14 (1973), 589.

8. $S$. Lascaud, $M$. Perrier, A. Vallee, $S$. Besner, J. Prud’homme, and $M$. Armand, “Phase Diagrams and Conductivity Behavior of Poly(Ethylene Oxide)-Molten Salt Rubbery Electrolytes,” Macromolecules, 27 (1994), 7469-7477.

9. Mohit Singh, Omolola Odusanya, Gregg $M$. Wilmes, Hany $B$. Eitouni, Enrique $D$. Gomez, Amish J. Patel, Vincent $L$. Chen, Moon Jeong Park, Panagiota Fragouli, Hermis Iatrou, Nikos Hadjichristidis, David Cookson, and Nitash P. Balsara, “Effect of Molecular Weight on the Mechanical and Electrical Properties of Block Copolymer Electrolytes”, Macromolecules, 40 (2007), 4578-4585.

10. Yanping Ma, Marc Doyle, Thomas $F$. Fuller, Marca $M$. Doeff, Lutgard C. De Jonghe, and John Newman, “The Measurement of a Complete Set of Transport Properties for a Concentrated Solid Polymer Electrolyte Solution,” Journal of the Electrochemical Society, 142 (1995), 1859-1869.

11. Danielle $M$. Pesko, Ksenia Timachova, Rajashree Bhattacharya, Mackensie C. Smith, Irune Villaluenga, John Newman, and Nitash P. Balsara, “Negative Transference Numbers in Poly(Ethylene Oxide)-based Electrolytes,” Journal of the Electrochemical Society, 164 (2017), E3569-E3575.

12. Danielle $M$. Pesko, Zhange Feng, Simar Sawhney, John Newman, Venkat Srinivasan, and Nitash P. Balsara, “Comparing Cycling Characteristics of Symmetric Lithium-Polymer-Lithium Cells with Theoretical Predictions,” Journal of the Electrochemical Society, 165 (2018), A3014-A3021.

13. James Clerk Maxwell, A Treatise on Electricity and Magnetism, 3rd ed., vol. $l$ (Oxford: Clarendon, 1904), pp. 435-449.

14. $D$. A. $G$. Bruggeman, “Berechnung verschiedener physikalischer Konstanten von heterogenen Substanzen. $I$. Dielektrizitatskonstanten und Leitfiihigkeiten derMischkorper aus isotropen Substanzen,” Annalen der Physik, ser. 5, 24 (1935), 636-664.

15. J. Sax and J. $M$. Ottino, “Modeling of Transport of Small Molecules in Polymer Blends: Application of Effective Medium Theory,” Polymer Science and Engineering, 23 (1983), 165-176.

16. Irune Villaluenga, Danielle $M$. Pesko, Ksenia Timachova, Zhange Feng, John Newman, Venkat Srinivasan, and Nitash P. Balsara, “Negative Stefan-Maxwell Diffusion Coefficients and Complete Electrochemical Transport Characterization of Homopolymer and Block Copolymer Electrolytes,” Journal of the Electrochemical Society, 165 (2018), A2766-A2773.

17. Scott A. Mullin, Gregory $M$. Stone, Ashoutosh Panday, and Nitash P. Balsara, “Salt Diffusion Coefficients in Block Copolymer Electrolytes,” Journal of the Electrochemical Society, 158 (2011), A619-A627.

18. J. Newman, “Thermoelectric Effects in Electrochemical Systems,” I&EC Research, 34 (1995) 3208-3216.

19. $R$. Pollard and J. Newman, “Transport Equations for a Mixture of Two Binary Molten Salts in a Porous Electrode,” Journal of the Electrochemical Society, 126 (1979), 1713-1717.

20. J. Newman and $L$. Hsueh, “The Effect of Variable Transport Properties on Mass Transfer to a Rotating Disk,” Electrochimica Acta, 12 (1967), 417-427.

21. Andreas Acrivos, “The asymptotic form of the laminar boundary-layer mass-transfer rate for large interfacial velocities,” Journal of Fluid Mechanics, 12 (1962), 337-357.

22. John Newman, “The Effect of Ionic Migration on Limiting Currents,” Industrial and Engineering Chemistry Fundamentals, 5 (1966), 525-529.

23. John Newman, “The Effect of Migration in Laminar Diffusion Layers,” International Journal of Heat and Mass Transfer, 10 (1967), 983-997.

24. Andreas Acrivos, “Solution of the Laminar Boundary Layer Energy Equation at High Prandtl Numbers,” The Physics of Fluids, 3 (1960), 657-658.

25. Jan Robert Selman, Measurement and Interpretation of Limiting Currents, dissertation, University of California, Berkeley, June 1971 (UCRL-20557).
