# appC: EN/ZH aligned prose blocks. Key = ZH block index. "EN: (unaligned)" means no reliable EN match; review against the English chapter file.

## [0]
EN: # Appendix C: Numerical Solution of Coupled, Ordinary Differential Equations
ZH: # 附录 C：耦合常微分方程组的数值解法

## [1]
EN: NUMERICAL SOLUTION OF COUPLED, ORDINARY DIFFERENTIAL EQUATIONS The mathematical modeling of physical phenomena usually finds expression in partial differential equations. Often these reduce to ordinary differential equations, either because only one independent variable is pertinent or because of the applicability of a special technique such as a similarity transformation or the method of separation of variables. The availability of digital computers and a generalized method of solution allows such problems to be treated without the drastic approximations frequently needed to obtain analytic solutions. The original problems are often nonlinear and involve several dependent variables, but by a proper linearization of such problems a convergent iteration scheme usually results, although convergence cannot generally be assured. We discuss here the errors involved in the finite-difference calculations, the linearization of nonlinear problems, the method of solving the linearized equations, and an example by two different methods. Since other, very different techniques (such as the Runge-Kutta method) work well with initial-value problems, attention is restricted here to boundary-value problems-that is, with boundary conditions at $x = 0$ and $x = L$ or $x = \infty$. The procedure used here has been found to be quite useful in a variety of problems, and it seems appropriate to report it[1,2] so that other workers can implement it with ease.
ZH: 物理现象的数学建模通常以偏微分方程的形式表述。这些方程往往化简为常微分方程，原因或在于只有一个自变量起作用，或在于相似变换、分离变量法等特殊方法适用。数字计算机的普及和通用解法的出现，使这类问题无需借助为求解析解而常常必需的大幅近似即可处理。原始问题往往是非线性的，并涉及多个因变量，但对这类问题作适当的线性化之后，通常可得到收敛的迭代格式，尽管一般无法保证收敛。这里我们讨论有限差分计算中涉及的误差、非线性问题的线性化、线性化方程的求解方法，以及用两种不同方法处理的一个例子。由于其他迥然不同的方法（如 Runge-Kutta 法）对初值问题很有效，此处的讨论仅限于边值问题，即在 $x = 0$ 和 $x = L$ 或 $x = \infty$ 处给出边界条件的问题。这里所采用的方法已被证明对各种问题都颇为有用，因此似宜予以报道 [1,2]，以便其他研究者能够方便地实现该方法。

## [2]
EN: Boundary-value problems of interest in the present context arise, for example, in the following situations:
ZH: 就本文所讨论的问题而言，所关心的边值问题出现在以下几种情形中：

## [3]
EN: 1. Mass transfer into a semi-infinite, stagnant medium (penetration model).
ZH: 1. 传入半无限静止介质中的传质（渗透模型）。

## [4]
EN: 2. Mass transfer in a stagnant film or a porous solid, as encountered with heterogeneous catalysis or porous electrode.
ZH: 2. 停滞膜或多孔固体中的传质，如多相催化或多孔电极中所遇到的情形。

## [5]
EN: 3. Mass transfer in boundary layers possessing profiles similar in the distance along a surface. This can include both free and forced convection, and for large Schmidt numbers the similarity of the hydrodynamics ceases to be essential (see Sections 17.5 and 17.6).
ZH: 3. 边界层中的传质，其分布沿表面距离具有相似性。此类问题可包括自由对流和强制对流；当施密特数较大时，流体动力学的相似性也不再是必需的（见第 17.5 节和第 17.6 节）。

## [6]
EN: 4. Velocity distributions in self-similar boundary layers. (See, for example, the hydrodynamics of a rotating disk in Section 15.4.)
ZH: 4. 自相似边界层中的速度分布。（例如，可参见第 15.4 节关于旋转圆盘流体动力学的讨论。）

## [7]
EN: 5. Distribution of charge and mass in diffuse, electric double layers.
ZH: 5. 分散双电层中电荷与质量的分布。

## [8]
EN: 6. Distributions of potential and of hole and electron concentrations in semiconductor electrodes.
ZH: 6. 半导体电极中电位以及空穴浓度和电子浓度的分布。

## [9]
EN: The concentration distributions of several species may be coupled among themselves or with the velocity and temperature fields for a number of reasons.
ZH: 由于多种原因，若干组分的浓度分布可能彼此耦合，也可能与速度场和温度场耦合。

## [10]
EN: 1. The diffusion coefficients, viscosity, and other physical properties depend upon the composition, temperature, and pressure.
ZH: 1. 扩散系数、黏度和其他物理性质取决于组成、温度和压力。

## [11]
EN: 2. The interfacial velocity at the surface is related to the rate of mass transfer.
ZH: 2. 表面处的界面速度与传质速率相关。

## [12]
EN: 3. The species may be charged and interact with each other through the electric potential.
ZH: 3. 组分可能带电，并通过电位彼此相互作用。

## [13]
EN: 4. The components may be involved in heterogeneous or homogeneous reactions described by equilibrium or rate expressions.
ZH: 4. 这些组分可能参与由平衡表达式或速率表达式所描述的非均相反应或均相反应。

## [14]
EN: 5. For free convection, the fluid motion results from density differences created by nonuniform composition and temperature.
ZH: 5. 在自由对流中，流体运动源于组成和温度不均匀所造成的密度差异。

## [15]
EN: The calculation procedure was first generalized to an arbitrary number of coupled equations for treating the effect of ionic migration on limiting currents (see Chapter 19), where an arbitrary number of species may be involved.
ZH: 该计算方法首先被推广到任意数目的耦合方程，用以处理电迁移对极限电流的影响（见第 19 章），其中可涉及任意数目的物种。

## [16]
EN: ## C.1 ERRORS IN FINITE-DIFFERENCE CALCULATIONS
ZH: ## C.1 有限差分计算中的误差

## [17]
EN: In simulation, we frequently use finite-difference approximations to the governing differential equations. This necessarily involves an error, which, however, can be made smaller by using more mesh nodes, characterized by the mesh interval $h$ between nodes. For example, we can write, for a first derivative,
ZH: 在模拟中，我们经常对控制微分方程采用有限差分近似。这必然带来误差，但可以通过使用更多的网格节点来减小该误差，网格节点的疏密由节点间的网格间隔 $h$ 表征。例如，对于一阶导数，可以写出

## [19]
EN: Here the mesh points are at $x_{j}$, where $x_{j+1} - x_{j} = h$. By using a central difference, the error is of order $h^{2}$. This can be a test of our computer program; a calculated overall or local answer should yield a straight line when plotted against $h^{2}$ on linear scales. Using successively smaller values of $h$ permits us to extrapolate to the correct answer.
ZH: 这里网格点位于 $x_{j}$，其中 $x_{j+1} - x_{j} = h$。采用中心差分时，误差为 $h^{2}$ 阶。这一点可用于检验我们的计算机程序：计算所得的整体解或局部解在以线性标度作图、横轴为 $h^{2}$ 时应给出一条直线。取一系列递减的 $h$ 值，即可外推得到正确解。

## [20]
EN: To obtain the error order, expand the unknown, $c_{i}$, in a Taylor series around the mesh point $j$. Express $c_{i}(j + 1)$ and $c_{i}(j - 1)$ in terms of this series. Eliminate the value of $c_{i}(j)$ between the two equations and divide by 2h.
ZH: 为确定误差阶，将未知量 $c_{i}$ 在网格点 $j$ 附近展开为 Taylor 级数，用该级数表示 $c_{i}(j + 1)$ 和 $c_{i}(j - 1)$，然后在两式之间消去 $c_{i}(j)$ 的值并除以 2h。

## [21]
EN: For a first-order differential equation, jagged results are obtained when a central difference is used because, in a sense, adjacent points are not connected to each other; in the calculation the point $j - 1$ is connected to the point at $j + 1$. However, the use of a backward (or forward) difference yields an error of order $h$:
ZH: 对于一阶微分方程，若采用中心差分，所得结果会呈锯齿状，因为在某种意义上相邻点彼此并不相连；在计算中，点 $j - 1$ 与 $j + 1$ 处的点相连。然而，采用后向（或前向）差分则会产生 $h$ 阶的误差：

## [24]
EN: At small values of $h$, this error is larger than an error of $O(h^{2})$.
ZH: 当 $h$ 较小时，该误差大于 $O(h^{2})$ 量级的误差。

## [25]
EN: The situation can be redeemed by instead writing the equation half-way between mesh points:
ZH: 若改在网格点之间的半格点处写出方程，则可弥补这一缺陷：

## [27]
EN: Practically, this means that any other terms in the equation must also be evaluated at this half-mesh point. For example, since $D_{i}(j - 1/2) \approx [D_{i}(j) + D_{i}(j -$ 1)]/2,
ZH: 实际上，这意味着方程中其他任何项也必须在这个半网格点上取值。例如，由于 $D_{i}(j - 1/2) \approx [D_{i}(j) + D_{i}(j -$ 1)]/2,

## [29]
EN: For second-order differential equations, central differences are appropriate:
ZH: 对于二阶微分方程，宜采用中心差分：

## [31]
EN: Remember that these equations and their error orders can be verified by expanding quantities in Taylor series about the appropriate point.
ZH: 记住，这些方程及其误差阶均可通过在相应点附近将各量展开为 Taylor 级数来验证。

## [32]
EN: There is another forward-difference formula for first derivatives:
ZH: 一阶导数还有另一个前向差分公式：

## [34]
EN: This is useful for expressing boundary conditions involving a derivative while still fitting it into the BAND structure. A similar backward-difference formula is useful when the derivative occurs at the right side of the domain:
ZH: 当需要在表达涉及导数的边界条件的同时仍将其纳入 BAND 结构时，这一公式很有用。当导数出现在求解域的右端时，类似的后向差分公式同样有用：

## [36]
EN: Internal boundaries between different regions, such as between a negative porous electrode and a separator, can also be handled with the usual tridiagonal BAND structure by writing a material balance for the half-element on each side of the boundary and then adding them together. Accuracy to order $h^{2}$ can still be achieved by this control-volume approach.
ZH: 不同区域之间的内部边界，例如负多孔电极与隔膜之间的边界，也可以按通常的三对角 BAND 结构处理：对边界两侧各半个单元写出物料平衡，再将二者相加。这种控制体方法仍可达到 $h^{2}$ 阶精度。

## [37]
EN: Another approach to handling boundary conditions at the left or right side of a region is to use an image point, which is outside the region by a distance $h$. Accuracy to order $h^{2}$ is achieved by programming the governing equations at the real boundary point, as at interior points, and programming the derivative boundary condition with a central difference, using the image point and the point just inside the region. This equation is stored at the image point and requires use of the X or Y array (see equation C.16 or C.26). In effect, the unknown at the imaginary point is eliminated between these two equations.
ZH: 处理区域左端或右端边界条件的另一种方法是引入镜像点，该点位于区域之外、距边界 $h$ 处。在实际边界点处像对内部点一样编写控制方程，并用镜像点与区域内紧邻边界的点、以中心差分编写导数边界条件，即可达到 $h^{2}$ 阶精度。该方程存放在镜像点处，需要用到 X 数组或 Y 数组（见方程 C.16 或 C.26）。实际上，这相当于在这两个方程之间消去虚设点处的未知量。

## [38]
EN: For third- and fourth-order differential equations, it is usually convenient to define an auxiliary variable, such as $c_{k} = c_{i}^{''}$, and treat instead coupled first- or second-order equations.
ZH: 对于三阶和四阶微分方程，通常可以方便地定义一个辅助变量，例如 $c_{k} = c_{i}^{''}$ ，并改为处理耦合的一阶或二阶方程。

## [39]
EN: A computer carries a limited number of significant figures, leading to a so-called round-off (truncation) error. Taking derivatives leads to a loss of significant figures, and this is aggravated by using a smaller mesh interval $h$ and more mesh points. Consequently, finite-difference and round-off errors work in opposite directions, one being larger at large $h$ and the other at small $h$. The user should be aware of the limitations of the computer and not push the calculations to too small a value of $h$ in a quest for very accurate results.
ZH: 计算机所能表示的有效数字位数有限，由此产生所谓的舍入（截断）误差。求导会造成有效数字的损失，而采用更小的网格间隔 $h$ 和更多的网格点会使这种损失加剧。因此，有限差分误差与舍入误差的作用方向相反：前者在大 $h$ 时较大，后者在小 $h$ 时较大。使用者应了解计算机的局限，不应为追求很高的精度而把计算推进到 $h$ 过小的程度。

## [40]
EN: Another possible source of errors is convergence over nonlinearities, where the finite-difference equations are not completely satisfied. Such errors can be made as small as wished, particularly by using a method with quadratic convergence characteristics. Here, the error on the kth iteration is proportional to the square of that at the ($k -$ 1)th iteration (after these errors become small). This means that the number of correct significant figures doubles with each iteration. See the next section for more detailed discussion of how to achieve quadratic convergence.
ZH: 另一种可能的误差来源是非线性迭代的收敛不完全，此时有限差分方程并未被完全满足。这类误差可以控制得任意小，尤其是采用具有二次收敛特性的方法时。此时，第 k 次迭代的误差与第 ($k -$ 1) 次迭代的误差的平方成正比（在这些误差变小之后）。这意味着每次迭代后正确有效数字的位数都翻倍。关于如何实现二次收敛的更详细讨论，见下一节。

## [41]
EN: A final source of error may be time stepping. This can have similar principles to finite-difference errors, with the time step $\Delta t$ playing the role of the mesh interval $h$. For example, one can regard battery simulation to involve coupled differential equations in distance, where what is to be solved at time $t$ looks like ordinary differential equations except that there is a dependence on the (now known) answers at $t - \Delta t$.
ZH: 最后一个误差来源可能是时间步进。其原理与有限差分误差类似，只是由时间步长 $\Delta t$ 扮演网格间隔 $h$ 的角色。例如，可以把电池仿真看作沿距离方向的一组耦合微分方程：在时间 $t$ 要求解的方程形式上像常微分方程，只不过还依赖于 $t - \Delta t$ 时刻（此时已知）的解。

## [42]
EN: ## C.2 CONVERGENCE OVER NONLINEARITIES
ZH: ## C.2 非线性问题的收敛性

## [43]
EN: The Newton-Raphson method is frequently applied to a nonlinear governing equation with one unknown, $c$. Seek the solution of
ZH: Newton-Raphson 法常用于求解只含一个未知量 $c$ 的非线性控制方程。试求

## [45]
EN: Let $c^\circ$ be an initial guess, and expand the function in a Taylor series about this point:
ZH: 设 $c^\circ$ 为初始猜测值，并在该点附近将函数展开为 Taylor 级数：

## [47]
EN: Let $\Delta c = c - c^\circ$, and call this a change variable. As an approximation, neglect higher (quadratic, cubic, etc.) terms and set the result to zero:
ZH: 令 $\Delta c = c - c^\circ$，称其为增量变量。作为近似，忽略高阶项（二次项、三次项等），并令结果为零：

## [49]
EN: Successive approximation, by setting $c^\circ$ to the old value of $c^\circ$ plus $\Delta c$, yields quadratic convergence.
ZH: 将 $c^\circ$ 的旧值加上 $\Delta c$ 后重新赋给 $c^\circ$，如此逐次逼近，即可得到二次收敛。

## [50]
EN: This method can be extended to several unknowns. A multidimensional Taylor series is now used, and a matrix inversion is needed to obtain values of $\Delta c_{k}$. In finite-difference calculations, we are likely to be concerned with a more general problem of the form
ZH: 该方法可以推广到多个未知量的情形。此时要使用多维 Taylor 级数，并需通过矩阵求逆求得 $\Delta c_{k}$ 的值。在有限差分计算中，我们要处理的往往是形式更为一般的问题：

## [52]
EN: We consider a number $n$ of unknowns $C_{k}$ designated by the subscript $k$ and defined at the mesh points $j$ by means of $n$ governing equations $g_{i} = 0$, each of which can contain all the unknowns and is defined at all the mesh points.
ZH: 设有 $n$ 个未知量 $C_{k}$，以下标 $k$ 区分，它们由 $n$ 个控制方程 $g_{i} = 0$ 在网格点 $j$ 处定义；每个方程都可以包含全部未知量，并在所有网格点处定义。

## [53]
EN: Again, each equation is expanded in a multidimensional Taylor series around $C_{k}^\circ_{,j}$, terms beyond the linear are dropped, and the result is set equal to zero:
ZH: 同样，将每个方程在 $C_{k}^\circ_{,j}$ 附近展开为多维 Taylor 级数，舍去高于线性的项，并令结果等于零：

## [55]
EN: This can be written in the general form
ZH: 这可以写成一般形式

## [57]
EN: where $^\circ$ | $^\circ$ | $^\circ$ |
ZH: 其中 $^\circ$ | $^\circ$ | $^\circ$ |

## [59]
EN: Equation C.13 is still a matrix equation to solve for $\Delta C_{k,j}$, but all $j$ must be considered at once. This is a tridiagonal matrix with respect to $j$:
ZH: 方程 C.13 仍然是求解 $\Delta C_{k,j}$ 的矩阵方程，但必须把所有 $j$ 同时考虑在内。它对 $j$ 而言是三对角矩阵：

## [60]
EN: B(1) D(1) A(2) B(2) D(2) A(3) B(3) D(3) 0 $\cdot$ ( ) $\Delta$ C $= G$, $\cdot$ $\cdot$ $0\,\text{A}$(nj $- 1$) B(nj $- 1$) D(nj $- 1$) A(nj) B(nj) where $G_{i} = g^\circ_{i,j}$; A, $B$, and $D$ represent ($n \times n$) submatrices embedded in an otherwise zero matrix; $G$ and $\Delta$ C are $n \times$ nj matrices. The A, $B$, C tridiagonal matrix shown above is ($n \times$ nj) $\times (n \times$ nj) if we count all the subarrays as $n \times n$. One wants to use an efficient matrix-inversion routine that takes advantage of the many zero elements. This routine, BAND(j), is described in more detail in the next section. One has here a convenient tool for handling coupled nonlinear differential equations, covering a variety of interesting problems.
ZH: 该矩阵方程即 $\Delta$C $= G$，其中 $G_{i} = g^\circ_{i,j}$；A、$B$ 和 $D$ 表示 ($n \times n$) 子矩阵，嵌在其余元素为零的矩阵中；$G$ 与 $\Delta$C 均为 $n \times$ nj 矩阵。若把所有子数组都按 $n \times n$ 计，则上式所示的 A、$B$、C 三对角矩阵为 ($n \times$ nj) $\times (n \times$ nj) 阶。人们希望采用一种能利用大量零元素的高效矩阵求逆算法；该算法 BAND(j) 将在下一节中更详细地介绍。至此，便有了处理耦合非线性微分方程的一种便利工具，可涵盖多种有意义的问题。

## [61]
EN: To get a little more generality, terms at $j + 2$ and $j - 2$ are added at the ends to facilitate handling boundary conditions with derivatives.
ZH: 为使方法更具一般性，在两端分别加入了 $j + 2$ 和 $j - 2$ 处的项，以便于处理含导数的边界条件。

## [62]
EN: $B D$ X A $B D$ A $B D$ 0 $\cdot$ ( ) $\Delta$ C $= G$, $\cdot$ $\cdot$ $0\,\text{A}$ $B D$ Y A $B$ where $^\circ$ | $^\circ$ |
ZH: $B D$ X A $B D$ A $B D$ 0 $\cdot$ ( ) $\Delta$ C $= G$ ， $\cdot$ $\cdot$ $0\,\text{A}$ $B D$ Y A $B$ 其中 $^\circ$ | $^\circ$ |

## [64]
EN: ## C.3 SOLUTION OF COUPLED, LINEAR, DIFFERENCE EQUATIONS
ZH: ## C.3 耦合线性差分方程组的求解

## [65]
EN: This section details the algorithm for solving for the unknowns. Because change variables $\Delta C_{k}$ do not need to be used, the program was written to solve a matrix equation where $G_{i}$ need not be zero when the program converges. Hence, the notation here uses $C_{k}$ instead of $\Delta C_{k}$ as the unknown.
ZH: 本节详述求解未知量的算法。由于不必使用增量变量 $\Delta C_{k}$，程序被编写成可求解这样的矩阵方程：程序收敛时 $G_{i}$ 无须为零。因此，这里的记号以 $C_{k}$ 而不是 $\Delta C_{k}$ 作为未知量。

## [66]
EN: The method is to start solving for the unknowns from left to right, but doing this requires a more complicated system because the values at $j + 1$ are not yet known. To handle this difficulty, the unknowns are expressed in terms of trial values $\xi_{k}(j)$ and a matrix $E$ that will allow later back substitution. This form is contained in equations (C.17, C.22), although the former requires an additional $x$ array to handle the X array. When reaching the right (nj) mesh point, there is enough information to calculate the unknowns $C_{k}(nj)$. Finally, one goes back through the system, from right to left, making back substitutions according to equation C.22 and lastly equation C.17. This procedure is elaborated upon below.
ZH: 该方法是从左至右依次求解未知量，但这样做需要一个更为复杂的体系，因为 $j + 1$ 处的值尚未求得。为解决这一困难，将未知量表示为试探值 $\xi_{k}(j)$ 与一个矩阵 $E$ 的组合，以便随后进行回代。这种形式见于方程 (C.17、C.22)，不过前者还需要额外的 $x$ 数组来处理 X 数组。当推进到最右侧的 (nj) 网格点时，已有足够的信息算出未知量 $C_{k}(nj)$。最后再自右向左遍历整个体系，按方程 C.22、最终按方程 C.17 逐次回代。这一过程将在下文详细说明。

## [67]
EN: At $j = 1$, the equations are
ZH: 在 $j = 1$ 处，方程为

## [69]
EN: There is no point for $j = 0$, so $A_{i,k}$ does not appear. However, in order to allow for the treatment of complex boundary conditions, the third term involving the unknowns at $j = 3$ has been added. For $j = 1$, let $C_{k}(j)$ take the form
ZH: 不存在 $j = 0$ 的网格点，因此不出现 $A_{i,k}$。不过，为了便于处理复杂的边界条件，又添加了涉及 $j = 3$ 处未知量的第三项。对于 $j = 1$，令 $C_{k}(j)$ 取如下形式

## [71]
EN: The term in $x$ permits the term in X in equation C.16 to be handled. Substitution into equation C.16 shows that $\xi_{k}, E_{k,l}$, and $x_{k,l}$ satisfy the equations
ZH: 含 $x$ 的项使方程 C.16 中的 X 项得以处理。将其代入方程 C.16 可知，$\xi_{k}, E_{k,l}$ 和 $x_{k,l}$ 满足下列方程组

## [75]
EN: which all have the same matrix of coefficients $B_{i,k}$ and which can be readily solved.
ZH: 它们都具有相同的系数矩阵 $B_{i,k}$ ，并且可以很容易地求解。

## [76]
EN: For the intermediate points, the governing equations are
ZH: 对于中间点，控制方程为

## [78]
EN: For the intermediate points, except $j =$ nj, the unknowns $C_{k}$ assume the form
ZH: 对于中间点，除 $j =$ nj外，未知量 $C_{k}$ 的表达式为

## [80]
EN: a little simpler than equation C.17. Substitution of equation C.22 into equation C.21 to eliminate first $C_{k}(j - 1)$ and then $C_{k}(j)$ and setting the remaining coefficient of each $C_{k}(j + 1)$ equal to zero yield a set of equations for the determination of $\xi_{k}$ and $E_{k,l}$:
ZH: 这比方程 C.17 稍简单一些。将方程 C.22 代入方程 C.21，先消去 $C_{k}(j - 1)$，再消去 $C_{k}(j)$，并令每个 $C_{k}(j + 1)$ 的剩余系数等于零，即得到一组用于确定 $\xi_{k}$ 和 $E_{k,l}$ 的方程：

## [83]
EN: where
ZH: 其中

## [85]
EN: The solution of these linear equations at each point $j$ is again straightforward, but the point at $j - 1$ must be calculated first, since $\xi_{k}(j - 1)$ appears on the right side of equation C.23 and $E_{k,l}(j - 1)$ appears in the matrix of coefficients $b_{i,k}$. The equations for $j = 2$ actually take a slightly different form since equation C.17 should be used instead of equation C.22 to eliminate $C_{k}(1)$ from equation C.21.
ZH: 在每个点 $j$ 处求解这些线性方程同样直截了当，但必须先算出 $j - 1$ 处的值，因为 $\xi_{k}(j - 1)$ 出现在方程 C.23 的右端，而 $E_{k,l}(j - 1)$ 出现在系数矩阵 $b_{i,k}$ 中。$j = 2$ 时的方程形式略有不同，因为此时应改用方程 C.17 而不是方程 C.22，以从方程 C.21 中消去 $C_{k}(1)$。

## [86]
EN: Finally, for $j =$ nj, one has
ZH: 最后，对于 $j =$ nj，有

## [88]
EN: where the coefficients $Y_{i,k}$ again allow the introduction of derivative boundary conditions at the upper limit ($x = L$) of the domain of interest, in the same way that the coefficients $X_{i,k}$ do at $x = 0$. If $C_{k}(j - 2)$ and $C_{k}(j - 1)$ are eliminated by means of equation C.22, then the values of $C_{k}(nj)$ can be determined from the resulting equations:
ZH: 其中系数 $Y_{i,k}$ 同样可以在所关心区域的上限（ $x = L$ ）处引入导数边界条件，其方式与系数 $X_{i,k}$ 在 $x = 0$ 处相同。若利用方程 C.22 消去 $C_{k}(j - 2)$ 和 $C_{k}(j - 1)$，则可由所得方程确定 $C_{k}(nj)$ 的值：

## [90]
EN: where
ZH: 其中

## [92]
EN: Having in hand values for $C_{k}(j)$ for $j =$ nj, one is now in a position to determine $C_{k}(j)$ in reverse order in $j$ from equation C.22 and finally to determine $C_{k}(1)$ from equation C.17. Such repetitive calculations are, of course, intended to be carried out with a digital computer.
ZH: 在已得到 $j =$ nj 的 $C_{k}(j)$ 值之后，就可以从方程 C.22 出发，按 $j$ 的相反顺序确定 $C_{k}(j)$，并最终由方程 C.17 确定 $C_{k}(1)$。当然，这类重复计算本就应该由数字计算机来完成。

## [93]
EN: Because the boundary-value problem involves boundary conditions at both $x = 0$ and $x = L$, it is not possible to start at either end and obtain final values of the unknowns; this is possible only for initial-value problems. Instead, BAND makes two passes through the domain of interest, in opposite directions. In equation C.22, $E_{k,l}$ allows the effects of the boundary conditions at $x = L$ to be propagated back through the domain, the effect not being realized until the back substitution is complete.
ZH: 由于边值问题在 $x = 0$ 和 $x = L$ 两端都给定边界条件，因此不可能从任一端出发就得到未知数的最终值；只有初值问题才能这样做。BAND 的做法是在所关心的区域内沿相反方向作两次扫描。在方程 C.22 中， $E_{k,l}$ 使 $x = L$ 处边界条件的影响得以反向传播到整个区域，而这种影响要到回代完成后才体现出来。

## [94]
EN: ## C.4 PROGRAM FOR COUPLED, LINEAR DIFFERENCE EQUATIONS
ZH: ## C.4 耦合线性差分方程组的计算程序

## [95]
EN: All the steps for solving coupled, linear difference equations have been given above. However, to program these complicated steps is a bit tricky, and it is easy to make a mistake. Consequently, we give here subroutines, written in Fortran 77, for implementing the solution method. To solve a problem, one then only needs to write a main program that supplies values of A, $B, D$, and $G$ appropriate to that problem. Remember that $G$ represents the governing equations and A, $B$, and $D$ are derivatives according to equations C.14. An example of a main program that uses these subroutines is given in the next section.
ZH: 求解耦合线性差分方程的所有步骤已在上文给出。然而，将这些复杂步骤编成程序颇为棘手，很容易出错。因此，我们在下面给出用 Fortran 77 编写的子程序，以实现上述求解方法。求解某一问题时，只需编写一个主程序，为该问题提供相应的 A、 $B, D$ 和 $G$ 值。请记住， $G$ 表示控制方程，而 A、 $B$ 和 $D$ 是按方程 C.14 定义的导数。下一节给出一个使用这些子程序的主程序示例。

## [96]
EN: To save storage space, the arrays A, $B, D$, and $G$ are to be supplied by the main program for each value of $j$, and the subroutine BAND(J) is to be called for each value of $j$. The values of X are to be supplied for $j = 1$, and the values of Y are to be supplied for $j =$ nj. The values of X are not to be disturbed for any intermediate calculations between $j = 1$ and $j =$ nj. The dimensions have been selected for $n = 6$, the number of unknown variables at each mesh point, and nj $= 402$, the number of mesh points including image points, if any. These can be changed appropriately for a particular problem. The second dimension of the $D$ array is to be 2n $+ 1$, to accommodate the 2n $+ 1$ unknowns represented in equations C.18, C.19, and C.20, although values need to be supplied only for the original $n$ by $n$ array. The second dimension of the $E$ array is $n + 1$ since $\xi_{k}$ is stored there.
ZH: 为节省存储空间，A、 $B, D$ 和 $G$ 各数组由主程序按 $j$ 的每个值提供，并按 $j$ 的每个值调用子程序 BAND(J)。X 的取值在 $j = 1$ 处给定，Y 的取值在 $j =$ nj 处给定。在 $j = 1$ 与 $j =$ nj 之间的任何中间计算中，不得改动 X 的取值。各维度是按 $n = 6$（每个网格点处未知变量的个数）和 nj $= 402$（网格点的个数，其中包括映像点，若有）选定的。这些维度可针对具体问题作相应修改。 $D$ 数组的第二维取为 2n $+ 1$，以容纳方程 C.18、C.19 和 C.20 中出现的 2n $+ 1$ 个未知数，尽管只需为原始的 $n$ × $n$ 数组提供数值。 $E$ 数组的第二维为 $n + 1$，因为 $\xi_{k}$ 就存放在那里。

## [97]
EN: The subroutine MATINV is used to solve the linear equations C.19, C.23, C.24, and C.27, which arise at each value of $j$. If, at any value of $j$, the determinant of the matrix of these equations is found to be zero, this fact is reported in the output. This usually indicates that all the equations have not been programmed or that they are not all independent. It can also indicate that the equations for $j = 1$ are not sufficient to determine the image points, although the equations for $j = 1$ and $j = 2$ would be sufficient to determine both the boundary point and the image point. In rare instances, it may indicate that the trial solution is inadequate and gives a zero determinant.
ZH: 子程序 MATINV 用于求解在每个 $j$ 值处出现的线性方程 C.19、C.23、C.24 和 C.27。若在某个 $j$ 值处发现这些方程所对应矩阵的行列式为零，程序将在输出中报告这一情况。这通常表明方程未全部编入程序，或这些方程并非彼此独立。它也可能表明 $j = 1$ 处的方程不足以确定映像点，而 $j = 1$ 和 $j = 2$ 处的方程则足以同时确定边界点和映像点。在极少数情况下，它可能表明试探解不合适，因而行列式为零。

## [98]
EN: SUBROUTINE MATINV (N,M,DETERM) IMPLICIT REAL*8(A-H,O-Z) COMMON A(6,6),B(6,6),C(6,402),D(6,13) DIMENSION ID(6) $DETERM=1.0$ DO 1 $I=1,N$ 1 $ID(I)=0$ DO 18 $NN=1,N$ $BMAX=1.1$ DO 6 $1=1,N$ IF(ID(I).NE.0) GO TO 6 $BNEXT=0.0$ $BTRY=0.0$ DO $5\,\text{J}$=1,N IF(ID(J).NE.0) GO TO 5 IF(DABS(B(I,J)).LE.BNEXT) GO TO 5 $BNEXT=DABS(B(I,J))$ IF(BNEXT.LE.BTRY) GO TO 5 $BNEXT=BTRY$ $BTRY=DABS(B(I,J))$ $JC=J$ 5 CONTINUE IF(BNEXT.GE.BMAX*BTRY) GO TO 6 $BMAX=BNEXT/BTRY$ $IROW=I$ $JCOL=JC$ 6 CONTINUE IF(ID(JC).EQ.O) GO TO 8 $DETERM=0.0$ RETURN 8 $ID(JCOL)=1$ IF(JCOL.EQ.IROW) GO TO 12 DO $10\,\text{J}$=1,N $SAVE=B(IROW$, J) $B(IROW,J)=B(JCOL,J)$ 10 $B(JCOL,J)=SAVE$ DO $11\,\text{K}$=1,M $SAVE=D(IROW,K)$ $D(IROW,K)=D(JCOL,K)$ 11 $D(JCOL,K)=SAVE$ $12\,\text{F}$=1.0/B(JCOL,JCOL) DO $13\,\text{J}$=1,N 13 $B(JCOL,J)=B(JCOL,J)*F$ DO $14\,\text{K}$=1,M 14 $D(JCOL,K)=D(JCOL,K)*F$ DO 18 $I=1,N$ IF(I.EQ.JCOL) GO TO 18 $F=B(I,JCOL)$ DO $16\,\text{J}$=1,N 16 $B(I,J)=B(I,J)-F*B(JCOL,J)$ DO $17\,\text{K}$=1,M 17 $D(I,K)=D(I,K)-F*D(JCOL,K)$ 18 CONTINUE RETURN END Experience suggests that there are distinct advantages in solving for the change variables $\Delta c_{k}$, as developed in Section C.2. Some advantages of this procedure are:
ZH: SUBROUTINE MATINV (N,M,DETERM) IMPLICIT REAL*8(A-H,O-Z) COMMON A(6,6),B(6,6),C(6,402),D(6,13) DIMENSION ID(6) DETERM=1.0 DO 1 I=1,N 1 ID(I)=0 DO 18 NN=1,N BMAX=1.1 DO 6 I=1,N IF(ID(I).NE.0) GO TO 6 BNEXT=0.0 BTRY=0.0 DO 5 J=1,N IF(ID(J).NE.0) GO TO 5 IF(DABS(B(I,J)).LE.BNEXT) GO TO 5 BNEXT=DABS(B(I,J)) IF(BNEXT.LE.BTRY) GO TO 5 BNEXT=BTRY BTRY=DABS(B(I,J)) JC=J 5 CONTINUE IF(BNEXT.GE.BMAX*BTRY) GO TO 6 BMAX=BNEXT/BTRY IROW=I JCOL=JC 6 CONTINUE IF(ID(JC).EQ.0) GO TO 8 DETERM=0.0 RETURN 8 ID(JCOL)=1 IF(JCOL.EQ.IROW) GO TO 12 DO 10 J=1,N SAVE=B(IROW,J) B(IROW,J)=B(JCOL,J) 10 B(JCOL,J)=SAVE DO 11 K=1,M SAVE=D(IROW,K) D(IROW,K)=D(JCOL,K) 11 D(JCOL,K)=SAVE 12 F=1.0/B(JCOL,JCOL) DO 13 J=1,N 13 B(JCOL,J)=B(JCOL,J)*F DO 14 K=1,M 14 D(JCOL,K)=D(JCOL,K)*F DO 18 I=1,N IF(I.EQ.JCOL) GO TO 18 F=B(I,JCOL) DO 16 J=1,N 16 B(I,J)=B(I,J)-F*B(JCOL,J) DO 17 K=1,M 17 D(I,K)=D(I,K)-F*D(JCOL,K) 18 CONTINUE RETURN END 经验表明，如 C.2 节所述，求解变化量 $\Delta c_{k}$ 具有明显优点。该做法的一些优点如下：

## [99]
EN: 1. The right side of the equation, which becomes $G_{i}(j)$, has a simple relationship to the original equation, thereby facilitating the checking of the computer program.
ZH: 1. 方程的右侧即为 $G_{i}(j)$，它与原始方程有简单的关系，从而便于检查计算机程序。

## [100]
EN: 2. $G_{i}(j)$ will vanish when the iteration process converges. This provides a clear convergence criterion and ensures that if an answer is obtained it is correct, if $G_{i}(j)$ has been programmed correctly, even if $A_{i,k}, B_{i,k}$, and $D_{i,k}$ are in error. This iteration procedure might even help with the inversion of certain linear equations.
ZH: 2. 当迭代过程收敛时， $G_{i}(j)$ 将趋于零。这提供了明确的收敛判据，并可确保：只要 $G_{i}(j)$ 编程正确，即使 $A_{i,k}, B_{i,k}$ 和 $D_{i,k}$ 有误，所得的解也是正确的。这种迭代方法甚至可能有助于某些线性方程组的求逆。

## [101]
EN: 3. $A_{i,k}, B_{i,k}$, and $D_{i,k}$ can be calculated with greater ease because of the relationships represented by equation C.14. This can help obtain an analytic form for the coefficients because they are derivatives of $G_{i}(j)$, which is itself related back to the original equation. Furthermore, one can develop an AUTOBAND program in which the coefficients are calculated by numerical derivatives. This greatly speeds the programming, but there are two difficulties. The increment used for the numerical derivatives can lead to errors if it is too small, because of round-off error, or if it is too large, because it yields a poor approximation to the derivative. (See, however, item 2.) The numerical derivative must also be evaluated many times, and this significantly increases the computation time.
ZH: 3. 由于方程 C.14 所表示的关系， $A_{i,k}, B_{i,k}$ 和 $D_{i,k}$ 的计算更为容易。这有助于得到系数的解析式，因为它们是 $G_{i}(j)$ 的导数，而后者本身又与原始方程相联系。此外，还可以编写 AUTOBAND 程序，用数值导数来计算这些系数。这大大加快了编程速度，但有两个困难。数值导数所用的增量若过小，会因舍入误差引入误差；若过大，则对导数的近似很差。（不过请参见第 2 条。）此外，数值导数必须多次求值，这会显著增加计算时间。

## [102]
EN: A sample of such an AUTOBAND program is given below. This is stated as a subroutine that would be called by a main program, and it succeeds in providing the information necessary for BAND by repeatedly calling the subroutine EQN(J,EQ,JP,K,DC), which in turn evaluates the governing equations (EQ(I)), written so as to equal zero when the correct answer has been obtained, with unknown C(K,JP) incremented by an amount DC.
ZH: 下面给出这样一个 AUTOBAND 程序的示例。它写成一个由主程序调用的子程序，通过反复调用子程序 EQN(J，EQ，JP，K，DC) 来提供 BAND 所需的信息；该子程序进而计算控制方程 EQ(I)——这些方程写成在得到正确答案时等于零的形式——计算时使未知量 C(K，JP) 增加一个 DC 的增量。

## [103]
EN: SUBROUTINE AUTOBAND IMPLICIT REAL*8 (A-H,O-Z) DIMENSION CC(6,402),DC(6),EQ(6) COMMON A(6,6),B(6,6),C(6,402),D(6,13),G(6),X(6,6),Y(6,6),N,NJ $JCOUNT=0$ $DC(1)=2.E-7$ $DC(2)=0.00002$ $DC(4)=0.01*DABS(AMP)$ IF(DC(4).LT.1.d-5) $DC(4)=1.d-5$ $DC(3)=DC(4)/0.1$ $DC(5)=0.00001$ $DC(6)=0.00002$ 7 $JCOUNT=JCOUNT+1$ DO $8\,\text{J}$=1,NJ DO 8 $I=1,N$ 8 $CC(I,J)=C(I,J)$ $J=0$ DO 9 $I=1,N$ DO $9\,\text{K}$=1,N $Y(I,K)=0.0D0$ 9 $X(I,K)=0.0D0$ $10\,\text{J}$=J+1 DO 11 $I=1,N$ $G(I)=0.0D0$ DO $11\,\text{K}$=1,N $A(I,K)=0.0D0$ $B(I,K)=0.0D0$ 11 $D(I,K)=0.0D0$ CALL EQN(J,EQ,1,1,0.0D0) $G(1)=EQ(1)$ $G(2)=EQ(2)$ $G(3)=EQ(3)$ $G(4)=EQ(4)$ $G(5)=EQ(5)$ $G(6)=EQ(6)$ DO $20\,\text{K}$=1,N CALL EQN(J,EQ,J,K,DC(K)) DO 12 $I=1,N$ 12 $B(I,K)=-(EQ(I)-G(I))/DC(K)$ IF(J.EQ.l) GO TO 14 CALL EQN(J,EQ,J-l,K,DC(K)) DO 13 $I=1,N$ $13\,\text{A}$(I,K)=-(EQ(I)-G(I))/DC(K) 14 IF(J.EQ.NJ) GO TO 16 CALL EQN(J,EQ,J+1,K,DC(K)) DO 15 $I=1,N$ 15 $D(I,K)=-(EQ(I)-G(I))/DC(K)$ 16 IF(J.NE.1) GO TO 18 CALL EQN(J,EQ,J+2,K,DC(K)) DO 17 $I=1,N$ 17 $X(I,K)=-(EQ(I)-G(I))/DC(K)$ 18 IF(J.NE.NJ) GO TO 20 CALL EQN(J,EQ,J-2,K,DC(K)) DO 19 $I=1,N$ 19 $Y(I,K)=-(EQ(I)-G(I))/DC(K)$ 20 CONTINUE CALL BAND(J) IF(J.LT.NJ) GO TO 10 DO $21\,\text{J}$=1,NJ IF(C(1,J).LT.-0.99*CC(1,J)) $C(1,J)=-0.99*CC(1,J)$ IF(C(N,J).GT.0.05) $C(N,J)=0.05$ IF(C(N,J).LT.-0.05) $C(N,J)=-0.05$ DO 21 $1=1,N$ $21\,\text{C}$(I,J)=CC(I,J)+C(I,J) IF(JCOUNT.GT.1l) GO TO 22 IF(DABS(C(N,NJ)-CC(N,NJ)).GT.1.0D-11*DABS(CC(N,NJ))) GO TO 7 IF(DABS(C(1,NJ)-CC(1,NJ)).GT.1.OD-11*DABS(CC(1,NJ))) GO TO 7 22 RETURN END SUBROUTINE EQN(J,EQ,JP,K,DC) IMPLICIT REAL*8 (A-H.O-Z) COMMON A(6,6),B(6,6),C(6,402),D(6,13),G(6),X(6,6),Y(6,6),N,NJ DIMENSION EQ(6) $CSAVE=C(K,JP)$ $C(K,JP)=C(K,JP)+DC$ C EQUATION 1 . . .
ZH: SUBROUTINE AUTOBAND IMPLICIT REAL*8 (A-H,O-Z) DIMENSION CC(6,402),DC(6),EQ(6) COMMON A(6,6),B(6,6),C(6,402),D(6,13),G(6),X(6,6),Y(6,6),N,NJ JCOUNT=0 DC(1)=2.E-7 DC(2)=0.00002 DC(4)=0.01*DABS(AMP) IF(DC(4).LT.1.d-5) DC(4)=1.d-5 DC(3)=DC(4)/0.1 DC(5)=0.00001 DC(6)=0.00002 7 JCOUNT=JCOUNT+1 DO 8 J=1,NJ DO 8 I=1,N 8 CC(I,J)=C(I,J) J=0 DO 9 I=1,N DO 9 K=1,N Y(I,K)=0.0D0 9 X(I,K)=0.0D0 10 J=J+1 DO 11 I=1,N G(I)=0.0D0 DO 11 K=1,N A(I,K)=0.0D0 B(I,K)=0.0D0 11 D(I,K)=0.0D0 CALL EQN(J,EQ,1,1,0.0D0) G(1)=EQ(1) G(2)=EQ(2) G(3)=EQ(3) G(4)=EQ(4) G(5)=EQ(5) G(6)=EQ(6) DO 20 K=1,N CALL EQN(J,EQ,J,K,DC(K)) DO 12 I=1,N 12 B(I,K)=-(EQ(I)-G(I))/DC(K) IF(J.EQ.1) GO TO 14 CALL EQN(J,EQ,J-1,K,DC(K)) DO 13 I=1,N 13 A(I,K)=-(EQ(I)-G(I))/DC(K) 14 IF(J.EQ.NJ) GO TO 16 CALL EQN(J,EQ,J+1,K,DC(K)) DO 15 I=1,N 15 D(I,K)=-(EQ(I)-G(I))/DC(K) 16 IF(J.NE.1) GO TO 18 CALL EQN(J,EQ,J+2,K,DC(K)) DO 17 I=1,N 17 X(I,K)=-(EQ(I)-G(I))/DC(K) 18 IF(J.NE.NJ) GO TO 20 CALL EQN(J,EQ,J-2,K,DC(K)) DO 19 I=1,N 19 Y(I,K)=-(EQ(I)-G(I))/DC(K) 20 CONTINUE CALL BAND(J) IF(J.LT.NJ) GO TO 10 DO 21 J=1,NJ IF(C(1,J).LT.-0.99*CC(1,J)) C(1,J)=-0.99*CC(1,J) IF(C(N,J).GT.0.05) C(N,J)=0.05 IF(C(N,J).LT.-0.05) C(N,J)=-0.05 DO 21 I=1,N 21 C(I,J)=CC(I,J)+C(I,J) IF(JCOUNT.GT.11) GO TO 22 IF(DABS(C(N,NJ)-CC(N,NJ)).GT.1.0D-11*DABS(CC(N,NJ))) GO TO 7 IF(DABS(C(1,NJ)-CC(1,NJ)).GT.1.0D-11*DABS(CC(1,NJ))) GO TO 7 22 RETURN END SUBROUTINE EQN(J,EQ,JP,K,DC) IMPLICIT REAL*8 (A-H,O-Z) COMMON A(6,6),B(6,6),C(6,402),D(6,13),G(6),X(6,6),Y(6,6),N,NJ DIMENSION EQ(6) CSAVE=C(K,JP) C(K,JP)=C(K,JP)+DC C EQUATION 1 . . .

## [104]
EN: 1 $EQ(1)=0.0$ ! insert appropriate equation here C EQUATION 2 . . .
ZH: 1 $EQ(1)=0.0$ ! insert appropriate equation here C EQUATION 2 . . .

## [105]
EN: 2 $EQ(2)=0.0$ ! insert appropriate equation here C EQUATION 3 . . .
ZH: 2 $EQ(2)=0.0$ ! insert appropriate equation here C EQUATION 3 . . .

## [106]
EN: 3 $EQ(3)=0.0$ ! insert appropriate equation here C EQUATION 4 . . .
ZH: 3 $EQ(3)=0.0$ ! insert appropriate equation here C EQUATION 4 . . .

## [107]
EN: 4 $EQ(4)=0.0$ ! insert appropriate equation here C and similarly for the other equations.
ZH: 4 $EQ(4)=0.0$ ! insert appropriate equation here C and similarly for the other equations.

## [108]
EN: $C(K,JP)=CSAVE$ RETURN END
ZH: $C(K,JP)=CSAVE$ RETURN END

## [109]
EN: ## C.5 PROGRAM FOR THE EFFECT OF IONIC MIGRATION ON LIMITING CURRENTS
ZH: ## C.5 电迁移对极限电流影响的计算程序

## [110]
EN: This program gives an example of the use of the subroutines presented earlier to solve a particular problem, that of the effect of ionic migration on limiting currents (see Chapter 19). Each iteration begins at statement 5 and involves setting up the coefficients A, $B, D$, and $G$ for each value of $j$ followed by calling subroutine BAND(J) for each value of $j$. In the program, U(I) is proportional to $z_{i}u_{i}$, and the electric potential is the nth unknown variable, the other unknowns being the $n - 1$ species concentrations. MODE is 1 for a Nernst stagnant diffusion layer, 2 for a growing mercury drop or unsteady diffusion into a stagnant fluid, and 3 for a rotating disk. The mesh size is $H$, and CR0 is the concentration of the reactant at the electrode (equal to zero at the limiting current). For cases below the limiting current, the concentration overpotential is also calculated according to the dilute solution development in Section 20.1 (see equation 20.7).
ZH: 本程序给出一个示例，说明如何利用前面介绍的子程序求解一个具体问题，即离子迁移对极限电流的影响（参见第 19 章）。每次迭代从语句 5 开始，先为 $j$ 的每个值建立系数 A、 $B, D$ 和 $G$，再对 $j$ 的每个值调用子程序 BAND(J)。程序中 U(I) 与 $z_{i}u_{i}$ 成正比，电位为第 n 个未知变量，其余未知量为 $n - 1$ 个物种的浓度。MODE 为 1 表示 Nernst 停滞扩散层，为 2 表示生长汞滴或向静止流体中的非稳态扩散，为 3 表示旋转圆盘。网格尺寸为 $H$，CR0 为电极处反应物的浓度（在极限电流下等于零）。对于低于极限电流的情形，浓差过电位也按第 20.1 节的稀溶液推导计算（参见方程 20.7）。

## [112]
EN: The heart and core of the program lies between the dashed lines, and the really important statements, which define values of $G$, are underlined. This program is written with change variables $\Delta C_{k}$. You can follow the various values of $j$ and equation numbers $i$ which determine which equations or boundary conditions are specified.
ZH: 程序的核心部分位于两虚线之间，其中真正重要的语句（即定义 $G$ 值的语句）带有下划线。本程序是按变化量 $\Delta C_{k}$ 编写的。读者可以循着 $j$ 和方程编号 $i$ 的各个取值，判断所指定的是哪些方程或边界条件。

## [113]
EN: Figure C.1 gives a BANDmap. This is an aid that shows explicitly what equations are being solved and how they fit in with the boundary equations. Here there is a material-balance equation for each solute species (equation 19.4 for the rotating disk and other boundary-layer flows, 19.9 for the growing mercury drop and other transient or penetration-type problems, or 19.12 for the Nernst stagnant diffusion layer and other quasi-potential problems), and electroneutrality (equation 16.3) constitutes the last equation so that the number of equations agrees with the number of unknowns. Equation 19.5 states the boundary conditions in the bulk solution. Equation 19.8 sets the concentration of the limiting reactant at the electrode, and equation 19.7 relates the flux densities at the electrode of the other species to that of the limiting reactant.
ZH: 图 C.1 给出了一个 BAND 图。这是一种辅助工具，可明确显示正在求解哪些方程以及它们如何与边界方程相配合。这里每个溶质物种都有一个物料平衡方程（旋转圆盘及其他边界层流动用方程 19.4，生长汞滴及其他瞬态或渗透型问题用 19.9，Nernst 停滞扩散层及其他准电位问题用 19.12），而电中性（方程 16.3）构成最后一个方程，使方程数目与未知数数目一致。方程 19.5 给出本体溶液中的边界条件。方程 19.8 设定电极处极限反应物的浓度，方程 19.7 则把其他物种在电极处的通量密度与极限反应物的通量密度联系起来。

## [114]
EN: C PROGRAM MIGR IMPLICIT REAL*8 (A-H,O-Z) COMMON A(6,6),B(6,6),C(6,402),D(6,13),G(6),X(6,6),Y(6,6),N,NJ C Program for effect of migration on limiting current DIMENSION U(6),V(402),DIF(6),Z(6),S(6),CIN(6),REF(6),cold(6,402) 102 FORMAT (4F8.4.A6) 103 FORMAT (/4H $NJ=,I4,5H, H=,F6.4//34H$ SPECIES $U$ DIF $Z$ $1\,\text{S}$/(1X,A6,2X,F8.3,F8.5,2F5.1)) 106 FORMAT (28H ROTATING DISK, $Sc**(-1/3)=,F7.4$) 109 FORMAT (27X.F10.6/(1X,A6,2X, 2E12.5)) 110 FORMAT (/35H SPECIES CINF CZERO AMP) 111 FORMAT ($8X,’ETA=’,F9.4,’$ mV, $ETA0=’,F9.4,’$ mV’) 112 FORMAT (5f12.8) 113 FORMAT ( 6H $AMP2=,F10.6,5X,2HV=,F10.6,2X,7HJC0UNT=,I4$) $F = 0.96487$ $FRT=96487.0/8.3143/298.15$ $AA=0.51023262$ ! constant a for flow to a rotating disk $BB=-0.61592201$ ! constant $b$ for flow to a rotating disk C $N$ is the number of unknowns $=$ number of species $+ 1$ C CR0 is thev concentration of the limiting reactant at the electrode.
ZH: C PROGRAM MIGR IMPLICIT REAL*8 (A-H,O-Z) COMMON A(6,6),B(6,6),C(6,402),D(6,13),G(6),X(6,6),Y(6,6),N,NJ C Program for effect of migration on limiting current DIMENSION U(6),V(402),DIF(6),Z(6),S(6),CIN(6),REF(6),COLD(6,402) 102 FORMAT (4F8.4,A6) 103 FORMAT (/4H NJ=,I4,5H, H=,F6.4//34H SPECIES U DIF Z S/(1X,A6,2X,F8.3,F8.5,2F5.1)) 106 FORMAT (28H ROTATING DISK, Sc**(-1/3)=,F7.4) 109 FORMAT (27X,F10.6/(1X,A6,2X,2E12.5)) 110 FORMAT (/35H SPECIES CINF CZERO AMP) 111 FORMAT (8X,'ETA=',F9.4,' mV, ETA0=',F9.4,' mV') 112 FORMAT (5F12.8) 113 FORMAT (6H AMP2=,F10.6,5X,2HV=,F10.6,2X,7HJC0UNT=,I4) F = 0.96487 FRT=96487.0/8.3143/298.15 AA=0.51023262 ! constant a for flow to a rotating disk BB=-0.61592201 ! constant b for flow to a rotating disk C N is the number of unknowns = number of species + 1 C CR0 is the concentration of the limiting reactant at the electrode.

## [115]
EN: 99 READ *, N,CR0 IF(N.LE.0) STOP C IR is the number of the limiting reactant.
ZH: 99 READ *, N,CR0 IF(N.LE.0) STOP C IR is the number of the limiting reactant.

## [116]
EN: $IR=N-1$ $NM1=N-1$ C D(I) is multiplied by 1.E5 before reading as DIF(I). C Equivalent ionic conductances (with a sign) are read as C U(I). These must be divided by $F$ to get z(i)u(i)F. C We divide by F/1.E5 so that the correct ratio of U(I)/DIF(I) C will be maintained. Then C(N,J) $=$ PHI will be in volts.
ZH: $IR=N-1$ $NM1=N-1$ C D(I) is multiplied by 1.E5 before reading as DIF(I). C Equivalent ionic conductances (with a sign) are read as C U(I). These must be divided by $F$ to get z(i)u(i)F. C We divide by F/1.E5 so that the correct ratio of U(I)/DIF(I) C will be maintained. Then C(N,J) $=$ PHI will be in volts.

## [117]
EN: READ 102, ($U(I),DIF(I),Z(I),S(I),REF(I),I=1,NM1$) $DIFMAX=0.0$ DO 98 $1=1,NM1$ IF(DIF(I).GT.DIFMAX) $DIFMAX=DIF(I)$ 98 U(I) $=$ U(I)/F C Scm3 is the Schmidt number to the -1/3 power. A zero value C corresponds to the infinite-Schmidt-number approximation.
ZH: READ 102, ( $U(I),DIF(I),Z(I),S(I),REF(I),I=1,NM1$ ) $DIFMAX=0.0$ DO 98 $1=1,NM1$ IF(DIF(I).GT.DIFMAX) $DIFMAX=DIF(I)$ 98 U(I) $=$ U(I)/F C Scm3 is the Schmidt number to the -1/3 power. C A zero value corresponds to the infinite-Schmidt-number approximation.

## [118]
EN: READ *, MODE,NJ,Scm3 if(mode.eq.1) then $CONST=0.0$ PRINT *, ’ Nernst stagnant diffusion layer’ $AMPD=1.0$ $XIMAX=1.0$ elseif(mode.eq.2) then $CONST= 2.0$ PRINT *, ’ growing drop or plane electrode’ $AMPD=1.128379167$ $XIMAX=3.3*(DIFMAX/DIF(IR))**0.5$ elseif(mode.eq.3) then $CONST= 3.0$ PRINT 106, Scm3 ! rotating disk $AMPD=1.119846522$ ! 1/GAMMA(4/3) $XIMAX=2.0*(DIFMAX/DIF(IR))**(1.0/3.0)$ endif $H=$ XIMAX/dble(NJ-1) PRINT 103, $NJ,H,(REF(I),U(I)*F,DIF(I),2(1),S(I),I=1,NM1)$ PRINT 110 96 READ *, ($CIN(I),I=1,NM1$) ! concentrations in the bulk $CIN(N)=0.0$ ! potential in the bulk IF(CIN(1).LT.0.0) GO TO 99 DO $4\,\text{J}$=1,NJ $V(J)=CONST*H*dble(NJ-J)*DIF(IR)$ C ZE is zeta in the Von Karman transformation for the C rotating disk, see section 15.4.
ZH: READ *, MODE,NJ,Scm3 if(mode.eq.1) then CONST=0.0 PRINT *, ' Nernst stagnant diffusion layer' AMPD=1.0 XIMAX=1.0 elseif(mode.eq.2) then CONST= 2.0 PRINT *, ' growing drop or plane electrode' AMPD=1.128379167 XIMAX=3.3*(DIFMAX/DIF(IR))**0.5 elseif(mode.eq.3) then CONST= 3.0 PRINT 106, Scm3 ! rotating disk AMPD=1.119846522 ! 1/GAMMA(4/3) XIMAX=2.0*(DIFMAX/DIF(IR))**(1.0/3.0) endif H= XIMAX/dble(NJ-1) PRINT 103, NJ,H,(REF(I),U(I)*F,DIF(I),Z(I),S(I),I=1,NM1) PRINT 110 96 READ *, (CIN(I),I=1,NM1) ! concentrations in the bulk CIN(N)=0.0 ! potential in the bulk IF(CIN(1).LT.0.0) GO TO 99 DO 4 J=1,NJ V(J)=CONST*H*dble(NJ-J)*DIF(IR) C ZE is zeta in the Von Karman transformation for the C rotating disk, see section 15.4.

## [119]
EN: $ZE=H*dble(NJ-J)*(3./AA)**(1./3.)*Scm3$ IF(MODE.EQ.3) $V(J)=V(J)*H*dble(NJ-J)$ 1*(1.0-ZE/AA*(1./3.+BB/6.*ZE+(BB*ZE)**2/30.
ZH: $ZE=H*dble(NJ-J)*(3./AA)**(1./3.)*Scm3$ IF(MODE.EQ.3) $V(J)=V(J)*H*dble(NJ-J)$ 1*(1.0-ZE/AA*(1./3.+BB/6.*ZE+(BB*ZE)**2/30. 1+AA*ZE**3/180.-(1.-4.*AA*BB)*ZE**4/1260.))

## [120]
EN: 1+AA*ZE**3/180.-(1.-4.*AA*BB)*ZE**4/1260.))
ZH: C(IR,J)= CR0 + (CIN(IR) -CR0)*dble(NJ-J)/dble(NJ-1) C(N,J)= 0.0 ! initialization DO 4 I=1,NM1 4 IF(I.NE.IR) C(I,J)= CIN(I) JCOUNT=0 AMP=0.0 5 JCOUNT=JCOUNT+1 J=0 DO 6 I=1,N DO 6 K=1,N Y(I,K)=0.0 6 X(I,K)=0.0 7 J=J+1 DO 8 I=1,N G(I)=0.0 cold(i,j)=c(i,j) DO 8 K=1,N A(I,K)=0.0 B(I,K)=0.0 8 D(I,K)=0.0 ------------------------------------------------------------------- if(j.eq.1) then C Boundary condition away from electrode DO 9 I=1,N G(I)= CIN(I)-c(i,j) 9 B(I,I)=1.0 else C Electroneutrality DO 11 K=1,NM1 g(n)=g(n)-z(k)*c(k,j) 11 B(N,K)= Z(K) if(j.lt.nj) then C Material balance at an interior point DO 12 I=1,NM1 PP= U(I)/DIF(I)*(C(N,J+1)-C(N,J-1))/2.0 PPP= U(I)/DIF(I)*(C(N,J+1)+C(N,J-1)-2.0*C(N,J)) CP= (C(I,J+1) - C(I,J-1))/2.0 G(I)= PPP*C(I,J) + PP*CP - H*V(J)/DIF(I)*CP %+c(i,i+1)+c(i,i-1)-2.0*c(i,j) A(I,I)= - 1.0 + PP/2.0 - H*V(J)/2.0/DIF(I) B(I,I)= 2.0 - PPP D(I,I)= - 1.0 - PP/2.0 + H*V(J)/2.0/DIF(I) A(I,N)= U(I)/DIF(I)*(CP/2.0 - C(I,J)) B(I,N)= 2.0*U(I)/DIF(I)*C(I,J) 12 D(I,N)= - U(I)/DIF(I)*(CP/2.0 + C(I,J)) elseif(j.eq.nj) then C Boundary condition at electrode. C Each flux is related to the flux of the principal reactant C for a single electrode reaction.

## [121]
EN: DO 14 $I=1,NM1$ IF(I.EQ.IR) GO TO 14 $Q=S(I)*DIF(IR)/S(IR)/DIF(I)$ $Q2=(S(I)/S(IR)*U(IR)*CR0-U(I)*C(I,NJ))/DIF(I)$ $PP=U(I)/DIF(I)*(3.0*C(N,J)-4.0*C(N,J-1)+C(N,J-2))$ $G(I)=Q*(3.0*c(ir,j)-4.0*c(ir,j-1)+c(ir,j-2))$ %+Q2*(3.0*c(n,j)-4.0*c(n,j-1)+c(n,j-2)) %-(3.0*c(i,j)-4.0*c(i,j-l)+c(i,j-2)) $Y(I,IR)=-Q$ $A(I,IR)=4.0*Q$ $B(I,IR)=-3.0*Q$ $Y(I,N)=-Q2$ $A(I,N)=4.0*Q2$ $B(I,N)=-3.0*Q2$ $Y(I,I)=1.0$ $A(I,I)=-4.0$ $B(I,I)=3.0+PP$ 14 continue $G(IR)=CR0-c(ir,j)$ ! Set concentration of principal reactant.
ZH: DO 14 $I=1,NM1$ IF(I.EQ.IR) GO TO 14 $Q=S(I)*DIF(IR)/S(IR)/DIF(I)$ $Q2=(S(I)/S(IR)*U(IR)*CR0-U(I)*C(I,NJ))/DIF(I)$ $PP=U(I)/DIF(I)*(3.0*C(N,J)-4.0*C(N,J-1)+C(N,J-2))$ $G(I)=Q*(3.0*c(ir,j)-4.0*c(ir,j-1)+c(ir,j-2))$ %+Q2*(3.0*c(n,j)-4.0*c(n,j-1)+c(n,j-2)) %-(3.0*c(i,j)-4.0*c(i,j-l)+c(i,j-2)) $Y(I,IR)=-Q$ $A(I,IR)=4.0*Q$ $B(I,IR)=-3.0*Q$ $Y(I,N)=-Q2$ $A(I,N)=4.0*Q2$ $B(I,N)=-3.0*Q2$ $Y(I,I)=1.0$ $A(I,I)=-4.0$ $B(I,I)=3.0+PP$ 14 continue $G(IR)=CR0-c(ir,j)$ ! Set concentration of principal reactant.

## [122]
EN: $B(IR,IR)=1.0$ endif endif CALL BAND(J) if(j.lt.nj) go to 7 do $i=1,n$ do $j=1,nj$ $c(i,j)=cold(i,j)+c(i,j)$ ! add corrections enddo enddo -------------------------------------------------------------------$AMPO=AMP$ $I=IR$ $j=nj$ $CP=(2.5*C(I,J)-4.8*C(I,J-1)+3.6*C(I,J-2)-1.6*C(I,J-3)+0.3*C(I,J-4)$ 1)/1.2/H $PP=(2.5*C(N,J)-4.8*C(N,J-1)+3.6*C(N,J-2)-1.6*C(N,J-3)+0.3*C(N,J-4)$ 1)/1.2/H $AMP=-H*(U(I)*CR0*PP/DIF(I)+CP)/(CIN(I)-CR0)/AMPD$ if(dabs(amp-ampo).gt.1.e-5*dabs(amp). and. JCOUNT.le.10) go to 5 if(dabs(amp-ampo).gt.1.e-5*dabs(amp)) :PRINT *, ’ The next run did not converge’ PRINT 109, $AMP,(REF(I),C(I,1),C(I,NJ),I=1,NM1)$ $c$ print 112, ($h*(nj-j),(c(i,j),i=1,nm1),j=nj,1,-1$) IF(CR0.EQ.0.0) GO TO 96 C Calculation of concentration overpotential.
ZH: B(IR,IR)=1.0 endif endif CALL BAND(J) if(j.lt.nj) go to 7 do i=1,n do j=1,nj c(i,j)=cold(i,j)+c(i,j) ! add corrections enddo enddo ------------------------------------------------------------------- AMPO=AMP I=IR j=nj CP=(2.5*C(I,J)-4.8*C(I,J-1)+3.6*C(I,J-2)-1.6*C(I,J-3)+0.3*C(I,J-4) 1)/1.2/H PP=(2.5*C(N,J)-4.8*C(N,J-1)+3.6*C(N,J-2)-1.6*C(N,J-3)+0.3*C(N,J-4) 1)/1.2/H AMP=-H*(U(I)*CR0*PP/DIF(I)+CP)/(CIN(I)-CR0)/AMPD if(dabs(amp-ampo).gt.1.e-5*dabs(amp) .and. JCOUNT.le.10) go to 5 if(dabs(amp-ampo).gt.1.e-5*dabs(amp)) :PRINT *, ' The next run did not converge' PRINT 109, AMP,(REF(I),C(I,1),C(I,NJ),I=1,NM1) c print 112, (h*(nj-j),(c(i,j),i=1,nm1),j=nj,1,-1) IF(CR0.EQ.0.0) GO TO 96 C Calculation of concentration overpotential.

## [123]
EN: $AN=0.0$ $ETAO=0.0$ $CAPINF=0.0$ DO 16 $I=1,NM1$ $AN=AN-S(I)*Z(I)$ IF(S(I).EQ.0.0 .OR. CIN(I).EQ.0.0) GO TO 16 $ETA0=ETA0+S(I)*DLOG(CIN(I)/C(I,NJ))$ 16 $CAPINF=CAPINF+Z(I)*U(I)*CIN(I)$ $ETA0=ETA0/AN/FRT*1000.0$ $ETA=-AN/S(IR)*AMP/CAPINF*DIF(IR)*(CIN(IR)-CR0)*XIMAX*AMPD$ $ETA=(ETA+C(N,NJ)-C(N,1))*1000.0 +$ ETA0 PRINT 111, ETA,ETA0 GO TO 96 END A sample data file follows:
ZH: AN=0.0 ETA0=0.0 CAPINF=0.0 DO 16 I=1,NM1 AN=AN-S(I)*Z(I) IF(S(I).EQ.0.0 .OR. CIN(I).EQ.0.0) GO TO 16 ETA0=ETA0+S(I)*DLOG(CIN(I)/C(I,NJ)) 16 CAPINF=CAPINF+Z(I)*U(I)*CIN(I) ETA0=ETA0/AN/FRT*1000.0 ETA=-AN/S(IR)*AMP/CAPINF*DIF(IR)*(CIN(IR)-CR0)*XIMAX*AMPD ETA=(ETA+C(N,NJ)-C(N,1))*1000.0 + ETA0 PRINT 111, ETA,ETA0 GO TO 96 END 一个示例数据文件如下：

## [124]
EN: 5 0 ! $N$, CR0 -197.600 5.26000 -1.00000-4.00000 OH- !U(I), DIF(I), Z(I), REF(I) -76.340 2.03200 -1.00000 0.00000 Cl50.110 1.33400 1.00000 0.00000 Na+ 0.000 2.00000 0.00000 1.00000 O2 3 101 0.032 ! MODE, NJ, Scm3 0.0 1.0 1.0 2.E-4 ! CIN (I) for $I = 1$ to NM1 -1.0 0.0 0.0 0.0 ! another set of bulk composition (or not) -5 0 0.0 ! another problem (or not)
ZH: 5 0 ! N, CR0 -197.600 5.26000 -1.00000 -4.00000 OH- ! U(I), DIF(I), Z(I), REF(I) -76.340 2.03200 -1.00000 0.00000 Cl- 50.110 1.33400 1.00000 0.00000 Na+ 0.000 2.00000 0.00000 1.00000 O2 3 101 0.032 ! MODE, NJ, Scm3 0.0 1.0 1.0 2.E-4 ! CIN(I) for I = 1 to NM1 -1.0 0.0 0.0 0.0 ! another set of bulk composition (or not) -5 0 0.0 ! another problem (or not)

## [125]
EN: ## C.6 SECOND EXAMPLE: MULTICOMPONENT DIFFUSION
ZH: ## C.6 第二示例：多组分扩散

## [126]
EN: Programming for concentrated solutions is recorded in the study by Tribollet and Newman.[3] However, that procedure is rather complicated. The process is made much more simple by programming directly the ordinary differential equations, setting forth separately the material balances and the multicomponent diffusion equations.
ZH: 针对浓溶液的编程方法已见于 Tribollet 和 Newman 的研究[3]。然而，该法相当复杂。若直接对常微分方程编程，分别列出物料平衡方程和多组分扩散方程，则可使该过程大为简化。

## [127]
EN: We choose an example very similar to the preceding one-the effect of migration on limiting currents. The basic problem is the same as that developed in Chapter 19, and it is still possible to identify three subcases: (i) a stagnant Nernst diffusion layer, (ii) a similarity transformation for transient problems such as the growing mercury drop and diffusion into a semi-infinite stagnant medium, and (iii) boundary-layer problems, as exemplified by the rotating-disk electrode.
ZH: 下面选一个与前述例子非常相似的例子——离子迁移对极限电流的影响。基本问题与第 19 章所推导的相同，仍可区分三种情形：(i) 停滞的 Nernst 扩散层；(ii) 瞬态问题的相似变换，例如生长汞滴以及向半无限静止介质中的扩散；(iii) 边界层问题，以旋转圆盘电极为例。

## [128]
EN: The transport problem for case 2 is developed explicitly here. The material balance
ZH: 此处具体展开情形 2 的输运问题。物料平衡

## [130]
EN: without any homogeneous chemical reactions, transforms to
ZH: 在不含任何均相化学反应的情况下，该式化为

## [132]
EN: where $y$
ZH: 其中 $y$ 为

## [134]
EN: and
ZH: 和

## [136]
EN: The term $c_{T}^{0}$ is the bulk (constant) value of $c_{T}$, which equals $\sum c_{i}$ and $\mathcal{D}_{0R}$ is the value of the diffusion coefficient for interaction between the limiting reactant $R$ and the solvent.
ZH: 其中 $c_{T}^{0}$ 是 $c_{T}$ 的本体（恒定）值，等于 $\sum c_{i}$； $\mathcal{D}_{0R}$ 则为极限反应物 $R$ 与溶剂之间相互作用的扩散系数值。

## [137]
EN: To put a specific problem in our minds, let us treat reduction of $O_{2}$ in a NaCl solution at the limiting current; see Problem 11.4. The species are $H_{2}O, OH^{-}, Cl^{-}, Na^{+}$, and $O_{2}$. The first 5 (or nm) variables are the values of $N_{k}$ . The next five variables are the particle fractions $c_{k}/c_{T}$, numbered from $k =$ nm $+ 1$ to $k =$ 2nm (or $k = 6$ to 10). The last variable is $\Phi$, which becomes $C_{n}$ or $C_{11}$.
ZH: 为使问题具体化，我们以 NaCl 溶液中 $O_{2}$ 在极限电流下的还原为例；参见习题 11.4。物种为 $H_{2}O, OH^{-}, Cl^{-}, Na^{+}$ 和 $O_{2}$。前 5 个（或 nm 个）变量是 $N_{k}$ 的值。接下来的 5 个变量是摩尔分数 $c_{k}/c_{T}$，编号从 $k =$ nm $+ 1$ 到 $k =$ 2nm（或 $k = 6$ 到 10）。最后一个变量是 $\Phi$，即 $C_{n}$ 或 $C_{11}$。

## [138]
EN: Only nm $- 1$ (or 4) multicomponent diffusion equations are independent. Equation 12.1 becomes
ZH: 只有 nm $- 1$ 个（或 4 个）多组分扩散方程是独立的。方程 12.1 变为

## [140]
EN: We approximate the electrochemical potential term according to
ZH: 电化学势项按下式近似：

## [142]
EN: Activity coefficients can be introduced if desired and if data are available.
ZH: 如有需要且有可用的数据，可以引入活度系数。

## [143]
EN: After transformation, the multicomponent diffusion equation becomes
ZH: 经过变换后，多组分扩散方程变为

## [145]
EN: The multicomponent diffusion coefficients can also be dependent on composition if data are available. But in the sample program we take $\mathcal{D}_{i0} = \mathcal{D}_{0i} = \mathcal{D}_{i}$ for solutes where $\mathcal{D}_{0i}$ refers to the solute/solvent interaction and $D_{i}$ is the dilute solution diffusion coefficient (see, e.g., Table 11.1), and $\mathcal{D}_{ij} =$ a large number otherwise, so that these solute/solute interactions are negligible (recall the reciprocal relationship between $K_{ij}$ and $\mathcal{D}_{ij}$).
ZH: 若数据可得，多组分扩散系数也可以依赖于组成。但在示例程序中，对溶质我们取 $\mathcal{D}_{i0} = \mathcal{D}_{0i} = \mathcal{D}_{i}$，其中 $\mathcal{D}_{0i}$ 指溶质/溶剂相互作用， $D_{i}$ 是稀溶液扩散系数（例如参见表 11.1）；其他情况下取 $\mathcal{D}_{ij} =$ 一大数，从而使这些溶质/溶质相互作用可以忽略（回想 $K_{ij}$ 与 $\mathcal{D}_{ij}$ 之间的互反关系）。

## [146]
EN: How these fit into the BAND(J) program is shown in the BANDmap in Figure C.2. Before looking at boundary conditions, note that equation 10 (or 2nm) relates to the fact that all concentrations add to $c_{T}$ or
ZH: 这些方程如何纳入 BAND(J) 程序，如图 C.2 中的 BAND 图所示。在讨论边界条件之前，请注意方程 10（或 2nm）所表达的是所有浓度之和等于 $c_{T}$，即

## [148]
EN: and equation C.11 (or 2nm $+ 1$) is the electroneutrality equation.
ZH: 而方程 C.11（或 2nm $+ 1$）即电中性方程。

## [149]
EN: The first-order equations each provide room for one boundary condition. For some equations, backward differences are used to leave room for a boundary condition at the left. In the BANDmap this is done for the material balances. The last of these, labeled $R$, calls for setting the concentration of the limiting reactant ($O_{2}$ in this example) at the electrode. (Here the electrode is at the left, and the bulk solution is at the right. This is the reverse of that in the preceding example and Figure C.1.) $E$ represents a flux boundary condition for the other species, wherein this flux density is related by Faraday’s law to that of the limiting reactant (which is still unknown at the beginning of the problem):
ZH: 每个一阶方程都为一个边界条件留出了位置。对某些方程采用向后差分，以便在左端为边界条件留出位置。在 BAND 图中，物料平衡方程就是这样处理的。其中最后一个标记为 $R$，要求在电极处设定极限反应物（本例中为 $O_{2}$）的浓度。（这里电极位于左端，本体溶液位于右端，与前例及图 C.1 的情形相反。） $E$ 表示其他物种的通量边界条件，即这些物种的通量密度按法拉第定律与极限反应物的通量密度相关联（后者在问题开始时仍是未知的）：

## [150]
EN: $s_{i}$ $N = N$ at $x = 0$. (C.37) $^{i} s_{R}^{R}$ The next four (or nm $- 1$) equations are written with forward differences. This provides room for conditions of the concentrations of three species and the potential in the bulk. The other two bulk values can be regarded as being set by the last two equations. (This could be a problem if one tries to set the bulk concentration of a neutral species by electroneutrality. An alternative, like that used in the preceding example, would be to specify all six values with the last six equations. This requires care to make sure that the set values do actually satisfy equation C.36 and electroneutrality.)
ZH: $s_{i}N_{i} = s_{R}N_{R}$ 在 $x = 0$ 处成立（C.37）。接下来的 4 个（或 nm $- 1$ 个）方程用向前差分写出，从而为三种物种的浓度以及本体溶液中的电位留出位置；另外两个本体值则可看作由最后两个方程确定。（若试图用中性物种的本体浓度来满足电中性，就可能出问题。另一种做法如前例，即用最后 6 个方程指定全部 6 个值，此时须格外小心，确保所设定的值确实满足方程 C.36 和电中性条件。）

## [152]
EN: The following computer program shows the heart of the program between the dashed lines, and the really important equations, those which define values for $G$, are underlined. You can follow the various values of $j$ and equation numbers $i$, which determine which equations or boundary conditions are specified.
ZH: 下面的计算机程序在两条虚线之间给出程序的核心部分，其中真正重要的方程（即定义 $G$ 值的方程）带有下划线。读者可以循着 $j$ 和方程编号 $i$ 的各个取值，判断所指定的是哪些方程或边界条件。

## [153]
EN: $c$ Transient, multicomponent migration and diffusion.
ZH: $c$ Transient, multicomponent migration and diffusion.

## [154]
EN: IMPLICIT REAL*8 (A-H,O-Z) COMMON A(11,11),B(11,11),C(11,402),D(11,23),G(11),X(11,11) :,Y(11,11),N,NJ dimension cold(11,402),dif(7,7),z(7),s(7),ref(7),u(7),cin(7) 101 format (i4,a6,2el5.5,2f6.1) 102 format (4f8.4,A6) 99 READ *, n,cr0 if(n.le.0) stop read 102, ($U(i),dif(1,i),z(i),s(i),ref(i),i=2,n$) read *, mode,nj,Scm3 96 read *, ($cin(i),i=2,n$) IF(CIN(2).LT.0.0) STOP $cin(n+1)=0.0$ $nm=n$ ! number of species, including the solvent $n=2*n+1$ ! number of unknowns, including the potential $ctot=55.5d-3$ ! mol/cm3 $cin(1)=ctot*1000$.
ZH: IMPLICIT REAL*8 (A-H,O-Z) COMMON A(11,11),B(11,11),C(11,402),D(11,23),G(11),X(11,11),Y(11,11),N,NJ dimension cold(11,402),dif(7,7),z(7),s(7),ref(7),u(7),cin(7) 101 format (i4,a6,2e15.5,2f6.1) 102 format (4f8.4,A6) 99 READ *, n,cr0 if(n.le.0) stop read 102, (U(i),dif(1,i),z(i),s(i),ref(i),i=2,n) read *, mode,nj,Scm3 96 read *, (cin(i),i=2,n) IF(CIN(2).LT.0.0) STOP cin(n+1)=0.0 nm=n ! number of species, including the solvent n=2*n+1 ! number of unknowns, including the potential ctot=55.5d-3 ! mol/cm3 cin(1)=ctot*1000.

## [155]
EN: do $i=2,nm$ $Dif(1,i)=dif(1,i)*ctot$ ! mol/cm-s, Dli times total concentration $Dif(i,1)=Dif(1,i)$ $cin(1)=cin(1)-cin(i)$ ! solvent concentration enddo do $i=1,nm$ do $k=1,nm$ if(dif(i,k).eq.0.0) $dif(i,k)=1.d6$ ! large value for solutes enddo enddo $h=6.0/dble(nj-1)$ do $j=1,nj$ ! initial values do $i=1,nm$ $c(i,j)=0.0$ ! flux densities $c(nm+i,j)=cin(i)/ctot/1000$. ! mole fractions enddo $c(n,j)=0.0$ ! potential enddo $c ref(1)=’$ H20’ $z(1)=0.0$ $s(1)=0.0$ do $i=1,nm$ print 101, i,ref(i),dif(1,i)/ctot,cin(i),z(i),s(i) enddo $jcount=0$ $jcount=jcount+1$ $j=0$ do $i=1,n$ do $k=1,n$ $x(i,k)=0.0$ $y(i,k)=0.0$ enddo enddo $j=j+l$ do $i=1,n$ $g(i)=0.0$ $cold(i,j)=c(i,j)$ do $k=1,n$ $a(i,k)=0.0$ $b(i,k)=0.0$ $d(i,k)=0.0$ enddo enddo -------------------------------------------------------------------$g(n-1)=1.0$ ! sum of mole fractions $= 1$ $g(n)=0.0$ ! electroneutrality do $i=1,nm$ $g(n-1)=g(n-1)-c(nm+i,j)$ $b(n-1,nm+i)=1.0$ $g(n)=g(n)-z(i)*c(nm+i,j)$ $b(n,nm+i)=z$ (i) enddo if(j.gt.1) then ! material balances do $i=1,nm$ $g(i)=c(i,j)-c(i,j-1)$ : -2.0*h*dble(j-1+j-2)/2.0*(c(nm+i,j)-c(nm+i,j-1)) $b(i,i)=-1.0$ $a(i,i)= 1.0$ $b(i,nm+i)=$ 2.0*h*dble(j-1+j-2)/2.0 $a(i,nm+i)=$ -2.0*h*dble(j-1+j-2)/2.0 enddo else ! boundary conditions at electrode $g(nm)=0.0-c(nm+nm,j)$ ! zero concentration of limiting reactant $b(nm,nm+nm)=1.0$ do $i=1,nm-1$ $g(i)=s(i)/s(nm)*c(nm,j)$ -c(i,j) ! relate flux density $b(i,i)=1.0$ ! to that of limiting reactant $b(i,nm)=-s(i)/s(nm)$ enddo endif if(j.lt.nj) then ! multicomponent-diffusion equations do $i=1,nm-1$ $g(nm+i)=-(c(nm+i,j+1)-c(nm+i,j))/h$ : -z(i)*(c(nm+i,j+1)+c(nm+i,j))/2.0*(c(n,j+1)-c(n,j))/h $d(nm+i,nm+i)=$ 1.0/h+z(i)/2.0*(c(n,j+1)-c(n,j))/h $b(nm+i,nm+i)=-1.0/h+z(i)/2.0*(c(n,j+1)-c(n,j))/h$ $b(nm+i,n)=-z(i)*(c(nm+i,j+1)+c(nm+i,j))/2.0/h$ $d(nm+i,n)=$ z(i)*(c(nm+i,j+1)+c(nm+i,j))/2.0/h do $k=1,nm$ if (k.ne.i) then $g(nm+i)=q(nm+i)+(c(nm+i,j)*c(k,j)+c(nm+i,j+1)*c(k,j+1)$ : -c(nm+k,j)*c(i,j)-c(nm+k,j+1)*c(i,j+1))*dif(1,3)/dif(i,k)/2.
ZH: do i=2,nm Dif(1,i)=dif(1,i)*ctot ! mol/cm-s, Dli times total concentration Dif(i,1)=Dif(1,i) cin(1)=cin(1)-cin(i) ! solvent concentration enddo do i=1,nm do k=1,nm if(dif(i,k).eq.0.0) dif(i,k)=1.d6 ! large value for solutes enddo enddo h=6.0/dble(nj-1) do j=1,nj ! initial values do i=1,nm c(i,j)=0.0 ! flux densities c(nm+i,j)=cin(i)/ctot/1000. ! mole fractions enddo c(n,j)=0.0 ! potential enddo ref(1)=' H2O' z(1)=0.0 s(1)=0.0 do i=1,nm print 101, i,ref(i),dif(1,i)/ctot,cin(i),z(i),s(i) enddo jcount=0 5 jcount=jcount+1 j=0 do i=1,n do k=1,n x(i,k)=0.0 y(i,k)=0.0 enddo enddo 7 j=j+1 do i=1,n g(i)=0.0 cold(i,j)=c(i,j) do k=1,n a(i,k)=0.0 b(i,k)=0.0 d(i,k)=0.0 enddo enddo ------------------------------------------------------------------- g(n-1)=1.0 ! sum of mole fractions = 1 g(n)=0.0 ! electroneutrality do i=1,nm g(n-1)=g(n-1)-c(nm+i,j) b(n-1,nm+i)=1.0 g(n)=g(n)-z(i)*c(nm+i,j) b(n,nm+i)=z(i) enddo if(j.gt.1) then ! material balances do i=1,nm g(i)=c(i,j)-c(i,j-1) : -2.0*h*dble(j-1+j-2)/2.0*(c(nm+i,j)-c(nm+i,j-1)) b(i,i)=-1.0 a(i,i)= 1.0 b(i,nm+i)= 2.0*h*dble(j-1+j-2)/2.0 a(i,nm+i)= -2.0*h*dble(j-1+j-2)/2.0 enddo else ! boundary conditions at electrode g(nm)=0.0-c(nm+nm,j) ! zero concentration of limiting reactant b(nm,nm+nm)=1.0 do i=1,nm-1 g(i)=s(i)/s(nm)*c(nm,j) -c(i,j) ! relate flux density b(i,i)=1.0 ! to that of limiting reactant b(i,nm)=-s(i)/s(nm) enddo endif if(j.lt.nj) then ! multicomponent-diffusion equations do i=1,nm-1 g(nm+i)=-(c(nm+i,j+1)-c(nm+i,j))/h : -z(i)*(c(nm+i,j+1)+c(nm+i,j))/2.0*(c(n,j+1)-c(n,j))/h d(nm+i,nm+i)= 1.0/h+z(i)/2.0*(c(n,j+1)-c(n,j))/h b(nm+i,nm+i)=-1.0/h+z(i)/2.0*(c(n,j+1)-c(n,j))/h b(nm+i,n)=-z(i)*(c(nm+i,j+1)+c(nm+i,j))/2.0/h d(nm+i,n)= z(i)*(c(nm+i,j+1)+c(nm+i,j))/2.0/h do k=1,nm if (k.ne.i) then g(nm+i)=q(nm+i)+(c(nm+i,j)*c(k,j)+c(nm+i,j+1)*c(k,j+1) : -c(nm+k,j)*c(i,j)-c(nm+k,j+1)*c(i,j+1))*dif(1,3)/dif(i,k)/2.

## [156]
EN: $b(nm+i,nm+i)=b(nm+i,nm+i)-c(k,j$ )*dif(1,3)/dif(i,k)/2.0 $d(nm+i,nm+i)=d(nm+i,nm+i)-c(k,j+1)*dif(1,3)/dif(i,k)/2.0$ $b(nm+i,nm+k)=b(nm+i,nm+k)+c(i,j$ )*dif(1,3)/dif(i,k)/2.0 $d(nm+i,nm+k)=d(nm+i,nm+k)+c(i,j+1)*dif(1,3)/dif(i,k)/2.0$ $b(nm+i,k)=-c(nm+i,j$ )*dif(1,3)/dif(i,k)/2.0 $d(nm+i,k)=-c(nm+i,j+1)*dif(1,3)/dif(i,k)/2.0$ $b(nm+i,i)=$ b(nm+i,i)+c(nm+k,j )*dif(1,3)/dif(i,k)/2.0 $d(nm+i,i)=$ d(nm+i,i)+c(nm+k,j+1)*dif(l,3)/dif(i,k)/2.0 endif enddo enddo else ! boundary conditions at bulk do $i=3,nm+1$ $g(nm+i-2)=c(nm+i,j)-c(nm+i,j)$ ! set concentration or potential $b(nm+i-2,nm+i)=1.0$ enddo endif $c$ call band(j) if(j.lt.nj) go to 7 $nerr=0$ do $j=l,nj$ do $i=1,n$ if(dabs(c(i,j)).gt.1.d-10*dabs(cold(i,j)) :.and. dabs(c(i,j)).gt.1.d-18) $nerr=nerr+1$ $c(i,j)=cold(i,j)+c(i,j)$ enddo enddo -------------------------------------------------------------------------print *, nerr,’fluxes $’,(c(i,1),i=1,nm)$ if(nerr.gt.0 .and. jcount.lt.30) go to 5 print *, ’ $z$ OH- Cl- ’ :,’ Na+ O2’ print 999, (h*dble(j-1),ctot*1000.*c(7,j),ctot*1000.*c (8,j) :,ctot*1000.*c(9,j),Ctot*1000.*c(10,j), $j=1,nj$ print *, ’solution number ’,jcount 999 format (fl0.3, 4fl5.6) 997 format (fl0.3, Ip3el5.7) end Figure C.2 gives a BANDmap showing how the governing equations and boundary conditions fit into a BAND structure. This can be contrasted with that in Figure C.1. Here first-order equations are programmed directly, with forward or backward differences being used so that the boundary conditions can be fit in where appropriate.
ZH: b(nm+i,nm+i)=b(nm+i,nm+i)-c(k,j)*dif(1,3)/dif(i,k)/2.0 d(nm+i,nm+i)=d(nm+i,nm+i)-c(k,j+1)*dif(1,3)/dif(i,k)/2.0 b(nm+i,nm+k)=b(nm+i,nm+k)+c(i,j)*dif(1,3)/dif(i,k)/2.0 d(nm+i,nm+k)=d(nm+i,nm+k)+c(i,j+1)*dif(1,3)/dif(i,k)/2.0 b(nm+i,k)=-c(nm+i,j)*dif(1,3)/dif(i,k)/2.0 d(nm+i,k)=-c(nm+i,j+1)*dif(1,3)/dif(i,k)/2.0 b(nm+i,i)= b(nm+i,i)+c(nm+k,j)*dif(1,3)/dif(i,k)/2.0 d(nm+i,i)= d(nm+i,i)+c(nm+k,j+1)*dif(1,3)/dif(i,k)/2.0 endif enddo enddo else ! boundary conditions at bulk do i=3,nm+1 g(nm+i-2)=c(nm+i,j)-c(nm+i,j) ! set concentration or potential b(nm+i-2,nm+i)=1.0 enddo endif c call band(j) if(j.lt.nj) go to 7 nerr=0 do j=1,nj do i=1,n if(dabs(c(i,j)).gt.1.d-10*dabs(cold(i,j)) :.and. dabs(c(i,j)).gt.1.d-18) nerr=nerr+1 c(i,j)=cold(i,j)+c(i,j) enddo enddo ------------------------------------------------------------------------- print *, nerr,'fluxes ',(c(i,1),i=1,nm) if(nerr.gt.0 .and. jcount.lt.30) go to 5 print *, ' z OH- Cl- ' :,' Na+ O2' print 999, (h*dble(j-1),ctot*1000.*c(7,j),ctot*1000.*c(8,j) :,ctot*1000.*c(9,j),ctot*1000.*c(10,j), j=1,nj) print *, 'solution number ',jcount 999 format (f10.3, 4f15.6) 997 format (f10.3, 1p3e15.7) end 图 C.2 给出了一个 BAND 图，说明控制方程和边界条件如何纳入 BAND 结构。这可与图 C.1 相对照。这里直接对一阶方程编程，采用向前或向后差分，以便在适当位置纳入边界条件。

## [157]
EN: Figure C.3 gives concentration profiles calculated by the program. This can be considered a solution to Problem 11.4(b), and the student can see how the profiles relate to electroneutrality, migration and diffusion of each species, and production or consumption, if any, in the electrode reaction.
ZH: 图 C.3 给出由该程序算得的浓度分布。这可以看作习题 11.4(b) 的一种解答，学生可从中看出各物种的浓度分布与电中性、电迁移和扩散以及电极反应中可能存在的生成或消耗之间的关系。

## [159]
EN: ## C.7 DISCUSSION AND CONCLUSIONS
ZH: ## C.7 讨论与结论

## [160]
EN: The procedure outlined here for solving coupled, nonlinear, difference equations by linearization and subsequent iteration is quite general and flexible and has proved useful for a number of problems. For special problems it may be possible to devise more efficient methods, but with a loss of generality and an expense of effort.
ZH: 此处概述的通过线性化及随后迭代求解耦合非线性差分方程的做法，具有很强的通用性和灵活性，对许多问题都已被证明有效。针对特殊问题，或许可以设计出效率更高的方法，但要以牺牲通用性、付出更多精力为代价。

## [161]
EN: Two other methods might occur to one faced with a problem of the type treated here. One is to linearize and decouple the equations by taking the coefficients of the derivatives to be given by a trial solution, for example, approximate $c_{1}dc_{2}/dx$ by $c^\circ_{1}dc_{2}/dx$. Then, the decoupled equations are solved one after another in a cyclic process, producing new functions to be used as a trial solution. In general, the convergence behavior is poorer than for the present method, although there are special problems where the coupling is not strong and the method works.
ZH: 面对此处所处理的这类问题时，人们还会想到另外两种方法。其一是把导数的系数取为由试探解给出，从而将方程线性化并解耦，例如用 $c^\circ_{1}dc_{2}/dx$ 近似 $c_{1}dc_{2}/dx$。随后在一个循环过程中逐个求解解耦后的方程，得出可用作试探解的新函数。一般而言，其收敛性不如本方法，不过在某些耦合不强的特殊问题上该方法仍然有效。

## [162]
EN: A second method would be to treat the problem as an initial-value problem and to fabricate the needed initial conditions. This method requires little storage space, but the adjustment of the added initial conditions so as to satisfy the boundary conditions at $x = L$ can be tricky or impossible.
ZH: 另一种方法是将问题作为初值问题处理，并构造出所需的初始条件。该方法所需的存储空间很小，但要把补充的初始条件调整到满足 $x = L$ 处的边界条件，则可能很棘手，甚至无法办到。

## [163]
EN: The errors in the present method arise from three sources, as discussed earlier: convergence errors for the nonlinear problem (which can be made negligibly small here), errors in the difference approximations to the differential equations (which decrease with the mesh interval $h$), and round-off errors in the computer (which increase as the mesh distance is decreased). Convergence may not be possible if there are sharp variations of the unknowns in some region of $x$; in such a case a singular-perturbation method may be appropriate.
ZH: 如前所述，本方法的误差有三个来源：非线性问题的收敛误差（在此可使其小到可以忽略），微分方程的差分逼近误差（随网格间隔 $h$ 而减小），以及计算机中的舍入误差（随网格间距的减小而增大）。若未知量在 $x$ 的某个区域内变化剧烈，则可能无法收敛；在这种情况下，采用奇异摄动方法可能是合适的。

## [164]
EN: ## REFERENCES
ZH: ## 参考文献
