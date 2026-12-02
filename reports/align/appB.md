# appB: EN/ZH aligned prose blocks. Key = ZH block index. "EN: (unaligned)" means no reliable EN match; review against the English chapter file.

## [0]
EN: # Appendix B: Vectors and Tensors
ZH: # 附录 B：矢量与张量

## [1]
EN: VECTORS AND TENSORS Transport equations can become quite lengthy, and this frequently leads one to introduce vector notation, which has several advantages:
ZH: 传输方程有时会变得相当冗长，这常常促使人们引入矢量记号，而矢量记号具有若干优点：

## [2]
EN: 1. The equations become considerably more compact when written in vector notation.
ZH: 1. 用矢量记号书写时，方程会紧凑得多。

## [3]
EN: 2. The equations have significance independent of any particular coordinate system.
ZH: 2. 方程的意义不依赖于任何特定坐标系。

## [4]
EN: 3. It is easier to grasp the meaning of an equation (after the vector notation becomes familiar).
ZH: 3. 熟悉矢量记号之后，更容易领会方程的含义。

## [5]
EN: You may regard vector notation as a form of shorthand writing, but it would be a good idea for you to develop an intuitive feel for the significance of some of the more common vector operations.
ZH: 你可以把矢量记号看作一种速记方式，但最好对若干常用矢量运算的含义形成直觉上的理解。

## [6]
EN: A vector has both magnitude and direction and can be decomposed into components in three rectangular directions:
ZH: 矢量既有大小又有方向，可以分解为沿三个相互垂直方向的分量：

## [8]
EN: Here, $e_{x}, e_{y}$, and $e_{z}$ denote unit vectors in the $x, y$, and $z$ directions, respectively.
ZH: 这里， $e_{x}, e_{y}$ 和 $e_{z}$ 分别表示 $x, y$ 和 $z$ 方向上的单位矢量。

## [9]
EN: The divergence of a vector field is
ZH: 矢量场的散度为

## [11]
EN: (These operations have different forms in other coordinate systems; see Ref. [1], pp. 832-837). This quantity is a scalar whose physical significance can be seen most easily from the continuity equation 15.2:
ZH: （这些运算在其他坐标系中具有不同的形式；参见参考文献 [1]，第 832–837 页。）该量是一个标量，其物理意义从连续性方程 15.2 最容易看出：

## [13]
EN: The mass flux is $\rho v$, showing the direction and magnitude of mass transfer per unit area, and $\nabla \cdot (\rho v)$ represents the rate of mass flowing away from a point-hence the name divergence. We might call $- \nabla \cdot (\rho v)$ the convergence of the mass flux $\rho v$. Then, the equation of continuity says $\partial\rho$ $= -\nabla \cdot (\rho\mathbf{v})$ $\partial t$ rate of accumulation $=$ rate of convergence or net input.
ZH: 质量通量为 $\rho v$，表示单位面积上传质的方向和大小； $\nabla \cdot (\rho v)$ 表示质量自某一点流出的速率——散度之名即由此而来。可以把 $- \nabla \cdot (\rho v)$ 称为质量通量 $\rho v$ 的收敛。于是，连续性方程表明：积累速率 $=$ 收敛速率或净输入，即 $\partial\rho$ $= -\nabla \cdot (\rho\mathbf{v})$ $\partial t$。

## [14]
EN: Similar conservation or continuity equations have appeared in other places, for example, in equations 11.3 and 11.13.
ZH: 类似的守恒或连续性方程也出现在别处，例如方程 11.3 和 11.13。

## [15]
EN: The curl of a vector field yields another vector defined as
ZH: 矢量场的旋度给出另一个矢量，其定义如下：

## [17]
EN: When $v$ is the fluid velocity, $\Omega$ is known as the vorticity, which can be regarded as proportional to the angular velocity (rad/s) of a fluid element. This vector operation is encountered in fluid mechanics and in electromagnetic theory (see equation 3.3), but electrochemists may find little use for it.
ZH: 当 $v$ 为流体速度时， $\Omega$ 称为涡度，可以看作与流体微元的角速度（rad/s）成正比。这种矢量运算在流体力学和电磁理论中都会遇到（见方程 3.3），但电化学家可能很少用到它。

## [18]
EN: The gradient of a scalar field is a vector:
ZH: 标量场的梯度是一个矢量：

## [20]
EN: The gradient of $\Phi$ shows the change of electric potential with position and is the negative of the electric field. The direction of the gradient shows the direction of the greatest change, and the magnitude is the rate of change in this direction. The gradient of a vector field, on the other hand, is a tensor. It has nine components because it is necessary to describe the rate of change of each component of the vector in each of three directions:
ZH: $\Phi$ 的梯度反映电位随位置的变化，且等于电场的负值。梯度的方向给出变化最大的方向，其大小则是该方向上的变化率。另一方面，矢量场的梯度是一个张量。它有九个分量，因为需要描述矢量每个分量沿三个方向各自的变化率：

## [22]
EN: $\partial v_{x}_{y} \partial v_{z}$ $\partial z \partial z \partial z$ A tensor is an operator for vectors. The result of a tensor operating on a vector is another vector:
ZH: 张量是作用于矢量的算符。张量作用于一个矢量，所得结果仍是矢量：

## [24]
EN: (The result of a tensor operating on a vector can also be written $a\cdot\tau$, but this is not the same as $\tau\cdot$ a; see entry 1(d) of Table B.1.)
ZH: （张量作用于矢量的结果也可以写成 $a\cdot\tau$，但它与 $\tau\cdot$ a 并不相同；参见表 B.1 的条目 1(d)。）

## [29]
EN: The stress $\tau$ due to viscous forces is a tensor (see Section 15.2). Its nine components tell us the force acting on surfaces with various orientations:
ZH: 黏性力产生的应力 $\tau$ 是一个张量（见第 15.2 节）。其九个分量给出作用在取向各异的表面上的力：

## [31]
EN: where $n$ is a unit vector normal to a surface and $f$ is the stress on the surface. The equation of motion for a Newtonian fluid of constant density and viscosity (equation 15.10) is a vector equation involving the tensor $\nabla v$. The components of this equation in rectangular coordinates are $\partial v \partial v \partial v \partial v$ 1 $\partial p \partial^{2}v \partial^{2}v \partial^{2}v$
ZH: 其中 $n$ 为垂直于表面的单位矢量， $f$ 为作用在表面上的应力。密度和黏度均为常数的牛顿流体的运动方程（方程 15.10）是一个涉及张量 $\nabla v$ 的矢量方程。该方程在直角坐标系中的各分量如下：

## [33]
EN: This equation and others of frequent use to us can be found written out in several coordinate systems in Ref. [1].
ZH: 本方程以及其他常用的方程，均可在参考文献 [1] 中找到以多种坐标系写出的形式。

## [34]
EN: A few definitions and identities are given in Table B.1. Vectors are denoted by boldface; Latin characters and tensors by boldface Greek characters. The directions $x, y$, and $z$ in rectangular coordinates are denoted 1, 2, and 3, so that $x_{2} = y, e_{2} = e_{y}$, and so on, and sums extend over the indices 1, 2, and 3.
ZH: 表 B.1 列出了若干定义和恒等式。矢量用粗体拉丁字母表示，张量用粗体希腊字母表示。直角坐标系中的方向 $x, y$ 和 $z$ 分别记为 1、2 和 3，因此 $x_{2} = y, e_{2} = e_{y}$，依此类推；求和则遍历指标 1、2 和 3。

## [35]
EN: REFERENCE
ZH: 参考文献

## [36]
EN: 1. R.B. Bird, W.E. Stewart, and E.N. Lightfoot, Transport Phenomena, second edition (New York: Wiley, 2002).
ZH: 1. R.B. Bird，W.E. Stewart和e.N. Lightfoot，《输运现象》，第二版 (纽约: 威利，2002)。
