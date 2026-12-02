# 附录 C：耦合常微分方程组的数值解法

物理现象的数学建模通常以偏微分方程的形式表述。这些方程往往化简为常微分方程，原因或在于只有一个自变量起作用，或在于相似变换、分离变量法等特殊方法适用。数字计算机的普及和通用解法的出现，使这类问题无需借助为求解析解而常常必需的大幅近似即可处理。原始问题往往是非线性的，并涉及多个因变量，但对这类问题作适当的线性化之后，通常可得到收敛的迭代格式，尽管一般无法保证收敛。这里我们讨论有限差分计算中涉及的误差、非线性问题的线性化、线性化方程的求解方法，以及用两种不同方法处理的一个例子。由于其他迥然不同的方法（如 Runge-Kutta 法）对初值问题很有效，此处的讨论仅限于边值问题，即在 $x = 0$ 和 $x = L$ 或 $x = \infty$ 处给出边界条件的问题。这里所采用的方法已被证明对各种问题都颇为有用，因此似宜予以报道 [1,2]，以便其他研究者能够方便地实现该方法。

就本文所讨论的问题而言，所关心的边值问题出现在以下几种情形中：

1. 传入半无限静止介质中的传质（渗透模型）。

2. 停滞膜或多孔固体中的传质，如多相催化或多孔电极中所遇到的情形。

3. 边界层中的传质，其分布沿表面距离具有相似性。此类问题可包括自由对流和强制对流；当施密特数较大时，流体动力学的相似性也不再是必需的（见第 17.5 节和第 17.6 节）。

4. 自相似边界层中的速度分布。（例如，可参见第 15.4 节关于旋转圆盘流体动力学的讨论。）

5. 分散双电层中电荷与质量的分布。

6. 半导体电极中电位以及空穴浓度和电子浓度的分布。

由于多种原因，若干组分的浓度分布可能彼此耦合，也可能与速度场和温度场耦合。

1. 扩散系数、黏度和其他物理性质取决于组成、温度和压力。

2. 表面处的界面速度与传质速率相关。

3. 组分可能带电，并通过电位彼此相互作用。

4. 这些组分可能参与由平衡表达式或速率表达式所描述的非均相反应或均相反应。

5. 在自由对流中，流体运动源于组成和温度不均匀所造成的密度差异。

该计算方法首先被推广到任意数目的耦合方程，用以处理电迁移对极限电流的影响（见第 19 章），其中可涉及任意数目的物种。

## C.1 有限差分计算中的误差

在模拟中，我们经常对控制微分方程采用有限差分近似。这必然带来误差，但可以通过使用更多的网格节点来减小该误差，网格节点的疏密由节点间的网格间隔 $h$ 表征。例如，对于一阶导数，可以写出

$$
\frac{dc_{i}}{dx} |_{j} = \frac{c_{i}(j + 1) - c_{i}(j - 1)}{2h} + O(h^{2}). \tag{C.1}
$$

这里网格点位于 $x_{j}$，其中 $x_{j+1} - x_{j} = h$。采用中心差分时，误差为 $h^{2}$ 阶。这一点可用于检验我们的计算机程序：计算所得的整体解或局部解在以线性标度作图、横轴为 $h^{2}$ 时应给出一条直线。取一系列递减的 $h$ 值，即可外推得到正确解。

为确定误差阶，将未知量 $c_{i}$ 在网格点 $j$ 附近展开为 Taylor 级数，用该级数表示 $c_{i}(j + 1)$ 和 $c_{i}(j - 1)$，然后在两式之间消去 $c_{i}(j)$ 的值并除以 2h。

对于一阶微分方程，若采用中心差分，所得结果会呈锯齿状，因为在某种意义上相邻点彼此并不相连；在计算中，点 $j - 1$ 与 $j + 1$ 处的点相连。然而，采用后向（或前向）差分则会产生 $h$ 阶的误差：

|

$$
\frac{dc_{i}}{dx} |_{j} = \frac{c_{i}(j) - c_{i}(j - 1)}{h} + O(h). \tag{C.2}
$$

当 $h$ 较小时，该误差大于 $O(h^{2})$ 量级的误差。

若改在网格点之间的半格点处写出方程，则可弥补这一缺陷：

$$
\frac{dc_{i}}{dx} |_{j-1/2} = \frac{c_{i}(j) - c_{i}(j - 1)}{h} + O(h^{2}). \tag{C.3}
$$

实际上，这意味着方程中其他任何项也必须在这个半网格点上取值。例如，由于 $D_{i}(j - 1/2) \approx [D_{i}(j) + D_{i}(j -$ 1)]/2,

$$
D_{i} \frac{dc_{i}}{dx} |_{j-1/2} = \frac{D_{i}(j) + D_{i}(j - 1)}{2} \frac{c_{i}(j) - c_{i}(j - 1)}{h} + O(h^{2}). \tag{C.4}
$$

对于二阶微分方程，宜采用中心差分：

$$
\frac{d^{2}c_{i}}{dx^{2}} |_{j} = \frac{c_{i}(j + 1) + c_{i}(j - 1) - 2c_{i}(j)}{h^{2}} + O(h^{2}). \tag{C.5}
$$

记住，这些方程及其误差阶均可通过在相应点附近将各量展开为 Taylor 级数来验证。

一阶导数还有另一个前向差分公式：

$$
\frac{dc_{i}}{dx} |_{j} = - \frac{c_{i}(j + 2) - 4c_{i}(j + 1) + 3c_{i}(j)}{2h} + O(h^{2}). \tag{C.6}
$$

当需要在表达涉及导数的边界条件的同时仍将其纳入 BAND 结构时，这一公式很有用。当导数出现在求解域的右端时，类似的后向差分公式同样有用：

$$
\frac{dc_{i}}{dx} |_{j} = \frac{c_{i}(j - 2) - 4c_{i}(j - 1) + 3c_{i}(j)}{2h} + O(h^{2}). \tag{C.7}
$$

不同区域之间的内部边界，例如负多孔电极与隔膜之间的边界，也可以按通常的三对角 BAND 结构处理：对边界两侧各半个单元写出物料平衡，再将二者相加。这种控制体方法仍可达到 $h^{2}$ 阶精度。

处理区域左端或右端边界条件的另一种方法是引入镜像点，该点位于区域之外、距边界 $h$ 处。在实际边界点处像对内部点一样编写控制方程，并用镜像点与区域内紧邻边界的点、以中心差分编写导数边界条件，即可达到 $h^{2}$ 阶精度。该方程存放在镜像点处，需要用到 X 数组或 Y 数组（见方程 C.16 或 C.26）。实际上，这相当于在这两个方程之间消去虚设点处的未知量。

对于三阶和四阶微分方程，通常可以方便地定义一个辅助变量，例如 $c_{k} = c_{i}^{''}$ ，并改为处理耦合的一阶或二阶方程。

计算机所能表示的有效数字位数有限，由此产生所谓的舍入（截断）误差。求导会造成有效数字的损失，而采用更小的网格间隔 $h$ 和更多的网格点会使这种损失加剧。因此，有限差分误差与舍入误差的作用方向相反：前者在大 $h$ 时较大，后者在小 $h$ 时较大。使用者应了解计算机的局限，不应为追求很高的精度而把计算推进到 $h$ 过小的程度。

另一种可能的误差来源是非线性迭代的收敛不完全，此时有限差分方程并未被完全满足。这类误差可以控制得任意小，尤其是采用具有二次收敛特性的方法时。此时，第 k 次迭代的误差与第 ($k -$ 1) 次迭代的误差的平方成正比（在这些误差变小之后）。这意味着每次迭代后正确有效数字的位数都翻倍。关于如何实现二次收敛的更详细讨论，见下一节。

最后一个误差来源可能是时间步进。其原理与有限差分误差类似，只是由时间步长 $\Delta t$ 扮演网格间隔 $h$ 的角色。例如，可以把电池仿真看作沿距离方向的一组耦合微分方程：在时间 $t$ 要求解的方程形式上像常微分方程，只不过还依赖于 $t - \Delta t$ 时刻（此时已知）的解。

## C.2 非线性问题的收敛性

Newton-Raphson 法常用于求解只含一个未知量 $c$ 的非线性控制方程。试求

$$
g(c) = 0. \tag{C.8}
$$

设 $c^\circ$ 为初始猜测值，并在该点附近将函数展开为 Taylor 级数：

$$
g(c) = g(c^\circ) + \frac{dg}{dc} |_{^\circ}(c - c^\circ) + · · ·. \tag{C.9}
$$

令 $\Delta c = c - c^\circ$，称其为增量变量。作为近似，忽略高阶项（二次项、三次项等），并令结果为零：

$$
\Delta c = - \frac{g(c^\circ)}{dg/dc ^\circ} . \tag{C.10}
$$

将 $c^\circ$ 的旧值加上 $\Delta c$ 后重新赋给 $c^\circ$，如此逐次逼近，即可得到二次收敛。

该方法可以推广到多个未知量的情形。此时要使用多维 Taylor 级数，并需通过矩阵求逆求得 $\Delta c_{k}$ 的值。在有限差分计算中，我们要处理的往往是形式更为一般的问题：

$$
g_{i}(C_{k,j},C_{k,j+1},C_{k,j-1}) = 0, i = 1\text{ to }n, \quad j = 1\text{ to }n_{j}, \quad k = 1\text{ to }n. \tag{C.11}
$$

设有 $n$ 个未知量 $C_{k}$，以下标 $k$ 区分，它们由 $n$ 个控制方程 $g_{i} = 0$ 在网格点 $j$ 处定义；每个方程都可以包含全部未知量，并在所有网格点处定义。

同样，将每个方程在 $C_{k}^\circ_{,j}$ 附近展开为多维 Taylor 级数，舍去高于线性的项，并令结果等于零：

$$
0 = g_{i}^\circ_{,j} + \sum_{k} \frac{\partial g_{i,j}}{\partial C_{k,j-1}} |_{^\circ}\Delta C_{k,j-1} + \sum_{k} \frac{\partial g_{i,j}}{\partial C_{k,j}} |_{^\circ}\Delta C_{k,j} + \sum_{k} \frac{\partial g_{i,j}}{\partial C_{k,j-1}} |_{^\circ}\Delta C_{k,j+1} \tag{C.12}
$$

这可以写成一般形式

$$
A^{\circ}_{i,k} = -\left( \frac{\partial g^{\circ}_{i,j}}{\partial C_{k,j-1}} \right)_{\circ}, \quad B^{\circ}_{i,k} = -\left( \frac{\partial g^{\circ}_{i,j}}{\partial C_{k,j}} \right)_{\circ}, \quad D^{\circ}_{i,k} = -\left( \frac{\partial g^{\circ}_{i,j}}{\partial C_{k,j-1}} \right)_{\circ}. \tag{C.14}
$$

方程 C.13 仍然是求解 $\Delta C_{k,j}$ 的矩阵方程，但必须把所有 $j$ 同时考虑在内。它对 $j$ 而言是三对角矩阵：

$$
\vmat{ B(1) & D(1) & ⋯ & ⋯ & ⋯ & ⋯ \\ A(2) & B(2) & D(2) & ⋯ & ⋯ & ⋯ \\ ⋯ & A(3) & B(3) & D(3) & ⋯ & ⋯ \\ ⋯ & ⋯ & ⋮ & ⋮ & ⋮ & ⋮ \\ 0 & ⋯ & ⋯ & A(n_{j}-1) & B(n_{j}-1) & D(n_{j}-1) \\ 0 & ⋯ & ⋯ & ⋯ & A(n_{j}) & B(n_{j}) }\Delta C = G,
$$

该矩阵方程即 $\Delta C = G$，其中 $G_{i} = g^{\circ}_{i,j}$；$A$、$B$ 和 $D$ 表示 ($n \times n$) 子矩阵，嵌在其余元素为零的矩阵中；$G$ 与 $\Delta C$ 均为 $n \times n_{j}$ 矩阵。若把所有子数组都按 $n \times n$ 计，则上式所示的 A、$B$、$D$ 三对角矩阵为 ($n \times n_{j}$) $\times$ ($n \times n_{j}$) 阶。人们希望采用一种能利用大量零元素的高效矩阵求逆算法；该算法 BAND(j) 将在下一节中更详细地介绍。至此，便有了处理耦合非线性微分方程的一种便利工具，可涵盖多种有意义的问题。

为使方法更具一般性，在两端分别加入了 $j + 2$ 和 $j - 2$ 处的项，以便于处理含导数的边界条件：

$$
\vmat{ B & D & X & 0 & 0 & 0 \\ A & B & D & 0 & 0 & 0 \\ 0 & A & B & D & 0 & 0 \\ 0 & 0 & A & B & D & 0 \\ 0 & 0 & 0 & A & B & D \\ 0 & 0 & 0 & Y & A & B }\Delta C = G,
$$

其中

$$
X^{\circ}_{i,k} = -\left( \frac{\partial g^{\circ}_{i,j}}{\partial C_{k,j+2}} \right)_{\circ}\quad\text{and}\quad Y^{\circ}_{i,k} = -\left( \frac{\partial g^{\circ}_{i,j}}{\partial C_{k,j-2}} \right)_{\circ}. \tag{C.15}
$$

## C.3 耦合线性差分方程组的求解

本节详述求解未知量的算法。由于不必使用增量变量 $\Delta C_{k}$，程序被编写成可求解这样的矩阵方程：程序收敛时 $G_{i}$ 无须为零。因此，这里的记号以 $C_{k}$ 而不是 $\Delta C_{k}$ 作为未知量。

该方法是从左至右依次求解未知量，但这样做需要一个更为复杂的体系，因为 $j + 1$ 处的值尚未求得。为解决这一困难，将未知量表示为试探值 $\xi_{k}(j)$ 与一个矩阵 $E$ 的组合，以便随后进行回代。这种形式见于方程 (C.17、C.22)，不过前者还需要额外的 $x$ 数组来处理 X 数组。当推进到最右侧的 (nj) 网格点时，已有足够的信息算出未知量 $C_{k}(nj)$。最后再自右向左遍历整个体系，按方程 C.22、最终按方程 C.17 逐次回代。这一过程将在下文详细说明。

在 $j = 1$ 处，方程为

$$
\sum_{k=1}^{n}B_{i,k}(1)C_{k}(1) + D_{i,k}(1)C_{k}(2) + X_{i,k}C_{k}(3) = G_{i}(1). \tag{C.16}
$$

不存在 $j = 0$ 的网格点，因此不出现 $A_{i,k}$。不过，为了便于处理复杂的边界条件，又添加了涉及 $j = 3$ 处未知量的第三项。对于 $j = 1$，令 $C_{k}(j)$ 取如下形式

$$
C_{k}(1) = \xi_{k}(1) + \sum_{l=1}^{n}E_{k,l}(1)C_{l}(2) + x_{k,l}C_{l}(3). \tag{C.17}
$$

含 $x$ 的项使方程 C.16 中的 X 项得以处理。将其代入方程 C.16 可知，$\xi_{k}, E_{k,l}$ 和 $x_{k,l}$ 满足下列方程组

$$
\sum_{k=1}^{n}B_{i,k}(1)\xi_{k}(1) = G_{i}(1), \tag{C.18}
$$

$$
\sum_{k=1}^{n}B_{i,k}(1)E_{k,l}(1) = -D_{i,l}(1), \tag{C.19}
$$

$$
\sum_{k=1}^{n}B_{i,k}(1)x_{k,l}(1) = -X_{i,l}, \tag{C.20}
$$

它们都具有相同的系数矩阵 $B_{i,k}$ ，并且可以很容易地求解。

对于中间点，控制方程为

$$
\sum_{k=1}^{n}A_{i,k}(j)C_{k}(j - 1) + B_{i,k}(j)C_{k}(j) + D_{i,k}(j)C_{k}(j + 1) = G_{i}(j). \tag{C.21}
$$

对于中间点，除 $j =$ nj外，未知量 $C_{k}$ 的表达式为

$$
C_{k}(j) = \xi_{k}(j) + \sum_{l=1}^{n}E_{k,l}(j)C_{l}(j + 1), \tag{C.22}
$$

这比方程 C.17 稍简单一些。将方程 C.22 代入方程 C.21，先消去 $C_{k}(j - 1)$，再消去 $C_{k}(j)$，并令每个 $C_{k}(j + 1)$ 的剩余系数等于零，即得到一组用于确定 $\xi_{k}$ 和 $E_{k,l}$ 的方程：

$$
\sum_{k=1}^{n}b_{i,k}(j)\xi_{k}(j) = G_{i}(j) - \sum_{l=1}^{n}A_{i,l}(j)\xi_{l}(j - 1), \tag{C.23}
$$

$$
\sum_{k=1}^{n}b_{i,k}(j)E_{k,m}(j) = -D_{i,m}(j), \tag{C.24}
$$

其中

$$
b_{i,k}(j) = B_{i,k}(j) + \sum_{l=1}^{n}A_{i,l}(j)E_{l,k}(j - 1). \tag{C.25}
$$

在每个点 $j$ 处求解这些线性方程同样直截了当，但必须先算出 $j - 1$ 处的值，因为 $\xi_{k}(j - 1)$ 出现在方程 C.23 的右端，而 $E_{k,l}(j - 1)$ 出现在系数矩阵 $b_{i,k}$ 中。$j = 2$ 时的方程形式略有不同，因为此时应改用方程 C.17 而不是方程 C.22，以从方程 C.21 中消去 $C_{k}(1)$。

最后，对于 $j =$ nj，有

$$
\sum_{k=1}^{n}Y_{i,k}C_{k}(j - 2) + A_{i,k}(j)C_{k}(j - 1) + B_{i,k}(j)C_{k}(j) = G_{i}(j), \tag{C.26}
$$

其中系数 $Y_{i,k}$ 同样可以在所关心区域的上限（ $x = L$ ）处引入导数边界条件，其方式与系数 $X_{i,k}$ 在 $x = 0$ 处相同。若利用方程 C.22 消去 $C_{k}(j - 2)$ 和 $C_{k}(j - 1)$，则可由所得方程确定 $C_{k}(nj)$ 的值：

$$
\sum_{k=1}^{n}b_{i,k}(j)C_{k}(j) = G_{i}(j) - \sum_{l=1}^{n}Y_{i,l}\xi_{l}(j - 2) - \sum_{l=1}^{n}a_{i,l}(j)\xi_{l}(j - 1), \tag{C.27}
$$

其中

$$
\begin{aligned}
a_{i,l}(j) &= A_{i,l}(j) + \sum_{m=1}^{n} Y_{i,m}E_{m,l}(j - 2) \\
b_{i,k}(j) &= B_{i,k}(j) + \sum_{l=1}^{n}a_{i,l}(j)E_{l,k}(j - 1).
\end{aligned} \tag{C.28}
$$

在已得到 $j =$ nj 的 $C_{k}(j)$ 值之后，就可以从方程 C.22 出发，按 $j$ 的相反顺序确定 $C_{k}(j)$，并最终由方程 C.17 确定 $C_{k}(1)$。当然，这类重复计算本就应该由数字计算机来完成。

由于边值问题在 $x = 0$ 和 $x = L$ 两端都给定边界条件，因此不可能从任一端出发就得到未知数的最终值；只有初值问题才能这样做。BAND 的做法是在所关心的区域内沿相反方向作两次扫描。在方程 C.22 中， $E_{k,l}$ 使 $x = L$ 处边界条件的影响得以反向传播到整个区域，而这种影响要到回代完成后才体现出来。

## C.4 耦合线性差分方程组的计算程序

求解耦合线性差分方程的所有步骤已在上文给出。然而，将这些复杂步骤编成程序颇为棘手，很容易出错。因此，我们在下面给出用 Fortran 77 编写的子程序，以实现上述求解方法。求解某一问题时，只需编写一个主程序，为该问题提供相应的 A、 $B, D$ 和 $G$ 值。请记住， $G$ 表示控制方程，而 A、 $B$ 和 $D$ 是按方程 C.14 定义的导数。下一节给出一个使用这些子程序的主程序示例。

为节省存储空间，A、 $B, D$ 和 $G$ 各数组由主程序按 $j$ 的每个值提供，并按 $j$ 的每个值调用子程序 BAND(J)。X 的取值在 $j = 1$ 处给定，Y 的取值在 $j =$ nj 处给定。在 $j = 1$ 与 $j =$ nj 之间的任何中间计算中，不得改动 X 的取值。各维度是按 $n = 6$（每个网格点处未知变量的个数）和 nj $= 402$（网格点的个数，其中包括映像点，若有）选定的。这些维度可针对具体问题作相应修改。 $D$ 数组的第二维取为 2n $+ 1$，以容纳方程 C.18、C.19 和 C.20 中出现的 2n $+ 1$ 个未知数，尽管只需为原始的 $n$ × $n$ 数组提供数值。 $E$ 数组的第二维为 $n + 1$，因为 $\xi_{k}$ 就存放在那里。

子程序 MATINV 用于求解在每个 $j$ 值处出现的线性方程 C.19、C.23、C.24 和 C.27。若在某个 $j$ 值处发现这些方程所对应矩阵的行列式为零，程序将在输出中报告这一情况。这通常表明方程未全部编入程序，或这些方程并非彼此独立。它也可能表明 $j = 1$ 处的方程不足以确定映像点，而 $j = 1$ 和 $j = 2$ 处的方程则足以同时确定边界点和映像点。在极少数情况下，它可能表明试探解不合适，因而行列式为零。

@@CODE@@
SUBROUTINE MATINV (N,M,DETERM)
      IMPLICIT REAL*8(A-H,O-Z)
      COMMON A(6,6),B(6,6),C(6,402),D(6,13)
      DIMENSION ID(6)
      DETERM = 1.0
      DO 1 I = 1,N
    1 ID(I) = 0
      DO 18 NN = 1,N
        BMAX = 1.1
        DO 6 I = 1,N
          IF (ID(I).NE.0) GO TO 6
          BNEXT = 0.0
          BTRY = 0.0
          DO 5 J = 1,N
            IF (ID(J).NE.0) GO TO 5
            IF (DABS(B(I,J)).LE.BNEXT) GO TO 5
            BNEXT = DABS(B(I,J))
            IF (BNEXT.LE.BTRY) GO TO 5
            BNEXT = BTRY
            BTRY = DABS(B(I,J))
            JC = J
    5     CONTINUE
          IF (BNEXT.GE.BMAX*BTRY) GO TO 6
          BMAX = BNEXT/BTRY
          IROW = I
          JCOL = JC
    6   CONTINUE
        IF (ID(JC).EQ.0) GO TO 8
        DETERM = 0.0
        RETURN
    8   ID(JCOL) = 1
        IF (JCOL.EQ.IROW) GO TO 12
        DO 10 J = 1,N
          SAVE = B(IROW,J)
          B(IROW,J) = B(JCOL,J)
   10   B(JCOL,J) = SAVE
        DO 11 K = 1,M
          SAVE = D(IROW,K)
          D(IROW,K) = D(JCOL,K)
   11   D(JCOL,K) = SAVE
   12   F = 1.0/B(JCOL,JCOL)
        DO 13 J = 1,N
   13   B(JCOL,J) = B(JCOL,J)*F
        DO 14 K = 1,M
   14   D(JCOL,K) = D(JCOL,K)*F
        DO 18 I = 1,N
          IF (I.EQ.JCOL) GO TO 18
          F = B(I,JCOL)
          DO 16 J = 1,N
   16     B(I,J) = B(I,J) - F*B(JCOL,J)
          DO 17 K = 1,M
   17     D(I,K) = D(I,K) - F*D(JCOL,K)
   18   CONTINUE
      RETURN
      END
@@ENDCODE@@

经验表明，如 C.2 节所述，求解变化量 $\Delta c_{k}$ 具有明显优点。该做法的一些优点如下：

1. 方程的右侧即为 $G_{i}(j)$，它与原始方程有简单的关系，从而便于检查计算机程序。

2. 当迭代过程收敛时， $G_{i}(j)$ 将趋于零。这提供了明确的收敛判据，并可确保：只要 $G_{i}(j)$ 编程正确，即使 $A_{i,k}, B_{i,k}$ 和 $D_{i,k}$ 有误，所得的解也是正确的。这种迭代方法甚至可能有助于某些线性方程组的求逆。

3. 由于方程 C.14 所表示的关系， $A_{i,k}, B_{i,k}$ 和 $D_{i,k}$ 的计算更为容易。这有助于得到系数的解析式，因为它们是 $G_{i}(j)$ 的导数，而后者本身又与原始方程相联系。此外，还可以编写 AUTOBAND 程序，用数值导数来计算这些系数。这大大加快了编程速度，但有两个困难。数值导数所用的增量若过小，会因舍入误差引入误差；若过大，则对导数的近似很差。（不过请参见第 2 条。）此外，数值导数必须多次求值，这会显著增加计算时间。

下面给出这样一个 AUTOBAND 程序的示例。它写成一个由主程序调用的子程序，通过反复调用子程序 EQN(J，EQ，JP，K，DC) 来提供 BAND 所需的信息；该子程序进而计算控制方程 EQ(I)——这些方程写成在得到正确答案时等于零的形式——计算时使未知量 C(K，JP) 增加一个 DC 的增量。

@@CODE@@
SUBROUTINE AUTOBAND
      IMPLICIT REAL*8 (A-H,O-Z)
      DIMENSION CC(6,402),DC(6),EQ(6)
      COMMON A(6,6),B(6,6),C(6,402),D(6,13),G(6),X(6,6),Y(6,6),N,NJ
      JCOUNT = 0
      DC(1) = 2.E-7
      DC(2) = 0.00002
      DC(4) = 0.01*DABS(AMP)
      IF (DC(4).LT.1.D-5) DC(4) = 1.D-5
      DC(3) = DC(4)/0.1
      DC(5) = 0.00001
      DC(6) = 0.00002
    7 JCOUNT = JCOUNT + 1
      DO 8 J = 1,NJ
        DO 8 I = 1,N
    8   CC(I,J) = C(I,J)
      J = 0
      DO 9 I = 1,N
        DO 9 K = 1,N
          Y(I,K) = 0.0D0
    9   X(I,K) = 0.0D0
   10 J = J + 1
      DO 11 I = 1,N
        G(I) = 0.0D0
        DO 11 K = 1,N
          A(I,K) = 0.0D0
          B(I,K) = 0.0D0
   11   D(I,K) = 0.0D0
      CALL EQN(J,EQ,1,1,0.0D0)
      G(1) = EQ(1)
      G(2) = EQ(2)
      G(3) = EQ(3)
      G(4) = EQ(4)
      G(5) = EQ(5)
      G(6) = EQ(6)
      DO 20 K = 1,N
        CALL EQN(J,EQ,J,K,DC(K))
        DO 12 I = 1,N
   12   B(I,K) = -(EQ(I) - G(I))/DC(K)
        IF (J.EQ.1) GO TO 14
        CALL EQN(J,EQ,J-1,K,DC(K))
        DO 13 I = 1,N
   13   A(I,K) = -(EQ(I) - G(I))/DC(K)
   14   IF (J.EQ.NJ) GO TO 16
        CALL EQN(J,EQ,J+1,K,DC(K))
        DO 15 I = 1,N
   15   D(I,K) = -(EQ(I) - G(I))/DC(K)
   16   IF (J.NE.1) GO TO 18
        CALL EQN(J,EQ,J+2,K,DC(K))
        DO 17 I = 1,N
   17   X(I,K) = -(EQ(I) - G(I))/DC(K)
   18   IF (J.NE.NJ) GO TO 20
        CALL EQN(J,EQ,J-2,K,DC(K))
        DO 19 I = 1,N
   19   Y(I,K) = -(EQ(I) - G(I))/DC(K)
   20 CONTINUE
      CALL BAND(J)
      IF (J.LT.NJ) GO TO 10
      DO 21 J = 1,NJ
        IF (C(1,J).LT.-0.99*CC(1,J)) C(1,J) = -0.99*CC(1,J)
        IF (C(N,J).GT.0.05) C(N,J) = 0.05
        IF (C(N,J).LT.-0.05) C(N,J) = -0.05
        DO 21 I = 1,N
   21   C(I,J) = CC(I,J) + C(I,J)
      IF (JCOUNT.GT.11) GO TO 22
      IF (DABS(C(N,NJ)-CC(N,NJ)).GT.1.0D-11*DABS(CC(N,NJ))) GO TO 7
      IF (DABS(C(1,NJ)-CC(1,NJ)).GT.1.0D-11*DABS(CC(1,NJ))) GO TO 7
   22 RETURN
      END

      SUBROUTINE EQN(J,EQ,JP,K,DC)
      IMPLICIT REAL*8 (A-H,O-Z)
      COMMON A(6,6),B(6,6),C(6,402),D(6,13),G(6),X(6,6),Y(6,6),N,NJ
      DIMENSION EQ(6)
      CSAVE = C(K,JP)
      C(K,JP) = C(K,JP) + DC
C
C     EQUATION 1 . . .
    1 EQ(1) = 0.0
C     insert appropriate equation here
C
C     EQUATION 2 . . .
    2 EQ(2) = 0.0
C     insert appropriate equation here
C
C     EQUATION 3 . . .
    3 EQ(3) = 0.0
C     insert appropriate equation here
C
C     EQUATION 4 . . .
    4 EQ(4) = 0.0
C     insert appropriate equation here
C     and similarly for the other equations.
      C(K,JP) = CSAVE
      RETURN
      END
@@ENDCODE@@

## C.5 电迁移对极限电流影响的计算程序

本程序给出一个示例，说明如何利用前面介绍的子程序求解一个具体问题，即离子迁移对极限电流的影响（参见第 19 章）。每次迭代从语句 5 开始，先为 $j$ 的每个值建立系数 A、 $B, D$ 和 $G$，再对 $j$ 的每个值调用子程序 BAND(J)。程序中 U(I) 与 $z_{i}u_{i}$ 成正比，电位为第 n 个未知变量，其余未知量为 $n - 1$ 个物种的浓度。MODE 为 1 表示 Nernst 停滞扩散层，为 2 表示生长汞滴或向静止流体中的非稳态扩散，为 3 表示旋转圆盘。网格尺寸为 $H$，CR0 为电极处反应物的浓度（在极限电流下等于零）。对于低于极限电流的情形，浓差过电位也按第 20.1 节的稀溶液推导计算（参见方程 20.7）。

![Figure C.1: BANDmap for migration program set up for oxygen reduction from a solution of NaCl. An alternative would be to use bulk boundary conditions only for the first four equations (for the potential and three concentrations) and to let one ion concentration in the bulk, say Cl-, to be determined by electroneutrality.](images/Figure_C_1.png)

程序的核心部分位于两虚线之间，其中真正重要的语句（即定义 $G$ 值的语句）带有下划线。本程序是按变化量 $\Delta C_{k}$ 编写的。读者可以循着 $j$ 和方程编号 $i$ 的各个取值，判断所指定的是哪些方程或边界条件。

图 C.1 给出了一个 BAND 图。这是一种辅助工具，可明确显示正在求解哪些方程以及它们如何与边界方程相配合。这里每个溶质物种都有一个物料平衡方程（旋转圆盘及其他边界层流动用方程 19.4，生长汞滴及其他瞬态或渗透型问题用 19.9，Nernst 停滞扩散层及其他准电位问题用 19.12），而电中性（方程 16.3）构成最后一个方程，使方程数目与未知数数目一致。方程 19.5 给出本体溶液中的边界条件。方程 19.8 设定电极处极限反应物的浓度，方程 19.7 则把其他物种在电极处的通量密度与极限反应物的通量密度联系起来。

@@CODE@@
      PROGRAM MIGR
      IMPLICIT REAL*8 (A-H,O-Z)
      COMMON A(6,6),B(6,6),C(6,402),D(6,13),G(6),X(6,6),Y(6,6),N,NJ
C
C     Program for effect of migration on limiting current
      DIMENSION U(6),V(402),DIF(6),Z(6),S(6),CIN(6),REF(6),COLD(6,402)
  102 FORMAT (4F8.4,A6)
  103 FORMAT (/4H NJ=,I4,5H, H=,F6.4//34H SPECIES U DIF Z S/
     1(1X,A6,2X,F8.3,F8.5,2F5.1))
  106 FORMAT (28H ROTATING DISK, Sc**(-1/3)=,F7.4)
  109 FORMAT (27X,F10.6/(1X,A6,2X,2E12.5))
  110 FORMAT (/35H SPECIES CINF CZERO AMP)
  111 FORMAT (8X,'ETA=',F9.4,' mV,  ETA0=',F9.4,' mV')
  112 FORMAT (5F12.8)
  113 FORMAT (6H AMP2=,F10.6,5X,2HV=,F10.6,2X,7HJCOUNT=,I4)
      F = 0.96487
      FRT = 96487.0/8.3143/298.15
      AA = 0.51023262       ! constant a for flow to a rotating disk
      BB = -0.61592201      ! constant b for flow to a rotating disk
C
C     N is the number of unknowns = number of species + 1
C     CR0 is the concentration of the limiting reactant at the electrode.
   99 READ *, N,CR0
      IF (N.LE.0) STOP
C
C     IR is the number of the limiting reactant.
      IR = N - 1
      NM1 = N - 1
C
C     D(I) is multiplied by 1.E5 before reading as DIF(I).
C     Equivalent ionic conductances (with a sign) are read as U(I).
C     These must be divided by F to get z(i)u(i)F. We divide by F/1.E5
C     so that the correct ratio of U(I)/DIF(I) will be maintained.
C     Then C(N,J) = PHI will be in volts.
      READ 102, (U(I),DIF(I),Z(I),S(I),REF(I),I=1,NM1)
      DIFMAX = 0.0
      DO 98 I = 1,NM1
        IF (DIF(I).GT.DIFMAX) DIFMAX = DIF(I)
   98   U(I) = U(I)/F
C
C     Scm3 is the Schmidt number to the -1/3 power. A zero value
C     corresponds to the infinite-Schmidt-number approximation.
      READ *, MODE,NJ,Scm3
      IF (MODE.EQ.1) THEN
        CONST = 0.0
        PRINT *, ' Nernst stagnant diffusion layer'
        AMPD = 1.0
        XIMAX = 1.0
      ELSEIF (MODE.EQ.2) THEN
        CONST = 2.0
        PRINT *, ' growing drop or plane electrode'
        AMPD = 1.128379167
        XIMAX = 3.3*(DIFMAX/DIF(IR))**0.5
      ELSEIF (MODE.EQ.3) THEN
        CONST = 3.0
        PRINT 106, Scm3
        AMPD = 1.119846522      ! 1/GAMMA(4/3)
        XIMAX = 2.0*(DIFMAX/DIF(IR))**(1.0/3.0)
      ENDIF
      H = XIMAX/DBLE(NJ-1)
      PRINT 103, NJ,H,(REF(I),U(I)*F,DIF(I),Z(I),S(I),I=1,NM1)
      PRINT 110
   96 READ *, (CIN(I),I=1,NM1)   ! concentrations in the bulk
      CIN(N) = 0.0               ! potential in the bulk
      IF (CIN(1).LT.0.0) GO TO 99
      DO 4 J = 1,NJ
        V(J) = CONST*H*DBLE(NJ-J)*DIF(IR)
C
C       ZE is zeta in the Von Karman transformation for the rotating
C       disk, see section 15.4.
        ZE = H*DBLE(NJ-J)*(3./AA)**(1./3.)*Scm3
        IF (MODE.EQ.3) V(J) = V(J)*H*DBLE(NJ-J)**2*
     1    (1.0-ZE/AA*(1./3.+BB/6.*ZE+(BB*ZE)**2/30.
     2    +AA*ZE**3/180.-(1.-4.*AA*BB)*ZE**4/1260.))
        C(IR,J) = CR0 + (CIN(IR)-CR0)*DBLE(NJ-J)/DBLE(NJ-1)
        C(N,J) = 0.0             ! initialization
        DO 4 I = 1,NM1
    4   IF (I.NE.IR) C(I,J) = CIN(I)
      JCOUNT = 0
      AMP = 0.0
    5 JCOUNT = JCOUNT + 1
      J = 0
      DO 6 I = 1,N
        DO 6 K = 1,N
          Y(I,K) = 0.0
    6   X(I,K) = 0.0
    7 J = J + 1
      DO 8 I = 1,N
        G(I) = 0.0
        COLD(I,J) = C(I,J)
        DO 8 K = 1,N
          A(I,K) = 0.0
          B(I,K) = 0.0
    8   D(I,K) = 0.0
C-------------------------------------------------------------------
      IF (J.EQ.1) THEN
C       Boundary condition away from electrode
        DO 9 I = 1,N
          G(I) = CIN(I) - C(I,J)
    9     B(I,I) = 1.0
      ELSE
C       Electroneutrality
        DO 11 K = 1,NM1
          G(N) = G(N) - Z(K)*C(K,J)
   11     B(N,K) = Z(K)
        IF (J.LT.NJ) THEN
C         Material balance at an interior point
          DO 12 I = 1,NM1
            PP = U(I)/DIF(I)*(C(N,J+1)-C(N,J-1))/2.0
            PPP = U(I)/DIF(I)*(C(N,J+1)+C(N,J-1)-2.0*C(N,J))
            CP = (C(I,J+1)-C(I,J-1))/2.0
            G(I) = PPP*C(I,J) + PP*CP - H*V(J)/DIF(I)*CP
     1        + C(I,J+1) + C(I,J-1) - 2.0*C(I,J)
            A(I,I) = -1.0 + PP/2.0 - H*V(J)/2.0/DIF(I)
            B(I,I) = 2.0 - PPP
            D(I,I) = -1.0 - PP/2.0 + H*V(J)/2.0/DIF(I)
            A(I,N) = U(I)/DIF(I)*(CP/2.0 - C(I,J))
            B(I,N) = 2.0*U(I)/DIF(I)*C(I,J)
   12       D(I,N) = -U(I)/DIF(I)*(CP/2.0 + C(I,J))
        ELSEIF (J.EQ.NJ) THEN
C         Boundary condition at electrode.
C         Each flux is related to the flux of the principal reactant
C         for a single electrode reaction.
          DO 14 I = 1,NM1
            IF (I.EQ.IR) GO TO 14
            Q = S(I)*DIF(IR)/S(IR)/DIF(I)
            Q2 = (S(I)/S(IR)*U(IR)*CR0 - U(I)*C(I,NJ))/DIF(I)
            PP = U(I)/DIF(I)*(3.0*C(N,J)-4.0*C(N,J-1)+C(N,J-2))
            G(I) = Q*(3.0*C(IR,J)-4.0*C(IR,J-1)+C(IR,J-2))
     1        + Q2*(3.0*C(N,J)-4.0*C(N,J-1)+C(N,J-2))
     2        - (3.0*C(I,J)-4.0*C(I,J-1)+C(I,J-2))
            Y(I,IR) = -Q
            A(I,IR) = 4.0*Q
            B(I,IR) = -3.0*Q
            Y(I,N) = -Q2
            A(I,N) = 4.0*Q2
            B(I,N) = -3.0*Q2
            Y(I,I) = 1.0
            A(I,I) = -4.0
            B(I,I) = 3.0 + PP
   14     CONTINUE
          G(IR) = CR0 - C(IR,J)   ! concentration of the principal reactant
          B(IR,IR) = 1.0
        ENDIF
      ENDIF
      CALL BAND(J)
      IF (J.LT.NJ) GO TO 7
      DO I = 1,N
        DO J = 1,NJ
          C(I,J) = COLD(I,J) + C(I,J)   ! add corrections
        ENDDO
      ENDDO
C-------------------------------------------------------------------
      AMPO = AMP
      I = IR
      J = NJ
      CP = (2.5*C(I,J)-4.8*C(I,J-1)+3.6*C(I,J-2)-1.6*C(I,J-3)
     1    +0.3*C(I,J-4))/1.2/H
      PP = (2.5*C(N,J)-4.8*C(N,J-1)+3.6*C(N,J-2)-1.6*C(N,J-3)
     1    +0.3*C(N,J-4))/1.2/H
      AMP = -H*(U(I)*CR0*PP/DIF(I)+CP)/(CIN(I)-CR0)/AMPD
      IF (DABS(AMP-AMPO).GT.1.E-5*DABS(AMP) .AND. JCOUNT.LE.10) GO TO 5
      IF (DABS(AMP-AMPO).GT.1.E-5*DABS(AMP))
     1  PRINT *, ' The next run did not converge'
      PRINT 109, AMP,(REF(I),C(I,1),C(I,NJ),I=1,NM1)
C     PRINT 112, (H*(NJ-J),(C(I,J),I=1,NM1),J=NJ,1,-1)
      IF (CR0.EQ.0.0) GO TO 96
C
C     Calculation of concentration overpotential.
      AN = 0.0
      ETA0 = 0.0
      CAPINF = 0.0
      DO 16 I = 1,NM1
        AN = AN - S(I)*Z(I)
        IF (S(I).EQ.0.0 .OR. CIN(I).EQ.0.0) GO TO 16
        ETA0 = ETA0 + S(I)*DLOG(CIN(I)/C(I,NJ))
   16   CAPINF = CAPINF + Z(I)*U(I)*CIN(I)
      ETA0 = ETA0/AN/FRT*1000.0
      ETA = -AN/S(IR)*AMP/CAPINF*DIF(IR)*(CIN(IR)-CR0)*XIMAX*AMPD
      ETA = (ETA + C(N,NJ)-C(N,1))*1000.0 + ETA0
      PRINT 111, ETA,ETA0
      GO TO 96
      END
@@ENDCODE@@

一个示例数据文件如下：

@@CODE@@
5 0                                  ! N, CR0
-197.600 5.26000 -1.00000 -4.00000 OH-   ! U(I), DIF(I), Z(I), REF(I)
-76.340 2.03200 -1.00000 0.00000 Cl-
50.110 1.33400 1.00000 0.00000 Na+
0.000 2.00000 0.00000 1.00000 O2
3 101 0.032                          ! MODE, NJ, Scm3
0.0 1.0 1.0 2.E-4                    ! CIN(I) for I = 1 to NM1
-1.0 0.0 0.0 0.0                     ! another set of bulk composition
-5 0 0.0                             ! another problem (or not)
@@ENDCODE@@

## C.6 第二示例：多组分扩散

针对浓溶液的编程方法已见于 Tribollet 和 Newman 的研究[3]。然而，该法相当复杂。若直接对常微分方程编程，分别列出物料平衡方程和多组分扩散方程，则可使该过程大为简化。

下面选一个与前述例子非常相似的例子——离子迁移对极限电流的影响。基本问题与第 19 章所推导的相同，仍可区分三种情形：(i) 停滞的 Nernst 扩散层；(ii) 瞬态问题的相似变换，例如生长汞滴以及向半无限静止介质中的扩散；(iii) 边界层问题，以旋转圆盘电极为例。

此处具体展开情形 2 的输运问题。物料平衡

$$
\frac{\partial c_{i}}{\partial t} = -\nabla\cdot\mathbf{N}_{i}, \tag{C.29}
$$

在不含任何均相化学反应的情况下，该式化为

$$
\frac{dN_{i}}{d\eta} = \frac{2\eta}{c_{T}^{0}} \frac{dc_{i}}{d\eta} , \tag{C.30}
$$

其中

$$
\eta = \frac{y}{2\sqrt{\mathcal{D}_{0R}t}} \tag{C.31}
$$

和

$$
\mathcal{N}_{i} = \frac{2}{c_{T}^{0}}\sqrt{\frac{t}{\mathcal{D}_{0R}}}\,N_{i}. \tag{C.32}
$$

其中 $c_{T}^{0}$ 是 $c_{T}$ 的本体（恒定）值，等于 $\sum c_{i}$； $\mathcal{D}_{0R}$ 则为极限反应物 $R$ 与溶剂之间相互作用的扩散系数值。

为使问题具体化，我们以 NaCl 溶液中 $O_{2}$ 在极限电流下的还原为例；参见习题 11.4。物种为 $H_{2}O, OH^{-}, Cl^{-}, Na^{+}$ 和 $O_{2}$。前 5 个（或 nm 个）变量是 $N_{k}$ 的值。接下来的 5 个变量是摩尔分数 $c_{k}/c_{T}$，编号从 $k =$ nm $+ 1$ 到 $k =$ 2nm（或 $k = 6$ 到 10）。最后一个变量是 $\Phi$，即 $C_{n}$ 或 $C_{11}$。

只有 nm $- 1$ 个（或 4 个）多组分扩散方程是独立的。方程 12.1 变为

$$
c_{i}\nabla\mu_{i} = RT \sum_{k} \frac{1}{c_{T}\mathcal{D}_{ik}} (c_{i}\mathbf{N}_{k} - c_{k}\mathbf{N}_{i}). \tag{C.33}
$$

电化学势项按下式近似：

$$
\nabla\mu_{k} = RT\nabla \ln ( \frac{c_{k}}{c_{T}} ) + z_{k}F\nabla\Phi. \tag{C.34}
$$

如有需要且有可用的数据，可以引入活度系数。

经过变换后，多组分扩散方程变为

$$
\frac{dc_{i}}{d\eta} + \frac{z_{i}Fc_{i}}{RT} \frac{d\Phi}{d\eta} = \sum_{k} \frac{\mathcal{D}_{0R}}{\mathcal{D}_{ik}} (c_{i}N_{k} - c_{k}N_{i}). \tag{C.35}
$$

若数据可得，多组分扩散系数也可以依赖于组成。但在示例程序中，对溶质我们取 $\mathcal{D}_{i0} = \mathcal{D}_{0i} = \mathcal{D}_{i}$，其中 $\mathcal{D}_{0i}$ 指溶质/溶剂相互作用， $D_{i}$ 是稀溶液扩散系数（例如参见表 11.1）；其他情况下取 $\mathcal{D}_{ij} =$ 一大数，从而使这些溶质/溶质相互作用可以忽略（回想 $K_{ij}$ 与 $\mathcal{D}_{ij}$ 之间的互反关系）。

这些方程如何纳入 BAND(J) 程序，如图 C.2 中的 BAND 图所示。在讨论边界条件之前，请注意方程 10（或 2nm）所表达的是所有浓度之和等于 $c_{T}$，即

$$
\sum_{k}x_{i} = 1, \tag{C.36}
$$

而方程 C.11（或 2nm $+ 1$）即电中性方程。

每个一阶方程都为一个边界条件留出了位置。对某些方程采用向后差分，以便在左端为边界条件留出位置。在 BAND 图中，物料平衡方程就是这样处理的。其中最后一个标记为 $R$，要求在电极处设定极限反应物（本例中为 $O_{2}$）的浓度。（这里电极位于左端，本体溶液位于右端，与前例及图 C.1 的情形相反。） $E$ 表示其他物种的通量边界条件，即这些物种的通量密度按法拉第定律与极限反应物的通量密度相关联（后者在问题开始时仍是未知的）：

$s_{i}N_{i} = s_{R}N_{R}$ 在 $x = 0$ 处成立（C.37）。接下来的 4 个（或 nm $- 1$ 个）方程用向前差分写出，从而为三种物种的浓度以及本体溶液中的电位留出位置；另外两个本体值则可看作由最后两个方程确定。（若试图用中性物种的本体浓度来满足电中性，就可能出问题。另一种做法如前例，即用最后 6 个方程指定全部 6 个值，此时须格外小心，确保所设定的值确实满足方程 C.36 和电中性条件。）

![Figure C.2: BANDmap for the effect of migration, using multicomponent diffusion equations. Reduction of O2 from a solution of NaCl.](images/Figure_C_2.png)

下面的计算机程序在两条虚线之间给出程序的核心部分，其中真正重要的方程（即定义 $G$ 值的方程）带有下划线。读者可以循着 $j$ 和方程编号 $i$ 的各个取值，判断所指定的是哪些方程或边界条件。

@@CODE@@
c
c     Transient, multicomponent migration and diffusion.
      IMPLICIT REAL*8 (A-H,O-Z)
      COMMON A(11,11),B(11,11),C(11,402),D(11,23),G(11),X(11,11),
     1       Y(11,11),N,NJ
      DIMENSION COLD(11,402),DIF(7,7),Z(7),S(7),REF(7),U(7),CIN(7)
  101 FORMAT (I4,A6,2E15.5,2F6.1)
  102 FORMAT (4F8.4,A6)
   99 READ *, N,CR0
      IF (N.LE.0) STOP
      READ 102, (U(I),DIF(1,I),Z(I),S(I),REF(I),I=2,N)
      READ *, MODE,NJ,Scm3
   96 READ *, (CIN(I),I=2,N)
      IF (CIN(2).LT.0.0) STOP
      CIN(N+1) = 0.0
      NM = N                ! number of species, including the solvent
      N = 2*N+1             ! number of unknowns, including the potential
      CTOT = 55.5D-3        ! mol/cm3
      CIN(1) = CTOT*1000.
      DO I = 2,NM
        DIF(1,I) = DIF(1,I)*CTOT   ! mol/cm-s, D_i times total concentration
        DIF(I,1) = DIF(1,I)
        CIN(1) = CIN(1) - CIN(I)   ! solvent concentration
      ENDDO
      DO I = 1,NM
        DO K = 1,NM
          IF (DIF(I,K).EQ.0.0) DIF(I,K) = 1.D6   ! large value for solutes
        ENDDO
      ENDDO
c
      H = 6.0/DBLE(NJ-1)
      DO J = 1,NJ
        DO I = 1,NM
          C(I,J) = 0.0                     ! flux densities
          C(NM+I,J) = CIN(I)/CTOT/1000.    ! mole fractions
        ENDDO
        C(N,J) = 0.0                       ! potential
      ENDDO
      REF(1) = ' H2O'
      Z(1) = 0.0
      S(1) = 0.0
      DO I = 1,NM
        PRINT 101, I,REF(I),DIF(1,I)/CTOT,CIN(I),Z(I),S(I)
      ENDDO
      JCOUNT = 0
    5 JCOUNT = JCOUNT + 1
      J = 0
      DO I = 1,N
        DO K = 1,N
          X(I,K) = 0.0
          Y(I,K) = 0.0
        ENDDO
      ENDDO
    7 J = J + 1
      DO I = 1,N
        G(I) = 0.0
        COLD(I,J) = C(I,J)
        DO K = 1,N
          A(I,K) = 0.0
          B(I,K) = 0.0
          D(I,K) = 0.0
        ENDDO
      ENDDO
C-------------------------------------------------------------------
      G(N-1) = 1.0                 ! sum of mole fractions = 1
      G(N) = 0.0                   ! electroneutrality
      DO I = 1,NM
        G(N-1) = G(N-1) - C(NM+I,J)
        B(N-1,NM+I) = 1.0
        G(N) = G(N) - Z(I)*C(NM+I,J)
        B(N,NM+I) = Z(I)
      ENDDO
      IF (J.GT.1) THEN             ! material balances
        DO I = 1,NM
          G(I) = C(I,J) - C(I,J-1)
     1      - 2.0*H*DBLE(J-1+J-2)/2.0*(C(NM+I,J)-C(NM+I,J-1))
          B(I,I) = -1.0
          A(I,I) = 1.0
          B(I,NM+I) = 2.0*H*DBLE(J-1+J-2)/2.0
          A(I,NM+I) = -2.0*H*DBLE(J-1+J-2)/2.0
        ENDDO
      ELSE                         ! boundary conditions at electrode
        G(NM) = 0.0 - C(NM+NM,J)   ! zero concentration of limiting reactant
        B(NM,NM+NM) = 1.0
        DO I = 1,NM-1
          G(I) = S(I)/S(NM)*C(NM,J) - C(I,J)   ! relate flux density
          B(I,I) = 1.0                          ! to that of limiting reactant
          B(I,NM) = -S(I)/S(NM)
        ENDDO
      ENDIF
      IF (J.LT.NJ) THEN            ! multicomponent-diffusion equations
        DO I = 1,NM-1
          G(NM+I) = -(C(NM+I,J+1)-C(NM+I,J))/H
     1      - Z(I)*(C(NM+I,J+1)+C(NM+I,J))/2.0*(C(N,J+1)-C(N,J))/H
          D(NM+I,NM+I) = 1.0/H + Z(I)/2.0*(C(N,J+1)-C(N,J))/H
          B(NM+I,NM+I) = -1.0/H + Z(I)/2.0*(C(N,J+1)-C(N,J))/H
          B(NM+I,N) = -Z(I)*(C(NM+I,J+1)+C(NM+I,J))/2.0/H
          D(NM+I,N) = Z(I)*(C(NM+I,J+1)+C(NM+I,J))/2.0/H
          DO K = 1,NM
            IF (K.NE.I) THEN
              G(NM+I) = G(NM+I) + (C(NM+I,J)*C(K,J)+C(NM+I,J+1)*C(K,J+1)
     1          - C(NM+K,J)*C(I,J)-C(NM+K,J+1)*C(I,J+1))*DIF(1,3)/DIF(I,K)/2.
              B(NM+I,NM+I) = B(NM+I,NM+I) - C(K,J)*DIF(1,3)/DIF(I,K)/2.0
              D(NM+I,NM+I) = D(NM+I,NM+I) - C(K,J+1)*DIF(1,3)/DIF(I,K)/2.0
              B(NM+I,NM+K) = B(NM+I,NM+K) + C(I,J)*DIF(1,3)/DIF(I,K)/2.0
              D(NM+I,NM+K) = D(NM+I,NM+K) + C(I,J+1)*DIF(1,3)/DIF(I,K)/2.0
              B(NM+I,K) = -C(NM+I,J)*DIF(1,3)/DIF(I,K)/2.0
              D(NM+I,K) = -C(NM+I,J+1)*DIF(1,3)/DIF(I,K)/2.0
              B(NM+I,I) = B(NM+I,I) + C(NM+K,J)*DIF(1,3)/DIF(I,K)/2.0
              D(NM+I,I) = D(NM+I,I) + C(NM+K,J+1)*DIF(1,3)/DIF(I,K)/2.0
            ENDIF
          ENDDO
        ENDDO
      ELSE                         ! boundary conditions at bulk
        DO I = 3,NM+1
          G(NM+I-2) = C(NM+I,J) - C(NM+I,J)   ! set concentration or potential
          B(NM+I-2,NM+I) = 1.0
        ENDDO
      ENDIF
      CALL BAND(J)
      IF (J.LT.NJ) GO TO 7
      NERR = 0
      DO J = 1,NJ
        DO I = 1,N
          IF (DABS(C(I,J)).GT.1.D-10*DABS(COLD(I,J))
     1        .AND. DABS(C(I,J)).GT.1.D-18) NERR = NERR + 1
          C(I,J) = COLD(I,J) + C(I,J)
        ENDDO
      ENDDO
C--------------------------------------------------------------------------
      PRINT *, NERR,'fluxes ',(C(I,1),I=1,NM)
      IF (NERR.GT.0 .AND. JCOUNT.LT.30) GO TO 5
      PRINT *, '  z   OH-   Cl-'
      PRINT *, '      Na+   O2'
      PRINT 999, (H*DBLE(J-1),CTOT*1000.*C(7,J),CTOT*1000.*C(8,J)
     1  ,CTOT*1000.*C(9,J),CTOT*1000.*C(10,J), J=1,NJ)
      PRINT *, 'solution number ',JCOUNT
  999 FORMAT (F10.3, 4F15.6)
  997 FORMAT (F10.3, 1P3E15.7)
      END
@@ENDCODE@@

图 C.2 给出了一个 BAND 图，说明控制方程和边界条件如何纳入 BAND 结构。这可与图 C.1 相对照。这里直接对一阶方程编程，采用向前或向后差分，以便在适当位置纳入边界条件。

图 C.3 给出由该程序算得的浓度分布。这可以看作习题 11.4(b) 的一种解答，学生可从中看出各物种的浓度分布与电中性、电迁移和扩散以及电极反应中可能存在的生成或消耗之间的关系。

![Figure C.3: Concentration profiles for reduction of O2 from a solution of NaCl, as calculated by the transient multicomponent-diffusion program.](images/Figure_C_3.png)

## C.7 讨论与结论

此处概述的通过线性化及随后迭代求解耦合非线性差分方程的做法，具有很强的通用性和灵活性，对许多问题都已被证明有效。针对特殊问题，或许可以设计出效率更高的方法，但要以牺牲通用性、付出更多精力为代价。

面对此处所处理的这类问题时，人们还会想到另外两种方法。其一是把导数的系数取为由试探解给出，从而将方程线性化并解耦，例如用 $c^\circ_{1}dc_{2}/dx$ 近似 $c_{1}dc_{2}/dx$。随后在一个循环过程中逐个求解解耦后的方程，得出可用作试探解的新函数。一般而言，其收敛性不如本方法，不过在某些耦合不强的特殊问题上该方法仍然有效。

另一种方法是将问题作为初值问题处理，并构造出所需的初始条件。该方法所需的存储空间很小，但要把补充的初始条件调整到满足 $x = L$ 处的边界条件，则可能很棘手，甚至无法办到。

如前所述，本方法的误差有三个来源：非线性问题的收敛误差（在此可使其小到可以忽略），微分方程的差分逼近误差（随网格间隔 $h$ 而减小），以及计算机中的舍入误差（随网格间距的减小而增大）。若未知量在 $x$ 的某个区域内变化剧烈，则可能无法收敛；在这种情况下，采用奇异摄动方法可能是合适的。

## 参考文献

1. John Newman , “Numerical Solution of Coupled, Ordinary Differential Equations,“ Industrial and Engineering Chemistry Fundamentals, 7 (1968), 514-517.

2. John Newman, “Numerical Solution of Coupled, Ordinary Differential Equations,” Lawrence Radiation Laboratory, University of California, Berkeley, August, 1967 (UCRL-17739).

3. Bernard Tribollet and John Newman, (1984). “Impedance Model for a Concentrated Solution. Application to the Electrodissolution of Copper in Chloride Solutions,” Journal of the Electrochemical Society, 131 (1984), 2780-2785.
