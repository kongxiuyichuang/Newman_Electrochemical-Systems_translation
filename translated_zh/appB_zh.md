# 附录 B：矢量与张量

传输方程有时会变得相当冗长，这常常促使人们引入矢量记号，而矢量记号具有若干优点：

1. 用矢量记号书写时，方程会紧凑得多。

2. 方程的意义不依赖于任何特定坐标系。

3. 熟悉矢量记号之后，更容易领会方程的含义。

你可以把矢量记号看作一种速记方式，但最好对若干常用矢量运算的含义形成直觉上的理解。

矢量既有大小又有方向，可以分解为沿三个相互垂直方向的分量：

$$
\mathbf{v} = \mathbf{e}_{x}v_{x} + \mathbf{e}_{y}v_{y} + \mathbf{e}_{z}v_{z}. \tag{B.1}
$$

这里， $e_{x}, e_{y}$ 和 $e_{z}$ 分别表示 $x, y$ 和 $z$ 方向上的单位矢量。

矢量场的散度为

$$
\nabla\cdot\mathbf{v} = \frac{\partial v_{x}}{\partial x} + \frac{\partial v_{y}}{\partial y} + \frac{\partial v_{z}}{\partial z} . \tag{B.2}
$$

（这些运算在其他坐标系中具有不同的形式；参见参考文献 [1]，第 832–837 页。）该量是一个标量，其物理意义从连续性方程 15.2 最容易看出：

$$
\frac{\partial\rho}{\partial t} = -\nabla \cdot (\rho\mathbf{v}). \tag{B.3}
$$

质量通量为 $\rho v$，表示单位面积上传质的方向和大小； $\nabla \cdot (\rho v)$ 表示质量自某一点流出的速率——散度之名即由此而来。可以把 $- \nabla \cdot (\rho v)$ 称为质量通量 $\rho v$ 的收敛。于是，连续性方程表明：积累速率 $=$ 收敛速率或净输入。

类似的守恒或连续性方程也出现在别处，例如方程 11.3 和 11.13。

矢量场的旋度给出另一个矢量，其定义如下：

$$
\Omega = \nabla \times \mathbf{v} = \vdet{ \mathbf{e}_{x} & \mathbf{e}_{y} & \mathbf{e}_{z} \\ \partial/\partial x & \partial/\partial y & \partial/\partial z \\ v_{x} & v_{y} & v_{z} } \tag{B.4}
$$

$$
\Omega = \mathbf{e}_{x}( \frac{\partial v_{z}}{\partial y} - \frac{\partial v_{y}}{\partial z} ) + \mathbf{e}_{y}( \frac{\partial v_{x}}{\partial z} - \frac{\partial v_{z}}{\partial x} ) + \mathbf{e}_{z}( \frac{\partial v_{y}}{\partial x} - \frac{\partial v_{x}}{\partial y} ). 
$$

当 $v$ 为流体速度时， $\Omega$ 称为涡度，可以看作与流体微元的角速度（rad/s）成正比。这种矢量运算在流体力学和电磁理论中都会遇到（见方程 3.3），但电化学家可能很少用到它。

标量场的梯度是一个矢量：

$$
\nabla\Phi = \mathbf{e}_{x} \frac{\partial\Phi}{\partial x} + \mathbf{e}_{y} \frac{\partial\Phi}{\partial y} + \mathbf{e}_{z} \frac{\partial\Phi}{\partial z} . \tag{B.5}
$$

$\Phi$ 的梯度反映电位随位置的变化，且等于电场的负值。梯度的方向给出变化最大的方向，其大小则是该方向上的变化率。另一方面，矢量场的梯度是一个张量。它有九个分量，因为需要描述矢量每个分量沿三个方向各自的变化率：

$$
\nabla\mathbf{v} = \vmat{ \frac{\partial v_{x}}{\partial x} & \frac{\partial v_{y}}{\partial x} & \frac{\partial v_{z}}{\partial x} \\ \frac{\partial v_{x}}{\partial y} & \frac{\partial v_{y}}{\partial y} & \frac{\partial v_{z}}{\partial y} \\ \frac{\partial v_{x}}{\partial z} & \frac{\partial v_{y}}{\partial z} & \frac{\partial v_{z}}{\partial z} }. \tag{B.6}
$$$

张量是作用于矢量的算符。张量作用于一个矢量，所得结果仍是矢量：

$$
\begin{aligned}
\mathbf{\tau}\cdot\mathbf{a} &= \mathbf{e}_{x}(\tau_{xx}a_{x} + \tau_{xy}a_{y} + \tau_{xz}a_{z}) \\
&\quad + \mathbf{e}_{y}(\tau_{yx}a_{x} + \tau_{yy}a_{y} + \tau_{yz}a_{z}) \\
&\quad + \mathbf{e}_{z}(\tau_{zx}a_{x} + \tau_{zy}a_{y} + \tau_{zz}a_{z}).
\end{aligned} \tag{B.7}
$$

（张量作用于矢量的结果也可以写成 $a\cdot\tau$，但它与 $\tau\cdot$ a 并不相同；参见表 B.1 的条目 1(d)。）

Table B.1 Vector and tensor algebra and calculus

| Item | Definition or identity |
| :---: | :--- |
| **1. Definitions** |  |
| (a) Dyadic product. | $(\mathbf{a}\mathbf{c})_{ij} = a_{i}c_{j}$. ($\mathbf{a}\mathbf{c}$ is a tensor.) |
| (b) Double dot product. | $\mathbf{\sigma} : \mathbf{\tau} = \sum_{i}\sum_{j}\sigma_{ij}\tau_{ij}$. |
| (c) A tensor operating on a vector from the right yields a vector. | $\mathbf{a} \cdot \mathbf{\tau} = \sum_{i}\sum_{j}\mathbf{e}_{i}a_{j}\tau_{ji}$. |
| (d) Transpose of a tensor. | $(\mathbf{\tau}^{*})_{ij} = \tau_{ji}$ or $\mathbf{\tau} \cdot \mathbf{a} = \mathbf{a} \cdot \mathbf{\tau}^{*}$. |
| (e) Product of two tensors. | $(\mathbf{\tau} \cdot \mathbf{\sigma}) \cdot \mathbf{v} = \mathbf{\tau} \cdot (\mathbf{\sigma} \cdot \mathbf{v})$ or $(\mathbf{\tau} \cdot \mathbf{\sigma})_{ij} = \sum_{k}\tau_{ik}\sigma_{kj}$. |
| (f) The divergence of a tensor is a vector. | $\nabla \cdot \mathbf{\tau} = \sum_{i}\sum_{j}\mathbf{e}_{i}\left(\frac{\partial\tau_{ji}}{\partial x_{j}}\right)$. |
| (g) Laplacian of a scalar. | $\nabla^{2}\Phi = \nabla \cdot \nabla\Phi = \sum_{i}\left(\frac{\partial^{2}\Phi}{\partial x_{i}^{2}}\right)$. |
| (h) Gradient of a vector. | $(\nabla\mathbf{v})_{ij} = \partial v_{j}/\partial x_{i}$. |
| (i) Laplacian of a vector. | $\nabla^{2}\mathbf{v} = \nabla \cdot \nabla\mathbf{v} = \nabla(\nabla \cdot \mathbf{v}) - \nabla \times \nabla \times \mathbf{v}$. |
| **2. Algebra** |  |
| (a) | $\mathbf{\tau} : (\mathbf{a}\mathbf{b}) = \mathbf{b} \cdot (\mathbf{\tau} \cdot \mathbf{a})$. |
| (b) | $(\mathbf{u}\mathbf{v}) : (\mathbf{w}\mathbf{z}) = (\mathbf{u}\mathbf{w}) : (\mathbf{v}\mathbf{z}) = (\mathbf{u} \cdot \mathbf{z})(\mathbf{v} \cdot \mathbf{w})$. |
| (c) | $\mathbf{a} \cdot (\mathbf{b}\mathbf{c}) = (\mathbf{a} \cdot \mathbf{b})\mathbf{c}$. |
| (d) | $(\mathbf{a}\mathbf{b}) \cdot \mathbf{c} = \mathbf{a}(\mathbf{b} \cdot \mathbf{c})$. |
| (e) | $\mathbf{a} \times (\mathbf{b} \times \mathbf{c}) = \mathbf{b}(\mathbf{a} \cdot \mathbf{c}) - \mathbf{c}(\mathbf{a} \cdot \mathbf{b})$. |
| (f) | $\mathbf{u} \cdot (\mathbf{v} \times \mathbf{w}) = \mathbf{v} \cdot (\mathbf{w} \times \mathbf{u})$. |
| (g) | $(\mathbf{u} \times \mathbf{v}) \cdot (\mathbf{w} \times \mathbf{z}) = (\mathbf{u} \cdot \mathbf{w})(\mathbf{v} \cdot \mathbf{z}) - (\mathbf{u} \cdot \mathbf{z})(\mathbf{v} \cdot \mathbf{w})$. |
| (h) | $\mathbf{v} \cdot (\mathbf{\tau}^{*} \cdot \mathbf{w}) = \mathbf{w} \cdot (\mathbf{\tau} \cdot \mathbf{v})$. |

Table B.1 Vector and tensor algebra and calculus (Continued)

| Item | Definition or identity |
| :---: | :--- |
| **3. Differentiation of products** |  |
| (a) | $\nabla\phi\psi = \phi\nabla\psi + \psi\nabla\phi$ (a vector). |
| (b) | $\nabla\phi\mathbf{v} = \phi\nabla\mathbf{v} + (\nabla\phi)\mathbf{v}$ (a tensor). |
| (c) | $\nabla(\mathbf{a} \cdot \mathbf{c}) = \mathbf{a} \cdot \nabla\mathbf{c} + \mathbf{c} \cdot \nabla\mathbf{a} + \mathbf{a} \times \nabla \times \mathbf{c} + \mathbf{c} \times \nabla \times \mathbf{a} = (\nabla\mathbf{c}) \cdot \mathbf{a} + (\nabla\mathbf{a}) \cdot \mathbf{c}$ (a vector). |
| (d) | $\nabla \cdot (\phi\mathbf{v}) = \phi\nabla \cdot \mathbf{v} + \mathbf{v} \cdot \nabla\phi$ (a scalar). |
| (e) | $\nabla \cdot (\mathbf{v} \times \mathbf{w}) = \mathbf{w} \cdot (\nabla \times \mathbf{v}) - \mathbf{v} \cdot (\nabla \times \mathbf{w})$ (a scalar). |
| (f) | $\nabla \times (\phi\mathbf{v}) = \phi\nabla \times \mathbf{v} + (\nabla\phi) \times \mathbf{v}$ (a vector). |
| (g) | $\nabla \times (\mathbf{b} \times \mathbf{c}) = \mathbf{b}(\nabla \cdot \mathbf{c}) - \mathbf{c}(\nabla \cdot \mathbf{b}) + \mathbf{c} \cdot \nabla\mathbf{b} - \mathbf{b} \cdot \nabla\mathbf{c}$ (a vector). |
| (h) | $\nabla \cdot (\mathbf{a}\mathbf{b}) = (\nabla \cdot \mathbf{a})\mathbf{b} + \mathbf{a} \cdot \nabla\mathbf{b}$ (a vector). |
| (i) | $\nabla \cdot (\phi\mathbf{\tau}) = \phi\nabla \cdot \mathbf{\tau} + (\nabla\phi) \cdot \mathbf{\tau}$ (a vector). |
| (j) | $\nabla \cdot (\mathbf{u} \cdot \mathbf{\tau}) = \mathbf{\tau} : \nabla\mathbf{u} + \mathbf{u} \cdot \nabla \cdot \mathbf{\tau}^{*}$ (a scalar). |
| **4. Various forms of Gauss’s law (divergence theorem) and Stokes’s law** ($dS$ = area element, $d\mathbf{l}$ = line element, $dv$ = volume element. Integration over a closed surface or a closed curve is denoted by a circle through the integral sign. In the first case, $dS$ is normally outward from the surface; in the second case, $d\mathbf{l}$ and $dS$ are related by a right-hand screw rule, that is, a right-hand screw turned in the direction of $d\mathbf{l}$ advances in the direction of $dS$.) |  |
| (a) | $\oint\mathbf{d}\mathbf{S} \cdot \mathbf{F} = \int dv\,\nabla \cdot \mathbf{F}$. |
| (b) | $\oint dS\,\phi = \int dv\,\nabla\phi$. |
| (c) | $\oint(\mathbf{d}\mathbf{S} \cdot \mathbf{G}) \cdot \mathbf{F} = \int dv\,\mathbf{F}\nabla \cdot \mathbf{G} + \int dv\,\mathbf{G} \cdot \nabla\mathbf{F}$. |
| (d) | $\oint\mathbf{d}\mathbf{S} \times \mathbf{F} = \int dv\,\nabla \times \mathbf{F}$. |
| (e) | $\oint\mathbf{d}\mathbf{S} \cdot \mathbf{\tau} = \int dv\,\nabla \cdot \mathbf{\tau}$. |
| (f) | $\oint\mathbf{d}\mathbf{S} \cdot (\Psi\nabla\phi - \phi\nabla\Psi) = \int dv\,(\Psi\nabla^{2}\phi - \phi\nabla^{2}\Psi)$. |
| (g) | $\oint d\mathbf{l} \cdot \mathbf{F} = \int\mathbf{d}\mathbf{S} \cdot \nabla \times \mathbf{F}$. |
| (h) | $\oint d\mathbf{l}\,\phi = \int\mathbf{d}\mathbf{S} \times \nabla\phi$. |
| **5. Miscellaneous** |  |
| (a) | $\nabla \cdot \nabla \times \mathbf{E} = 0$. |
| (b) | $\nabla \times \nabla\phi = 0$. |
| (c) | $\mathbf{w} \cdot \nabla\mathbf{v} = \sum_{i}\sum_{j}\mathbf{e}_{i}w_{j}\frac{\partial v_{i}}{\partial x_{j}}$. |
| (d) | $D/Dt = \partial/\partial t + \mathbf{v} \cdot \nabla$. |
| (e) | $D\mathbf{v}/Dt = \partial\mathbf{v}/\partial t + \frac{1}{2}\nabla v^{2} - \mathbf{v} \times \nabla \times \mathbf{v}$，其中 $\mathbf{v}$ 是质量平均速度。 |

黏性力产生的应力 $\mathbf{\tau}$ 是一个张量（见第 15.2 节）。其九个分量给出作用在取向各异的表面上的力：

$$
\mathbf{f} = \mathbf{n} \cdot \mathbf{\tau}, \tag{B.8}
$$

其中 $n$ 为垂直于表面的单位矢量， $f$ 为作用在表面上的应力。密度和黏度均为常数的牛顿流体的运动方程（方程 15.10）是一个涉及张量 $\nabla v$ 的矢量方程。该方程在直角坐标系中的各分量如下：

$$
\begin{aligned}
\frac{\partial v_{x}}{\partial t} + v_{x}\frac{\partial v_{x}}{\partial x} + v_{y}\frac{\partial v_{x}}{\partial y} + v_{z}\frac{\partial v_{x}}{\partial z} &= -\frac{1}{\rho}\frac{\partial p}{\partial x} + \nu(\frac{\partial^{2}v_{x}}{\partial x^{2}} + \frac{\partial^{2}v_{x}}{\partial y^{2}} + \frac{\partial^{2}v_{x}}{\partial z^{2}}) + g_{x} \\
\frac{\partial v_{y}}{\partial t} + v_{x}\frac{\partial v_{y}}{\partial x} + v_{y}\frac{\partial v_{y}}{\partial y} + v_{z}\frac{\partial v_{y}}{\partial z} &= -\frac{1}{\rho}\frac{\partial p}{\partial y} + \nu(\frac{\partial^{2}v_{y}}{\partial x^{2}} + \frac{\partial^{2}v_{y}}{\partial y^{2}} + \frac{\partial^{2}v_{y}}{\partial z^{2}}) + g_{y} \\
\frac{\partial v_{z}}{\partial t} + v_{x}\frac{\partial v_{z}}{\partial x} + v_{y}\frac{\partial v_{z}}{\partial y} + v_{z}\frac{\partial v_{z}}{\partial z} &= -\frac{1}{\rho}\frac{\partial p}{\partial z} + \nu(\frac{\partial^{2}v_{z}}{\partial x^{2}} + \frac{\partial^{2}v_{z}}{\partial y^{2}} + \frac{\partial^{2}v_{z}}{\partial z^{2}}) + g_{z}.
\end{aligned} \tag{B.9}
$$

本方程以及其他常用的方程，均可在参考文献 [1] 中找到以多种坐标系写出的形式。

表 B.1 列出了若干定义和恒等式。矢量用粗体拉丁字母表示，张量用粗体希腊字母表示。直角坐标系中的方向 $x, y$ 和 $z$ 分别记为 1、2 和 3，因此 $x_{2} = y, e_{2} = e_{y}$，依此类推；求和则遍历指标 1、2 和 3。

## 参考文献

1. R.B. Bird, W.E. Stewart, and E.N. Lightfoot, Transport Phenomena, second edition (New York: Wiley, 2002).
