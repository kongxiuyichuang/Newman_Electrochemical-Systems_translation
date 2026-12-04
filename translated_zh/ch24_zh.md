# 第 24 章：阻抗

阻抗：对处于平衡态的系统施加轻微扰动，并研究它如何返回平衡态，可以了解该系统的许多信息。若扰动以单一频率稳定施加，并在从极低到极高的不同频率上重复实验，分析就会简单得多。不同现象在不同的频率下才变得重要。电化学系统之所以易于研究，是因为以正弦方式改变电极电位很容易，而且很容易获得用于施加信号和分析系统响应的电子设备。

正弦波的振幅决定了扰动小到什么程度。振幅较小时，系统呈线性行为，一个频率不会干扰另一个频率。

一种可行的方法是采用电子学中研究的等效电路。主要元件是电阻器、电容器和电感器，此外还可以加上电源。图 24.1 是一个整流器，用于把交流电源转换为直流电源。该整流器只允许电流沿箭头方向流动。对于图中所示的全波整流器，电流只沿一个方向流动，但其中含有由许多频率构成的纹波，如图 24.2 所示。

构建更复杂的电感器、电容器和电阻器网络可以获得更好的滤波效果。然而，这里的目的不是设计整流器系统，而是要引入这些电路元件和等效电路的概念。

研究者可以发挥想象力，构建一个能反映所研究系统物理特性的等效电路。然而，更好的做法是写出描述所发生过程的复杂物理规律与化学规律。这些规律基本上就是热力学、电化学与化学动力学以及输运现象的定律，它们构成了本书 A、 $B$ 和 C 部分。这正是基于物理原理为稳态或瞬态过程建立系统模型的方法。将更完整的模型线性化，便可径直建立阻抗模型。可处理的物理模型的复杂程度大概没有上限。本章涉及多个系统，包括：

1. 如图 18.4 所示的圆盘电极，圆盘周围是绝缘平面，远处设有对电极。就第一个例子而言，假设电解质溶液搅拌得非常充分，因而不存在浓度梯度。这种溶液相当于一个电阻，但构成的是分布参数系统——电极各部分并不等效，因为有些部分向远处的对电极输送电流比另一些部分更容易。

![Figure 24.1: Equivalent circuit with, from left to right, a power source, a rectifier, a capacitor, a resistor, an inductor, another capacitor, and a DC output.](images/Figure_24_1.png)

![Figure 24.2: Wave forms, with, from top to bottom, a 60-Hz sinusoidal alternating current (AC), direct current (DC) after half-wave rectification, DC after full-wave rectification, and DC at the outlet after some filtering.](images/Figure_24_2.png)

表面现象（第 7 章和第 8 章已讨论）被简化为带双电层电容的线性动力学。界面的等效电路如图 24.3 所示。

电阻代表电极动力学（采用线性动力学，见方程 8.7），电容则代表双电层，其电容为常数。若动力学非常快，该电阻将为零。系统本身已是线性的，只是各元件并非简单相连。电流从电极各处流出，经电解质溶液流向对电极。[1]

2. 第二个例子是旋转圆盘电极，不过这里又加入了流体流动和浓度梯度。稳态行为在第 21 章讨论。然而，这个例子还要处理转速可按正弦规律变化、但变化幅度很小的情况。

复杂性分为三个层次：用交流振荡处理流体动力学速度分布，处理该流体动力学流动中的浓度分布，以及处理界面及其动力学和双电层电容。[2]

![Figure 24.3: Equivalent circuit of the interface, showing a resistor for electrochemical kinetics in parallel with a capacitor for the double-layer capacity.](images/Figure_24_3.png)

3. 第 22 章讨论了复杂程度各异的多孔电极，这在电化学储能（电池）中有重要应用。有一个复杂的计算机程序（在网站 http://www.cchem.berkeley.edu/jsngrp/ 上称为 dualfoil）可用于处理锂、锂离子和镍/金属氢化物电池的放电与循环。同样，把这个基于详细物理定律的程序改造为阻抗计算程序也很容易。[3]（这项工作已在同一网站上完成。）

为满足从稳态出发的要求，应在开路状态下对电池施加交流扰动。然而，显然只有在电池因其放电过程而在单个交流周期内不发生显著变化的频率范围内，阻抗结果才有意义。这类限制同样适用于腐蚀体系或任何最终会退化的体系的阻抗建模。

这种阻抗建模的通用做法（或关键）是把物理模型中出现的一切物理量都表示成稳态部分与正弦变化部分之和。对于圆盘的转速 $\overline{\Omega}$，

$$
\Omega = \overline{\Omega} + \Delta\Omega\,mathrm{Re}\lbrace \exp (j\omega t)\rbrace, \tag{24.1}
$$

其中 $\omega$ 是叠加在稳态转速 $\overline{\Omega}$ 上的变化的角频率， $j$ 是 −1 的平方根。因此，存在一个转动频率和一个叠加变化的频率。由于扰动幅值 $\Delta\Omega$ 很小，系统是线性的，所以系统的所有部分都以同一频率 $\omega$ 变化。于是，例如溶液中任意一点的电位为

$$
\Phi = \overline{\Phi}(r, z) + \mathrm{Re}\lbrace \tilde{\Phi}(r, z)\exp (j\omega t)\rbrace. \tag{24.2}
$$

$\tilde{\Phi}$ 一般是取决于位置的复数量。这种复数表述方式比另一种同样正确却更繁琐的做法更便于处理，后者要把各量的幅值和相位角都表示为位置的函数。尽管 $\tilde{\Phi}$ 是复数，像 $\overline{\Phi}$ 这样的量仍是实数；这正是方程 24.1 中取实部的原因。

由于系统是线性的，一次只需处理一个频率 $\omega$。使扰动的幅值 $\Delta\Omega$ 保持很小，系统即可在稳态附近线性化。在某些情形下，外加电位和转速可以同时变化。只要两种扰动都保持很小，它们就不会相互干扰。

## 24.1 圆盘电极上的频率色散

嵌在绝缘平面中的圆盘电极，其物理模型以第 7、8、18 章为基础。溶液中的电位满足拉普拉斯方程

$$
\nabla^{2}\Phi = 0. \tag{24.3}
$$

远离圆盘电极处，取电位为零。

$$
\Phi \rightarrow 0\quad\text{as}\quad r^{2} + z^{2} \rightarrow \infty, \tag{24.4}
$$

其中 $r$ 和 $z$ 是圆柱坐标。在绝缘平面上，电位梯度的法向分量为零。

$$
\frac{\partial\Phi}{\partial z} = 0\quad\text{at}\quad z = 0,\ r > r_{0}. \tag{24.5}
$$

在电极表面上，电流密度的法向分量与电位有关，其中既有动力学分量，也有电容分量。

$$
i_{n} = -\kappa \frac{\partial\Phi}{\partial z} = C\frac{d(V - \Phi_{0})}{d t} + (\alpha_{a} + \alpha_{c})\frac{i_{0}F}{R T}(V - \Phi_{0})\quad\text{at}\quad z = 0,\ r < r_{0}. \tag{24.6}
$$

动力学部分已由更一般的 Butler–Volmer 方程线性化得到。

如前一节所述，所有变量，如 $\tilde{i}_{n}, \tilde{\Phi}$ 和 $\tilde{V}$ ，都需要被视为复变量的实部，如

$$
V = \overline{V} + \mathrm{Re}\lbrace \tilde{V}\exp (j\omega t)\rbrace. \tag{24.7}
$$

为得到交流问题，需将方程 24.2 代入方程 24.3 至 24.6。于是 $t$ 被替换为 $\omega$，而 $\omega$ 一次只有一个取值。物理模型中的每个方程都会在阻抗模型中产生三个方程：一个对应稳态问题（以 $\overline{\Phi}$ 为例，已在第 18.3 节中处理），另外两个分别对应瞬态方程的实部和虚部；再从后两者中消去 $exp(j\omega t)$。

例如，代入方程 24.6 可得（以下均取 $z = 0$ 和 $r < r_{0}$）

$$
\tilde{i}_{n} = -\kappa\frac{\partial \overline{\Phi}}{\partial z} = (\alpha_{a} + \alpha_{c})\frac{i_{0}F}{R T}(\overline{V} - \overline{\Phi}_{0}), \tag{24.8}
$$

以及

$$
\tilde{i}_{n} = -\kappa\frac{\partial \tilde{\Phi}}{\partial z} = j\omega C(\tilde{V} - \tilde{\Phi}_{0}) + (\alpha_{a} + \alpha_{c})\frac{i_{0}F}{R T}(\tilde{V} - \tilde{\Phi}_{0}). \tag{24.9}
$$

物理问题中的时间导数由变量的复数部分乘以 $j\omega$ 代替。最后一个方程的实部和虚部表明：$C(\tilde{V} - \Phi_{0})$ 的实部出现在虚部方程中，而 $C(\tilde{V} - \Phi_{0})$ 的虚部出现在实部方程中。因此，这两个方程是耦合的。

稳态部分与第 18.3 节已求解的稳态部分相同，圆盘上的电流分布如图 18.5 所示。若采用原始的 Butler–Volmer 方程 16.10，稳态问题将是非线性的，Tafel 动力学下圆盘电极上的电流分布则见图 18.6。作为给学生的练习：为 Butler–Volmer 动力学建立相应的阻抗问题（但仍保留方程 24.3 至 24.5），在第 18.3 节对问题稳态部分所作处理的基础上加以推广，同时把方程 24.6 或其推广形式在稳态解附近线性化，从而得到一个仍然是线性的交流问题。（见习题 24.1。）

交流问题的求解仍相对简单。控制微分方程来自方程 24.3。对于圆盘电极的这种几何形状，有三种适用的数学方法。[4] 常用的是分离变量法，Hankel 变换和叠加积分则是另外两种方法。阻抗问题通常可以用与求解其稳态部分相同的解法来处理。尽管阻抗问题是线性的，但它仍需以稳态部分的解为基础。

本分析的主要结果是由圆盘电极和溶液构成的系统的阻抗。通常并不需要求出溶液中电位实部和虚部的详细分布，甚至可能也不需要电极上 $\tilde{i}_{n}$ 的复数分布。该系统的复阻抗可定义为

$$
Z = \tilde{V}/\tilde{I} = R_{eff} + \frac{1}{j\omega\pi r_{0}^{2}C_{eff}}, \tag{24.10}
$$

这可以看作电阻 $R_{eff}$ 与电容 $\pi r_{0}^{2}C_{eff}$ 的串联。 $R_{eff}$ 既包括溶液电阻，也包括界面动力学的贡献。 $C_{eff}$ 具有双电层电容的单位（ $F/m^{2}$ ）。不过， $R_{eff}$ 和 $C_{eff}$ 最好被视为有效值：它们反映动力学、双电层电容和溶液电阻所起的作用，同时又计及界面与电解质溶液之间复杂的几何关系。要得到这一结果必须经过上述分析。 $R_{eff}$ 和 $C_{eff}$ 一般随频率 $\omega$ 变化，因此它们并不代表简单的电阻元件和电容元件。

可用无量纲数群表示 $4\kappa r_{0}R_{eff}$ 和 $C/C_{eff}$ 如何随 $\Omega = \omega Cr_{0}/\kappa$ 和 J $= (\alpha_{a} + \alpha_{c})i_{0}Fr_{0}/R T\kappa$ 变化。前者是系统电阻与一次电流分布下电阻 $1/4\kappa r_{0}$ 之比（见方程 18.9），后者是双电层电容 C 与相应有效值之比。对于线性动力学，这些量取决于第 18.3 节定义的参数 J 和无量纲频率 $\Omega = \omega Cr_{0}/\kappa$。

当 J 为零时，不发生电化学反应。此时在低频下，双电层电容是电流流动的主要阻碍，电流密度均匀但呈电容性， $C/C_{eff} = 1$ ，而 $4\kappa r_{0}R_{eff}$ 为 1.081，该值对应于电流密度均匀时的电阻。在高频下，圆盘上的电流密度趋近一次分布， $4\kappa r_{0}R_{eff}$ 趋于 1， $C/C_{eff}$ 则趋于无穷大。在一次分布下，对电流流动的阻碍完全来自溶液。

当 J 不为零时，低频行为趋近第 18.3 节所讨论的二次电流分布的相应行为。电流分布变为图 18.5 给出的分布。 $C/C_{eff}$ 变为零， $4\kappa r_{0}R_{eff}$ 则趋近于 J 取相应值时的数值。在高频下，电容电流密度再次趋近一次分布， $4\kappa r_{0}R_{eff}$ 趋近于 1， $C/C_{eff}$ 趋于无穷大，与 J 为零时的情况大体相同。

当趋近一次电流分布时，圆盘边缘附近的小区域内电流密度变得非常大，其值由方程 18.8 给出，并在图 18.5 中表现为 J 趋于无穷大时的极限。参考文献 [1] 对 $\omega Cr_{0}/\kappa$ 的大值作了奇异摄动分析，把圆盘的边缘区域与远离边缘的区域分开处理。由此得到渐近行为

$$
C/C_{eff} \rightarrow 0.563 + 0.25\ln (\overline{\Omega})\quad\text{as}\quad \overline{\Omega} \rightarrow \infty. \tag{24.11}
$$

图 24.4 给出了该渐近线以及 $\omega Cr_{0}/\kappa$ 取有限值时的一些计算值。

Nişancıoğlu 和 Newman[5] 处理了一个类似的系统，其中对圆盘电极施加恒定电流或恒定电位。他们给出了电流分布如何偏离一次分布，尤其是在短时间内。他们还处理了高交换电流密度下的稳态问题。Smyrl 和 Newman[6] 考察了 Tafel 动力学可视为 Butler–Volmer 方程有效近似的高电流密度情形。Tribollet 等[8] 描述了一种由低频段的阻抗数据测定反应物种扩散系数的方法。

![Figure 24.4: Frequency dependence of apparent capacity on a smooth disk in the absence of faradaic reactions.](images/Figure_24_4.png)

## 24.2 圆盘电极的调制流动

第 15.4 节讨论了旋转圆盘上的流体流动。这是一种复杂的流动，带有几分龙卷风式的旋转运动。旋转的圆盘带动相邻流体层沿角向一起旋转。这种流动的向心力使流体产生离开轴线的径向流动，同时出现朝向圆盘的轴向流动，以补充沿径向流出的流体。这种流动在许多应用中都有意义，因为它可以被精确计算，而且朝向圆盘的流动只取决于到圆盘的距离，与径向和角向无关。这为测定扩散系数、研究非均相反应的动力学提供了手段。

Tokuda 等[7] 提出了当时一种新的阻抗技术：对圆盘的转速施加微小扰动，如方程 24.1 所示。角速度的变化会引起电流或电位的变化，这些变化同样是周期性的，因而容易测量。原有理论把流动视为按瞬时转速处于准稳态，这一处理在 $p = \omega/\Omega$ 较小时给出良好结果，但在较大时理论与实验之间的偏差变得明显。本章至此所述的方法可以解决这一问题。

流体流动。——第 15.4 节说明了如何用 von Kármán 变换把流体动力学的控制方程化为关于到圆盘距离 $z$ 的四个常微分方程。结果表明，转速 $\overline{\Omega}$ 作正弦变化的瞬态流动仍可借助 von Kármán 变换化为常微分方程，只是现在还要计入速度对时间的相应导数。对 $v_{r}$ 、 $v_{\theta}$ 、 $v_{z}$ 以及动压 P 等全部变量的处理，显示了阻抗方法的威力。按参数 $\Delta\Omega/\Omega$ 展开，除得到四个稳态方程 15.26 外，还得到四个关于速度扰动和动压扰动的复方程。后四个方程又给出关于实部和虚部的八个方程。

边界条件 15.17 也按同样方式处理，只需把 $\overline{\Omega}$ 用方程 24.1 替换。由此得到的扰动量的常微分方程是线性、耦合的，可用本书附录 C 详述的方法求解。这些方程中还用到通过求解非线性方程得到的稳态速度函数。

即方程 15.26（连同边界条件 15.27），如第 15.4 节所述。另见图 15.2 和习题 24.2。

对于问题的后续部分，最有用的是靠近圆盘的速度分布，特别是 $v_{z}$ 的分布，因为电化学系统中遇到的施密特数 Sc 通常较高，扩散层一般很薄（见第 17.5 节和 17.6 节）。必要的信息可在原始文献中找到。[2]

传质应用。——扩散层中关键物种的浓度由非稳态对流扩散方程 17.2 控制。

$$
\frac{\partial c_{i}}{\partial t} + v_{z}\frac{\partial c_{i}}{\partial z} = D_{i}\frac{\partial^{2}c_{i}}{\partial z^{2}}. \tag{24.12}
$$

这适用于含大量支持电解质的溶液，也可用于二元电解质（见方程 11.21）。假设 $v_{z}$ 已知，并由前面的分析给出。又假设圆盘是均匀可及的，因为 $v_{z}$ 与 $r$ 无关，故 $\tilde{i}_{n}$ 均匀， $\overline{c}_{i}$ 只依赖于 $z$。于是电位 $\tilde{\Phi}$ 的径向依赖可以忽略。见第 21 章。

方程 24.12 在 $c_{i}$ 中是线性的，但在扰动幅度上是非线性的，因为 $\overline{v}_{z}$ 和 $\overline{c}_{i}$ 都具有交流部分。因此，在线性化后，问题的交流部分为

$$
j\omega \tilde{c}_{i} + \overline{v}_{z}\frac{\partial \tilde{c}_{i}}{\partial z} + \tilde{v}_{z}\frac{\partial c_{i}}{\partial z} = D_{i}\frac{\partial^{2}\tilde{c}_{i}}{\partial z^{2}}. \tag{24.13}
$$

$\overline{c}_{i}$ 按第 17 章的方法确定。 $\tilde{i}_{n}$ 可介于零与极限电流密度之间。 $\overline{c}_{i}$ 的边界条件取为

$$
\overline{c}_{i} = \tilde{c}_{i,0}\quad\text{at}\quad z = 0\quad\text{and}\quad \tilde{c}_{i} \rightarrow 0\quad\text{as}\quad z \rightarrow \infty. \tag{24.14}
$$

本小节的目标是把 $\tilde{c}_{i,0}$ 与 $\partial \tilde{c}_{i}/\partial z|_{z=0}$ 联系起来，以便下一小节讨论界面和流体动力学阻抗。

所涉及的参数已通过引入变量 $\zeta = z\sqrt{\overline{\Omega}/\nu}$ 而得到简化，该变量本质上是轴向距离 $z$ 与流体动力学边界层厚度之比。微分方程中引入了扩散系数，因此施密特数 Sc $= \nu/D_{i}$ 成为一个参数。对于传质问题，宜将 $\zeta$ 替换为

$$
\xi = \varsigma\left( \frac{a\nu}{3D_{i}} \right)^{1/3}, \tag{24.15}
$$

该量本质上是 $z$ 与扩散层厚度之比（比较习题 17.3）。因此， $\overline{c}_{i}$ 取决于 $c_{i,\infty} - \tilde{c}_{i,0}$、$\mathrm{Sc}$ 和 $\xi$。

由于方程 24.13 对 $\tilde{c}_{i}$ 是线性的，可以先求出齐次方程的解（即去掉含 $\tilde{c}_{i}$ 的项）。这称为对流 Warburg 问题，文献中已有讨论。其中一个齐次解记为 $\theta(\xi, \mathrm{Sc})$。然后通过降阶即可得到非齐次方程的一个特解。

参考文献 [2] 通过把结果写成如下形式来处理这些问题

$$
\frac{d\tilde{c}_{i}}{d\xi}|_{\xi=0} = \tilde{c}_{i,0}\theta'(0) + \frac{\Delta\Omega}{\overline{\Omega}}\frac{d c_{i}}{d\xi}|_{\xi=0}W, \tag{24.16}
$$

其中 $\theta'(\xi) = d\theta/d\xi$，$W$ 是一个已定义的量。$\theta'(0)$ 和 $W$ 都取决于 $\mathrm{Sc}$ 和 $p = \omega/\overline{\Omega}$，并在参考文献 [2] 中以表格列出。$\tilde{c}_{i,0}$ 与 $d\tilde{c}_{i}/d\xi|_{\xi=0}$ 之间的这一关系，是揭示问题第三部分界面行为所必需的。

电化学应用。——界面行为的具体细节尚未引入。参考文献 [2] 采用了铁氰化物和亚铁氰化物的电化学氧化还原反应

$$
\mathrm{Fe(CN)_{6}^{3-}} + \mathrm{e^{-}} \rightarrow \mathrm{Fe(CN)_{6}^{4-}} \tag{24.17}
$$

以及双电层电容。反应本身相当容易进行，该体系也已有充分研究，包括溶液的输运性质。稳态电流密度可处于阳极极限电流与阴极极限电流之间的任意位置。

要在此处正确处理该问题，需先假定支持电解质大量过量，求出稳态浓度分布。针对稳态电流，需确定表面（ $z = 0$ ）处两种微量离子的浓度以及双电层电容 C。

这些稳态结果为流体动力学调制提供了基础。表面上的边界条件可以写作

$$
i_{n} = i_{f} + i_{c}, \tag{24.18}
$$

其中

$$
i_{f} = i_{0}\left[ \frac{c_{4,0}}{c_{4,\infty}}\exp ( \frac{\alpha_{a}F\eta}{R T} ) - \frac{c_{3,0}}{c_{3,\infty}}\exp ( \frac{-\alpha_{c}F\eta}{R T} )\right] \tag{24.19}
$$

和

$$
i_{c} = C\frac{d(V - \Phi_{0})}{d t} \tag{24.20}
$$

分别是电极表面总电流密度的法拉第部分和电容性部分。总过电位 $\eta$ 是表面过电位与浓差过电位之和；参见习题 20.4 和方程 21.4。

$$
\eta = V - \Phi_{0} - U_{\infty}, \tag{24.21}
$$

其中 $U_{\infty}$ 是反应在本体条件下的开路电位， $\overline{\Phi}_{0}$ 是把溶液本体中的电位外推到表面 (如同不存在浓度变化) 所得到的电位。( $\overline{\Phi}_{0}$ 本应像第 21 章那样加上波浪号，但那样会与表示偏离稳态值的交流量的波浪号相混淆。)方程 24.19 可显式给出产物离子与反应物离子的反应级数，并使 $i_{0}$ 和 $U_{\infty}$ 可作为常数，因为它们是在 (稳态) 本体浓度下求值的。其使用应限于支持电解质过量的溶液。参考文献 [2] 的作者引入了 $\tilde{i}_{n}R$ 项，以防在测量 $\tilde{V}$ (相对于 $\overline{\Phi}_{0}$ ) 时计入了部分溶液电阻。

如方程 24.18 那样区分法拉第电流与电容性电流的能力，已受到质疑。参见第 8 章参考文献 [8～11] 中方程 8.70 下面两段的讨论。此处可暂不考虑这一问题。

电极表面的边界条件还包括反应物和产物离子的通量密度与法拉第电流密度之间的关系：

$$
-D_{i}\frac{\partial c_{i}}{\partial z}|_{z=0} = -\frac{s_{i}i_{f}}{n F}, \tag{24.22}
$$

其中 $s_{i}$ 和 $n$ 是单电极反应中涉及的化学计量系数和电子数 (参见方程 16.8)。

进一步假设 $\overline{\Phi}_{0}$ 和 $\tilde{i}_{n}$ 在圆盘表面上均匀。若要像第 21 章那样考虑它们的变化，将相当复杂。方程 24.22 中电迁移对通量密度的贡献也被忽略，这与支持电解质过量的假设一致；同时还忽略了反应物和产物的双电层吸附。

既然已陈述了电极表面的边界条件及其假设，就可以按本章的方式继续，即把方程 24.2 代入各变量，对所有相关方程线性化，并区分这些方程的稳态部分与 AC 部分。这涉及 $c_{i,0}$ 和 $d\tilde{c}_{i}/d z|_{z=0}$ ；这两个量之间的关系以及它们与流体动力学和对流扩散的关系已在前一小节中建立 (参见方程 24.16)。

这里作了一些必要的近似，例如忽略 $\overline{\Phi}_{0}$ 的径向变化。为对流体动力学调制理论进行实验验证，还采用了其他一些近似，包括使用支持电解质和只考虑单一电化学反应。仍可引入相当高的复杂性。为验证理论并揭示某些本质，可以研究像铁氰化物/亚铁氰化物这样的易进行反应，使表面过电位相比浓差过电位可以忽略。

在本节中，被调制的是圆盘转速。也可以改为调制电极电位或电流 (甚至可在不同的频率下)。这里的恒电位控制是指 $\tilde{V} = 0$，并以 $\tilde{i}_{n}$ 测量响应；恒电流控制则指 $\tilde{i}_{n} = 0$，并以 $\tilde{V}$ 测量响应。这里电化学反应涉及两种物种，可以通过把稳态电极电位设得很正或很负来只关注其中之一。图 24.5 给出恒电流控制下、极限电流一半处的实测响应：A 部分为响应的相位角， $B$ 部分为响应的幅值除以极低频率下的幅值。(图注：支持电解质为 $1\,\text{M}$ KCl，Sc $= 1200, \Omega = 120\,\text{rpm}$ ；(a) 相移与无量纲频率，(b) 归一化振幅与无量纲频率。)

![Figure 24.5: Comparison between the theoretical curve from equation 24.23 and the experimental data in galvanostatic mode. The data were obtained with the $\mathrm{Fe(CN)_{6}^{3-}}/\mathrm{Fe(CN)_{6}^{4-}}$ system at $\tilde{i}_{n} = 0.5\,i_{\lim}$. Supporting electrolyte is $1\,\text{M}$ KCl, $\mathrm{Sc} = 1200$, $\overline{\Omega} = 120\,\text{rpm}$. (a) phase shift versus dimensionless frequency, (b) normalized amplitude versus dimensionless frequency.](images/Figure_24_5.png)

值得注意的是，理论与实验能够相互吻合，即使幅值降低到原来的 1/2000。用于表示理论的方程为

$$
\frac{\tilde{V}}{\Delta\Omega} = -\tilde{i}\frac{Z_{D}}{\overline{\Omega}}W, \tag{24.23}
$$

其中

$$
Z_{D} = \frac{-R T}{(n F)^{2}}\sum_{i=3}^{4}\frac{s_{i}^{2}\delta_{i}}{\tilde{c}_{i,0}D_{i}\theta_{i}'(0)} \tag{24.24}
$$

是快速动力学下的扩散或对流 Warburg 阻抗近似，其中 W 和 $Z_{D}$ 是在假定两个扩散系数相等的条件下求出的。

$$
\delta_{i} = \sqrt{\frac{\nu}{\overline{\Omega}}}\left( \frac{3D_{i}}{a\nu} \right)^{1/3}. \tag{24.25}
$$

## 24.3 电池用多孔电极

电池体系通常利用多孔电极来促进固相与电解液之间的接触 (参见第 22 章)。电化学反应为电池放电提供能量，但会引起组成乃至形貌的变化。此外，还可能存在双电层充电、温度变化与传热。电池模型从简单的等效电路到对化学与物理过程 (包括热效应) 的描述不等。本章要说明的是，几乎任何用于描述电池放电与退化的模型都可以稍加修改来处理阻抗现象。(阻抗测量通常围绕开路状态施加扰动，以避免 Kramers-Kronig 关系适用条件方面的问题，详见下一节。)

阻抗测试相对而言是非侵入性的，可以在不破坏电池的前提下揭示有关电池及其性质的丰富信息。这类数据最好用相当完整的物理与化学模型来解释，因为响应的变化可以与模型中的具体因素相联系。阻抗测量的另一用途是检测并解释电池随老化而发生的变化，这普遍适用于腐蚀与退化体系。变化本身可以从随时间的测量中检测出来，但若采用仅能拙劣地 (或以不确定的方式) 反映实际体系的电阻-电容模型，其解释就会打折扣。

锂离子电池、镍/金属氢化物电池和铅酸电池的模型已建立得相当详细，可纳入众多特征来描述固相与溶液相中的扩散、反应的化学计量关系、同时发生的多个反应等。借助这些模型，可以更准确地再现放电行为、加深理解，并运用阻抗方法。把阻抗分析纳入模型的步骤十分直接：如方程 24.2 那样，把所有量表示为稳态部分与小幅交流扰动之和，并代入模型方程，包括任何可能反映浓度变化、活性物质消耗、双电层充电和产热的瞬态项；将方程线性化，使其由一个 (可能非线性的) 稳态部分和一个线性交流部分表示。若放电的非线性问题是按适当方法对非线性项迭代、并具有二次收敛性 (见附录 C) 求解的，则交流部分的矩阵很容易由求解放电行为所用的矩阵得到。由于现在每个被处理的物理量都有实部和虚部，该矩阵由四个子矩阵组成：左上和右下子矩阵与迭代非线性项时所用的相同，可认为它们分别描述所有实部如何影响其他实部 (左上子矩阵) 以及所有虚部如何影响其他虚部；时间导数产生含 $j\omega$ 的项，正如从方程 24.6 到 24.9 的过程，它们填充另外两个子矩阵，描述虚部如何影响所有实部，反之亦然。

在运行计算机程序时，首先求解稳态部分，必要时对非线性项进行迭代。该稳态部分与频率 $\omega$ 无关，但若问题是非线性的，就必须用这一稳态部分来求解 AC 部分的线性方程。习题 24.1 有助于理解其工作方式。随后，始终使用同一稳态部分，逐一频率地走完整个所需的频率范围。

参考文献 [3] 更详细地讨论了这一过程，并给出锂离子电池的实例。该模型用浓溶液理论处理二元电解质 (见第 12 章)，并考虑欧姆电位降、包括双电层充电在内的电荷传递过程、表面膜、活性材料球形颗粒内部的扩散 (包括多种粒径和不同材料，如 $\mathrm{Li}_{y}\mathrm{CoO_{2}}$ 与 $\mathrm{Li}_{y}\mathrm{Mn_{2}O_{4}}$ 混合)、电荷守恒以及孔隙中的径向扩散。(其中某些特征可能尚未纳入阻抗分析，因为程序是按需修改的，而阻抗未必是重点。)

图 22.6 给出 $\mathrm{Li}/\mathrm{PEO}_{18}\mathrm{LiCF_{3}SO_{3}}/\mathrm{Li}_{y}\mathrm{TiS_{2}}$ 体系阻抗响应的复阻抗图 (详见参考文献 [3])，其中 $\mathrm{Li}_{y}\mathrm{TiS_{2}}$ 材料的固相扩散系数取了多个不同值。基准情形以圆圈为符号。频率从右上方开始，向左下方升高，最终落在实轴上。注意单位 ( $\Omega-cm^{2}$ ) 反映了建模与放大时真正重要的是体系的单位面积。可以把该阻抗理解为电位 $\tilde{V}$ 除以电流密度 $\tilde{i}_{n}$ 。

高频区有一个特征半圆，与动力学和界面电容有关 (见图 24.3 和习题 24.3)。向低频方向，曲线转向右上方，反映出扩散效应以及活性物质在交流扰动所覆盖的电位范围内容量有限。

研究阻抗的人习惯于识别这类复阻抗图上的某些特征。然而，沿曲线移动时，图上并不能清楚显示频率是多少，因而损失了一些信息。另一种表示是 Bode 图，其中阻抗的模与频率 $\omega$ 均按对数标度作图；并在配套的图上把复数的相位角对频率的对数作图。图 24.5 即为 Bode 图的一例。所有信息都清晰可见，但应记住：角度是由某点向原点所连线在复平面上的角度，而不是复阻抗图 (图 24.6) 上曲线的切线。

不同过程的时间常数或特征频率 (如双电层电容与扩散) 可能相差很大，因此它们会出现在图的不同部位。两个电极的效应可能彼此叠加，而在实际电池中很难插入参比电极。模型在这方面很有帮助，因为可以改变参数来观察不同效应在图上出现的位置。

参考文献 [3] 更深入地探讨了一个有意思的问题：通过考察计算得到的阻抗谱，能多好地检测出固态扩散系数的值？模型中输入一个确定值，能否从结果中把它反演出来？该文考察了文献中提出的三种方法，以检验实验所能期望的精度。随着 $D_{s}$ 增大，它不再是限制因素，也就无法由阻抗数据准确反演；然而，即使在较小的 $D_{s}$ 值下，体系的有限容量等其他因素也可能使结果模糊不清。

参考文献[9]探讨了在用解析模型表征复杂现象时，其适用范围的极限。该方法首先考虑单个球形颗粒中的瞬态扩散过程，然后在此基础上引入表面膜效应。单个这样的颗粒的阻抗响应可以被认为是用于构建多孔电极和最终具有两个多孔电极和隔膜的系统的构建块。作者发现，他们可以在构建完整系统并考虑孔隙溶液中的欧姆电位降的情况下，仍然得到解析解；然而，他们未能将孔隙溶液中的瞬态扩散效应纳入模型（而这一效应在文献[3]的计算机分析中已被考虑）。

![Figure 24.6: Dependence of the impedance response on the diffusion coefficient Ds in the positive-electrode material LiyTiS2.](images/Figure_24_6.png)

de Levie[10] 对粗糙电极和多孔电极的色散效应给出了早期而完整的处理。其中一个特征是：多孔电极往往使相位角减半。参考文献 [3] 指出，计算机模型未必表现出这种相位角减半，因为该模型虽然包含了轴向扩散，却未包含径向或垂直于孔隙方向的扩散。

## 24.4 Kramers-Kronig 关系式

Jakšić 和 Newman[11] 旨在表明 Kramers-Kronig (K-K) 关系适用于描述阻抗行为，并利用这些关系把 24.1 节中的有效电阻 ( $R_{eff}$ ) 和有效双电层电容 ( $C_{eff}$ ) 计算为频率的函数，从而说明该理论及其结果与 K-K 关系的一致性。物理学中的因果性原理导致电极体系的阻抗在频率平面的下半平面内解析。因此，若把单极点 $\omega_{0} = \omega$ 排除在积分区域之外，则函数 $(Z(\omega_{0}) - Z_{\infty})/(\omega_{0} - \omega)$ 在任意闭合围道 C 内处处解析，沿 C 的围道积分因而为零。当围道的一部分是无穷远处的半圆时，沿该半圆的积分同样为零。这些基本性质是应用 Kramers-Kronig (K-K) 关系的主要前提。[12-14] 于是，借助 K-K 关系，可由有效电阻求有效双电层电容，反之亦然，同时避免了被积函数奇异性带来的困难。

围绕整个轮廓 C 的积分导致 [14]

$$
\int_{-\infty}^{\infty} \frac{Z(\omega_{0}) - Z_{\infty} - j\sigma/\omega_{0}}{\omega_{0} - \omega} d\omega_{0} + \pi j[Z(\omega) - Z_{\infty} - j\sigma/\omega] = 0, \tag{24.26}
$$

其中积分取柯西主值。第二项由 $\omega = \omega_{0}$ 处的柯西积分公式给出。引入 $Z_{\infty}$ 与 $\sigma$ 项，是为了使被积函数在零频和无穷远处都具有良好行为；即使对于电阻、电容这样的简单元件，这也是必要的。

对于电极阻抗，上述方程可拆分为两个 Kramers-Kronig 关系：

$$
Z_{r}(\omega) - Z_{\infty} = \frac{-1}{\pi} \int_{-\infty}^{\infty} \frac{Z_{i}(\omega_{0}) - \sigma/\omega_{0}}{\omega_{0} - \omega} d\omega_{0}, \tag{24.27}
$$

以及

$$
Z_{i}(\omega) = \frac{1}{\pi} \int_{-\infty}^{\infty} \frac{Z_{r}(\omega_{0}) - Z_{\infty}}{\omega_{0} - \omega} d\omega_{0} + \frac{\sigma}{\omega} , \tag{24.28}
$$

并且认识到阻抗的实部和虚部分别是频率的偶函数和奇函数，由此可得到在正频率区间上积分的表达式。

$$
Z_{r}(\omega) - Z_{\infty} = \frac{-2}{\pi} \int_{0}^{\infty} \frac{\omega_{0}Z_{i}(\omega_{0})}{\omega_{0}^{2} - \omega^{2}} d\omega_{0}, \tag{24.29}
$$

和

$$
Z_{i}(\omega) = \frac{2\omega}{\pi} \int_{0}^{\infty} \frac{Z_{r}(\omega_{0}) - Z_{\infty}}{\omega_{0}^{2} - \omega^{2}} d\omega_{0} + \frac{\sigma}{\omega} . \tag{24.30}
$$

由于第一个方程的左边是阻抗的实部，而积分号下是虚部，该式允许由整个频率范围内的阻抗虚部算出给定频率 $\omega$ 处的实部；第二个方程则相反。这种由一个量算出另一个量的能力，与 Gibbs-Duhem 方程 (见方程 2.36) 有些类似——由 (单一溶质的) 活度系数数据可以算出渗透系数，反之亦然。不同之处在于，K-K 关系本质上是积分关系，而 Gibbs-Duhem 关系是在一点上成立的微分关系。K-K 关系可用作实验阻抗数据的一致性检验，正如 Gibbs-Duhem 方程可用作二元体系两组分化学势的一致性检验。同样，仅凭其中一个量即可算出另一个量。这两类做法在科研中都有应用。

K-K 关系相当普遍：只要存在稳态，它就适用于任何物理体系。燃料电池在稳态下运行时可以使用；而放电条件下的电池没有稳态。K-K 关系会自动适用于任何围绕稳态作扰动的、物理上合理的模型。因此，24.1 节的分析是有效的，因为它基于物理模型。

使用等效电路模型的一个主要而隐含的原因，也许在于它们能保证所得阻抗满足 K-K 关系。另一方面，若分别对阻抗的实部和虚部作经验拟合，通常不能指望其满足 K-K 关系。

有时 (如 Kramers 与 Kramer 各自独立完成的早期工作)，阻抗函数的一部分比另一部分更易测量。此时 K-K 关系就提供了计算缺失函数的手段。电导率与介电常数对应同一物理量的实部与虚部，其中一个比另一个更易测量。

总的结论是：阻抗数据应当满足 K-K 关系，而 K-K 关系可用作数据一致性的检验。

参考文献 [11] 的其余部分以直接的方式处理积分中的奇异性。由于

$$
\int_{0}^{\infty} \frac{d\omega_{0}}{\omega_{0}^{2} - \omega^{2}} = 0, \tag{24.31}
$$

上述关系可以改写，以避免 $\omega_{0} = \omega$ 处的奇点。

$$
Z_{r}(\omega) - Z_{\infty} = \frac{-2}{\pi} \int_{0}^{\infty} \frac{\omega_{0}Z_{i}(\omega_{0}) - \omega Z_{i}(\omega)}{\omega_{0}^{2} - \omega^{2}} d\omega_{0}, \tag{24.32}
$$

并且

$$
Z_{i}(\omega) = \frac{2\omega}{\pi} \int_{0}^{\infty} \frac{Z_{r}(\omega_{0}) - Z_{r}(\omega)}{\omega_{0}^{2} - \omega^{2}} d\omega_{0} + \frac{\sigma}{\omega} . \tag{24.33}
$$

## 习题

24.1 针对第 24.1 节的体系建立阻抗问题，但把边界条件 24.6 中的线性动力学替换为 Butler-Volmer 方程 8.6。讨论：对问题的稳态部分而言，这如何导致第 18.3 节所处理的稳态非线性问题，而对 AC 问题仍然是线性问题？稳态问题的解如何进入 AC 问题？

24.2 对旋转速度按方程 24.1 调制的旋转圆盘流动问题，给出完整而明确的问题表述。

(a) 你应该从什么方程开始？

答案：方程 15.18 用于物质平衡，方程 15.19 至 15.21 用于动量平衡。

(b) 你应该使用什么坐标系？(答案：圆柱坐标系，如第 15.4 节所述。)

(c) 应采用什么边界条件？(答案：方程 15.17。)

(d) 简述随后的步骤。(答案：把方程 24.2 代入所有变量所满足的方程和边界条件；按小参数 $\Delta\Omega/\Omega$ 展开这些方程，并略去二次及更高次项以线性化；把这些方程分为问题的稳态部分与瞬态部分。应当同时得到微分方程和边界条件。建议采用记号 $p = \omega/\Omega$，以及

$$
\begin{aligned}
v_{r} &= r\Omega F(\varsigma) + r\Delta\Omega\,\mathrm{Re}(\tilde{f}(\varsigma)\exp(j\omega t)), \\
v_{\theta} &= r\Omega G(\varsigma) + r\Delta\Omega\,\mathrm{Re}(\tilde{g}(\varsigma)\exp(j\omega t)), \\
v_{z} &= \sqrt{\nu\Omega}\,[H(\varsigma) + (\Delta\Omega/\Omega)\,\mathrm{Re}(\tilde{h}(\varsigma)\exp(j\omega t))], \\
\mathcal{P} &= \mu\Omega\,[P(\varsigma) + (\Delta\Omega/\Omega)\,\mathrm{Re}(\tilde{p}(\varsigma)\exp(j\omega t))],
\end{aligned}
$$

其中 $\varsigma = z\sqrt{\Omega/\nu}$。若遇到困难，可查阅原始文献。)

(e) 提出一个 BAND 图 (见附录 C)，说明如何把上述所有方程和边界条件纳入 BAND(j) 计算机程序。由于稳态问题可以 (通过对非线性项迭代) 先于 AC 问题求解，你可能需要绘制两个 BAND 图。你也可以只做一个：稳态问题的，或瞬态问题的——后者已有稳态解，只需选取一个或多个 $\omega$ (或 $p = \omega/\Omega$ ) 值依次计算。

24.3 把图 24.3 视为你要分析的整个体系，即把重点放在界面的阻抗 $[(\tilde{V} - \Phi_{0})/\tilde{i}_{n}]$ 上。方程 24.6 至 24.9 已提供了所需的全部内容。求出复阻抗的表达式，并证明它在复阻抗图上应呈现为半圆。半圆的直径是多少？半圆顶部的 (特征) 频率是多少？除表达式外，还要给出 $C = 10\,\mu\text{F/cm}^{2}$、 $i_{0} = 10^{-3} A/cm^{2}$ 和 $T = 298.15\,\text{K}$ 时该直径与频率的数值。设 $\alpha_{a} + \alpha_{c} = 1, r_{0} = 5\,\text{mm}$ 和 $\kappa = 0.2\,\text{S/cm}$ 。

24.4 利用方程 24.32 和 24.33 证明电阻器的阻抗没有虚部，而电容器的阻抗没有实部。$Z_{\infty}$ 和 $\sigma$ 项在分析中是否重要？

(a) 取电阻器阻抗的实部为 $R_{eff}$ ，用方程 24.32 计算阻抗的虚部。

(b) 取电容器阻抗的虚部为 $1/j\omega\pi r_{0}^{2}C_{eff}$ ，用方程 24.33 计算阻抗的实部。

## 符号说明

- $c_{i}$ 物种 $i$ 的浓度，$mol/cm^{3}$

- $C$ 双电层电容， $F/m^{2}$

- $C_{eff}$ 双电层电容 (有效值)， $F$

- $D_{i}$ 物种 $i$ 的扩散系数，$cm^{2}/s$

- $D_{s}$ 固体电池材料中的扩散系数， $cm^{2}/s$

- $F$ 法拉第常数， $96487\,\text{C}$/mol

- $F, G, H$ 无量纲速度分量

- $i$ 电流密度， $A/cm^{2}$

- $i_{c}$ 电容电流密度， $A/cm^{2}$

- $i_{f}$ 法拉第电流密度， $A/cm^{2}$

- $i_{lim}$ 极限电流密度， $A/cm^{2}$

- $i_{n}$ 法向电流密度， $A/cm^{2}$

- $i_{0}$ 交换电流密度， $A/cm^{2}$

- $I$ 电流或电流密度

- $j$ 为 -1 的平方根

- J $(\alpha_{a} + \alpha_{c})i_{0}Fr_{0}/R T\kappa$，无量纲交换电流密度

- $n$ 单个电极反应中涉及的电子数

- $p \omega/\Omega$

- P 动压， $N/cm^{2}$

- $r$ 径向距离， $\text{cm}$

- $r_{0}$ 圆盘半径， $\text{cm}$

- $R$ 通用气体常数， $8.3143\,\text{J/mol}$·$K$

- $R_{eff}$ 有效电阻， $\text{ohm}$

- $s_{i}$ 物种 $i$ 的化学计量系数

- Sc $= \nu/D_{i}$，施密特数（$\text{Schmidt number}$）

- $t$ 时间， $s$

- $U_{\infty}$ 本体组成下的开路电位， $V$

- $V$ 电极电位， $V$

- $v_{r}, v_{\theta,} v_{z}$ 速度分量， $\text{cm/s}$

- $z$ 轴向距离， $\text{cm}$

- $Z$ 阻抗， $\text{ohm}$

- $\alpha_{a}, \alpha_{c}$ 传递系数

- $\delta$ 无量纲平均电流密度

- $\delta_{i}$ 扩散层厚度， $\text{cm}$

- $\eta$ 总过电位， $V$

- $\theta$ 无量纲浓度

- $\kappa$ 电导率， $\text{S/cm}$

- $\mu$ 黏度，mPa·$s$

- $\nu$ 运动黏度， $cm^{2}/s$

- $\xi, \zeta$ 距电极的无量纲距离，参见方程 24.15

- $\sigma$ 电阻项

- $\overline{\Phi}$ 稳态电位， $V$

- $\overline{\Phi}_{0}$ 本体电位外推到表面处的值， $V$

- $\omega$ 叠加变化的频率， $\text{rad/s}$

- $\overline{\Omega}$ 转速（稳态值）， $\text{rad/s}$

- 下标、上标和特殊符号

- AC 交流电

- DC 直流电

- Re 实部

- Im 虚部

- overbar 表示稳态分量

- tilde 表示振荡分量

## 参考文献

1. John Newman, “Frequency Dispersion in Capacity Measurements at a Disk Electrode,” Journal of the Electrochemical Society, 117 (1970), 198-203.

2. Bernard Tribollet and John Newman, “The Modulated Flow at a Rotating Disk Electrode,” Journal of the Electrochemical Society, 130 (1983), 2016-2026.

3. Marc Doyle, Jeremy P. Meyers, and John Newman, “Computer Simulations of the Impedance Response of Lithium Recharageable Batteries,” Journal of the Electrochemical Society, 147 (2000), 99-110.

4. John Newman, “The Fundamental Principles of Current Distribution and Mass Transport in Electrochemical Cells.” Allen J. Bard, ed., Electroanalytical Chemistry (New York: Marcel Dekker, Inc., 1973), 6, 187-352.

5. Kemal Nişancıoğlu and John Newman, “The Short-Time Response of a Disk Electrode,” Journal of the Electrochemical Society, 121 (1974), 523-527.

6. William $H$. Smyrl and John Newman, “Current Distribution at Electrode Edges at High Current Densities,” Journal of the Electrochemical Society, 136 (1989), 132-139.

7. Bernard Tribollet, John Newman, and William $H$. Smyrl, “Determination of the Diffusion Coefficient from Impedance Data in the Low Frequency Range,” Journal of the Electrochemical Society, 135 (1988), 134-138.

8. Koichi Tokuda, Stanley Bruckenstein, and Barry Miller, “The Frequency Response of Limiting Currents to Sinusoidal Speed Modulation at a Rotating Disk Electrode,” Journal of the Electrochemical Society, 122 (1975), 1316-1322.

9. Jeremy P. Meyers, Marc Doyle, Robert $M$. Darling, and John Newman, “The Impedance Response of a Porous Electrode Composed of Intercalation Particles,” Journal of the Electrochemical Society, 147 (2000), 2930-2940.

10. Robert de Levie, “Electrochemical Response of Porous and Rough Electrodes,” in Paul Delahay, ed., Advances in Electrochemistry and Electrochemical Engineering (New York: Interscience Publishers), 6 (1967), pp. 329-397.

11. Milan $M$. Jakšić and John Newman, “The Kramers-Kronig Relations and Evaluation of Impedance for a Disk Electrode,” Journal of the Electrochemical Society, 133 (1986), 1097-1101.

12. $H$. A. Kramers, Physikalische Zeitschrift, 30 (1929), 522. Also Collected Scientific Papers (Amsterdam: North-Holland Publishing Co., 1956), $p$. 347.

13. $R$. de $L$. Kronig, “On the Theory of the Dispersion of X-Rays,” Journal of the Optical Society of America Review of Scientific Instruments, 12 (1926), 547-557.

14. $L. D$. Landau and $E. M$. Lifshitz, Electrodynamics of Continuous Media, Vol. 8, Course of Theoretical Physics (New York: Pergamon Press, 1960), pp. 256-284.
