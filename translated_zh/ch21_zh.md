# 第 21 章：低于极限电流下的电流分布

当电流低于极限电流、但已达到极限电流相当大的一部分时，必须考虑电极附近的浓度变化、与电极反应相关的表面过电位以及本体溶液中的欧姆电位降。这些问题在本质上比第 17 章和第 18 章所讨论的对流输运问题或电位理论问题更为复杂，而在后两类问题中，上述因素中的一个或多个可以忽略不计。

在许多电解池中，浓度变化仍局限于电极附近的薄扩散层，拉普拉斯方程也仍适用于这些扩散层之外的本体溶液。这意味着可以分别考察这些不同的区域。由于扩散层很薄，本体区实际上占据了由池壁和电极所围成的全部电解溶液区域。在该区域中，电位的确定须满足拉普拉斯方程，并与该区域边界上的电流密度分布相一致。在扩散层中，浓度的确定须满足输运方程的相应形式，壁面处的质量通量要与电极上的电流密度分布相适应，而远离电极处浓度趋近本体浓度。电极表面的电流分布与浓度必须自行调整，以与由本体区电位计算所得的过电位变化相符。因此，我们面对的是一个奇异摄动问题，两个区域的处理通过边界条件相互耦合。

扩散层很薄，这还使得可以把电池电位的不可逆部分分解为表面过电位、浓差过电位与溶液中欧姆电位降之和（见第 1.6 节）。表面过电位已在第 1.3 节、第 16.2 节和第 8 章中定义并讨论，它通过极化方程 16.9 与电极表面的浓度和电流密度相联系。除非电极上的浓度和电流密度均匀，否则表面过电位会随电极上的位置而变化。浓差过电位已在第 1.5 节和第 20 章中讨论；一般而言，浓差过电位也取决于沿电极表面的位置。

Asada 等人 [1] 采用把扩散层与本体溶液分开处理的方法，处理了极限电流以下矩形电池中的自由对流问题，该电池两端各有一块垂直电极。Newman 针对层流强制对流系统论证了这种做法的合理性 [2]，并把该方法应用于旋转圆盘电极 [3-5]。参考文献 [6-12] 讨论了对这些结果的实验验证。对于两块长度为 $L$、相距 $h$、相对放置并嵌入稳定层流流道壁中的电极，其所对应的问题在参考文献 [13] 中给出了表述，并已由 Parrish 和 Newman 求解 [5,14]。Alkire 和 Mirarefi [15] 研究了带有下游或上游对电极的内部管状电极。White 和 Newman [16] 处理了旋转圆盘上的同时反应，Edwards 和 Newman [17] 以及 White 等人 [18] 处理了通道流几何构型。Pierini 和 Newman 把这些方法用于环盘几何 [19]，Pierini 等人将其用于圆盘电极上的氧化还原反应 [20]，而 Nişancioğlu 和 Newman 则处理了旋转球电极 [21]。

## 21.1 本体介质

这里我们处理的是强制对流系统，其中流体力学速度分布可视为已知。当 Péclet 数 Pe $= UL/D_{R}$（其中 $U$ 为特征速度，$L$ 为特征长度）较大时，除电极表面附近的薄扩散层之外，对流传质胜过扩散。在这些扩散层之外的本体溶液中，浓度是均匀的，电位满足拉普拉斯方程（见第 18.1 节）。我们用波浪号表示该区域内的电位和电流分布。于是有

$$
\nabla^{2}\tilde{\Phi} = 0. \tag{21.1}
$$

在本体介质中，电流密度与电位梯度的关系由欧姆定律给出：

$$
\mathbf{i} = -\kappa_{\infty}\nabla \tilde{\Phi}. \tag{21.2}
$$

在这个奇异摄动问题中，当 Péclet 数趋近无穷大时，扩散层厚度趋于零。因此，我们在由电极和电解池绝缘壁所限制的区域内求解拉普拉斯方程，就好像扩散层不存在一样。在壁面处，本体区中的电流密度必须与扩散层外极限处的电流密度相匹配。在第 21.3 节中我们将说明，电流密度的法向分量在薄扩散层内变化很小，基本上等于壁面处的值。因此，拉普拉斯方程的边界条件为

$$
\frac{\partial \tilde{\Phi}}{\partial y} = - \frac{i_{n}}{\kappa_{\infty}} \quad\quad\text{at}\quad y = 0, \tag{21.3}
$$

其中 $y$ 是距壁面的距离，$i_{n}$ 是 $i$ 在壁面处的 $y$ 分量。因此，$i_{n}$ 表示对流向电极的外电流的贡献，并且在绝缘表面上为零。在电极上，只有在同时求解本体介质和扩散层之后才能确定 $i_{n}$。

对于本体介质，拉普拉斯方程的求解与第 18 章中大致相同，那里没有浓度变化；可以采用相同的方法，而在那里被证明难以处理的几何构型，在这里也同样难以处理。对于流道壁上的平面电极 [5,13,14]，可以使用积分方程来关联壁面处的电位与电位梯度的法向分量，从而求解拉普拉斯方程。对于圆盘电极，用分离变量法得到的无穷级数的系数 [3] 可以实现同样的目的，尽管也可以使用积分方程 [22]。在可以使用这些方法的情况下，就计算量和精度而言，它们优于用有限差分对本体介质中的拉普拉斯方程作数值求解。

若 $V_{met}$ 为电极金属的电位，而本体溶液中的 $\Phi$ 是由与工作电极同类的参比电极测得的电位，则电极上的总过电位为

$$
\eta = V_{met}(x) - \Phi_{0}(x), \tag{21.4}
$$

其中 $x$ 是沿电极量度的距离，$\Phi_{0}$ 是 $\Phi$ 在 $y = 0$ 处的取值。它是与扩散层中浓度变化相关的浓差过电位 $\eta_{c}$ 和与多相电极反应相关的表面过电位 $\eta_{s}$ 之和，

$$
\eta = \eta_{c} + \eta_{s}. \tag{21.5}
$$

可以看出，这与我们先前用位于分散双电层之外和本体溶液中的参比电极对 $\eta_{c}$ 和 $\eta_{s}$ 所作的定义一致。由于 $\Phi_{0}$ 是 $\Phi$ 在 $y = 0$ 处的取值，在方程 21.4 中将它从 $V_{met}$ 中减去，相当于减去本体溶液中的欧姆电位降；该欧姆电位降按实际的电流分布计算，但以恒定电导率 $\kappa_{\infty}$ 外推到电极表面，就好像扩散层中不存在浓度变化一样。因此，$\eta$（尤其是 $\eta_{c}$）只包含与扩散层中浓度变化相关的欧姆电位降。

## 21.2 扩散层

由于扩散层很薄，曲率的影响可以忽略，我们采用常用的边界层坐标：$x$ 为自上游端沿电极量度的距离，$y$ 为距表面的法向距离。在扩散层中，输运方程简化为

$$
\frac{\partial c_{i}}{\partial t} + v_{x} \frac{\partial c_{i}}{\partial x} + v_{y} \frac{\partial c_{i}}{\partial y} = D_{i} \frac{\partial^{2}c_{i}}{\partial y^{2}} + z_{i}u_{i}F(c_{i} \frac{\partial^{2}\Phi}{\partial y^{2}} + \frac{\partial c_{i}}{\partial y} \frac{\partial\Phi}{\partial y} ). \tag{21.6}
$$

在右侧，与关于 $y$ 的导数相比，关于 $x$ 的导数已被忽略。

我们还假设施密特数 Sc $= \nu/D_{R}$ 很大。这意味着即便与可能存在的任何流体力学边界层相比，扩散层也很薄；而且在扩散层内，速度分量可表示为（见方程 17.62 和 17.69）

$$
v_{x} = y\beta(x) \quad\quad\text{and}\quad v_{y} = - \frac{1}{2} y^{2} \frac{(\mathcal{R}\beta)'}{\mathcal{R}} , \tag{21.7}
$$

其中 $\beta(x)$ 是固体壁面处的速度导数，即在 $y = 0$ 处 $\beta = \partial v_{x}/\partial y$；撇号表示对 $x$ 的导数。这些方程适用于二维扩散层和轴对称扩散层；对于二维扩散层，$\mathcal{R}(x)$ 应取为 1。

在扩散层传质的方程 21.6 中，只出现电位对 $y$ 的导数，而不出现 $\Phi$ 本身或 $\Phi$ 对 $x$ 的导数。因此，可在扩散层中引入一个新的电位 $\phi$，其定义为

$$
\phi = \Phi(x,y) - \Phi_{0}(x), \tag{21.8}
$$

或者甚至可以在每个 $x$ 值处任意选取 $\phi$ 的零点。这样，$\Phi_{0}(x)$ 只在确定总过电位 $\eta$ 时才有意义。

如果进一步愿意忽略扩散层中的迁移，问题将大大简化，于是方程 21.6 变为

$$
\frac{\partial c_{i}}{\partial t} + y\beta \frac{\partial c_{i}}{\partial x} - \frac{y^{2}(\mathcal{R}\beta)'}{2\mathcal{R}} \frac{\partial c_{i}}{\partial y} = D_{i} \frac{\partial^{2}c_{i}}{\partial y^{2}} . \tag{21.9}
$$

即使本体溶液中的欧姆电位降对沿电极表面的总过电位的变化具有重要影响，但扩散层内的迁移对电流分布没有至关重要的影响。我们已经看到，在极限电流下，迁移的效果是改变电流的大小而不是分布。

方程 21.9 适用于支持电解质过量的情形（见第 11.5 节）。但是，如第 18 章所述，本体溶液中欧姆电位降的重要性取决于特征长度与电导率 $\kappa_{\infty}$ 之比，即使在有支持电解质存在时，该比值也可能很大。方程 21.9 也适用于另一极端情形，即二元电解质溶液（见第 11.4 节），此时须将 $D_{i}$ 用二元电解质的扩散系数 $D$ 代替。

方程 21.6 对每个物种各有一个，须与关于浓度和电位的电中性方程 16.3 联立求解。对于简化情形，只需对参与电极反应的物种求解方程 21.9。

当 $y$ 趋于无穷大时，浓度趋近其本体值。在电极表面，通量由方程 16.8 与电流密度相联系：

$$
N_{in} = - \frac{s_{i}}{n F} i_{n} \quad\quad\text{at}\quad y = 0. \tag{21.10}
$$

当迁移可忽略时，上式变为

$$
\frac{\partial c_{i}}{\partial y} = \frac{s_{i}i_{n}}{n F D_{i}} \quad\quad\text{at}\quad y = 0. \tag{21.11}
$$

于是，第 17.12 节中的方程使我们能够求解扩散层方程 21.9（在稳态下），并把表面浓度与表面处的浓度导数关联起来。此后就不再需要引用扩散层方程了。将方程 21.11 代入方程 17.95，得到

$$
\frac{s_{i}i_{n}(x)}{n F D_{i}} = - \frac{\sqrt{\mathcal{R}\beta}}{\Gamma(4/3)} \int_{0}^{x} \frac{d c_{i,0}}{d x} |_{x=x_{0}} \frac{d x_{0}}{(9D_{i}\int_{x_{0}}^{x} \mathcal{R}\sqrt{\mathcal{R}\beta}d x)^{1/3}} , \tag{21.12}
$$

其中 $c_{i,0}(x)$ 是物种 $i$ 的表面浓度。应用中应记住这是一个 Stieltjes 积分（见习题 17.8）。

## 21.3 边界条件与求解方法

与扩散层和本体介质有关的若干边界条件前面已经讨论过。本体溶液中电位 $\Phi$ 的解必须满足式 21.3 所给出的条件，该条件把电位导数与外电流密度联系起来；它同时通过方程 21.4 给出总过电位。扩散层中的解则需通过方程 21.10 使通量与电流密度相匹配，这一点已包含在方程 21.12 之中。

扩散层与本体介质中的电流密度必须相互匹配。电流密度满足方程 11.14：

$$
\nabla\cdot\mathbf{i} = 0. \tag{21.13}
$$

在二维扩散层中，这可以写成

$$
\frac{\partial i_{x}}{\partial x} + \frac{\partial i_{y}}{\partial y} = 0 \tag{21.14}
$$

或者

$$
i_{y} = i_{n} - \int_{0}^{y} \frac{\partial i_{x}}{\partial x} d y. \tag{21.15}
$$

由于扩散层很薄，$i_{y}$ 在扩散层的整个厚度上近似为常数，因此把壁面处的值用于边界条件 21.3，以求解本体介质中的拉普拉斯方程是合适的。

剩下的是选取浓差过电位 $\eta_{c}$ 与表面过电位 $\eta_{s}$ 的表达式。前者可由方程 20.7 算出。然而，方程 20.15 和 20.17 的优点是只涉及表面处的浓度，而不涉及扩散层中的浓度分布，因此，若已采用方程 21.12，则适合使用它们。对于许多电极，表面过电位可通过方程 16.10 与电流密度相关联：

$$
i_{n} = i_{0}[\exp ( \frac{\alpha_{a}F}{R T} \eta_{s}) - \exp (- \frac{\alpha_{c}F}{R T} \eta_{s})], \tag{21.16}
$$

其中交换电流密度 $i_{0}$ 取决于邻近电极的溶液的组成。

此时的情况可能令人困惑，尤其是在扩散层方面，因为我们已经给出了若干个可供选择的方程。设只有一种反应物，并采用方程 21.12 作为扩散层方程、采用方程 20.15 或 20.17 作为浓差过电位。此时主要的未知量是电流密度和电极表面的浓度，它们必须自行调整，以与从电极电位中减去欧姆电位降后所得到的总过电位 $\eta$ 相符。

假设已知 $\eta$ 沿电极的分布。那么方程 21.16 中的 $\eta_{s}$ 可用 $\eta - \eta_{c}$ 代替，其中 $\eta_{c}$ 由方程 20.15 或 20.17 与表面浓度相联系。将方程 21.16 代入方程 21.12，便得到关于表面浓度的积分方程。该积分方程的数值求解实际上相当简单，因为扩散层中不存在效应的上游传播，关于 $c_{i,0}$ 的非线性方程只需在每个 $x$ 值处求解一次。

建议采用以下步骤来解决这个问题：

1. 假设 $i_{n}(x)$ 沿电极表面分布。

2. 根据拉普拉斯方程和边界条件 21.3 计算本体介质中的电位。

解中存在一个任意的可加常数。

3. 计算总过电位 $\eta$ 沿电极的分布。

4. 求解该电极上表面浓度的积分方程。该积分方程如上所述由方程 21.12、21.16、20.15 或 20.17 以及 21.5 构成。除表面浓度外，该计算还给出电流分布 $i_{n}$，以及总过电位在 $\eta_{c}$ 与 $\eta_{s}$ 之间的分解。

5. 在步骤 3 中计算总过电位时，加性常数存在不确定性，这可以通过在步骤 2 中同时指定电极电位与加性常数来消除。若单个电极的行为不受对电极位置的影响，则此时可改为指定电极相对于适当放置的参比电极的电位，或指定扩散层起点处的电流密度或总过电位，从而避免试错计算。然而，若指定了流向该电极的总电流，就必须调整步骤 3 中的常数，直至达到该电流；因此，步骤 3 与 4 必须反复进行，直到满足这一条件。如果两个电极相互直接影响，则必须指定总电流（使两电极上的总电流相同），并同样重复步骤 3 与 4。

6. 如果有两个电极，则现在必须对第二个电极执行步骤 3 至 5。

7. 步骤 3 至 6 给出电极上新的电流分布 $i_{n}$，它可能与步骤 2 中所用的分布不同。此时必须以新的电流密度分布重复步骤 2 至 6，并持续进行，直到由步骤 3 至 6 得到的分布与步骤 2 中所用的分布足够吻合。若所选取的新电流分布是步骤 2 中所用的先前分布与步骤 3 至 6 产生分布的平均值，通常就能使这一过程收敛。

其他收敛方法也已证明有效，其中包括多维 Newton-Raphson 法。

## 21.4 旋转圆盘电极的计算结果

下面考察嵌入较大绝缘圆盘中的旋转圆盘电极 [3,5]（见图 17.2）上的电流分布，两者都在电解溶液中绕各自的轴旋转。对电极应位于足够远处，以免影响圆盘电极上的电流分布。极限电流已在第 17.2 节、第 17.13 节和第 19.2 节中讨论，它均匀分布在电极表面上。一次电流分布和二次电流分布已在第 18.2 节和第 18.3 节中讨论。

假设只有一种反应物的浓度是重要的，该反应物在扩散层中的浓度服从方程

$$
ay\Omega^{√} \frac{\Omega}{\nu} (r \frac{\partial c_{R}}{\partial r} - y \frac{\partial c_{R}}{\partial y} ) = D \frac{\partial^{2}c_{R}}{\partial y^{2}} , \tag{21.17}
$$

方程 21.9 的一种形式。对于单盐溶液， $D$ 是盐的扩散系数。对于含有过量支持电解质的溶液中的次要组分反应， $D$ 表示反应物的扩散系数。在这两种情况下，电极表面的法向电流密度由

$$
\frac{s_{R}i_{n}}{n F} = \frac{D}{1 - t} \frac{\partial c_{R}}{\partial y} \quad\quad\text{at}\quad y = 0, \tag{21.18}
$$

其中 $t$ 是反应物的迁移数。

对于浓差过电位，我们采用了如下表达式

$$
\eta_{c} = - \frac{R T}{ZF} [\ln ( \frac{c_{\infty}}{c_{0}} ) - t(1 - \frac{c_{0}}{c_{\infty}} )]. \tag{21.19}
$$

这相应于单盐溶液中的金属沉积（见方程 20.15），只要取 $t$ 为反应阳离子的迁移数，并令

$$
Z = - \frac{z_{+}z_{-}}{z_{+} - z_{-}} . \tag{21.20}
$$

若取 $t = 0$、$Z = - n/s_{R}$，则方程 21.19 可近似用于含过量惰性电解质的溶液中次要组分的反应（见方程 20.17）。

电极动力学由方程 16.10 表示，其中取 $\alpha_{a} = \alpha Z$、$\alpha_{c} = \beta Z$，并把交换电流密度的浓度依赖关系写成如下形式

$$
i_{0}(c_{0}) = ( \frac{c_{0}}{c_{\infty}} )^{\gamma}i_{0}(c_{\infty}). \tag{21.21}
$$

于是，电流分布由七个无量纲参数决定。它们分别是无量纲交换电流密度 J、无量纲平均电流密度 $\delta$、无量纲极限电流密度 $N$、迁移数 $t$、交换电流密度浓度依赖关系中的指数 $\gamma$，以及动力学方程中的 $\alpha$ 和 $\beta$。J、$\delta$ 和 $N$ 由下式给出

$$
J = \frac{Z F r_{0}}{R T\kappa_{\infty}} i_{0}(c_{\infty}), \delta = \frac{Z F r_{0}}{R T\kappa_{\infty}} i_{avg}, \tag{21.22}
$$

和

$$
N = -( \frac{r_{0}^{2}\Omega}{\nu} )^{1/2}( \frac{a\nu}{3D} )^{1/3} \frac{n Z F^{2}D c_{\infty}}{s_{R}R T(1 - t)\kappa_{\infty}} , \tag{21.23}
$$

其中 $r_{0}$ 是圆盘电极的半径。

图 21.1 显示了电极表面处反应物浓度的分布。由于欧姆电位降的存在，圆盘边缘附近的电流密度往往较高，从而使浓度下降。旋转速度 $N^{2}$ 越高，分布越不均匀，但浓度不会变为负值。圆盘最先在边缘附近达到传质限制。图 21.2 显示了相应的电流分布，以 $i_{n}/i_{lim}$ 表示。由于电位降不均匀，局部电流密度可能超过平均极限电流密度，但由于对流和扩散的传质速率有限，它很可能向边缘处再度下降。较高的 $N$ 值同样导致更不均匀的分布。

图 21.1 和 21.2 中相应的曲线可以通过以下事实识别：

$$
\frac{i_{n}}{i_{\lim }} = 1 - \frac{c_{0}}{c_{\infty}} \tag{21.24}
$$

在圆盘中心处。

图 21.3 显示了系统参数如何影响电流分布的非均匀性（参见图 18.7），但这一次在电流水平（$\delta$）之外还计入了浓度变化（N）的影响，而 J 仅限于可逆与 Tafel 两种情形。请注意，除非非常接近极限电流，传质限制并不能保证电流密度均匀。

图 21.4 显示了 $0.1\,\text{M}$ 硫酸铜溶液中铜沉积的极化曲线。[23] 与这种低电导率溶液中的欧姆电位降相比，圆盘中心处的浓差过电位和表面过电位贡献相对较小。欧姆电位并非线性，因为电流分布在极限电流附近会发生变化。该系统的其他参数为 $i_{0} = 1\,\text{mA/cm}^{2}$ 和 $\kappa_{\infty} = 0.00872\,\text{S/cm}$ ，它们对应于 $25^\circ\text{C}$ 下的 $0.1\,\text{M}$ $CuSO_{4}$ 溶液。

![Figure 21.1: SurfaceconcentrationforTafelkinetics.Source:JohnNewman1966.[3] Reproducedwithpermission of The Electrochemical Society, Inc.](images/Figure_21_1.png)

![Figure 21.2: Current distribution for Tafel kinetics with an appreciable fraction of the limiting current. Source: W. R. Parrish and John Newman 1969.[5] Reproduced with permission of The Electrochemical Society, Inc.](images/Figure_21_2.png)

![Figure 21.3: Currentdensityatthecenterofthedisk.Source:JohnNewman1966.[3] Reproducedwithpermission of The Electrochemical Society, Inc.](images/Figure_21_3.png)

![Figure 21.4: Overpotentials for copper deposition on a rotating disk. Dashed line is ohmic drop for the primary current distribution; Φ0, ηc, and ηs are evaluated at the center of the disk. Source: John Newman 1966.[3] Reproduced with permission of The Electrochemical Society, Inc.](images/Figure_21_4.png)

图 21.5 显示了圆盘中心、边缘和 $r = 0.898r_{0}$ 处的总过电位 $\eta$ 。欧姆电位降 $\Phi_{0}$ 也取决于径向位置，使得电极电位 $V = \Phi_{0} + \eta$ 保持均匀。图 21.5 显示，边缘的过电位可能是 $0.8\,\text{V}$ ，而中心的过电位仅为 $0.25\,\text{V}$ 。因此，氢可能在中心达到极限电流之前就开始在边缘析出。

![Figure 21.5: Total overpotential at several positions on the disk.](images/Figure_21_5.png)

## 习题

21.1 假设我们希望处理一个涉及氧化还原反应和过量支持电解质的电化学系统中的电流分布。试用方程 17.96 证明，表面产物浓度与反应物浓度可按

$$
\frac{c_{40} - c_{4\infty}}{c_{R0} - c_{R\infty}} = \frac{s_{4}}{s_{R}}(\frac{D_{R}}{D_{4}})^{2/3}
$$

相关联（比较方程 19.19），其中反应产物标记为组分 4。再用这一结果证明，根据方程 20.17，对于铁氰化物与亚铁氰化物等摩尔溶液中的铁氰化物还原，浓差过电位可表示为

$$
\eta_{c} = -\frac{R T}{F}\ln[\frac{c_{R\infty}}{c_{R0}} + (\frac{D_{R}}{D_{4}})^{2/3}(\frac{c_{R\infty}}{c_{R0}} - 1)].
$$

这些结果意味着每个扩散层只需要求解一个形式为 21.12 的扩散层方程。

21.2 对于旋转圆盘电极，证明参数 $N$ 可以表示为

$$
N = -\Gamma(\frac{4}{3})\frac{Z F r_{0}}{R T\kappa_{\infty}}i_{\lim},
$$

从而证明它是一个无量纲的极限电流密度。

21.3 本节更详细地考虑习题 18.3 中电路板孔内的电镀。镀槽中的对流使孔内的流动可很好地按 Poiseuille 流近似：

$$
v_{z} = 2⟨v_{z}⟩(1 - \frac{r^{2}}{R^{2}}), \quad v_{r} = v_{\theta} = 0.
$$

平均速度为 $5\,\text{cm/s}$。溶液中含有 $0.5\,\text{M}$ $CuSO_{4}$ 和 $1.5\,\text{M}$ $H_{2}SO_{4}$。

(a) 忽略电迁移的影响，计算单个孔极限电流的数值。

(b) 对第 (a) 部分的极限电流结果给出数值修正，以计入电迁移的影响。

(c) 在电流达到极限电流的可观分数但仍低于极限电流的情况下，建立孔内电流与电位分布的控制方程，但不求解。为此，假设铜的浓度没有因表面反应而降低。

21.4 要设计一个电化学反应器，在阳极将 A 氧化为 $B$ ，同时在阴极将 A 还原为 C。C 不溶，但 $B$ 可溶，最终会从生成它的阳极输运到阴极表面，并在那里被还原，从而降低电流效率，还可能降低反应器的产率。

具体来说，可以将 A 视为亚铁离子，将 $B$ 视为铁离子，将 C 视为镀在阴极上的金属铁——尽管有机电合成中的例子可能同样重要。

该反应器由两块平面电极构成，二者嵌在具有充分发展层流的流道壁内（见图 21.6）。针对这一几何形状与速度分布，一位修过传递现象课程的学生提出，求解下列问题相对容易：

![Figure 21.6: Channel flow cell, with diffusion layers shown for the two electrodes.](images/Figure_21_6.png)

$$
v_{x}\frac{\partial c_{i}}{\partial x} = D_{i}\frac{\partial^{2}c_{i}}{\partial y^{2}}.
$$

边界条件为：$c_{i} = 0$ 在 $x = 0$ 处，$c_{i} = 1$ 在 $y = 0$、$x > 0$ 处。

$$
c_{i} = 0 \quad\text{at}\quad y = h,\ x > 0.
$$

讨论该数学解如何有助于电化学反应器的设计，包括评估有多少产物在阴极被还原回 A。

## 符号说明

- a 0.51023

- $c_{i}$ 物种 $i$ 的浓度， $mol/cm^{3}$

- $D$ 反应物或二元电解质的扩散系数， $cm^{2}/s$

- $D_{i}$ 物种 $i$ 的扩散系数， $cm^{2}/s$

- $F$ 法拉第常数，$96,487\,\text{C/mol}$

- $h$ 流道两壁之间的距离， $\text{cm}$

- $i$ 电流密度， $A/cm^{2}$

- $i_{n}$ 电极表面的法向电流密度， $A/cm^{2}$

- $i_{0}$ 交换电流密度， $A/cm^{2}$

- J 无量纲交换电流密度

- $L$ 电极长度， $\text{cm}$

- $L$ 特征长度， $\text{cm}$

- $n$ 电极反应中转移的电子数

- $N$ 无量纲极限电流密度

- $N_{in}$ 物种 $i$ 通量的法向分量， $mol/cm^{2}\cdot s$

- Pe 佩克莱数

- $r$ 径向距离， $\text{cm}$

- $r_{0}$ 圆盘电极半径， $\text{cm}$

- $R$ 通用气体常数， $8.3143\,\text{J/mol}\cdot K$

- $\mathcal{R}$ 轴对称表面到对称轴的距离， $\text{cm}$

- $s_{i}$ 电极反应中物种 $i$ 的化学计量系数

- Sc 施密特数

- $t$ 时间， $s$

- $t$ 反应物的迁移数

- $T$ 绝对温度， $K$

- $u_{i}$ 物种 $i$ 的迁移率， $cm^{2}\cdot mol/J\cdot s$

- $U$ 特征速度， $\text{cm/s}$

- $v$ 流体速度， $\text{cm/s}$

- $V, V_{met}$ 电极电位， $V$

- $x$ 沿电极距其上游边缘的距离， $\text{cm}$

- $y$ 距电极表面的距离， $\text{cm}$

- $z_{i}$ 物种 $i$ 的电荷数

- $Z -z_{+}z_{-}/(z_{+} - z_{-})$，适用于二元电解质

- $Z -n/s_{R}$，适用于过量支持电解质

- $\alpha_{a}, \alpha_{c}$ 传递系数

- $\alpha, \beta$ 传递系数

- $\beta(x)$ 壁面处的速度导数 $\partial v_{x}/\partial y$ ， $s^{-1}$

- $\gamma$ 交换电流密度 $i_{0}$ 对浓度依赖关系中的指数

- $\Gamma(4/3)$ 0.89298，即 $4/3$ 的伽马函数

- $\delta$ 无量纲平均电流密度

- $\eta$ 总过电位， $V$

- $\eta_{c}$ 浓差过电位， $V$

- $\eta_{s}$ 表面过电位， $V$

- $\kappa$ 电导率， $\text{S/cm}$

- $\nu$ 运动黏度， $cm^{2}/s$

- $\phi$ 电位（见方程 21.8）， $V$

- $\Phi$ 电位， $V$

- $\Omega$ 转速， $\text{rad/s}$

- 上标和下标

- $\sim$ 在本体介质中

- 0 在电极表面处

- $\infty$ 在本体溶液中

- $R$ 反应物

## 参考文献

1. Kameo Asada, Fumio Hine, Shiro Yoshizawa, and Shinzo Okada, “Mass Transfer and Current Distribution under Free Convection Conditions,” Journal of the Electrochemical Society, 107 (1960), 242-246.

2. John Newman, “The Effect of Migration in Laminar Diffusion Layers,” International Journal of Heat and Mass Transfer, 10 (1967), 983-997.

3. John Newman, “Current Distribution on a Rotating Disk below the Limiting Current,” Journal of the Electrochemical Society, 113 (1966), 1235-1241.

4. John Newman, “The Diffusion Layer on a Rotating Disk Electrode,” Journal of the Electrochemical Society, 114 (1967), 239.

5. W. $R$. Parrish and John Newman, “Current Distribution on a Plane Electrode below the Limiting Current,” Journal of the Electrochemical Society, 116 (1969), 169-172.

6. $D. H$. Angell, $T$. Dickinson, and $R$. Greef, “The Potential Distribution near a Rotating-Disk Electrode,” Electrochimica Acta, 13 (1968), 120-123.

7. W. J. Albery and J. Ulstrup, “The Current Distribution on a Rotating Disk Electrode,” Electrochimica Acta, 13 (1968), 281-284.

8. Vinay Marathe and John Newman, “Current Distribution on a Rotating Disk Electrode,” Journal of the Electrochemical Society, 116 (1969), 1704-1707.

9. Stanley Bruckenstein and Barry Miller, “An Experimental Study of Nonuniform Current Distribution at Rotating Disk Electrodes,” Journal of the Electrochemical Society, 117 (1970), 1044-1048.

10. William $H$. Smyrl and John Newman, “Ring-Disk and Sectioned Disk Electrodes,” Journal of the Electrochemical Society, 119 (1972), 212-219.

11. William $H$. Smyrl and John Newman, “Detection of Nonuniform Current Distribution on a Disk Electrode,” Journal of the Electrochemical Society, 119 (1972), 208-212.

12. Barry Miller and Maria $I$. Bellavance, “Measurement of Current and Potential Distribution at Rotating-Disk Electrodes,” Journal of the Electrochemical Society, 120 (1973), 42-53.

13. John Newman, “Engineering Design of Electrochemical Systems,” Industrial and Engineering Chemistry, 60(4) (April 1968), 12-27.

14. W. $R$. Parrish and John Newman, “Current Distributions on Plane, Parallel Electrodes in Channel Flow,” Journal of the Electrochemical Society, 117 (1970), 43-48.

15. Richard Alkire and Ali Asghar Mirarefi, “The Current Distribution within Tubular Electrodes under Laminar Flow,” Journal of the Electrochemical Society, 120 (1973), 1507-1515.

16. Ralph White and John Newman, “Simultaneous Reactions on a Rotating Disk Electrode,” Journal of Electroanalytical Chemistry and Interfacial Electrochemistry, 82 (1977), 173-186.

17. Victoria Edwards and John Newman, “Design of Thin-Gap Channel Flow Cells,” Journal of the Electrochemical Society, 134 (1987), 1181-1186.

18. $R. E$. White, Mike Bain, and Mike Raible, “Parallel Plate Electrochemical Reactor Model,” Journal of the Electrochemical Society, 130 (1983), 1037-1042.

19. Peter Pierini and John Newman, “Current Distribution on a Rotating Ring-Disk Electrode below the Limiting Current,” Journal of the Electrochemical Society, 124 (1977), 701-706.

20. Peter Pierini, Peter Appel, and John Newman, “Current Distribution on a Disk Electrode for Redox Reactions,” Journal of the Electrochemical Society, 123 (1976), 366-369.

21. Kemal Nis¸anciogˇlu and John Newman, “Current Distribution on a Rotating Sphere below the Limiting Current,” Journal of the Electrochemical Society, 121 (1974), 241-246.

22. John Newman, “The Fundamental Principles of Current Distribution and Mass Transport in Electrochemical Cells,” in Allen J. Bard, ed., Electroanalytical Chemistry (New York: Marcel Dekker, 1973), Vol. 6, pp. 187-352.

23. $L$. Hsueh and J. Newman, “Mass Transfer and Polarization at a Rotating Disk Electrode,” Electrochimica Acta, 12 (1967), 429-438.
