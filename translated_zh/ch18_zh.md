# 第 18 章：电位理论的应用

电化学系统控制关系的建立会产生复杂的耦合非线性问题；除非施加严格的限制与近似并牺牲一般性，否则这类问题通常无法求得解析解。上一章讨论了可以忽略电迁移的情形，此时可采用与传热及非离子传质类似的解和方法。另一条经典途径是考虑浓度梯度可以忽略、电位由拉普拉斯方程支配时的电流与电位分布，其动机可能是在电沉积中获得均匀的金属分布。本章给出拉普拉斯方程的解。

介于第 17 章与第 18 章这两个极端之间的中间情形也可以建立。第 19 章在第 17 章的基础上进一步说明：当溶液介于二元电解质与充分支持的溶液之间时，极限电流如何改变。第 21 章则说明如何处理既不能保证不存在电迁移（如第 17 章）、也不能保证不存在浓度梯度（如本章）的情形。

本章讨论拉普拉斯方程的解，首先处理忽略表面过电位 $\eta_{s}$ 的近似。由此得到所谓的一次分布（电流或电位），此时紧邻电极的溶液电位沿电极表面处处相同。于是人们开始关注电极上的电流分布以及电化学电池的电阻。

一次电流分布是对实际电流分布非均匀程度最高的近似。人们希望通过考虑电极极化的影响来放松这一近似。这要求采用显式的电极动力学形式，从而在如何求解问题以及如何处理大量物理参数两方面都增加复杂性。不过，由于几何构型和拉普拉斯方程的使用均未改变，该问题仍可视为简单。某些求解方法依然有效，或可推广以处理边界条件的改变。还应认识到，由于溶液组成均匀，电位的概念仍然定义明确。

本章最后值得提及的一种情形是均匀电流密度。这种情形使我们关注沿电极表面可能出现的最大电位变化，并可由此扩展为一条重要的电化学工程原理。尽管一次分布关注的是非均匀的电流密度和电池电阻，但相对电流密度分布与系统的尺度（大小）以及溶液的电导率无关。而在均匀电流密度下，电极表面上的最大电位变化与系统的尺寸 $L$ 成正比，与溶液的电导率 $\kappa$ 成反比。

## 18.1 电位理论问题的简化

当溶液中的浓度梯度可以忽略时，将方程 16.1 代入方程 16.4 可得

$$
\mathbf{i} = -\kappa\nabla\Phi, \tag{18.1}
$$

其中

$$
\kappa = F^{2}\sum_{i}z_{i}^{2}u_{i}c_{i} \tag{18.2}
$$

是溶液的电导率；由电中性关系 16.3，对流输运各项之和为零。方程 16.2 乘以 $z_{i}$ 并对 $i$ 求和，可得

$$
\nabla^{2}\Phi = 0, \tag{18.3}
$$

也就是说，电位满足拉普拉斯方程。

边界条件由方程 18.1 确定。在绝缘体上

$$
\frac{\partial\Phi}{\partial y} = 0, \tag{18.4}
$$

其中 $y$ 是距表面的法向距离。在电极上，方程 18.1 通过方程 16.9 或 16.10 将该电位导数与表面过电位联系起来。若溶液中的电位 $\Phi$ 是用与工作 $electrode,^{*}$ 同类型的参比电极测得的，则表面过电位由下式给出

$$
\eta_{s} = V - \Phi \quad\quad\text{at}\quad y = 0, \tag{18.5}
$$

其中 $V$ 是金属电极的电位。由此产生的边界条件是电位与电位导数之间的非线性关系，这在电位理论的其他应用中并不常见。

按上述方式表述，电位分布问题类似于固体中的稳态温度分布问题：电位相当于温度，电流密度相当于热流密度，电导率相当于热导率。因此，熟悉 Carslaw 和 Jaeger[1] 等有关热传导的专著是有益的。具备静电学[2] 和无粘性流体流动[3] 方面的知识也有帮助，因为它们同样涉及拉普拉斯方程的求解。

Rousselot[4] 对电位分布问题作了有趣的讨论。Kronsbein[5] 对文献作了历史性回顾，Fleck[6] 综述了此类问题的现有解析解。近期的综述包括 West 和 Newman 的综述[7]。

![Figure 18.1: Two plane electrodes opposite each other in the walls of an insulating flow channel, showing equipotential surfaces (- - -) and current lines (-).](images/Figure_18_1.png)

## 18.2 一次电流分布

一次电流分布与电位分布定义为一并忽略表面过电位的理想情形，此时紧邻电极的溶液被视为一个等势面。即便几何构型相对简单，拉普拉斯方程也并非容易求解。

Moulton[8] 给出了两个电极任意置于矩形边界上时一次电流分布的经典解。这是求解拉普拉斯方程的一种方法——共形映射[9]——的示例，此例中使用了 Schwarz-Christoffel 变换。

考虑这种几何的一种特殊情形：两个平面电极相对置于流动通道的壁上（见图 17.8）。图 18.1 示意了 $L =$ 2h 时的电位分布。图中电流线用实线表示，等势面用虚线表示，这两组曲线在溶液中处处相互垂直。等势线在电极边缘附近密集；在该点，一次电流密度为无穷大。

图 18.2 示出 $L =$ 2h 时电极上的一次电流分布，其表达式为

$$
\frac{i_{n}}{i_{avg}} = \frac{\epsilon \cosh \epsilon/K(\tanh ^{2}\epsilon)}{\sqrt{\sinh ^{2}\epsilon - \sinh ^{2}(2x\epsilon/L})} , \tag{18.6}
$$

其中 $\epsilon = \pi$ L/2h，$x$ 自电极中心量起，K(m) 是第一类完全椭圆积分，其数值表见参考文献 [10]。由这个电流密度表达式的复杂程度，或许可以体会到求取电位分布的困难。作为对比，图 18.2 还给出了层流下的传质极限电流分布（见第 17.4 节）。

图 18.2 所示的一次电流分布与流速无关，因为对流足够强，足以消除浓度变化，因而分布是对称的。在电极两端电流密度为无穷大，因为电流可以经电极两端以外的溶液流过（见图 18.1）。这是一次电流分布的一般特征。在电极与绝缘体相接处，除非二者成直角，电流密度不是无穷大就是零（见图 18.3 和习题 18.5）。当电极与绝缘体位于同一平面内时，在足够靠近边缘的位置，一次电流密度与距边缘距离的平方根成反比；方程 18.6 给出的电流密度即体现了这一行为。一般而言，一次电流分布表明，电极上较难接近的部位所接受的电流密度较低。

一次电流分布仅由几何因素决定。因此，只有电池的几何比值出现在参数 $\epsilon$ 中，溶液的电导率则不出现在其中。该电池的电阻为

![Figure 18.2: Current distribution on planar electrodes. Here x is measured from the edge of the electrode, not the center.](images/Figure_18_2.png)

![Figure 18.3: Behavior of the primary current distribution near the edge of an electrode.](images/Figure_18_3.png)

$$
R = \frac{1}{\kappa W} \frac{K(1/\cosh ^{2}\epsilon)}{K(\tanh ^{2}\epsilon)} , \tag{18.7}
$$

其中 W 是垂直于通道长度的电极宽度。

Kasper[11] 给出了点电极与平面电极、平行于平面电极和平面绝缘体的线电极，以及各种构型的圆柱电极的一次电流分布。这些体系说明了镜像法的应用。Hine 等人[12] 描述了两个无限长、有限宽的平面电极的一次电流分布，这两个电极被限制在两块无限大绝缘平面之间，这两块平面垂直于电极但不与电极接触。Wagner[13] 给出了平面电极中二维狭缝的一次电流分布。这些是 Schwarz-Christoffel 变换的进一步例子。Kojima[14] 汇集了各种构型下两电极间电阻的多种表达式。一次电流分布类似于边界温度固定时的传热阻力计算[15]，也类似于介质电容的计算。

对于半径为 $r_{0}$、嵌入无限大绝缘平面中且对电极位于无穷远处的圆盘电极，一次电流分布由下式给出[16]

$$
\frac{i_{n}}{i_{avg}} = \frac{0.5}{\sqrt{1 - r^{2}/r}_{02}} , \tag{18.8}
$$

溶液中的等势线与电流线如图 18.4 所示。同样，等势线在电极边缘附近密集；在该点电流密度为无穷大，且在靠近该点处与距边缘距离的平方根成反比。电流分布只与几何因素有关，而对无穷远处半球形对电极的电阻为

$$
R = \frac{1}{4\kappa r_{0}}. \tag{18.9}
$$

这是应用分离变量法得到傅里叶级数与积分的一个简单例子[17,18]。

![Figure 18.4: Current (- - -) and potential (-) lines for a disk electrode. Source: John Newman 1966.[16] Reproduced with permission of The Electrochemical Society, Inc.](images/Figure_18_4.png)

对于嵌入绝缘平面中的两个电极，平方根反比定律在电极边缘附近适用。然而，当隔板宽度趋近于零时，系数变得无穷大，以致两个电极之间没有间隔时，流经其间的总电流为无穷大。因此，当两个不同电位的电极相互接触时，一次分布的解没有物理意义。

## 18.3 二次电流分布

考虑缓慢的电极动力学后，电极附近的电解液不再是一个等势面，计算结果即为所谓的二次电流分布。电极极化的总体效应是使二次电流分布比一次分布更接近均匀，并把电极边缘处的无穷大电流密度限制为有限值。这可以看作是电极界面上附加了一个电阻的结果。此时数学问题归结为求解拉普拉斯方程，但需满足一个更复杂、甚至可能非线性的边界条件。

文献中采用过多种电极极化表达式，这既反映了电极动力学的多样性，也反映了近似方法的多样性。实践中，电极动力学方程常被替换为表面过电位与电极处电位导数之间的线性关系或对数（Tafel）关系。无论如何，除几何比值外，确定电流分布还需要额外的参数。线性近似与对数近似的优点是只引入一个新参数，因此无需过分复杂化即可处理相当接近实际的情形。

对于足够小的表面过电位，方程 16.10 可以线性化为

$$
i_{n} = \eta_{s} \frac{d i_{n}}{d\eta_{s}} |_{\eta_{s}=0} = (\alpha_{a} + \alpha_{c}) \frac{i_{0}F}{R T} \eta_{s} = -\kappa \frac{\partial\Phi}{\partial y} \quad\quad\text{at}\quad y = 0. \tag{18.10}
$$

这为拉普拉斯方程提供了一个线性边界条件，并在文献中广受欢迎，因为由此得到的线性问题尚有希望求解。此外，如果电极上的电流密度范围足够窄——这正是电镀中所希望达到的——那么当然有理由在表面过电位的某个其他非零值附近对极化方程作线性化。最后，采用线性极化时，确定电流分布所需的参数较为节省，因而有理由针对某一特定几何构型计算出一族表征电流分布的曲线。

二次电流分布 $i_{n}/i_{avg}$ 与一次分布取决于相同的几何比值；此外，对于线性极化，它还取决于参数 $(L/\kappa)d i_{n}/d\eta_{s}$，其中 $L$ 是系统的特征长度。Hoar 和 Agar[19] 已指出该参数可用于表征电解液电阻、极化以及电池尺寸对电流分布的影响。当两个电极都发生极化时，就存在两个这样的参数，它们分别涉及阳极和阴极上极化曲线的斜率。

对于圆盘电极，线性极化的附加参数为 [20]

$$
J = (\alpha_{a} + \alpha_{c}) \frac{i_{0}F r_{0}}{R T\kappa} . \tag{18.11}
$$

圆盘电极上线性极化的二次电流分布如图 18.5 所示，其中 $N = \infty$ 意味着旋转速度如此之高，以至于可以忽略浓度变化。

![Figure 18.5: Secondary current distribution for linear polarization at a disk electrode. Source: John Newman 1966.[20] Reproduced with permission of The Electrochemical Society, Inc.](images/Figure_18_5.png)

当 J $\rightarrow \infty$ 时，得到一次电流分布，此时界面上的欧姆电阻超过动力学电阻。对于任何有限的 J 值，分布都更接近均匀，且在圆盘边缘处为有限值。当 J $\rightarrow 0$ 时分布是均匀的，但此时平均电流必须很小，线性规律才仍然适用。除此之外，电流分布 $i_{n}/i_{avg}$ 与电流大小无关。

Tafel 极化定律即方程 16.10 中一个指数项可忽略的情形，它在文献中也广为采用。对于阴极反应，有

$$
\eta_{s} = - \frac{R T}{\alpha_{c}F} [\ln (-i_{n}) - \ln i_{0}]. \tag{18.12}
$$

Tafel 方程之所以广受欢迎，是因为它虽然是一个相当接近实际的极化定律，却只向问题中引入最少的附加参数。除依赖与一次电流分布相同的几何比值外，电流分布 $i_{n}/i_{avg}$ 现在还依赖于参数 $|i_{avg}|\alpha_{c}FL/R T\kappa$。此时电流分布依赖于电流的大小，但与交换电流密度 $i_{0}$ 的数值无关，因为 Tafel 极化只在电流密度明显高于交换电流密度时才适用。

图 18.6 给出了圆盘电极上 Tafel 极化的二次电流分布[20]。它与线性极化的二次电流分布相似，但参数 $|i_{avg}|\alpha_{c}F r_{0}/R T\kappa$ 现在起着参数 J 的作用（特征长度则取圆盘电极的 $r_{0}$）。特别地，当该参数趋于无穷大时，仍趋于一次电流分布。

![Figure 18.6: Secondary current distribution for Tafel polarization at a disk electrode. Source: John Newman 1966.[20] Reproduced with permission of The Electrochemical Society, Inc.](images/Figure_18_6.png)

极化参数总是与特征长度成正比，与电导率 $\kappa$ 成反比，并涉及极化的性质。因此可以概括出一条一般规律：对于大尺寸系统和小电导率，无论极化定律的形式如何，电流分布都将趋近于一次分布。

若不愿对完整的 Butler-Volmer 方程作线性近似或 Tafel 近似，则圆盘电极上的二次电流分布取决于参数 $\alpha_{a}/\alpha_{c}$、J（由方程 18.11 定义）和

$$
\delta = \frac{(\alpha_{a} + \alpha_{c})F r_{0}}{R T\kappa} i_{avg}. \tag{18.13}
$$

此时电流分布的一般作图变得繁琐。因此，我们选取圆盘中心处的电流密度与平均电流密度之比作为非均匀性的度量。该比值对均匀分布为 1，对极度非均匀的一次分布为 0.5。

为说明 J 与 $\delta$ 如何共同影响非均匀性[20]，我们在图 18.7 中对 $\alpha_{a} = \alpha_{c}$ 绘出了这一比值。对于大电流（$|\delta| \gg$ J），适用 Tafel 结果。随着电流减小，分布更接近均匀，但在低电流下趋近的是给定 J 值对应的线性结果，而不是完全均匀的电流密度。J 值越大，线性结果适用的电流密度也越大。

量 $\kappa/(L d i_{n}/d\eta_{s})$ 的重要性由 Hoar 和 Agar[19] 指出，后来被称为 Wagner 数 Wa，以纪念一位完善了它的应用并加深了对其理解的研究者[21]。

![Figure 18.7: Current density at the center of the disk when concentration polarization is absent. Source: John Newman 1966.[20] Reproduced with permission of The Electrochemical Society, Inc.](images/Figure_18_7.png)

历史上，其应用可能仅限于电极动力学作线性化的情形（见方程 18.10 下方的说明），但 J 和 $|i_{avg}|\alpha_{c}FL/R T\kappa$ 都可视为 Wagner 数的倒数。当 Wagner 数趋近于零时，电流分布趋于一次分布。

Kasper[11] 处理了线性极化对一些线-平面体系和圆柱电极的影响。Wagner 处理了带二维狭缝的平面电极的二次电流分布[13]、绝缘通道壁中平面电极的两种情形，以及具有三角形轮廓的非平面电极[21]。Wagner 就线性极化处理过的一种情形——嵌入绝缘平面中、对电极位于无穷远处的有限宽度平面电极——已由 Gnusin 等人[22] 按 Tafel 极化作了处理。Parrish 和 Newman[23,24] 讨论了这一情形以及流动通道壁中相对放置的两个平面电极的情形（见图 17.8）。

其中一些情形说明了如何把沿电极表面分布的电流源用作将问题化为积分方程的方法。所得积分方程可能是线性或非线性的，取决于所用的极化定律，往往需要数值求解。

圆盘电极的一次电流分布（再次示于图 18.8）可与第 17.2 节中由对流和扩散控制时得到的均匀分布相对照。从传质角度看，圆盘上非均匀的欧姆电位降破坏了均匀的可及性。电极极化则在由参数 $\delta$ 和 J 决定的程度上促使分布趋于均匀。电阻、扩散与对流因素如何相互作用，将在第 21 章讨论。均匀电流密度下圆盘附近的电位分布[20] 也示于图 18.8（另见 Nanis 和 Kesselman[25]）。该曲线经过归一化，便于与一次电流分布的 $\Phi_{0}4\kappa r_{0}/I = 1$ 值进行比较。显然，均匀电位与均匀电流密度这两个极端情形彼此不相容。

均匀电流密度代表了与圆盘相邻溶液中电位变化的极端情况。圆盘中心和边缘之间的最大电位差为

$$
\Delta\Phi_{0} = \frac{0.363r_{0}i_{avg}}{\kappa} . \tag{18.14}
$$

![Figure 18.8: Primary current distribution and potential distribution for a uniform current density on a disk electrode. Source: John Newman 1966.[20] Reproduced with permission of The Electrochemical Society, Inc.](images/Figure_18_8.png)

该公式对于极限电流曲线的形状[26]、可通过阳极或阴极保护而免于腐蚀的圆盘尺寸[27]、恒电位电解的条件[28]，以及电极动力学参数的确定[29]，都具有重要意义。在每种情形下，都存在一个容许的最大电位变化，它决定了给定电导率溶液中 $r_{0}$ 与 $i_{avg}$ 的允许取值（另见方程 22.56）。对金属表面实施阴极保护以防其腐蚀，是均匀电流分布概念的一项有用应用，因此将在第 18.5 节单独讨论。

## 18.4 有限差分数值解法

电流分布问题的解析解通常局限于简单的几何排列以及无极化或线性极化的情形。借助计算机计算某些积分和无穷级数，可便于使用某些解析解。有些方法，如 Wagner 的积分方程法，或带待定系数的无穷级数解，需要对电极上的电流分布或这些系数进行数值计算。当可以采用这类方法时，与用有限差分法数值求解拉普拉斯方程相比，工作量更小，结果也更精确。

例如，有限差分法和有限元法本是针对热传导问题发展起来的，后来被推广到电解池。商用有限元软件包的普及使这一技术便于分析复杂几何构型上的电流分布。

## 18.5 阴极保护原理

铁的腐蚀是通过电化学溶解发生的：

$$
\mathrm{Fe} \rightarrow \mathrm{Fe^{2+}} + 2\mathrm{e^{-}}. \tag{18.15}
$$

亚铁离子有沉淀为氢氧化亚铁的趋势：

$$
\mathrm{Fe^{2+}} + 2\mathrm{H_{2}O} \rightarrow \mathrm{Fe(OH)_{2}} + 2\mathrm{H^{+}}. \tag{18.16}
$$

因此，腐蚀表面附近的土壤或介质趋于变得更酸性；若氢氧根离子被消耗，土壤则变得碱性更弱：

$$
\mathrm{Fe^{2+}} + 2\mathrm{OH^{-}} \rightarrow \mathrm{Fe(OH)_{2}}. \tag{18.17}
$$

铁的溶解是阳极过程。在腐蚀中，电子并不流向外部电路，因此必须在另一种电化学过程中被消耗，而该过程常常就发生在同一金属表面上。常见的氧化剂是氧，可以写出

$$
\mathrm{O_{2}} + 4\mathrm{e^{-}} + 2\mathrm{H_{2}O} \rightarrow 4\mathrm{OH^{-}} \tag{18.18}
$$

或者

$$
\mathrm{O_{2}} + 4\mathrm{e^{-}} + 4\mathrm{H^{+}} \rightarrow 2\mathrm{H_{2}O}. \tag{18.19}
$$

在这个过程中，介质碱性增强或酸性减弱。因此，如果反应 18.15、18.16 和 18.19，或反应 18.15、18.17 和 18.18，同时发生在同一表面上，金属就会腐蚀，

$$
2\mathrm{Fe} + \mathrm{O_{2}} + 2\mathrm{H_{2}O} \rightarrow 2\mathrm{Fe(OH)_{2}}, \tag{18.20}
$$

既不出现酸或碱的失衡，也没有电流向外流动。

对于像铁这样活泼的金属，酸也可以充当氧化剂。阴极反应可以写成

$$
2\mathrm{H^{+}} + 2\mathrm{e^{-}} \rightarrow \mathrm{H_{2}}. \tag{18.21}
$$

整个腐蚀反应可以写成

$$
\mathrm{Fe} + 2\mathrm{H^{+}} \rightarrow \mathrm{Fe^{2+}} + \mathrm{H_{2}} \tag{18.22}
$$

或

$$
\mathrm{Fe} + 2\mathrm{H_{2}O} \rightarrow \mathrm{Fe(OH)_{2}} + \mathrm{H_{2}}. \tag{18.23}
$$

这些反应之间的关系可以用 Pourbaix 图（即电位-pH 图）来表示；见图 18.9。与图 2.2 相关的正文中也讨论了这类图。在这类图上，用虚线标出水的稳定窗口是很方便的。

在标记为 $\mathrm{O_{2}}$ 的线上方的电极电位处，有通过反应 18.18 或 18.19 的逆反应析出氧的倾向。电位取决于 pH，因为反应涉及 $\mathrm{H^{+}}$ 和 $\mathrm{OH^{-}}$ 离子，但这两个反应在图上合并为一条线。可以认为，反应 18.18 发生在图中氢氧根离子占优的右侧，而在氢离子占优的左侧，把反应写成 18.19 则是自然的写法。在这条线下方，氧倾向于按 18.18 和 18.19 所写的方向发生电化学反应而被消耗。该电位线还取决于氧的分压或逸度；习惯上按 $1\,\text{bar}$ 或 $1\,\text{atm}$ 的取值绘制此曲线。因此，只有当电极电位高于这条线时（此时溶液保持在 $1\,\text{bar}$ 的总压力下），才可能形成 $\mathrm{O_{2}}$ 气泡。

![Figure 18.9: Simplified Pourbaix diagram for iron in water at 25 C. The oxide phases Fe2O3 and Fe3O4 are not shown.](images/Figure_18_9.png)

可能需要把电极电位维持在明显高于 $\mathrm{O_{2}}$ 线的水平，气泡才会出现，因为此时才存在显著的热力学驱动力来推动该反应。离 $\mathrm{O_{2}}$ 线的垂直距离就是该反应的过电位：线以上的点为正（阳极）过电位，线以下的点为负（阴极）过电位。电化学反应速率与过电位之间的关系是电化学动力学的研究对象。氧的反应相对缓慢，其缓慢程度随金属种类和温度而不同。

类似地，标记为 $\mathrm{H_{2}}$ 的线给出了反应 18.21 的平衡电位。在低于这条线的电极电位下氢倾向于析出，在高于这条线的电位下则被消耗。与氧反应一样，平衡电位既取决于 pH，也取决于（氢的）分压；要以可观的速率推动反应，必须有非零的过电位。

因此可以说，在 Pourbaix 图上水在 $\mathrm{O_{2}}$ 线与 $\mathrm{H_{2}}$ 线之间是稳定的；高于上线时水易于析出 $\mathrm{O_{2}}$，低于下线时水易于析出 $\mathrm{H_{2}}$。

根据方程 18.15，铁溶解的热力学平衡电位是约 -$0.409\,\text{V}$ 处的水平线（多年来标准电极电位一直取为 -$0.440\,\text{V}$）。在 pH 高于 5.84 的一侧，亚铁离子按反应 18.16 沉淀。在该值的右侧，按逻辑应把反应写成

$$
\mathrm{Fe} + 2\mathrm{OH^{-}} \rightarrow \mathrm{Fe(OH)_{2}} + 2\mathrm{e^{-}}. \tag{18.24}
$$

图中还给出了该反应单独的平衡电位；它与标记为 $\mathrm{O_{2}}$ 和 $\mathrm{H_{2}}$ 的线具有相同的斜率，因为这些反应中每涉及一个 $\mathrm{OH^{-}}$ 或 $\mathrm{H^{+}}$ 离子都对应一个电子。因此可以得出结论：不涉及 $\mathrm{H^{+}}$ 或 $\mathrm{OH^{-}}$ 离子的电极反应（如方程 18.15）在图中是一条水平线，而不涉及电子的反应（如方程 18.16）则是一条垂直线。其他反应的斜率取决于每转移一个电子所涉及的氢离子或氢氧根离子的数目。

亚铁离子氧化为铁离子，

$$
\mathrm{Fe^{2+}} \rightarrow \mathrm{Fe}^{3+} + \mathrm{e^{-}}, \tag{18.25}
$$

在图中用 $U = 0.770\,\text{V}$ 处的水平线表示。这条线还取决于两种离子的浓度；它是按两者浓度相等绘制的。铁离子浓度增大时该线上移，亚铁离子浓度增大时该线下移。反应 18.15 的线也取决于亚铁离子浓度；它是按“理想的 $1\,\text{m}$ 溶液”绘制的。

电位-pH 图表明，就 $\mathrm{H^{+}}$ 的氧化作用而言铁是不稳定的，在图的左侧尤其如此。在任何 pH 下，氧氧化铁都有很强的驱动力，而水溶液介质中的反应通常只受 $\mathrm{O_{2}}$ 向铁表面输运速率的限制。我们还看到，$\mathrm{O_{2}}$ 足以把亚铁离子氧化为铁离子。这张图上所表示的化学内容十分丰富。

阴极保护的策略现在可以表述得很简单：我们希望借助外部电源把铁的电极电位维持在足够低的水平，使反应 18.15 和 18.24 受到抑制。这样铁就不会腐蚀，但必须补充电子，使输运到表面的氧按反应 18.18 被还原、氢离子按反应 18.21 被还原。这就引出一个有趣的设计问题：如何布置阳极以提供电流的离子传导分量，而电源的负极则直接连到需要阴极保护的铁上（见图 18.10）。

阴离子和阳离子在土壤中迁移，以平衡还原 $\mathrm{O_{2}}$ 所需的电流。乍看之下，这似乎会降低受保护阴极附近的 pH。然而，阴极反应 18.18、18.19 或 18.21 会抵消这一趋势，实际上使铁阴极附近的 pH 升高。事实上，这种化学环境的变化对保护过程的重要性可能与电荷的直接流动相当。

图 18.9 中的电位是相对于理想 $1\,\text{m}$ 溶液中的氢电极绘制的。在土壤应用中，通常使用饱和 $Cu/CuSO_{4}$ 参比电极，其电位相对于氢电极为 $0.316\,\text{V}$。图 18.11 在电位-pH 图上给出了相对于 $Cu/CuSO_{4}$ 电极的一些相关电位。图中还标出了阴极保护系统中阳极和阴极的一些可能位置，二者都取标称 pH 为 7。（近侧与远侧的含义稍后说明。$x = 0$ 与 $x = L$ 的含义见图 18.15；$x$ 是沿管道从供电引线算起的轴向距离。）

一个具体的例子是一条长长的圆柱形埋设管道，需要通过一个与管道平行的较小圆柱形阳极来保护，如图 18.12 所示。设计问题涉及确定阳极放置的距离。我们可以按以下方式进行：

![Figure 18.10: Cathodic protection system.](images/Figure_18_10.png)

![Figure 18.11: PotentialrelativetoanadjacentsaturatedCu/CuSO4 referenceelectrode.Arrowsindicatedirection of pH shift induced by the expected electrochemical reactions.](images/Figure_18_11.png)

1. 计算或估计氧向表面的输运速率。由于氧不是离子，因此只涉及通过土壤的扩散和对流。按法拉第定律把这一传质速率换算成必须由阳极通过土壤提供的电流密度，以还原氧并防止铁溶解。我们知道，这可以表述为流向受到适当保护的表面的电流密度，因为

![Figure 18.12: Protected pipeline and parallel, cylindrical anode that provides the required current. Source: Ref. 30. Reproduced with permission of The Electrochemical Society, Inc.](images/Figure_18_12.png)

(a) 在铁电位附近的任何电位下，几乎所有氧都会被还原（在极限电流下）。图 18.13 给出了三种可能的电极反应的电流-电位特性以及这些电流之和。

(b) 铁溶解反应的电流密度应该可以忽略不计，因为这是阴极保护的目的。

(c) 析氢的电流密度应保持在低值，因为只要允许析氢，就会浪费电流，还可能引起钢的氢脆（这是不希望的），并使电流流动发生畸变，以致流向钢表面较远部位的电流不足。

氧还原所需的电流密度通常可以表示为整个表面的均匀值 $i_{avg}$ ，除非更详细的输运计算导致了特定的分布。氧输运分析给出了所需的总电流。

2. 在土壤中放置一个或多个阳极以提供总电流，同时不对阳极附近的钢表面造成过度保护（过度保护会使该处析出氢，并必然使表面较远的部位保护不足）。根据图 18.13，要求阴极任何部分的电位相对于邻近的 $Cu/CuSO_{4}$ 参比电极都保持比 -$0.850\,\text{V}$ 更负，以提供足够的保护，同时使表面各部分都比 -$1.20\,\text{V}$ 更正，以防止析氢过于剧烈。因此，阴极旁土壤中的电位变化不得超过 $350\,\text{mV}$，这便成为布置阳极以及确定可保护表面大小的重要设计判据。

3. 确定阳极与阴极近端之间土壤中的电位下降，因为这是电池电位的重要组成部分，必须由整流器提供 (牺牲阳极如锌或镁也只能提供有限的电位)。

4. 计算阳极和阴极中的电位变化，以及连接电极与电源的引线中的电位变化。这些因素会影响阴极表面相对于邻近土壤是否保持在 350 mV 的窗口之内。

图 18.11 还给出了一些假想的电极电位（相对于邻近土壤）。阳极析出氧，其所取的过电位为 $0.5\,\text{V}$。电化学反应倾向于降低 pH，如水平箭头所示。$x = 0$ 处阴极的“近”侧（与电源接到阳极的位置相对）取为 -$1.20\,\text{V}$，即在析氢限制下尽可能负。$x = 0$ 处的“远”侧取为 -$0.907\,\text{V}$。因此，本例中近侧与远侧之间土壤中的电位变化为 $293\,\text{mV}$。

![Figure 18.13: Current-potential curve for a local element. The electrode potential is the potential of the protected surface minus that of the adjacent soil, as assessed with a Cu/CuSO4 reference electrode. The current density for oxygen is shown constant at -1, corresponding to the limiting current density in this range of potentials. Source: Ref. 30. Reproduced with permission of The Electrochemical Society, Inc.](images/Figure_18_13.png)

在图 18.12 中可以看到阴极管道的近侧与远侧。如何在不过度保护近侧的前提下把所需的电流密度送到远侧？定性地说，把阳极放在很远的地方意味着电流可以从阳极向各个方向流出，并最终从各个方向趋近阴极，因而只在阴极附近的土壤中产生很小的电位变化。然而，$d$ 值大就需要很高的总电池电位。此外，它还会在距阴极一定距离处的土壤中产生电场，这可能干扰该地区的其他钢结构和阴极保护系统。这种干扰可能相当有害：另一结构可提供一条替代通路，使电流在土壤中流向第三种结构的近端，穿过该结构到达阴极附近的一点，再经土壤流到阴极。然而，当电流离开第三种结构时，那里将发生阳极反应，导致该结构腐蚀加剧，最终失效。

最后，可用于放置阳极的用地有限，而且最好使土壤中电流流经各处的电导率都均匀一致。

我们还可以问：合适的距离 $d$ 是如何取决于问题中各参数的？按照前面的讨论，这些参数包括保护所需的电流密度 $i_{avg}$、待保护结构的尺寸（这里是 $r_{c}$）以及土壤电导率 $\kappa$。此外还有适当保护所允许的窗口 $\Delta\Phi_{max} = 350\,\text{mV}$ 以及阳极半径 $r_{a}$。在处理这一问题的过程中，会得到一些量纲分析的结果。

当土壤中的浓度变化和非均匀性可以忽略时，土壤中的电位满足拉普拉斯方程 18.3。这是一个很好的方程：它是齐次的，不引入特征长度或特征电位，而且用解析方法和数值方法求解它的经验十分丰富。至于边界条件，可以说电位在无穷远处趋于零。更确切地说，应当说没有电流从阳极-阴极系统流向无穷远（或流向远处的大地）。阴极上氧的还原使我们得到该处的均匀电流密度条件，

$$
\kappa \frac{\partial\Phi}{\partial n} = i_{avg} \quad\text{on the cathode}, \tag{18.26}
$$

其中 $n$ 是从被保护表面指向土壤的法向距离， $i_{avg}$ 被视为正数 (见上述步骤 1)。如果阳极相对较小，其上的电流密度将相当均匀，同时土壤中的电位对角度的依赖性很小。我们将取

$$
\Phi = \text{constant on the anode}, \tag{18.27}
$$

其中该常数是我们为确定整流器电压而需要求出的值。

现在我们有了一个定义明确的问题。$r_{c}, r_{a}$ 和 $d$ 的取值通过“在阴极上”和“在阳极上”这样的规定进入问题。若取 $\kappa\Phi/i_{avg} r_{c}$ 作为无量纲电位，则 $\kappa$ 和 $i_{avg}$ 将不再作为独立参数出现。若用阴极半径 $r_{c}$ 使长度和位置坐标无量纲化，则问题中只剩几何长度比。其中之一是 $d/r_{c}$，需要求出它的值以满足约束 $\Delta\Phi < 0.350\,\text{V}$，其中 $\Delta\Phi$ 是保护表面附近土壤中电位变化的幅度。当然，应用这一条件时，电位须按上述方式用 $\kappa, i_{avg}$ 和 $r_{c}$ 无量纲化。剩下的长度比是 $r_{a}/r_{c}$。由于该量很小，它对 $\Delta\Phi$ 的影响几乎可以忽略，但对阳极与阴极近侧之间土壤中的电位降仍有显著影响，因为阳极半径很小时电阻会变得很大。

图 18.14 给出了图 18.12 所示几何尺寸下土壤中的等电位线。阳极是左侧的小圆点，阴极是最靠右的那个最小半圆，$\Phi = 0$ 的等值线延伸至无穷远。电流由阳极经土壤流向阴极，因此满足拉普拉斯方程的电位沿这一方向降低。阴极上的无量纲法向电位梯度为 1。

文献[30] 在双极圆坐标系中用分离变量法求解了 Laplace 方程，在该坐标系中阳极和阴极表面构成自然边界。可以看出，阴极上的电位并不均匀，因为 $\kappa\Phi/i_{avg}r_{c} = - 2$ 的等值线与表面并不重合。本题中等电位线近似为圆。学生可以作垂直于等电位线的曲线，勾画出从阳极到阴极的电流线。电流线同样近似为圆。

![Figure 18.14: Equipotentialcontours(ofthequantityκΦ/iavgrc)forthecathodicprotectionsystemwithrc/ra =24 and d/rc = 8 and for a uniform current density on the cathode. Source: Ref. 30. Reproduced with permission of The Electrochemical Society, Inc.](images/Figure_18_14.png)

本题中 $i_{avg}$ 取为 $1.1\,\text{mA}$/m^{2}，$\kappa = 10^{-3} S/m$。因此，图 18.14 中所示的无量纲电位必须乘以

$$
i_{avg}r_{c}/\kappa = 1.1 \times 10^{-3} \times 0.6/10^{-3} = 0.66 V \tag{18.28}
$$

即可得到土壤中的实际电位。这样便得到表 18.1 最后一列中的电位（Mg 阳极的数值除外）。于是，土壤中近侧与远侧之间的电位变化（取自图 18.14）为 $(2.412 - 1.967) \times 0.66 = 0.293\,\text{V}$，而阳极与阴极近侧之间的电位变化为 $(5.392 + 1.967) \times 0.66 = 4.856\,\text{V}$。图 18.11 说明了表 18.1 第 2 列的前两项；根据其他实验，我们给阳极加上 $0.5\,\text{V}$ 的动力学过电位，得到 $0.999\,\text{V}$ 的电位，并把阴极近侧取为 -$1.2\,\text{V}$，即前面为适当阴极保护所定义的极限。第一列的数值由第 2 列和第 3 列推出。因此，在 $x = 0$ 处需要在阳极与阴极之间施加 $7.056\,\text{V}$ 的电位差。此外，还须在阳极与阴极近侧之间土壤的电位差上再加上约 $2.2\,\text{V}$ 的“反电动势”。

要理解 $x = L$ 处的数值，需要看如图 18.15 所示的阳极供电方式。阳极的单位长度电阻为 $\rho' = 1.07\,\text{m}$Ω/m，在长度 $L$ 上的电位降为

$$
\Delta V = \rho'\pi r_{c} i_{avg}L^{2}. \tag{18.29}
$$

由于电流沿长度 $L$ 处处从阳极流向阴极，这一 $\Delta V$ 值只是全部电流沿阳极流过整个长度 $L$ 时所得到值的一半。图 18.15 要求每隔 $300\,\text{m}$ 设一处阳极连接，这样选取是为了使阳极内的电位变化约为 $50\,\text{mV}$。取 $L = 150\,\text{m}$ 及其他参数已给出的数值，得 $\Delta V = 0.050\,\text{V}$。沿阳极的电位降带来的后果是：$x = L$ 处阴极受到的保护不如 $x = 0$ 处。请注意，阳极中这 $50\,\text{mV}$ 的压降并不加到对整流器的要求上，该要求仍为 $7.056\,\text{V}$。$x = L$ 处施加在阳极与阴极之间的电位降至 $7.006\,\text{V}$，但该处管道仍得到充分保护，因为阴极与远侧土壤之间的电位仍为 -$0.857\,\text{V}$，低于所需的 -$0.85\,\text{V}$。在设计系统时，必须确保阳极中的电位降与阴极周围土壤中的电位变化之和小于 $350\,\text{mV}$，即防止铁溶解和析氢所允许的电位窗口。这一规则也适用于其他几何形状的阴极保护系统。

Table 18.1 Supplemental potential map for the base case

| Location | Metal to $\infty$ | Metal to soil | Soil to $\infty$ |
| :---: | :---: | :---: | :---: |
| Anode | 4.558 | 0.999 | 3.558 |
| Cathode, near side, $x = 0$ | -2.498 | -1.2 | -1.298 |
| Cathode, far side, $x = 0$ | -2.498 | -0.907 | -1.592 |
| Cathode, near side, $x = L$ | $-2.448^{a}$ | -1.15 | -1.298 |
| Cathode, far side, $x = L$ | $-2.448^{a}$ | -0.857 | -1.592 |
| Mg anode (1.0V overpotential) | -2.498 | -1.686 | -0.812 |

![Figure 18.15: Potentials in the conductors of the system. Variable resistors are suggested between the anode and the power supply cable. Source: Ref. 30. Reproduced with permission of The Electrochemical Society, Inc.](images/Figure_18_15.png)

图 18.16 给出了作为几何比 $d/r_{c}$ 函数的设计依据。下方曲线表示阴极周围土壤中的无量纲电位变化。虽然该曲线是针对某一特定 $r_{c}/r_{a}$ 值绘制的，但它对阳极半径 $r_{a}$ 的取值并不特别敏感。上方曲线为阳极与阴极之间土壤中的无量纲电位差，它对 $r_{a}$ 更为敏感，因为电流线和电位线都集中在小阳极附近。

![Figure 18.16: Variation of potential in the soil around the cathode and the average potential drop in the soil between the anode and the cathode. Note the logarithmic scales. For comparison, the points show the potential difference between the anode and the cathode when the soil potential near the cathode is uniform (corresponding to the primary current distribution in this system). Source: Ref. 30. Reproduced with permission of The Electrochemical Society, Inc.](images/Figure_18_16.png)

（如果改用阴极上的近点而不是近点与远点的平均值，会更有用一些，因为这样只需再加上 $2.2\,\text{V}$ 便可得到所需的施加电位。见图 18.20。）

我们如何使用这张设计图？首先计算 $\kappa\Delta\Phi_{max}/i_{avg}r_{c}$，以求得阴极周围所允许的无量纲电位变化。不妨对 $\Delta\Phi_{max}$ 取 $300\,\text{mV}$ 而不取 $350\,\text{mV}$，以便给阳极自身留出一些电位变化。计算所得的值即为图 18.16 中的纵坐标。横向读到下方曲线，即可求出阳极与阴极之间所需的距离 $d$。再向上读到相应的上方曲线，即可得到阳极与阴极之间土壤中的电位降，这是求所需整流器电位的一部分。若所需电流密度 $i_{avg}$、管道尺寸 $r_{c}$ 或土壤电阻率 $1/\kappa$ 较大（或允许的电位变化 $\Delta\Phi_{max}$ 较小），设计任务就更困难，需要更大的间距和相应更大的整流器电位。相反，在土壤电阻率很低等极端情形下，阳极可以放在离被保护管道很近的地方，几乎不必担心。至于阳极应放在多少倍管径之外，并不存在通用的经验法则。

在某些情况下，可能需要或希望使用两个阳极而不是一个。例如，阳极所承载的电流较小时，其寿命可能更长。或者希望降低整流器电位，或希望减小间距以便把电场限制在更靠近被保护管道的区域。如果忽略阳极之间的相互作用，就可以把不同位置上单个阳极各自产生的电流分布和电位分布叠加起来。

![Figure 18.17: Equipotential contours for two symmetrically placed anodes, with rc/ra = 24 and d/rc = 1. Source: Ref. 30. Reproduced with permission of The Electrochemical Society, Inc.](images/Figure_18_17.png)

下面用对称地置于待保护管道两侧的两个阳极来说明这一点。图 18.17 给出了间距为 $d/r_{c} = 1$ 时的等电位线。把图 18.18 所示的该距离处单个阳极的电位分布，关于过阴极中心的竖直平面作镜像，即可得到置于阴极右侧的第二个阳极所产生的分布。要得到两个阳极共同产生的分布，只需把两个分布相加再除以 2，因为此时每个阳极承载的电流是阴极电流的一半。于是，阴极近处的无量纲电位为 (0.6329 $-$ 1.5109)/2 $= - 0.439$，如图 18.17 所示。管道顶部此时成为“远”点，其无量纲电位为 -0.929。

在 $i_{avg}, r_{c}$ 和 $\kappa$ 的取值与前面相同的情况下，该阳极间距下阴极周围土壤中的电位变化为 $(0.929 - 0.439) \times 0.66 = 0.323\,\text{V}$，仍在适当保护所允许的窗口之内。同时，土壤中从阳极到阴极近侧的电位差为 $(1.629 + 0.439) \times 0.66 = 1.365\,\text{V}$（而所需的施加电位已由一个阳极时的 $7.056\,\text{V}$ 降至两个阳极时的 $3.564\,\text{V}$）。

按此方式，可以为对称置于管道两侧的两个阳极绘制设计图。图 18.19 给出了该图，同时还画出了单个阳极的电位变化以及渐近形式。对于两个阳极，电位变化比单个阳极小，且随间距增大下降得更快。若更细致地考察电位分布的细节（例如图 18.18 中单个阳极的情形），还可以为对称、甚至非对称布置的更多阳极绘制类似的图。叠加法是一种近似方法，因为叠加后阳极表面不再保持等电位，但对小阳极而言这一近似很好。阴极确实仍保持均匀的电流密度，因为此处叠加的是两个解，而每个解在阴极上都给出均匀的电流密度。

阳极与阴极近侧之间土壤的电位差直接决定对整流器电位的要求，它按对数规律依赖于阳极半径。

![Figure 18.18: Equipotential contours for one anode, rc/ra = 24 and d/rc = 1. Source: Ref. 30. Reproduced with permission of The Electrochemical Society, Inc.](images/Figure_18_18.png)

将各项对数项相减，便可建立一种作图方法，使图线主要反映对 $d/r_{c}$ 的依赖关系。图 18.20 给出了一个阳极的情形，图 18.21 给出了对称放置两个阳极的情形。（$\kappa(\Phi_{a} - \Phi_{near})/i_{avg}r_{c}$ 是所要求的量，在图 18.20 中约等于 $ln(D^{2}/r_{a}r_{c})$。图中实际画出的正是对这一近似式的校正值，图 18.21 亦然。）

根据图 18.19 至 18.21 中的渐近线编制设计电子表格是一件简单的事，见表 18.2。第一列对应图 18.12、18.14 和 18.16 所示的单阳极情形；第二列处理图 18.17、18.19 和 18.21 所示的双阳极情形。第一组行给出每种情形的输入设计参数；这里唯一的差别是阳极到管道的距离：这两列中 $d$ 分别为 4.8 和 $0.6\,\text{m}$。

第二组行给出了单阳极设计的若干方面，包括土壤中的几个关键电位差。第 1 列没有问题，但第 2 列表明 $0.6\,\text{m}$ 的阳极间距过小，电位窗口已被超出（$1320\,\text{mV}$），尽管所需的阳极-阴极电位有所降低（降至 $4.58\,\text{V}$）。

第三组行给出的是双阳极设计的同样结果。这里 $0.6\,\text{m}$ 的阳极间距在阴极附近产生的电位变化（$330\,\text{mV}$）仍在规定范围之内。

底部五行汇总了对整流器的要求，表明大部分欧姆电位降发生在阳极引线中（见图 18.15）。所幸这些压降并非全部表现为被保护阴极周围土壤中的电位变化。

图18.19至18.21中的虚线用于获得 $\Phi_{near} - \Phi_{far}$ 和 $\Phi_{anode} - \Phi_{near}$ 。阳极中的电位降来自方程 18.29，阳极引线中的电位降来自类似的等式。

![Figure 18.19: Variation of potential in the soil around the cathode for one or two anodes. Asymptotes of values of κΔΦ/iavgrc for large d/rc are also shown (dashed lines). Source: Ref. 30. Reproduced with permission of The Electrochemical Society, Inc.](images/Figure_18_19.png)

牺牲阳极：有时可以不使用外加阳极和外部电源，而改用一种因自身化学本性而电位很负的金属。锌和镁常用于这一用途。

在相邻土壤中，锌相对于 $Cu/CuSO_{4}$ 电极的电位约为 -$1.15\,\text{V}$。将其直接与钢表面电连接，就能保护钢而不会有过度保护的危险。因此，锌常用作表面的覆盖层，例如采用浸入熔融锌、在钢上电镀锌或其他涂覆方式（镀锌钢）。即使覆盖层中有小孔，暴露出来的钢仍受到阴极保护。当需要电子来还原到达表面的氧分子时，锌优先于铁溶解。

由于锌的电位如此之负，本来预计它会在水中溶解并放出氢气。然而，纯锌上 $\mathrm{H_{2}}$ 析出的过电位相当高，因此锌的预期用途是切实可行的。

由于锌的电位最负也只到 -$1.15\,\text{V}$，用一个远离的锌阳极所能保护的表面大小因而受到限制。它不能用于上述管道实例，因为即使在双阳极系统中，阳极与管道近侧之间土壤中也需要 $1.365\,\text{V}$ 的电位降。

![Figure 18.20: Correction for the potential difference in the soil between the anode and the near part of the cathode, for a cylindrical cathode with a single anode.](images/Figure_18_20.png)

相对于 $Cu/CuSO_{4}$ 参比电极，镁的理论开路电位约为 -$2.7\,\text{V}$，但由于自发反应（析出氢），其实际电位只有约 -$1.7\,\text{V}$。[31] 这意味着即使没有额外的电流用于保护表面，镁的寿命也是有限的。

（比 Zn）更负的电位意味着镁可能对表面造成过保护。另一方面，更有条件把阳极埋在土壤中、使其距待保护表面较近。据估计 [30]，上述管道可用 6 根镁阳极线（直径 $1.5\,\text{cm}$）加以保护，这些阳极线在距管道 $30\,\text{cm}$ 处沿管道对称布置。

**钝化和局部腐蚀** 图 18.13 描绘了铁在相对于 $Cu/CuSO_{4}$ 参比电极约 -$0.4\,\text{V}$ 的电位下的钝化。由于在该电位下生成保护性氧化膜，溶解速率降至可忽略的数值。

这种钝化意味着可以采用阳极保护：借助电源和辅助阴极向钢结构施加电位，使各部分相对于 $Cu/CuSO_{4}$ 参比电极保持在例如 -0.3 与 +$0.5\,\text{V}$ 之间。此外，钝化状态下的电流密度可以很小，例如 $1\,\text{mA/cm}^{2}$。这两个因素共同使设计参数 $\kappa\Delta\Phi_{max}/i_{avg}r_{c}$ 的取值更大。然而，若表面的某些部位未能得到适当保护，则可能导致灾难性失效。

钝化现象还会导致局部腐蚀，点蚀就是很好的讨论实例。保护性氧化膜可能随机出现微小破裂，随后形成近似半球形的蚀坑。氧仍不断输运到周围表面，使其保持钝化。为平衡这部分氧还原所需的阳极电流集中在不断长大的蚀坑表面上，由此造成的腐蚀可能远甚于均匀腐蚀条件下的预期。离子向阳极蚀坑内的迁移使氯离子浓度升高，从而使钝化氧化物的不稳定性超过该区域氧传输不足本身所致的程度。

![Figure 18.21: Correction for the potential difference in the soil between the anode and the near part of the cathode, for a cylindrical cathode with two anodes symmetrically placed.](images/Figure_18_21.png)

水线腐蚀与缝隙腐蚀是表面差异充气引起的另外两类局部腐蚀。

不锈钢之所以具有更高的耐蚀性，是因为它更容易钝化，即在钝化氧化膜出现之前只能维持很小的阳极电流密度。

## 习题

18.1 毛细管的内半径为 $r_{0}$，长度为 $L$。一个电极完全覆盖其一端的横截面。毛细管的外半径可视为很大，对电极则置于距毛细管开口很远处。

(a) 用文字或草图描述毛细管末端电极上的一次电流分布。明确考虑 $L$ 很大或很小两种情形。

Table 18.2 Design spreadsheet

| Protection of one pipeline with parallel cylindrical anodes |  |  |
| 4.8 | 0.6 | $m$, distance of anode from pipeline, $d$ |
| 100,000 | 100,000 | $\Omega$ cm, soil resistivity |
| :---: | :---: | :---: |
| 0.00107 | 0.00107 | $\Omega/m$, anode resistance per unit length |
| 1.1 | 1.1 | $mA/m^{2}$, pipe current density |
| 26 | 26 | mA/m, maximum allowed anode current per unit length |
| 150 | 150 | $m$, half the distance between anode connections, $L$ |
| 2.5 | 2.5 | cm, anode radius, $r_{a}$ |
| 0.6 | 0.6 | $m$, pipe radius, $r_{c}$ |
| One-anode design |  |  |
| 0.44444 | 2 | dimensionless potential, near-far |
| 7.35952 | 3.60559 | dimensionless potential, anode-near |
| 293.33 | 1320 | mV, soil potential difference, near-far |
| 4.86 | 2.38 | $V$, soil potential difference, anode-near |
| 4.15 | 4.15 | mA/m, anode current per unit length |
| 49.92 | 49.92 | mV, ohmic drop in anode |
| 1.24 | 1.24 | A, required current per anode connection |
| 7.06 | 4.58 | $V$, applied potential at $x = 0$ |
| Two-anode design |  |  |
| 0.02469 | 0.5 | dimensionless potential, near-far |
| 4.53287 | 2.0631 | dimensionless potential, anode-near |
| 16.30 | 330.00 | mV, soil potential difference, near-far |
| 2.99 | 1.36 | $V$, soil potential difference, anode-near |
| 2.07 | 2.07 | mA/m, anode current per unit length |
| 24.96 | 24.96 | mV, ohmic drop in anode |
| 0.62 | 0.62 | A, required current per anode connection |
| 5.19 | 3.56 | $V$, applied potential at $x = 0$ |
| 3600.00 | 3600.00 | $m$, pipe length to be protected with one rectifier |
| 0.0042 | 0.0042 | $\Omega/m$, lead wire resistance per unit length |
| 28.22 | 28.22 | $V$, lead wire potential drop |
| 14.93 | 14.93 | A, rectifier current |
| 35.27 | 32.80 | $V$, rectifier potential (one anode) |

$^{a}$ Bold numbers call attention to critical numbers in the design with respect to the allowed potential variation of 350 mV in the soil adjacent to the protected structure.

(b) 说明电极上的二次电流分布可能与 (a) 部分中所述的不同。

(c) 当毛细管长度为其直径的数倍时，系统的电阻可近似为 $L/\pi r_{0}^{2}\kappa$，其中 $\kappa$ 为电解液的电导率。该表达式未计入电流线从本体溶液进入毛细管时汇聚所产生的端部效应。

为评估这一端部效应，应求解什么微分方程以确定毛细管口附近区域的电位分布？忽略浓度变化。写出该方程并说明其名称。若在特定坐标系中写出方程，务必定义该坐标系。

(d) 仔细给出 (c) 中微分方程的解所应满足的边界条件。问题的表述应使毛细管长度 $L$ 不参与端部效应修正的确定，即取 $L$ 足够大，使其值不影响管开口附近区域的电位分布。务必给出足以确定该区域电位分布的边界条件，但不要给出任何多余的边界条件。

![Figure 18.22: Ring-disk electrode, frequently rotated to provide a known hydrodynamic flow.](images/Figure_18_22.png)

(e) 若已得到 (c) 与 (d) 中所提问题的解，你将如何计算电阻的端部效应修正？

(f) 由量纲分析给出端部效应修正的数量级，即把它表示为一个应加到 (c) 中所述电阻值上的电阻。

18.2 将采用分段电极检验电镀液的效能。在一绝缘平面内有一个半径为 $r_{0}$ 的圆盘电极，其外围是自 $r = r_{0}$ 至 $r = r_{1}$ 的绝缘表面，再往外是自 $r = r_{1}$ 至 $r = r_{2}$ 的环电极（见图 18.22）。该装置与常规旋转圆盘电极一样旋转。环电极与盘电极保持在同一电位（以远处的对电极作参照），但可分别测量流过两者的电流。

(a) 描述该两电极体系中的极限电流分布。当间隙距离 $r_{1} - r_{0}$ 变为零时会发生什么？

(b) 若交换电流密度约为 $10^{-3} A/cm^{2}$、$35^\circ\text{C}$ 下溶液电导率约为 $0.01\,\text{S/cm}$，则环-盘体系应取多大，才能使环电极的平均电流密度约为盘电极的 1.5 倍？假设环与盘的面积大致相等，且间隙宽度可忽略。要用该方法近似测定交换电流密度，宜在使线性电极动力学成立的条件下操作。

(c) 为确保系统在线性范围内而不是在Tafel范围内运行，应通过的最大电流是多少？在计算结果之前，请明确说明你的评判标准。

(d) 在此电流下，估算环电极与盘电极的欧姆电位降之差。在得出数值结果时，请明确说明所作的假设。

(e) 在此电流下，期望在极限电流的 10%（或更低）下运行。若金反应物（以 $KAu(CN)_{2}$ 形式存在）在本体溶液中的浓度为 $0.02\,\text{mol}$/L，则所要求的最低转速为多少？所需的其他物性数据可自行取值。

![Figure 18.23: A section of a plate of thickness L with a two-dimensional slot of width h through its thickness.](images/Figure_18_23.png)

18.3 现需在长 $20\,\text{cm}$、宽 $10\,\text{cm}$、厚 $0.02\,\text{cm}$ 的印刷电路板板面上镀铜。不仅板面要镀，直径为 $0.004\,\text{cm}$ 的孔也需镀上一薄层铜。电路板置于充分搅拌的电镀槽中，两侧各有一个距板面 $3\,\text{cm}$ 的对电极。

(a) 描绘电路板整个板面上电流的一次分布。

并画出孔内以及板面相毗邻部位上的一次分布。

(b) 描述二次电流分布与一次分布预期有何不同。

(c) 列出电路板板面上二次分布的方程与边界条件，但不求解。为此忽略板上的孔。

聚丙烯夹具将电路板固定在槽的中央，但同时把板的两条相对边缘各遮蔽 $0.5\,\text{cm}$。除此以外，电路板填满槽的整个横截面。

18.4 一块厚度为 $L$ 的板沿厚度方向开有宽度为 $h$ 的二维槽（见图 18.23）。直角坐标的原点取在板中心线与槽中心线处。两个对电极对称地分列板的两侧。现考虑槽深处电位分布为 $\Phi = A\cosh(\lambda z/h)\cos(\lambda y/h)$ 的可能性，其中 A 为常数。

(a) 该电位分布是否满足拉普拉斯方程？

(b) 沿板的中心线（$z =$ 0）应满足什么边界条件？

从该体系普遍适用的对称性条件看，这是否合理？从所建议的电位解析式看，这是否合理？

(c) 沿槽的中心线（$y =$ 0）应满足什么边界条件？从该体系的对称性条件看，这是否合理？

从所建议的电位解析式看，这是否合理？

(d) 电位在原点处是否存在鞍点？

(e) 沿电极表面（槽内），对总电极电流有贡献的电流密度如何分布？

(f) 对于深槽，按所建议的解析解，穿透深度是多少？

（当各量随距离呈指数变化时，穿透深度即这些量变化一个因子 $e$ 所经过的距离。）

(g) 对于一次电流与电位分布，确定参数 $\lambda$ 及穿透深度的数值。（板的电位为零。）

(h) 对于二次分布，在线性电极动力学成立、交换电流密度为 $i_{0} = 5 \times 10^{-4} A/cm^{2}$ 的情况下，讨论如何确定参数 $\lambda$ 与穿透深度的数值。只需给出确定 $\lambda$ 的清晰图解法，并说明其值如何随 $i_{0}$ 的大小变化即可。

![Figure 18.24: An electrode at ∠θ = 0 meets an insulator at ∠θ = α.](images/Figure_18_24.png)

18.5 处于角度 $\theta = 0$ 的电极与处于角度 $\theta = \alpha$ 的绝缘体相接（见图 18.24）。在适当的坐标系中求解拉普拉斯方程并施加恰当的边界条件，以说明该角区一次电流与电位分布如何变化。假设电位对距角点自身的距离 $r$ 呈幂次依赖关系。

18.6 点蚀涉及铁基合金中半球形蚀坑的生长。半球形表面在活性区以 $5\,\text{A/cm}^{2}$ 的电流密度溶解，而周围平面处于钝化状态，可近似为绝缘体（对电极位于无穷远处）。当蚀坑长到直径 $0.2\,\text{mm}$ 时，试估算溶液中两个位置的电位——蚀坑边缘与蚀坑底部，二者均相对于远处的溶液。只需作数量级估算。电解液的电导率为 $0.07\,\text{S/cm}$。

18.7 Hull 槽（见图 18.25）用于检验电镀液的“均镀能力”，即评估在电极上形成的沉积层有多不均匀，因为电极各部分的可及程度并不相同。槽的两端各有一个平面电极：一个电极垂直于槽的四个绝缘边界，另一个则与其中一个绝缘壁成角度 $\alpha$，如图所示。该槽还能显示沿其表面不同电流密度下所形成沉积层的性质。

![Figure 18.25: Top view of the Hull cell.](images/Figure_18_25.png)

作为一种极端情形，现要计算每个电极邻接溶液中可能出现的最大电位变化，并假定它出现在每个电极上电流密度均匀之时。试确定该条件下溶液中的电位分布，并求出每个电极邻接溶液中的最大电位变化。计算中进一步假设溶液搅拌十分充分，且每个电极的金属都是良导体。

试对下述情形求数值结果：阳极为 $10\,\text{cm}$×$10\,\text{cm}$，距阴极最近处为 $10\,\text{cm}$，角度 $\alpha$ 为 $45^\circ$，阳极上的电流密度为 $20\,\text{mA/cm}^{2}$，溶液电导率为 $0.06\,\text{S/cm}$。

18.8 一次电流分布往往代表电极上电流不均匀的另一个极端。试画出 Hull 槽两个电极上的一次分布，并讨论草图中显示的任何显著特征。

18.9 置于 Hull 槽中的溶液含 $0.1\,\text{mol}$/L 的 $AgNO_{3}$，并含或多或少的 $HNO_{3}$ 作为支持电解质，两个电极均为银。在槽中无明显搅拌的情况下，预计哪个电极先达到极限电流？请列出你估算该电极上平均极限电流密度所用的公式、原理和方法。

18.10 铜盘在海水中旋转时，观察到其优先在外缘附近腐蚀。

另一方面，观察到铁盘在靠近中心的部位优先发生腐蚀。定性地讨论这些观察结果。

18.11 两个平面绝缘体以角度 $\alpha$ 相交。现要确定此类拐角附近的电流与电位分布。特别地，有多少电流进入锐角？对某些大角度，电流密度是否会趋于无穷大？写出柱坐标系下的拉普拉斯方程，其中 $z$ 轴为两绝缘平面的交线。求电位 $\Phi$ 的最简单非平凡解，要求与 $z$ 无关，且在绝缘体上满足正确的边界条件。

18.12 习题 18.5 已确定电极边缘附近的一次电位分布。仅当极化参数（J 或 $\delta$）为无穷大时，该分布才严格成立。当极化参数为大的有限值时，该分布对大 $\bar{r}$ 是很好的近似；此时对线性动力学有 $\bar{r} = r(\alpha_{a} + \alpha_{c})F i_{0}/R T\kappa$，对 Tafel 动力学有 $\bar{r} = r(\alpha_{a}F P_{0}/R T\kappa)^{2\beta/\pi}$，其中 $\beta$ 是绝缘体与电极之间的夹角（习题 18.5 中记为 $\alpha$）。

在拐角附近，电极上的一次电流密度按 $i_{n} \rightarrow P_{0}r^{\beta}$ 变化，其中 $P_{0}$ 是取决于整体几何形状与电流的参数。

(a) 将 $r$ 与拉伸电位

$$
\varphi = \frac{\alpha_{a}F}{R T}(V - \Phi) - \frac{2\beta}{\pi}\ln\frac{\alpha_{a}F P_{0}}{R T\kappa} + \ln\frac{\alpha_{a}F i_{0}}{R T\kappa}
$$

代入 Tafel 动力学边界条件与匹配条件

$$
\Phi(r \rightarrow \infty) = -\frac{2\beta}{\pi\kappa}P_{0}r^{\pi/2\beta}\sin\frac{\pi\theta}{2\beta},
$$

以表明所得的问题表述在拉伸变量下不含参数。（假设 $V = 0$。）试用拉伸变量预测：当 $P_{0}$ 很大时，电极边缘处的电流密度如何取决于 $P_{0}$。

(b) 对于线性动力学，必须如何拉伸电位才能使问题表述不含参数？当交换电流密度很大时，$i_{edge}/i_{avg}$ 如何随 $i_{0}$ 变化？

在两种情况下，结果都应表明：对钝角 $i_{edge}/i_{avg}$ 趋于无穷大，对锐角则趋于零。

18.13 根据以下热力学数据（$25^\circ\text{C}$）计算图 18.9 中的电位和 pH 值：

各物质及其状态、$\mu_{i}^{0}(kJ/mol)$ 依次为：Fe 固态 0；$\mathrm{Fe^{2+}}$ 稀溶液 -78.90；$\mathrm{Fe(OH)_{2}}$ 固态 -486.5；$\mathrm{OH^{-}}$ 稀溶液 -157.244；$\mathrm{Fe}^{3+}$ 稀溶液 -4.7；$\mathrm{H^{+}}$ 稀溶液 0；$\mathrm{H_{2}}$ 气态 0；$\mathrm{O_{2}}$ 气态 0；$\mathrm{H_{2}}$ 液态 -237.129。

18.14 图 18.9 中 $\mathrm{H_{2}}$ 线所在位置的 $p_{\mathrm{O_{2}}}$ 值是多少？

答案：

$$
p_{\mathrm{O_{2}}} = \exp[-\frac{1.229 \times 96487}{2 \times 8.3143 \times 298.15}] = 4.1 \times 10^{-11}\,\text{bar}.
$$

18.15 试将方程 18.27 之后的参数分析与第 18.2、18.3 节中针对一次和二次电流分布问题所作的量纲分析进行比较和对照。

18.16 大型水平钢表面（储罐底部）需采用一系列半径为 $r_{a}$ 的水平阳极进行阴极保护，这些阳极埋设在受保护表面以下深度 $h$ 处，彼此的中心间距为 $d$。

(a) 画出该几何情形的清晰示意图，并突出其中的重复单元。在受保护表面上清楚标出“近”点与“远”点。

(b) 若可假定受保护表面需要均匀的阴极保护电流密度 $i_{avg}$（为方便起见取为正值），土壤具有均匀的电导率 $\kappa$，且受保护表面须相对于邻近的 $Cu/CuSO_{4}$ 参比电极维持在 -0.85 与 -$1.20\,\text{V}$ 之间，试定义涵盖该情形的无量纲设计关联式。哪些几何比值支配该问题？

(c) 本问题中的电位分布应由什么微分方程和边界条件支配？请充分运用 (a) 部分所绘的草图。

(d) 定性讨论设计准则如何依赖于某一临界几何比值。

用一个草图来说明这个结果。

18.17 试讨论将 $\kappa\Delta\Phi_{max}/i_{avg}$ 用作特征长度，以表征阴极可被阴极保护的范围大小。

18.18 推导方程 18.29。

18.19 相对于饱和的 $Cu/CuSO_{4}$ 参比电极，图 18.13 所示的阴极电流密度在 -0.85 至 -$1.20\,\text{V}$ 范围内并非严格恒定。试尽可能定量地讨论：若合理设计的判据仍按阴极相对于邻近土壤的电位来表述，则采用恒定氧还原电流密度的设计方法是否偏于保守。

18.20 对习题 18.19 作更充分的展开，并讨论其复杂性——这种复杂性不在于计算，而在于如何将结果表达为简单的设计图。

18.21 电位范围判据常用于断电法或电流中断法。

这是否等同于在通电状态下观察电位？（参见文献 [32]。）电流中断后，欧姆电位降真的会消失吗？还是说，在将土壤电位外推至阴极表面时仍须同样谨慎？请根据双电层电容（$r_{c}C/\kappa$）估算时间常数。

18.22 解释 Pourbaix 图（图 18.9），以判断反应 18.23 是否自发进行，并说明推理过程。

18.23 试在如图 18.14 或 18.17 那样的等电位图上绘出电流线。

## 符号说明

- $c_{i}$ 物种 $i$ 的浓度，$mol/cm^{3}$

- $F$ 法拉第常数，$96,487\,\text{C/mol}$

- $h$ 流道壁之间的距离， $\text{cm}$

- $i_{n}$ 电极上电流密度的法向分量，$A/cm^{2}$

- $i_{0}$ 交换电流密度， $A/cm^{2}$

- $I$ 总电流，$\text{A}$

- J 无量纲交换电流密度

- $K$ 第一类完全椭圆积分

- $L$ 电极长度， $\text{cm}$

- $L$ 特征长度， $\text{cm}$

- $r$ 径向位置坐标，$\text{cm}$

- $r_{0}$ 圆盘电极半径， $\text{cm}$

- $R$ 通用气体常数，$8.3143\,\text{J/mol}$·$K$

- $R$ 电阻， $\Omega$

- $T$ 绝对温度，$K$

- $u_{i}$ 物种 $i$ 的迁移率，$cm^{2} mol/J\cdot s$

- $V$ 电极电位， $V$

- W 电极宽度，$\text{cm}$

- Wa 瓦格纳数 (Wagner数)

- $x$ 沿电极表面测量的距离，$\text{cm}$

- $y$ 距表面的法线距离， $\text{cm}$

- $z_{i}$ 物种 $i$ 的电荷数

- $\alpha_{a}, \alpha_{c}$ 传递系数

- $\delta$ 无量纲平均电流密度

- $\epsilon$ $\pi L/2h$

- $\eta_{s}$ 表面过电位，$V$

- $\kappa$ 电导率，$\text{S/cm}$

- $\Phi$ 电位，$V$

- 下标

- avg 平均值

- 0 电极表面处

## 参考文献

1. $H. S$. Carslaw and J. C. Jaeger, Conduction of Heat in Solids (Oxford: Clarendon Press, 1959).

2. John David Jackson, Classical Electrodynamics (New York: Wiley, 1975).

3. $L. M$. Milne-Thomson, Theoretical Hydrodynamics (New York: Macmillan, 1960).

4. Robert $H$. Rousselot, Répartition du potentiel et du courant dans les électrolytes (Paris: Dunod, 1959).

5. John Kronsbein, “Current and Metal Distribution in Electrodeposition. $I$ Critical Review of the Literature,” Plating, 37 (1950), 851-854.

6. $R. N$. Fleck, Numerical Evaluation of Current Distribution in Electrochemical Systems, MS thesis, University of California, Berkeley, September 1964 (UCRL-11612).

7. Alan C. West and John Newman, “Determining Current Distributions Governed by Laplace’s Equation,” Modem Aspects of Electrochemistry, 23 (1992), 101-147.

8. $H$. Fletcher Moulton, “Current Flow in Rectangular Conductors,” Proceedings of the London Mathematical Society (ser. 2), 3 (1905), 104-110.

9. Ruel $V$. Churchill, Complex Variables and Applications (New York: McGraw-Hill, 1960).

10. Milton Abramowitz and Irene A. Stegun, eds., Handbook of Mathematical Functions, (Washington, DC: National Bureau of Standards, 1964), $p$. 608.

11. Charles Kasper, “The Theory of the Potential and the Technical Practice of Electrodeposition,” Transactions of the Electrochemical Society, 77 (1940), 353-384; 78 (1940), 131-160; 82 (1942), 153-184.

12. Fumio Hine, Shiro Yoshizawa, and Shinzo Okada, “Effect of Walls of Electrolytic Cells on Current Distribution,” Journal of the Electrochemical Society, 103 (1956), 186-193.

13. Carl Wagner, “Calculation of the Current Distributions at Electrodes Involving Slots,” Plating, 48 (1961), 997-1002.

14. Kaoru Kojima, “Engineering Analysis of Electrolytic Cells: Electric Resistance between Electrodes,” Research Reports of the Faculty of Engineering. Niigata University, No. 13 (1964).

15. Ulrich Grigull, Die Grundgesetze der Wärmeübertragung (Berlin: Springer, 1955), $p$. 117.

16. John Newman, “Resistance for Flow of Current to a Disk,” Journal of the Electrochemical Society, 113 (1966), 501-502.

17. Ruel $V$ Churchill, Fourier Series and Boundary Value Problems (New York: McGrawHill, 1963).

18. Parry Moon and Domina Eberle Spencer, Field Theory Handbook (Berlin: Springer, 1961).

19. $T$. P. Hoar and J. $N$. Agar, “Factors in Throwing Power Illustrated by Potential-Current Diagrams,” Discussions of the Faraday Society, No. 1 (1947), 162-168.

20. John Newman, “Current Distribution on a Rotating Disk below the Limiting Current,” Journal of the Electrochemical Society, 113 (1966), 1235-1241.

21. Carl Wagner, “Theoretical Analysis of the Current Density Distribution in Electrolytic Cells,” Journal of the Electrochemical Society, 98 (1951), 116-128.

22. $N$. P. Gnusin, $N$. P. Poddubnyˇı, $E. N$. Rudenko, and A. $G$. Fomin, “Raspredelenie toka na katode $v$ vide polosy $v$ poluprostranstve elektrolita $s$ polyarizatsionnoˇı krivoˇı vyrazhaemoˇı formulaˇı Tafelya,” Elektrokhimiya, 1 (1965), 452-459.

23. W. $R$. Parrish and John Newman, “Current Distribution on a Plane Electrode below the Limiting Current,” Journal of the Electrochemical Society, 116 (1969), 169-172.

24. W. $R$. Parrish and John Newman, “Current Distributions on Plane, Parallel Electrodes in Channel Flow,” Journal of the Electrochemical Society, 117 (1970), 43-48.

25. Leonard Nanis and Wallace Kesselman, “Engineering Applications of Current and Potential Distributions in Disk Electrode Systems,” Journal of the Electrochemical Society, 118 (1971), 454-461.

26. Ralph White and John Newman, “Simultaneous Reactions on a Rotating-Disk Electrode,” Journal of Electroanalytical Chemistry, 82 (1977), 173-186.

27. Sonny Xiao-zhe Li and John Newman, “Cathodic Protection for Disks of Various Diameters,” Journal of the Electrochemical Society, 148 (2001), B157-B162.

28. John Newman and J. $E$. Harrar, “Potential Distribution in Axisymmetric Mercury-Pool Electrolysis Cells at the Limiting Current,” Journal of the Electrochemical Society, 120 (1973), 1041-1044.

29. William $H$. Smyrl and John Newman, “Detection of Nonuniform Current Distribution on a Disk Electrode,” Journal of the Electrochemical Society, 119 (1972), 208-212.

30. John Newman, “Cathodic Protection with Parallel Cylinders,” Journal of the Electrochemical Society, 138 (1991), 3554-3560.

31. Mars $G$. Fontana and Norbert $D$. Greene, Corrosion Enginering (New York: McGrawHill, 1978).

32. John Newman, “Ohmic Potential Measured by Interrupter Techniques,” Journal of the Electrochemical Society, 117 (1970), 507-508.
