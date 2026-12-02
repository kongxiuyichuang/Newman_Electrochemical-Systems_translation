# 第 19 章：电迁移对极限电流的影响

第 17 章讨论了对流输运问题，大多涉及极限电流且支持电解质过量。如果电流维持在极限值，而支持电解质的浓度相对反应离子有所降低，则可得到一个相对简单的问题。由于电流处于极限值，溶液本体中的欧姆电位降仍可忽略$^{*}$，电流分布由扩散层中的传质决定。不过，扩散层中电场的存在会因反应离子的电迁移而使极限电流增大或减小。

可将图 17.1 视为 $CuSO_{4}$ 在极限电流下沉积的浓度分布。在扩散层内，电迁移与扩散都对传质有贡献。由于电极表面处浓度为零，该处的电场非常强。若此时加入一种惰性电解质（如 $H_{2}SO_{4}$），电场将大大减弱，在电极表面尤为明显。电迁移的贡献减小，极限电流也随之降低。

由于电中性条件 16.3，只含两种离子的溶液同样满足对流扩散方程 17.2，只是其中的 $D_{i}$ 要替换为电解质的扩散系数 $D$（见第 11.4 节）。因此，求解这类溶液在极限电流下的对流输运问题相对简单（见第 17.13 节）。这些结果表明，与在过量惰性电解质溶液中相同放电离子的情形相比，极限电流有所增大，这可归因于扩散层中的电迁移效应。

对于存在一定量惰性电解质、但其量并非大量过量的中间情形，极限电流的计算颇受关注。Eucken[1] 给出了可用停滞 Nernst 扩散层描述的体系中三种离子类型的解（另见参考文献 [2]）。由于氢离子在生长中汞滴上放电的实验数据[3]与 Eucken 的公式不符，Heyrovský[4] 否定了他的方法，并引入了一个包含放电离子迁移数的校正因子。这种迁移数校正并没有定量依据，但已在电化学文献中根深蒂固。

Okada 等人[5] 考虑了离子迁移对生长中汞滴极限电流的影响，Gordon 等人[6] 则考虑了旋转圆盘电极的情形。Newman[7] 研究了四种情况下的这种效应：旋转圆盘、生长中汞滴、向半无限介质中的渗透，以及停滞的 Nernst 扩散层。极限电流与极限扩散电流之比 $I_{L}/I_{D}$ 是衡量迁移效应的便捷指标，其值按第 17 章处理支持电解质过量的对流输运问题的方法计算，并取决于本体溶液中的浓度比。

迁移对极限电流的影响是一个简单例子，所说明的现象在非电解质体系中并不存在；这与对流输运问题形成对照，后者在传热和非电解质传质中均有直接的类比。

## 19.1 理论分析

对于旋转圆盘，速度的法向分量仅取决于 $y$，即距圆盘的距离（参见第 15.4 节）。因此，$c_{i}$ 和 $\Phi$ 在扩散层中也仅取决于 $y$，且极限电流密度在盘面上均匀分布。将方程 16.1 和 16.2 合并，可得

$$
D_{i} \frac{d^{2}c_{i}}{d y^{2}} - v_{y} \frac{d c_{i}}{d y} + z_{i}u_{i}F(c_{i} \frac{d^{2}\Phi}{d y^{2}} + \frac{d c_{i}}{d y} \frac{d\Phi}{d y} ) = 0. \tag{19.1}
$$

我们进一步用速度关于 $y$ 的幂级数展开的首项来近似速度：

$$
v_{y} = -a\Omega \sqrt{\frac{\Omega}{\nu}} y^{2}, \tag{19.2}
$$

其中 a $= 0.51023$。在高施密特数下，该近似在扩散层内应成立。引入新变量

$$
\xi = y(\frac{a\nu}{3D_{R}})^{1/3}\sqrt{\frac{\Omega}{\nu}}, \tag{19.3}
$$

其中 $D_{R}$ 为极限反应物的扩散系数，方程 19.1 变为

$$
\frac{D_{i}}{D_{R}} c_{i}^{''} + 3\xi^{2}c_{i}' + \frac{z_{i}u_{i}F}{D_{R}} (c_{i}\Phi^{''} + c_{i}'\Phi') = 0, \tag{19.4}
$$

其中撇号表示对 $\xi$ 求导。

每种溶质都有一个形如方程 19.4 的方程。这些方程需与关于溶质浓度 $c_{i}$ 和电位 $\Phi$ 的电中性方程 16.3 联立求解。

边界条件可表述为

$$
c_{i} = c_{i\infty}\quad\quad\text{at}\quad\,\xi = \infty, \quad \Phi = 0\quad\quad\text{at}\quad\,\xi = \xi_{\max }, \tag{19.5}
$$

其中零电位点 $\xi_{max}$ 可任意选取。设电极反应由方程 16.7 表示，则电极处某物种通量密度的法向分量通过方程 16.8 与电流密度的法向分量相关联。由于电流密度事先未知，我们改为将某物种的通量密度与极限反应物的通量关联起来：

$z_{i}u_{i}Fc_{i}\frac{\partial\Phi}{\partial y} + D_{i}\frac{\partial c_{i}}{\partial y} = \frac{s_{i}}{s_{R}}(z_{R}u_{R}Fc_{R}\frac{\partial\Phi}{\partial y} + D_{R}\frac{\partial c_{R}}{\partial y})$ (19.6) 在 $y = 0$ 处。就变量 $\xi$ 而言，此式变为

$$
z_{i}u_{i}Fc_{i}\Phi' + D_{i}c_{i}' = \frac{s_{i}}{s_{R}} (z_{R}u_{R}Fc_{R}\Phi' + D_{R}c_{R}') \quad\quad\text{at}\quad\,\xi = 0. \tag{19.7}
$$

极限电流下，极限反应物的边界条件为

$$
c_{R} = 0\quad\quad\text{at}\quad\,\xi = 0. \tag{19.8}
$$

这些边界条件对于所处理的问题应当是充分的。方程 19.4 与 16.3 构成一组耦合的非线性常微分方程，其边界条件分别位于零和无穷远处。可用附录 C 所述的数值方法方便地求解。事实上，针对这一问题的计算机程序就收录在附录 C 中。结果将在随后几节讨论。求得浓度和电位分布后，即可由极限反应物的通量得到极限电流密度。极限电流与极限扩散电流之比 $I_{L}/I_{D}$ 是衡量迁移效应的便捷指标。

在其他水动力条件下，迁移效应所导致的问题也类似。对于在初始成分均匀的溶液中生长的汞滴，其瞬态传输方程可简化为

$$
\frac{D_{i}}{D_{R}} c_{i}^{''} + 2\xi c_{i}' + \frac{z_{i}u_{i}F}{D_{R}} (c_{i}\Phi^{''} + c_{i}'\Phi') = 0, \tag{19.9}
$$

这里采用了与推导 Ilkovič 方程 17.81 时相同的近似（不计修正项）。方程 19.9 取代了圆盘情形下的方程 19.4。对于以恒定体积速率生长的汞滴，$\xi$ 的含义为

$$
\xi = y( \frac{7}{12D_{R}t} )^{1/2}, \tag{19.10}
$$

尽管分析并不限于此情形。

对于由无限大静止介质向平面电极的传质，瞬态输运方程同样化为方程 19.9，其中 $\xi$ 的含义为：

$$
\xi = \frac{y}{\sqrt{4D_{R}t}} . \tag{19.11}
$$

对于厚度为 $\delta$ 的虚构停滞 Nernst 扩散层中的稳态传质，输运方程为

$$
\frac{D_{i}}{D_{R}} c_{i}^{''} + \frac{z_{i}u_{i}F}{D_{R}} (c_{i}\Phi^{''} + c_{i}'\Phi') = 0, \tag{19.12}
$$

其中 $y$ 为距电极表面的距离，

$$
\xi = \frac{y}{\delta}. \tag{19.13}
$$

这几种情况非常相似，都可用同一个计算机程序处理，尤其是因为边界条件 19.5、19.7 和 19.8 对极限电流下的所有情况都适用（只是对 Nernst 扩散层，条件 19.5 施加于 $\xi = 1$ 处）。

由于生长中汞滴与向无限大停滞介质渗透这两种情形的数学问题相同，校正因子 $I_{L}/I_{D}$ 在这两个瞬态过程中完全相同。也可借助 Lighthill 变换（见第 17.5 和 17.6 节）证明[8]：对于任意二维和轴对称扩散层中的稳态传质，校正因子与旋转圆盘所得结果完全相同。这意味着电流密度沿电极的分布方式与忽略迁移时相同（见第 17 章），但各处电流密度的大小都按同一恒定因子 $I_{L}/I_{D}$ 增大或减小，该因子取决于溶液的本体组成。

## 19.2 极限电流的校正因子

图 19.1[7] 给出了旋转圆盘电极上金属沉积的 $I_{L}/I_{D}$ 比值。考察 $CuSO_{4}-H_{2}SO_{4}$ 体系的实线曲线。所谓扩散极限电流，是指大量 $H_{2}SO_{4}$ 中只含少量 $CuSO_{4}$ 时存在的电流，因为此时电迁移不应有贡献。因此，横坐标是所加离子的当量浓度与反离子当量浓度之比的平方根，纵坐标则反映极限电流因迁移效应而增大的程度。当 $r = 0$ 时，得到的是单一盐 $CuSO_{4}$ 的溶液。可见，加入 $MgSO_{4}$ 还是 $H_{2}SO_{4}$ 差别很小。图中还给出了由 $AgNO_{3}$ 和 $HNO_{3}$ 溶液沉积银的曲线。

横坐标采用平方根刻度，这是因为向单一盐溶液中只加入少量支持电解质就会使极限电流显著降低：在反应物浓度趋近于零的电极表面，电场受到强烈影响。

我们还计算了其他几种水动力情况下的这种迁移效应：极谱中常见的生长中汞滴、虚构的停滞 Nernst 扩散层，以及向半无限停滞介质中的渗透。上述几种情况中，只有当反应离子的扩散系数与体系中其他离子显著不同时，迁移效应才会有明显差别，图 19.2 给出了 HCl-KCl 溶液中氢离子放电的情形。图中还列出 Šlendyk[3] 的极谱数据以作比较。对于 $0.001\,\text{N}$ HCl 溶液，理论与实验吻合良好。$0.01\,\text{N}$ HCl 溶液的偏差[9]可归因于电极反应所产生氢的溶解度极限被超过，气泡以理论未曾考虑的方式搅动溶液。

迁移效应并不总能提高极限电流。对于阴离子的阴极还原，例如 KOH 溶液中的铁氰化物还原，电迁移会降低极限电流，因为此时电场方向倾向于把阴离子驱离电极。图 19.3 以本体浓度等摩尔的铁氰化物和亚铁氰化物示出了这一情形。在氧化还原体系中，离子迁移的效应通常较小，因为产物离子始终存在于电极表面。因此，当本体溶液中既无支持电解质也无产物离子时，旋转圆盘电极上阴极过程$^{†}$的 $I_{L}/I_{D} = 0.866$，阳极过程的 $I_{L}/I_{D} = 1.169$。

![Figure 19.1: Effect of migration on limiting currents for metal deposition on a disk electrode. Source: Newman 1966.[7] Reproduced with permission of the American Chemical Society.](images/Figure_19_1.png)

![Figure 19.2: Effect of migration on limiting currents in discharge of hydrogen ions from KCl solutions. Lines represent values calculated with the present theory. Source: Newman 1966.[7] Reproduced with permission of the American Chemical Society.](images/Figure_19_2.png)

我们发现，对于从停滞半无限流体向平面电极的非稳态传质，迁移对极限电流影响的校正因子，其曲线与向生长中汞滴的非稳态传质完全相同。此外，对于任意二维和轴对称扩散层中的稳态传质，其效应也与旋转圆盘所示者完全相同[8]。准势变换[10]使许多只涉及一个电极反应且处于停滞条件的有趣问题，都可以像 Nernst 停滞扩散层那样处理。问题中依赖于几何的部分化为给定几何下准势的 Laplace 方程（用第 18 章所述方法求解），化学部分则与处理 Nernst 扩散层时相同，甚至可以包含物性变化以及任意数目的平衡均相反应[11-13]。微电极也可归入这一类。

![Figure 19.3: Effect of migration on limiting currents for a redox reaction. Equimolar potassium ferrocyanide and ferricyanide in KOH, for a disk electrode. Source: Newman 1966.[7] Reproduced with permission of the American Chemical Society.](images/Figure_19_3.png)

## 19.3 支持电解质的浓度变化

对于许多放电反应，支持电解质在电极表面的浓度高于本体溶液。在计算迁移对极限电流的影响时，可以顺带算出这一浓度差。然而，该值在自由对流问题中颇受关注，因为对流速度来自电极反应在溶液中造成的密度差，而这些密度差受支持电解质浓度的影响程度与受反应物浓度的影响大致相同（见第 17.10 节）。

图 19.4 给出了两种体系（$Ag^{+}$ 由 $AgNO_{3}-HNO_{3}$ 溶液放电，$\mathrm{H^{+}}$ 由 HCl-KCl 溶液放电）以及几种水动力学情况下电极表面的若干浓度值。对于这些一价离子，当支持电解质过量时，所加离子的浓度差约为反应物离子浓度差的一半。当没有支持电解质时，该差值自然趋于零，但即使只有少量杂质，它也会迅速增大（注意横坐标采用平方根刻度）。

对于氧化还原体系，必须同时关注所加入的离子和产物离子。图 19.5 给出了亚铁氰化物离子阳极氧化的这些浓度差，图 19.6 则给出铁氰化物阴极还原的情形。在后一种情况下，所加入的氢氧根离子在电极附近被消耗。这些图中，亚铁氰化物和铁氰化物离子在本体溶液中的浓度相等，反离子为 $K^{+}$。横坐标刻度见图 19.3。硫酸铜-硫酸体系的结果留待下一节讨论。

![Figure 19.4: Concentration difference of the added ion divided by that of the reactant. The abscissa scale is defined in Figures 19.1 and 19.2.](images/Figure_19_4.png)

第 11.5 节讨论了含支持电解质的体系，说明了如何计算支持电解质以及次要物种的浓度分布。现在用这一方法计算 $r \rightarrow 1$ 极限（即支持电解质大量过量）下所加离子和产物离子的表面浓度。按此步骤应能得到图 19.4 至图 19.6 中 $r = 1$ 时的纵坐标值。

利用 Nernst–Einstein 关系 11.41，旋转圆盘的方程 19.4 变为

$$
3\xi^{2} \frac{d c_{i}}{d\xi} + \frac{D_{i}}{D_{R}} [ \frac{d^{2}c_{i}}{d\xi^{2}} + z_{i} \frac{d}{d\xi} (c_{i} \frac{d\phi}{d\xi} )] = 0, \tag{19.14}
$$

其中 $\phi = F\Phi/R T$。令所加离子和反离子分别为物种 1 和 2，反应物为 $R = 3$，产物为物种 4，同样只以少量存在。

对于反应物，在 $r \rightarrow 1$ 的极限下可忽略离子迁移，其浓度分布由下式给出

$$
c_{R} = \frac{c_{R}^{\infty}}{\Gamma(4/3)} \int_{0}^{\xi} e^{-x^{3}} d x. \tag{19.15}
$$

对于产物，迁移也可以忽略，方程 19.14 变为

$$
3\xi^{2} \frac{d c_{4}}{d\xi} + \frac{D_{4}}{D_{R}} \frac{d^{2}c_{4}}{d\xi^{2}} = 0, \tag{19.16}
$$

![Figure 19.5: Surface concentrations for the anodic reaction in the K3Fe(CN)6-K4Fe(CN)6-KOH system.](images/Figure_19_5.png)

并且电极处的边界条件 19.7 变为

$$
D_{4} \frac{d c_{4}}{d\xi} = \frac{s_{4}}{s_{R}} D_{R} \frac{d c_{R}}{d\xi}\quad\quad\text{at}\quad\,\xi = 0. \tag{19.17}
$$

因此，解是

$$
c_{4} = c_{4}^{\infty} + \frac{s_{4}}{s_{R}} \frac{D_{R}}{D_{4}} \frac{c_{R}^{\infty}}{\Gamma(4/3)} \int_{\infty}^{\xi}e^{-x^{3}D_{R}/D_{4}} d x, \tag{19.18}
$$

由此我们得到

$$
\frac{c_{4}^{0} - c_{4}^{\infty}}{c_{R}^{\infty}} = - \frac{s_{4}}{s_{R}} ( \frac{D_{R}}{D_{4}} )^{2/3}. \tag{19.19}
$$

线性化后，反离子和所加离子的方程为

$$
3\xi^{2} \frac{d c_{1}}{d\xi} + \frac{D_{1}}{D_{R}} [ \frac{d^{2}c_{1}}{d\xi^{2}} + z_{1} \frac{d}{d\xi} (c_{1}^{0} \frac{d\phi}{d\xi} )] = 0, \tag{19.20}
$$

$$
3\xi^{2} \frac{d c_{2}}{d\xi} + \frac{D_{2}}{D_{R}} [ \frac{d^{2}c_{2}}{d\xi^{2}} + z_{2} \frac{d}{d\xi} (c_{2}^{0} \frac{d\phi}{d\xi} )] = 0, \tag{19.21}
$$

![Figure 19.6: Surface concentrations for the cathodic reaction in the K3Fe(CN)6-K4Fe(CN)6-KOH system.](images/Figure_19_6.png)

其中 $c_{1}^{0}$ 和 $c_{2}^{0}$ 是不存在反应物和产物物种时这些离子的均匀浓度（见第 11.5 节）。

浓度满足以下形式的电中性关系

$$
z_{1}c_{1} + z_{2}c_{2} + z_{3}c_{3} + z_{4}c_{4} = 0, \tag{19.22}
$$

$$
z_{1}c_{1}^{0} + z_{2}c_{2}^{0} = 0. \tag{19.23}
$$

因此，从方程 19.20 和 19.21 中消去 $\phi$ 和 $c_{2}$，可得

$$
\begin{aligned}
(1 - \frac{z_{1}}{z_{2}} )( \frac{d^{2}c_{1}}{d\xi^{2}} + 3\xi^{2} \frac{D_{R}}{D_{e}} \frac{d c_{1}}{d\xi} ) &= \frac{z_{3}}{z_{2}} (1 - \frac{D_{R}}{D_{2}} ) \frac{d^{2}c_{3}}{d\xi^{2}} \\
&\quad + \frac{z_{4}}{z_{2}} (1 - \frac{D_{4}}{D_{2}} ) \frac{d^{2}c_{4}}{d\xi^{2}} ,
\end{aligned} \tag{19.24}
$$

其中

$$
D_{e} = \frac{D_{1}D_{2}(z_{1} - z_{2})}{z_{1}D_{1} - z_{2}D_{2}} . \tag{19.25}
$$

这是方程 11.34 对存在两个次要物种情形的推广。将方程 19.15 和 19.18 代入，得到

$$
\begin{aligned}
(1 - \frac{z_{1}}{z_{2}})(\frac{d^{2}c_{1}}{d\xi^{2}} + 3\xi^{2}\frac{D_{R}}{D_{e}}\frac{d c_{1}}{d\xi}) &= 3\xi^{2}\frac{z_{R}}{z_{2}}(\frac{D_{R}}{D_{2}} - 1)\frac{c_{R}^{\infty}}{\Gamma(4/3)}e^{-\xi^{3}} \\
&\quad - 3\xi^{2}\frac{z_{4}}{z_{2}}\frac{s_{4}}{s_{R}}\frac{D_{R}}{D_{4}}(\frac{D_{R}}{D_{4}} - \frac{D_{R}}{D_{2}})\frac{c_{R}^{\infty}}{\Gamma(4/3)}e^{-\xi^{3}D_{R}/D_{4}}.
\end{aligned} \tag{19.26}
$$

这个方程在无穷远处满足边界条件的解是

$$
\begin{aligned}
c_{1} &=c_{1}^{\infty} + \frac{z_{R}}{z_{2} - z_{1}} \frac{(D_{R}/D_{2}) - 1}{(D_{R}/D_{e}) - 1} \frac{c_{R}^{\infty}}{\Gamma(4/3)} \int_{\infty}^{\xi}e^{-x^{3}} d x + B\int_{\infty}^{\xi}e^{-x^{3}D_{R}/D_{e}}d x \\
&\quad + \frac{z_{4}}{z_{2} - z_{1}} \frac{s_{4}}{s_{R}} \frac{D_{R}}{D_{4}} \frac{(D_{4}/D_{2}) - 1}{(D_{4}/D_{e}) - 1} \frac{c_{R}^{\infty}}{\Gamma(4/3)} \int_{\infty}^{\xi}e^{-x^{3}D_{R}/D_{4}}d x.
\end{aligned} \tag{19.27}
$$

电极处的边界条件为离子 1 和 2 的通量密度均为零，其形式为

$$
\frac{d c_{1}}{d\xi} + z_{1}c_{1}^{0} \frac{d\phi}{d\xi} = 0 \quad\quad\text{and}\quad\quad \frac{d c_{2}}{d\xi} + z_{2}c_{2}^{0} \frac{d\phi}{d\xi} = 0. \tag{19.28}
$$

利用方程 19.23，此式变为

$$
\frac{d c_{1}}{d\xi} + \frac{d c_{2}}{d\xi} = 0, \tag{19.29}
$$

而根据方程 19.22，我们有

$$
\begin{aligned}
\frac{d c_{1}}{d\xi} (1 - \frac{z_{1}}{z_{2}} ) &= \frac{z_{3}}{z_{2}} \frac{d c_{3}}{d\xi} + \frac{z_{4}}{z_{2}} \frac{d c_{4}}{d\xi} \\
&= \frac{z_{R}}{z_{2}} \frac{c_{R}^{\infty}}{\Gamma(4/3)} + \frac{z_{4}}{z_{2}} \frac{s_{4}}{s_{R}} \frac{D_{R}}{D_{4}} \frac{c_{R}^{\infty}}{\Gamma(4/3)}
\end{aligned} \tag{19.30}
$$

在 $\xi = 0$ 处。由此可确定方程 19.27 中的常数 $B$：

$$
B = \frac{c_{R}^{\infty}}{\Gamma(4/3)} \frac{(D_{R}/D_{e}) - (D_{R}/D_{2})}{z_{2} - z_{1}} [ \frac{z_{R}}{(D_{R}/D_{e}) - 1} + \frac{s_{4}}{s_{R}} \frac{z_{4}}{(D_{4}/D_{e}) - 1} ]. \tag{19.31}
$$

最后，可计算物种 1 在本体与电极表面之间的浓度变化：

所得结果为

$$
\begin{aligned}
\frac{c_{1}^{0} - c_{1}^{\infty}}{c_{R}^{\infty}} &= -\frac{z_{R}}{z_{2} - z_{1}}\{ \frac{(D_{R}/D_{2}) - 1}{(D_{R}/D_{e}) - 1}[ 1 - ( \frac{D_{e}}{D_{R}} )^{1/3} ] + ( \frac{D_{e}}{D_{R}} )^{1/3} \} \\
&\quad - \frac{z_{4}}{z_{2} - z_{1}}\frac{s_{4}}{s_{R}}\{ \frac{(D_{4}/D_{2}) - 1}{(D_{4}/D_{e}) - 1}[ 1 - ( \frac{D_{e}}{D_{4}} )^{1/3} ] + ( \frac{D_{e}}{D_{4}} )^{1/3} \}( \frac{D_{R}}{D_{4}} )^{2/3}.
\end{aligned} \tag{19.32}
$$

无产物离子的情况可通过令 $s_{4} = 0$ 或 $z_{4} = 0$ 来处理。将下标 1 和 2 互换，即可由方程 19.32 得到关于 $c_{2}$ 的相应方程。

对于生长中的汞滴，浓度差的表达式应变为

$$
\begin{aligned}
\frac{c_{1}^{0} - c_{1}^{\infty}}{c_{R}^{\infty}} &= -\frac{z_{R}}{z_{2} - z_{1}}\{ \frac{(D_{R}/D_{2}) - 1}{(D_{R}/D_{e}) - 1}[ 1 - ( \frac{D_{e}}{D_{R}} )^{1/2} ] + ( \frac{D_{e}}{D_{R}} )^{1/2} \} \\
&\quad - \frac{z_{4}}{z_{2} - z_{1}}\frac{s_{4}}{s_{R}}\{ \frac{(D_{4}/D_{2}) - 1}{(D_{4}/D_{e}) - 1}[ 1 - ( \frac{D_{e}}{D_{4}} )^{1/2} ] + ( \frac{D_{e}}{D_{4}} )^{1/2} \}( \frac{D_{R}}{D_{4}} )^{1/2}
\end{aligned} \tag{19.33}
$$

并且

$$
\frac{c_{4}^{0} - c_{4}^{\infty}}{c_{R}^{\infty}} = - \frac{s_{4}}{s_{R}} ( \frac{D_{R}}{D_{4}} )^{1/2}. \tag{19.34}
$$

Hauser和Newman[14] 将此分析扩展到包括支持电解质的一个离子参与电极反应的情况。

多年来，我们发现了许多情形，其中电极处电位梯度的符号与我们根据电流方向所作的预期相反。按照习题 11.4 的要求，绘制反应物、产物和支持电解质的浓度分布是一件很有趣的事。电位梯度的反转会在浓度分布中造成意想不到的极小值或极大值，并可追溯到扩散电位项 (参见方程 11.11)。Hauser 和 Newman[14] 更详细地研究了这一现象，发现仅根据反应的化学计量以及溶液中各物种的电荷数、扩散系数和迁移率，就可以预测电位梯度是否反转 (见习题 19.7)。只有当反应涉及一种以上离子物种时才会发生反转。将 $Zn(OH)_{4}^{2-}$ 和 $CuCl_{2}^{-}$ 还原为金属时会发生反转，而 $AuCl_{4}^{-}$ 的还原则不会。

## 19.4 硫酸氢根离子的作用

硫酸氢根离子在硫酸溶液中并不完全解离 (见第 4.7 节)。硫酸铜与硫酸溶液的电导率就是一个简单而引人注目的例子，如图 19.7 所示。向硫酸溶液中加入硫酸铜时，电导率反而下降。若根据极限离子迁移率预测电导率 (见表 11.1)，则只有假定硫酸氢根离子未解离，所得结果才与该观察一致。另一方面，基于硫酸根离子和氢离子的预测却在定性和定量上都与实验值不符。

硫酸氢根离子的不完全解离，对离子迁移在极限电流中的作用也应产生显著影响。向硫酸溶液中加入硫酸铜时，电场之所以增强，不仅因为电流增大，还因为氢离子结合生成硫酸氢根离子、使电导率降低。这一点示于图 19.8。横坐标中的参数 $r$ 仍基于硫酸与硫酸铜的化学计量浓度之比。

硫酸氢根离子的部分解离也可以考虑在内。[2] 与第 19.1 节一样，我们为氢离子、硫酸根离子、硫酸氢根离子和铜离子写出物料平衡方程，并在适当之处计入均相反应中的生成速率。

$$
\mathrm{HSO_{4}^{-}} \rightleftharpoons \mathrm{H^{+}} + \mathrm{SO_{4}^{2-}} \tag{19.35}
$$

![Figure 19.7: Conductivity of aqueous solutions of copper sulfate and sulfuric acid at 25 C. Source: Data from Kern and Chang 1923.[15]](images/Figure_19_7.png)

![Figure 19.8: EffectofmigrationintheCuSO4-H2SO4 systemwithnodissociationandwithcompletedissociation of bisulfate ions.](images/Figure_19_8.png)

(见方程 16.2)。假设反应速度很快，因此浓度也满足关系式 (见方程 4.64)。

$$
K' = \frac{c_{\mathrm{H^{+}}}^{*}c_{\mathrm{SO_{4}^{2-}}}^{*}}{c_{\mathrm{HSO_{4}^{-}}}^{*}} , \tag{19.36}
$$

其中 $K'$ 被视为与位置无关。星号表示：这些量对应于把溶液看作由水分子与氢离子、硫酸氢根离子、硫酸根离子和铜离子组成的体系。随后将物料平衡方程相加，得到三个不含反应速率的方程。然后利用这三个方程、方程 19.36 以及电中性关系，通过附录 C 所述的数值方法确定四种离子的浓度分布和电位分布。

令 $c_{A}^{\infty}$ 和 $c_{B}^{\infty}$ 为硫酸铜和硫酸的本体化学计量浓度，令 $I$ 为按完全解离约定计算的本体离子强度：

$$
I = 4c_{A}^{\infty} + 3c_{B}^{\infty}. \tag{19.37}
$$

两个重要参数将是反应物和支持电解质的相对量，表示为

$$
r = \frac{c_{B}^{\infty}}{c_{A}^{\infty} + c_{B}^{\infty}} , \tag{19.38}
$$

以及离子强度与解离常数之比 I/K'。

迁移对极限电流的影响见图 19.9 和图 19.10，分别对应旋转圆盘电极和生长中的汞滴。纵坐标 $I_{L}/I_{D}$ 是在排除黏度变化影响时，支持电解质充足的溶液的极限电流与极限扩散电流之比。横坐标是方程 19.38 中定义的比值 $r$，并以 I/K' 的值作为参数。两条实线分别表示硫酸氢根离子完全解离 (I/K' $= 0$) 和不发生解离 (I/K' $= \infty$) 两种极端情形。

![Figure 19.9: Effect of migration for a rotating-disk electrode. Source: Hsueh and Newman 1971.[2] Reproduced with permission of the American Chemical Society.](images/Figure_19_9.png)

![Figure 19.10: Effect of migration for a growing mercury drop or in a stagnant diffusion cell. Source: Hsueh and Newman 1971.[2] Reproduced with permission of the American Chemical Society.](images/Figure_19_10.png)

两种电化学体系中，电极表面与本体溶液之间硫酸的浓度差分别如图 19.11 和图 19.12 所示。可以注意到，当硫酸氢根离子未完全解离时，对于某些 $r$ 值，硫酸浓度甚至会在电极表面附近降低。定性地讲，硫酸氢根离子含有氢，由于带负电荷而被推离电极。对于完全不解离的情形，应认为 $r = 0.5$ 对应于硫酸氢铜的二元溶液。

对于停滞的 Nernst 扩散层可以得到解析解，图 19.13 和图 19.14 所示的结果则使图 19.9 至图 19.12 描绘的图景趋于完整。准电位把这里讨论的物理情形推广到包括停滞条件下的微电极和点蚀。

在实际应用中，可将解离常数 $K'$ 与本体溶液的真实离子强度 $I_{r}$ 关联起来：

$$
I_{r} = \frac{1}{2} \sum_{i}z_{i}^{2}c_{i}^{*\infty}, \tag{19.39}
$$

这一关联关系已由图 4.4 和方程 4.66 给出。

图 19.15 表明，在硫酸铜/硫酸体系中可能出现的浓度差范围很宽。图中除旋转圆盘、生长中的汞滴和停滞的 Nernst 扩散层外，还给出了第 19.6 节的自由对流结果。为便于比较，图中也绘出了 Wilke 等[16] 以及 Fenech 和 Tobias[17] 计算的值。对于图 19.15 所绘的量，可由 Brenner 的某一实验结果[18] 推得 0.71 这个值。Hsueh 和 Newman[2] 得到四个介于 0.50 至 0.57 之间的值，以及一个 0.75 的值。

![Figure 19.11: Surface concentration change for a rotating-disk electrode. Source: Hsueh and Newman 1971.[2] Reproduced with permission of the American Chemical Society.](images/Figure_19_11.png)

## 19.5 支持电解质的佯谬

支持电解质的使用提出了许多问题，例如:

1. 哪一种物种承载电流？

2. 如果反应物在扩散层中承载电流，支持电解质又如何产生影响？

3. 如果支持电解质在扩散层中静止不动，那么它在溶液本体中是否也静止不动？再者，究竟是哪一种物种在承载电流？

我们将在这一部分努力回答这些问题。

从基本输运关系也许能更清楚地看出问题的本质。若不存在浓度梯度，则适用方程 18.1：

$$
\mathbf{i} = -\kappa\nabla\Phi, \tag{19.40}
$$

![Figure 19.12: Surface concentration change for a growing mercury drop or in a stagnant diffusion cell. Source: Hsueh and Newman 1971.[2] Reproduced with permission of the American Chemical Society.](images/Figure_19_12.png)

其中

$$
\kappa = F^{2}\sum_{i}z_{i}^{2}u_{i}c_{i}. \tag{19.41}
$$

这就是用交流电、以电导池测得的电导率，也是定义迁移数 (方程 11.9) 以及判断各物种如何贡献电流的常用依据。这些概念有时会与对支持电解质效应作更细致分析所得到的结果相冲突。

考虑一个装有两个电极、两极之间盛有溶液的电解池。每个电极附近都存在一个停滞的扩散层，其中传质效应显著，而本体溶液则充分混合。

在电极上，除反应物外所有物种的通量均为零。在停滞的扩散层中，这意味着加入的离子和反离子都静止不动，它们通过调整浓度分布使电迁移与扩散的作用力相互抵消。那么，当支持电解质不承载电流时，它又怎能降低电场强度呢？在这方面，加入支持电解质的效果与加入更多反应电解质本质上并无不同。这种过量电解质同样不会移动。习题 19.7 或许有助于进一步理解：即使存在浓度梯度，加入支持电解质为何仍能降低电位梯度——只不过此时必须把电导率 $\kappa$ 换成 $\kappa'$，否则方程 19.40 和 19.41 并不适用：

![Figure 19.13: Effect of migration in a Nernst diffusion layer. Source: Hsueh and Newman 1971.[2] Reproduced with permission of the American Chemical Society.](images/Figure_19_13.png)

$$
\kappa' = -F^{2}\frac{\sum_{i}z_{i}^{2}u_{i}c_{i}/D_{i}}{\sum_{i}z_{i}s_{i}/nD_{i}}
$$

我们之所以可能使用支持电解质而不加入更多反应电解质，有几个原因。没有支持电解质时，溶液的电导率可能受反应电解质溶解度的限制。电导率较高时，电流分布往往更均匀 (见第 18.3 节)，欧姆电位降也更小。我们可能希望减少工作物质的用量，并采用较便宜的材料，以便在其变脏时弃去。我们可能还需要调节 pH (另见第 1.6 节)。

![Figure 19.14: Surface concentration change in a Nernst diffusion layer. Source: Hsueh and Newman 1971.[2] Reproduced with permission of the American Chemical Society.](images/Figure_19_14.png)

现在假设停滞扩散层以外的区域被充分搅拌，因而没有浓度梯度。(考虑第 1 章讨论的旋转圆柱体系可能有所帮助。图 1.7 和图 1.10 给出了浓度分布。) 在该区域，方程 19.40 应当适用，于是支持电解质显然在移动并承载电流。怎么会出现通量在扩散层边缘突然变为零的情况呢？实际上，支持电解质的净通量在整个溶液中都必须为零。搅拌的速度场不可能是一维的。本体溶液中存在足够大的浓度梯度，使对流抵消支持电解质的迁移通量，并增强反应物的迁移通量；这正是搅拌的目的所在。(可与第 15.7 节关于湍流输运机制和涡流扩散率的描述相对照。) 搅拌越强烈，梯度越小；但由于溶液呈电中性，流体运动本身并不承载电流。然而，本体中的电位降仍由方程 19.40 给出，并且可以通过加入支持电解质而显著减小。

![Figure 19.15: Concentration differences of sulfuric acid possible in the copper sulfate, sulfuric acid system with complete and with no dissociation of bisulfate ions and for several hydrodynamic situations.](images/Figure_19_15.png)

因此，关于每种离子物种承载多少电流的说法取决于所选的参考系。有些人的答案以净通量为依据；另一些人倾向于忽略对流通量，认为它对电流没有贡献；还有人仅根据迁移通量和迁移数给出答案。

最后，人们可能会困惑：加入支持电解质虽然降低了欧姆电位降，却仍可使极限电流减小为原来的 1/2。原因在于，在极限电流下本体溶液中的电位降并不起作用。支持电解质降低了扩散层中的电场，使迁移对反应物的通量不再有贡献，从而降低了极限电流密度。在这一点上，可以将图 1.13 与图 1.12 作对比。无支持电解质时要通过 $5\,\text{A}$ 约需 $0.6\,\text{V}$，而有支持电解质时仅需约 $0.26\,\text{V}$。在较高电位下，有支持电解质时扩散层中的传质会成为更严重的限制。

## 19.6 自由对流的极限电流

向溶液中加入支持电解质，并不能使自由对流问题直接与二元流体中的传热和非电解质传质问题相类比；因为虽然它确实削弱了离子迁移的作用，但支持电解质的浓度变化对密度变化的影响程度与反应物大致相同，从而影响速度分布。由于传质速率取决于速度分布，极限电流密度也会受到影响。

实际关心的量是向壁面的传质和壁面处的剪应力。对于从溶液到垂直电极的层流自由对流，若表面与本体溶液之间的密度差 $\Delta\rho$ 恒定，则结果可表示为无量纲形式

$$
Nu_{avg} = \frac{s_{R}i_{avg}L}{n F D_{R}c_{R\infty}} = C(ScGr)^{1/4} \tag{19.42}
$$

和

$$
\frac{\tau_{0}}{Lg\Delta\rho} = B(ScGr)^{-1/4}, \tag{19.43}
$$

其中 $\tau_{0}$ 是沿长度 $L$ 平均的壁面剪应力，$g$ 是重力加速度的大小，Sc $= v/D_{R}$ 是施密特数，Gr 是格拉晓夫数

$$
Gr = \frac{g L^{3}\Delta\rho}{\rho_{\infty}\nu^{2}} , \tag{19.44}
$$

而 $\Delta\rho = |\rho_{\infty} - \rho_{0}|$ 是本体溶液与电极表面之间密度差的大小。C 和 $B$ 是取决于施密特数和本体溶液组成的无量纲系数。表 17.2 给出了二元流体的 C 值。对于密度差 $\Delta\rho$ 恒定的垂直表面，局部传质速率与 $x^{1/4}$ 成反比，局部剪应力与 $x^{1/4}$ 成正比，其中 $x$ 是自边界层起点沿表面量起的竖直距离。

我们[19] 在施密特数趋于无穷的极限下处理该问题，并将结果表示为 $C/C_{b}$ 和 $B/B_{b}$ 的形式，其中 $C_{b}$ 和 $B_{b}$ 是适用于二元流体的值，分别为 $C_{b} = 0.670327$ 和 $B_{b} = 0.932835$。

首先处理硫酸铜/硫酸体系。鉴于硫酸氢根离子的解离常数很小，计算中既考虑了硫酸氢根离子完全不解离的情形，也考虑了其完全解离为硫酸根离子和氢离子的情形 (另见第 19.4 节)。图 19.16 给出了硫酸氢根离子完全解离时的 $B/B_{b}$，以及无解离和完全解离两种情形下比值 $C/C_{b}$ 的结果。虚线表示旋转圆盘相应的 $I_{L}/I_{D}$ 值。

对于二元电解质溶液中的金属沉积，可以证明：

$$
C = \frac{(D/D_{R})^{3/4}}{1 - t_{R}} C_{b}(Sc_{e}) \tag{19.45}
$$

以及

$$
B = ( \frac{D}{D_{R}} )^{1/4}B_{b}(Sc_{e}) \tag{19.46}
$$

(见方程 17.99 和习题 17.7)，其中 $Sc_{e} = v/D$ 基于盐的扩散系数 $D$，$t_{R}$ 是反应阳离子的迁移数 (见方程 11.22 和 11.28)。

当 $r$ 趋近于 1 时，如果格拉晓夫数中 $\Delta\rho$ 的出现已足以关联支持电解质的效应，人们会预计 $C/C_{b}$ 和 $B/B_{b}$ 也趋近于 1。相反的行为恰恰强调：这些比值不仅反映离子迁移的影响，还反映密度分布与二元流体不相似这一事实。

![Figure 19.16: Coefficients for shear stress (complete dissociation only) and mass transfer in the CuSO4-H2SO4 system. Dashed curves show for comparison values of IL/ID for the rotating disk. Source: [14]. Reproduced with permission of the American Chemical Society.](images/Figure_19_16.png)

具体而言，由于氢离子的扩散系数较大，$H_{2}SO_{4}$ 的扩散层厚度大于 $CuSO_{4}$。因此，扩散层外侧的密度差为正，电极附近则为负。所以，$\Delta\rho$ 的数值本身并不能提供关于密度分布的充分信息。事实上，加入 $H_{2}SO_{4}$ 后，速度分布在扩散层内出现最大值，图 19.17 示出了硫酸过量时的这种情形。由于这些现象在某些氧化还原体系中表现得更为剧烈，我们将推迟对其作进一步讨论。图 19.17 中，横坐标是相似变量。

$$
\eta = y( \frac{3g\Delta\rho}{4\nu D_{R}\rho_{\infty}x} )^{1/4}, \tag{19.47}
$$

速度分布与 $d F/d\eta$ 的关系为

$$
\frac{d F}{d\eta} = ( \frac{3\nu\rho_{\infty}}{4g\Delta\rho D_{R}x} )^{1/2}v_{x}. \tag{19.48}
$$

氧化还原反应

$$
Fe(CN)_{6}^{3-} + e^{-} \rightleftharpoons Fe(CN)_{6}^{4-} \tag{19.49}
$$

该反应在传质研究中很常用，虽不常见，但也已用于自由对流研究。该体系的增密程度远弱于硫酸铜溶液，因为产物离子的过量在很大程度上补偿了反应物的亏损。

![Figure 19.17: Velocity profiles for binary salt solution (CuSO4) and for CuSO4 with excess H2SO4 (r = 0.99998) completely dissociated and undissociated. Source: Hauser and Newman 1989.[14] Reproduced with permission of the American Chemical Society.](images/Figure_19_17.png)

![Figure 19.18: Coefficient for mass-transfer rate in the supported ferricyanide-ferrocyanide systems, for equal bulk concentrations of K3Fe(CN)6 and K4Fe(CN)6. Source: Hauser and Newman 1989.[14] Reproduced with permission of the American Chemical Society.](images/Figure_19_18.png)

比值 $C/C_{b}$ 如图 19.18 所示，它是下列变量的函数：

$$
r = \frac{c_{OH^{-}}^{\infty}}{c_{K^{+}}^{\infty} + c_{Na^{+}}^{\infty}} . \tag{19.50}
$$

溶液中亚铁氰化钾和铁氰化钾的本体浓度相等，并加入氢氧化钠或氢氧化钾作为支持电解质。作为比较，图 19.18 中还绘出了以 KOH 为支持电解质时旋转圆盘的 $I_{L}/I_{D}$ 值。

图 19.18 表明，$C/C_{b}$ 的值与旋转圆盘的 $I_{L}/I_{D}$ 值存在显著偏离。相比之下，图 19.19 所示的浓度比基本上与流体力学状况无关，几乎与旋转圆盘的结果一致 (图中未给出)。图 19.18 反映出含支持电解质溶液的密度分布与二元溶液相比差异显著。图 19.20 的速度分布显示了这一显著后果：分布中出现一个最大值，随着 KOH 的加入，该最大值更加显著，而速度的大小则减小。$r = 0.95$ 时的速度分布得到一个收敛但在物理上不合理的解，因为远离电极处的速度方向发生了反转。在阴极情形下，当 $r$ 大于 0.85 (KOH 支持电解质) 或大于 0.75 (NaOH 支持电解质) 时，未能得到合理的解。

![Figure 19.19: Surface concentrations in the supported ferricyanide-ferrocyanide systems, for equal bulk con- centrations of K3Fe(CN)6 and K4Fe(CN)6. Source: Hauser and Newman 1989.[14] Reproduced with permission of the American Chemical Society.](images/Figure_19_19.png)

这种情况与含支持电解质的 $CuSO_{4}$ 体系只有程度上的差别。图 19.21 比较了两种情形下的归一化密度分布。铁氰化物/亚铁氰化物体系的增密程度弱于 $CuSO_{4}$，因此加入支持电解质对密度分布的影响可以相对大得多，如图 19.21 所示。

![Figure 19.20: Velocity profiles for various values of r for cathodic reduction of ferricyanide ions with KOH supporting electrolyte. Source: Hauser and Newman 1989.[14] Reproduced with permission of the American Chemical Society.](images/Figure_19_20.png)

![Figure 19.21: Normalized density profiles for binary salt solution (CuSO4), for CuSO4 with excess H2SO4 (r = 0.99998), and for equimolar ferricyanide-ferrocyanide with excess KOH (cathodic reaction, cOH-/cK+ = 0.95). Source: Hauser and Newman 1989.[14] Reproduced with permission of the American Chemical Society.](images/Figure_19_21.png)

这里报道的许多现象都可归因于所用支持电解质的扩散系数较大。对于溶质扩散系数大致相同的体系，可以通过对其他流体力学情形的计算来估算 $I_{L}/I_{D}$ 的值，然后假定它就等于自由对流下的 $C/C_{b}$ 值，误差很小。

本分析适用于大施密特数。在这一极限下，利用 Acrivos 变换 (见第 17.10 节) 可将上述结果应用于其他几何形状。这意味着用 C 替换方程 17.91 中的系数 0.6705，或用 3C/4 替换方程 17.90 和 17.92 中的系数 0.5029。

## 习题

19.1 利用第 17.13 节的结果证明，对于二元盐溶液中阳离子的放电，迁移的修正系数在圆盘电极上为 $\frac{I_{L}}{I_{D}} = \frac{(D/D_{R})^{2/3}}{1 - t_{R}}$，在生长中的汞滴上为 $\frac{I_{L}}{I_{D}} = \frac{(D/D_{R})^{1/2}}{1 - t_{R}}$。并证明对于停滞的 Nernst 扩散层，相应的表达式为

$\frac{I_{L}}{I_{D}} = \frac{D/D_{R}}{1 - t_{R}}$。

19.2 验证方程 19.33 和 19.34。

19.3 证明，对于停滞的 Nernst 扩散层，方程 19.33 和 19.34 应替换为

$$
\begin{aligned}
\frac{c_{4}^{0} - c_{4}^{\infty}}{c_{R}^{\infty}} &= -\frac{s_{4}}{s_{R}}\frac{D_{R}}{D_{4}}, \\
\frac{c_{1}^{0} - c_{1}^{\infty}}{c_{R}^{\infty}} &= -\frac{z_{R}}{z_{2} - z_{1}} - \frac{z_{4}}{z_{2} - z_{1}}\frac{s_{4}}{s_{R}}\frac{D_{R}}{D_{4}}.
\end{aligned}
$$

19.4 第 19.3 节的后半部分讨论了极限电流下支持电解质大量过量时的浓度分布。试用这些结果重新考察习题 11.4 中提出的问题。

19.5 需要求出湍流中氢离子放电的 $I_{L}/I_{D}$ 的数值。

为此，我们采用旋转圆柱体系，其中极限电流出现在内侧的旋转圆柱上。假设两个电极上均不生成气泡。

(a) 说明在阴极发生的电化学反应。

(b) 对于含大量过量氯化钾作支持电解质的极稀盐酸水溶液，给出旋转电极上总极限电流的公式。

(c) 对于同样的极稀盐酸水溶液，但在不含氯化钾的情况下 (即对于二元电解质)，求出旋转电极上总极限电流的表达式。

(d) 求出该特定湍流体系的 $I_{L}/I_{D}$ 的表达式和数值。使用表 11.1 中的输运性质。

19.6 习题 2.18 处理了一个用于产生氯酸盐离子的电池。试绘出各离子组成随距阳极 (氯酸盐在此生成) 距离变化的分布图。尝试满足电中性条件，并说明如何使扩散与电迁移的贡献与各离子物种的净通量密度相协调。

19.7 由于扩散电位，溶液中的电场有时会在电极附近发生反向，即在 $y = 0$ 处 $\partial\Phi/\partial y$ 对阳极为正、对阴极为负。此处， $\Phi$ 为静电位， $y$ 是自电极表面向溶液内部量起的位置。假设已达稳态。

(a) 证明在扩散层之外、$\nabla c_{i} = 0$ 的溶液中，这种电场反向绝不可能出现。

(b) 对于单个电极反应

$$
\sum s_{i}M_{i}^{z_{i}} \rightarrow ne^{-}
$$

写出法拉第定律，将电极处的通量密度 $N_{iy}$ 用电流密度的法向分量 $i_{n}$ 表示。

(c) 在第 (b) 问的基础上，将物种 $i$ 浓度梯度的法向分量用电流密度和电位梯度表示。

(d) 将浓度梯度乘以电荷数后对 $i$ 求和，从而在不涉及浓度梯度的表达式中，将电位梯度的法向分量与电极上的电流密度联系起来。

(e) 用反应 Cu $+ 2Cl^{-} \rightarrow CuCl_{2}^{-} + e^{-}$ 检验该表达式。

使用 Nernst–Einstein 关系，并取电极附近的组成为 $c_{KCl} = 1\,\text{M}$、 $c_{KCuCl_{2}} = 0.001\,\text{M}$，并将 $CuCl_{2}^{-}$ 的扩散系数取为 $0.54 \times 10^{-5} cm^{2}/s$。

## 符号说明

- a 0.51023

- $B$ 自由对流中剪切应力的系数

- $B_{b}$ 0.932835

- $c_{i}$ 组分 $i$ 的浓度， $mol/cm^{3}$

- C 自由对流中传质的系数

- $C_{b}$ 0.670327

- $D$ 二元电解质的扩散系数， $cm^{2}/s$

- $D_{e}$ 支持电解质的扩散系数， $cm^{2}/s$

- $D_{i}$ 组分 $i$ 的扩散系数， $cm^{2}/s$

- $F$ 法拉第常数，96,487 C/mol

- $F$ 自由对流的无量纲流函数

- $g$ 重力加速度的大小， $cm/s^{2}$

- Gr 格拉晓夫数

- $i$ 电流密度， $A/cm^{2}$

- $I$ 离子强度， $\text{mol/L}$

- $I_{D}$ 极限扩散电流

- $I_{L}$ 极限电流

- $I_{r}$ 真离子强度， $\text{mol/L}$

- $K'$ 解离常数， $\text{mol/L}$

- $L$ 垂直电极高度， $\text{cm}$

- $n$ 电极反应中转移的电子数

- Nu Nusselt 数

- $r$ 支持电解质与总电解质的比值

- $R$ 通用气体常数， $8.3143\,\text{J/mol}\cdot\text{K}$

- $s_{i}$ 电极反应中组分 $i$ 的化学计量系数

- Sc 施密特数

- $t$ 时间， $s$

- $t_{i}$ 组分 $i$ 的迁移数

- $T$ 绝对温度， $K$

- $u_{i}$ 组分 $i$ 的迁移率， $cm^{2}\cdot mol/J\cdot s$

- $v_{x}$ 平行于电极的速度分量， $\text{cm/s}$

- $v_{y}$ 垂直于电极的速度分量， $\text{cm/s}$

- $x$ 从边界层起始处沿电极量起的距离， $\text{cm}$

- $y$ 距电极的法向距离， $\text{cm}$

- $z_{i}$ 组分 $i$ 的电荷数

- $\Gamma(4/3)$ 0.89298，即 $4/3$ 的伽马函数

- $\delta$ Nernst 停滞扩散层的厚度， $\text{cm}$

- $\eta$ 自由对流的相似变量

- $\kappa$ 电导率， $\text{S/cm}$

- $\nu$ 运动黏度， $cm^{2}/s$

- $\xi$ 距电极的无量纲距离

- $\rho$ 密度， $g/cm^{3}$

- $\Delta\rho |\rho_{\infty} - \rho_{0}|$

- $\tau_{0}$ 电极上的平均剪切应力， $N/cm^{2}$

- $\phi F\Phi/R T$

- $\Phi$ 电位， $V$

- $\Omega$ 旋转速度， $\text{rad/s}$

- 下标和上标

- avg 平均值

- $R$ 限制性反应物

- 0 电极表面处

- 0 支持离子的零阶浓度

- $\infty$ 本体溶液中

- * 见方程 19.36

## 参考文献

1. Arnold Eucken, “Über den stationären Zustand zwischen polarisierten Wasserstoffelektroden,” Zeitschrift für physikalische Chemie, 59 (1907), 72-117.

2. Limin Hsueh and John Newman, “The Role of Bisulfate Ions in Ionic Migration Effects,” Industrial and Engineering Chemistry Fundamentals, 10 (1971), 615-620.

3. $I$. Šlendyk, “Polarographic Studies with the Dropping Mercury Kathode. Part XXI. Limiting Currents of Electrodeposition of Metals and of Hydrogen,” Collection of Czechoslovak Chemical Communications, 3 (1931), 385-395.

4. $D$ Ilkovicˇ, “Polarographic Studies with the Dropping Mercury Kathode. Part XLIV. The Dependence of Limiting Currents on the Diffusion Constant, on the Rate of Dropping and on the Size of Drops,” Collection of Czechoslovak Chemical Communications, 6 (1934), 498-513.

5. Shinzo Okada, Shiro Yoshizawa, Fumio Hine, and Kameo Asada, “Effect of Migration on Polarographic Limiting Current,” Journal of the Electrochemical Society of Japan, (Overseas Edition) 27 (1959), E51-E52.

6. Stanley $L$. Gordon, John $S$. Newman, and Charles W. Tobias, “The Role of Ionic Migration in Electrolytic Mass Transport; Diffusivities of $[Fe(CN)_{6}]^{3-}$ and $[Fe(CN)_{6}]^{4-}$ in KOH and NaOH Solutions,” Berichte der Bunsengesellschaft für physikalische Chemie, 70 (1966), 414-420.

7. John Newman, “Effect of Ionic Migration on Limiting Currents,” Industrial and Engineering Chemistry Fundamentals, 5 (1966), 525-529.

8. John Newman, “The Effect of Migration in Laminar Diffusion Layers,” International Journal of Heat and Mass Transfer, 10 (1967), 983-997.

9. John Newman and Limin Hsueh, “Currents Limited by Gas Solubility,” Industrial and Engineering Chemistry Fundamentals, 9 (1970), 677-679.

10. Daniel $R$. Baker, Mark W. Verbrugge, and John Newman, “A transformation for the treatment of diffusion and migration. Application to stationary disk and hemisphere electrodes,” Journal of Electroanalytical Chemistry, 314 (1991), 23-44.

11. Bava Pillay and John Newman, “Modeling Diffusion and Migration in Dilute Electrochemical Systems Using the Quasi-Potential Transformation,” Journal of the Electrochemical Society, 140 (1993), 414-420.

12. Mark W. Verbrugge, Daniel $R$. Baker, and John Newman, “Dependent-Variable Transformation for the Treatment of Diffusion, Migration, and Homogeneous Reactions. Application to a Corroding Pit,” Journal of the Electrochemical Society, 140 (1993), 2530-2537.

13. Mark W. Verbrugge, Daniel $R$. Baker, and John Newman, “Reaction Distribution in a Corroding Pit,” Electrochimica Acta, 38 (1993), 1649-1659.

14. Alan $K$. Hauser and John Newman, “Potential and Concentration Variations of a Reacting, Supporting Electrolyte,” Journal of the Electrochemical Society, 136 (1989), 3319-3325.

15. Edward $F$. Kern and $M$. Y. Chang, “Conductivity of Copper Refining Electrolytes,” Transactions of the American Electrochemical Society, 41 (1922), 181-196.

16. C. $R$. Wilke, $M$. Eisenberg, and C. W. Tobias, “Correlation of Limiting Currents under Free Convection Conditions,” Journal of the Electrochemical Society, 100 (1953), 513-523.

17. $E$. J. Fenech and C. W. Tobias, “Mass Transfer by Free Convection at Horizontal Electrodes,” Electrochimica Acta, 2 (1960), 311-325.

18. A. Brenner, “A Method for Studying Cathode Films by Freezing,” Proceedings of the American Electroplaters’ Society, (1940), 95-98.

19. Jan Robert Selman and John Newman, “Free-Convection Mass Transfer with a Supporting Electrolyte,” Journal of the Electrochemical Society, 118 (1971), 1070-1078.
