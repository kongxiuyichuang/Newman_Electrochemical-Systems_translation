# Appendix B: Vectors and Tensors

VECTORS AND TENSORS Transport equations can become quite lengthy, and this frequently leads one to introduce vector notation, which has several advantages:

1. The equations become considerably more compact when written in vector notation.

2. The equations have significance independent of any particular coordinate system.

3. It is easier to grasp the meaning of an equation (after the vector notation becomes familiar).

You may regard vector notation as a form of shorthand writing, but it would be a good idea for you to develop an intuitive feel for the significance of some of the more common vector operations.

A vector has both magnitude and direction and can be decomposed into components in three rectangular directions:

$$
\mathbf{v} = \mathbf{e}_{x}v_{x} + \mathbf{e}_{y}v_{y} + \mathbf{e}_{z}v_{z}. \tag{B.1}
$$

Here, $e_{x}, e_{y}$, and $e_{z}$ denote unit vectors in the $x, y$, and $z$ directions, respectively.

The divergence of a vector field is

$$
\nabla\cdot\mathbf{v} = \frac{\partial v_{x}}{\partial x} + \frac{\partial v_{y}}{\partial y} + \frac{\partial v_{z}}{\partial z} . \tag{B.2}
$$

(These operations have different forms in other coordinate systems; see Ref. [1], pp. 832-837). This quantity is a scalar whose physical significance can be seen most easily from the continuity equation 15.2:

$$
\frac{\partial\rho}{\partial t} = -\nabla \cdot (\rho\mathbf{v}). \tag{B.3}
$$

The mass flux is $\rho v$, showing the direction and magnitude of mass transfer per unit area, and $\nabla \cdot (\rho v)$ represents the rate of mass flowing away from a point-hence the name divergence. We might call $- \nabla \cdot (\rho v)$ the convergence of the mass flux $\rho v$. Then, the equation of continuity says $\partial\rho$ $= -\nabla \cdot (\rho\mathbf{v})$ $\partial t$ rate of accumulation $=$ rate of convergence or net input.

Similar conservation or continuity equations have appeared in other places, for example, in equations 11.3 and 11.13.

The curl of a vector field yields another vector defined as

$$
\begin{aligned}
&\quad \mathbf{e}_{x} \mathbf{e}_{y} \mathbf{e}_{z} \\
\Omega &= \nabla \times \mathbf{v} = |\partial/\partial x \partial/\partial y \partial/\partial z| \\
&\quad v_{x} v_{y} v_{z} \\
&= \mathbf{e}_{x}( \frac{\partial v_{z}}{\partial y} - \frac{\partial v_{y}}{\partial z} ) + \mathbf{e}_{y}( \frac{\partial v_{x}}{\partial z} - \frac{\partial v_{z}}{\partial x} ) + \mathbf{e}_{z}( \frac{\partial v_{y}}{\partial x} - \frac{\partial v_{x}}{\partial y} ).
\end{aligned} \tag{B.4}
$$

When $v$ is the fluid velocity, $\Omega$ is known as the vorticity, which can be regarded as proportional to the angular velocity (rad/s) of a fluid element. This vector operation is encountered in fluid mechanics and in electromagnetic theory (see equation 3.3), but electrochemists may find little use for it.

The gradient of a scalar field is a vector:

$$
\nabla\Phi = \mathbf{e}_{x} \frac{\partial\Phi}{\partial x} + \mathbf{e}_{y} \frac{\partial\Phi}{\partial y} + \mathbf{e}_{z} \frac{\partial\Phi}{\partial z} . \tag{B.5}
$$

The gradient of $\Phi$ shows the change of electric potential with position and is the negative of the electric field. The direction of the gradient shows the direction of the greatest change, and the magnitude is the rate of change in this direction. The gradient of a vector field, on the other hand, is a tensor. It has nine components because it is necessary to describe the rate of change of each component of the vector in each of three directions:

$$
\nabla\mathbf{v} = ( \frac{\partial v_{x}}{\partial^{\partial}v_{x}^{x}} \frac{}{\partial y} \frac{\partial v_{y}}{\partial^{\partial}v_{y}^{y}} \frac{}{\partial^{\partial}v^{y}} \frac{\partial v_{z}}{\partial^{\partial}v_{z}^{z}} \frac{}{\partial y} ). \tag{B.6}
$$

$\partial v_{x}_{y} \partial v_{z}$ $\partial z \partial z \partial z$ A tensor is an operator for vectors. The result of a tensor operating on a vector is another vector:

$$
\begin{aligned}
\tau \cdot \mathbf{a} &= \mathbf{e}_{x}(\tau_{xx}a_{^{x}a}+ \tau_{xy}a_{^{y}a}+ \tau_{xz}a_{z})_{a} \\
&\quad ^{+}+^{\mathbf{e}}\mathbf{e}_{z}^{y}((\tau_{zx}^{\tau_{yx}}a_{x}^{x}+^{+}\tau_{zy}^{\tau_{yy}}a_{y}^{y}+^{+}\tau_{zz}^{\tau_{yz}}a_{z}^{z})).
\end{aligned} \tag{B.7}
$$

(The result of a tensor operating on a vector can also be written $a\cdot\tau$, but this is not the same as $\tau\cdot$ a; see entry 1(d) of Table B.1.)

Table B.1 Vector and tensor algebra and calculus

| 1. Definitions |  |  |
| :---: | :---: | :---: |
| (a) Dyadic product. $(ac)_{ij} =a_{i}c_{j}$. (ac is a tensor.) |  |  |
| (b) Double dot product. | $\sum\sum$ |  |
| $\sigma$ ∶ $\tau =_{ij} \sigma_{ij}\tau_{ij}$. |  |  |
| (c) A tensor operating on a vector from the right yields a vector. |  |  |
| $\sum\sum$ |  |  |
| $\mathbf{a} \cdot\tau =_{ij} \mathbf{e}_{i}a_{j}\tau_{ji}$. |  |  |
| (d) Transpose of a tensor. |  |  |
| $(\tau^{*})_{ij} = \tau_{ij}$ or $\tau\cdot\mathbf{a} = \mathbf{a} \cdot\tau^{*}$. |  |  |
| (e) Product of two tensors. |  |  |
| $\sum$ |  |  |
| $(\tau\cdot\sigma)\cdot\mathbf{v} = \tau\cdot(\sigma\cdot\mathbf{v})$ or $(\tau\cdot\sigma)_{ij} =_{k} \tau_{ik}\sigma_{kj}$. |  |  |
| (f) The divergence of a tensor is a vector. |  |  |
| $\sum\sum$ | $\partial\tau$ |  |
| $\nabla\cdot\tau =$ | $\mathbf{e} (^{ji})$. |  |
| $_{ij}^{i} \partial x_{j}$ |  |  |
| (g) Laplacian of a scalar. |  |  |
| $\sum \partial^{2}\Phi$ |  |  |
| $\nabla^{2}\Phi = \nabla\cdot\nabla\Phi =$ | ( | ). |
| $i$ | $\partial x_{i}^{2}$ |  |
| (h) Gradient of a vector. $(\nabla v)_{ij} = \partial v_{j}/\partial x_{i}$. |  |  |
| (i) Laplacian of a vector. $\nabla^{2}v = \nabla \cdot \nabla v = \nabla(\nabla\cdot$ v)- $\nabla \times \nabla \times v$. |  |  |
| 2. Algebra |  |  |
| (a) $\tau:(ab) = b\cdot(\tau\cdot$ a). |  |  |
| (b) (uv):(wz) $=$ (uw):(vz) $= (u\cdot z)(v\cdot w)$. |  |  |
| (c) $a\cdot(bc) = (a\cdot$ b)c. |  |  |
| (d) $(ab)\cdot c = a(b\cdot c)$. |  |  |
| (e) $a\times(b\times c) = b(a\cdot c)-c(a\cdot b)$. |  |  |
| (f) $u\cdot(v\times w) = v\cdot(w\times u)$. |  |  |
| (g) $(u\times v)\cdot(w\times z) = (u\cdot w)(v\cdot z)-(u\cdot z)(v\cdot w)$. |  |  |
| (h) $v\cdot(\tau^{*}\cdot w) = w\cdot(\tau\cdot v)$. |  |  |
| continued |  |  |

Table B.1 (Continued)

| 3. Differentiation of products |  |  |
| :---: | :---: | :---: |
| (a) $\nabla\phi\psi = \phi\nabla\psi+\psi\nabla\phi$ (a vector). |  |  |
| (b) $\nabla\phi v = \phi\nabla v+(\nabla\phi)v$ (a tensor). |  |  |
| $\nabla(\mathbf{a} \cdot\mathbf{c}) = \mathbf{a} \cdot\nabla\mathbf{c}+\mathbf{c}\cdot\nabla\mathbf{a} +\mathbf{a} \times\nabla\times\mathbf{c}+\mathbf{c}\times\nabla\times\mathbf{a}$ |  |  |
| (c) |  |  |
| $= (\nabla c)\cdot\mathbf{a} +(\nabla a)\cdot\mathbf{c}$ (avector). |  |  |
| (d) $\nabla\cdot(\phi v) = \phi\nabla \cdot v+v\cdot \nabla\phi$ (a scalar). |  |  |
| (e) $\nabla\cdot(v\times w) = w\cdot(\nabla\times v)-v\cdot(\nabla\times w)$ (a scalar). |  |  |
| (f) $\nabla\times(\phi v) = \phi\nabla \times v+(\nabla\phi)\times v$ (a vector). |  |  |
| (g) $\nabla\times(b\times c) = b(\nabla\cdot c)-c(\nabla\cdot b)+c\cdot \nabla b-b\cdot \nabla c$ (a vector). |  |  |
| (h) $\nabla\cdot(ab) = (\nabla\cdot a)b+a\cdot \nabla b$ (a vector). |  |  |
| (i) $\nabla\cdot(\phi\tau) = \phi\nabla \cdot\tau+(\nabla\phi)\cdot\tau$ (a vector). |  |  |
| (j) $\nabla\cdot(u\cdot\tau) = \tau: \nabla u+u\cdot \nabla \cdot\tau^{*}$ (a scalar). |  |  |
| 4. Various forms of Gauss’s law (divergence theorem) and Stokes’s law ($dS =$ area element, dl $=$ line |  |  |
| element, dv $=$ volume element. Integration over a closed surface or a closed curve is denoted by a circle |  |  |
| through the integral sign. In the first case, $dS$ is normally outward from the surface; in the second case, |  |  |
| dl and $dS$ are related by a right-hand screw rule, that is, a right-hand screw turned in the direction of dl |  |  |
| advances in the direction of $dS.$) |  |  |
| (a) $\oint\mathbf{d}\mathbf{S}\cdot\mathbf{F} = \int$ dv $\nabla\cdot\mathbf{F}$. |  |  |
| (b) $\oint\mathbf{d}\mathbf{S}\phi = \int$ dv $\nabla\phi$. |  |  |
| (c) $\oint(\mathbf{d}\mathbf{S}\cdot\mathbf{G})\cdot\mathbf{F} = \int$ dv $\mathbf{F}\nabla\cdot\mathbf{G}+\int$ dv $\mathbf{G}\cdot\nabla\mathbf{F}$. |  |  |
| (d) $\oint\mathbf{d}\mathbf{S}\times\mathbf{F} = \int$ dv $\nabla\times\mathbf{F}$. |  |  |
| (e) $\oint\mathbf{d}\mathbf{S}\cdot\tau = \int$ dv $\nabla\cdot\tau$. |  |  |
| (f) $\oint\mathbf{d}\mathbf{S}\cdot(\Psi\nabla\phi-\phi\nabla\Psi) = \int dv(\Psi\nabla^{2}\phi-\phi\nabla^{2}\Psi)$. |  |  |
| (g) $\oint dl\cdot\mathbf{F} = \int\mathbf{d}\mathbf{S}\cdot\nabla\times\mathbf{F}$. |  |  |
| (h) $\oint dl\phi = \int\mathbf{d}\mathbf{S}\times\nabla\phi$. |  |  |
| 5. Miscellaneous |  |  |
| (a) $\nabla\cdot \nabla \times E = 0$. |  |  |
| (b) $\nabla\times \nabla\phi = 0$. |  |  |
| $\sum\sum$ | $\partial v$ |  |
| (c) $\mathbf{w} \cdot\nabla\mathbf{v} =$ | $\mathbf{e}w$ | $^{i}$. |
| $^{ijij}\partial x_{j}$ |  |  |
| (d) D/Dt $= \partial/\partial t+\mathbf{v} \cdot\nabla$. |  |  |
| 1 | $where\mathbf{v}$ is the mass-average velocity. |  |
| (e) $D\mathbf{v}/Dt = \partial\mathbf{v}/\partial$ t+ $\nabla v^{2} -\mathbf{v} \times\nabla\times\mathbf{v}$. |  |  |
| 2 |  |  |
|  |  |  |

The stress $\tau$ due to viscous forces is a tensor (see Section 15.2). Its nine components tell us the force acting on surfaces with various orientations:

$$
\mathbf{f} = \mathbf{n} \cdot \tau, \tag{B.8}
$$

where $n$ is a unit vector normal to a surface and $f$ is the stress on the surface. The equation of motion for a Newtonian fluid of constant density and viscosity (equation 15.10) is a vector equation involving the tensor $\nabla v$. The components of this equation in rectangular coordinates are $\partial v \partial v \partial v \partial v$ 1 $\partial p \partial^{2}v \partial^{2}v \partial^{2}v$

$$
\begin{aligned}
\frac{x}{\partial t} + v_{x} \frac{x}{\partial x} + v_{y} \frac{x}{\partial y} + v_{z} \frac{x}{\partial z} &= -_{\rho\partial x} + v( \frac{x}{\partial x^{2}} + \frac{x}{\partial y^{2}} + \frac{x}{\partial z^{2}} ) + g \\
\frac{\partial v_{y}}{\partial t} + v_{x} \frac{\partial v_{y}}{\partial x} + v_{y} \frac{\partial v_{y}}{\partial y} + v_{z} \frac{\partial v_{y}}{\partial z} &= - \frac{1}{\rho} \frac{\partial p}{\partial y} + v( \frac{\partial^{2}v_{y}}{\partial x^{2}} + \frac{\partial^{2}v_{y}}{\partial y^{2}} + \frac{\partial^{2}v_{y}}{\partial z^{2}} ) + g \\
\frac{\partial v_{z}}{\partial t} + v_{x} \frac{\partial v_{z}}{\partial x} + v_{y} \frac{\partial v_{z}}{\partial y} + v_{z} \frac{\partial v_{z}}{\partial z} &= - \frac{1}{\rho} \frac{\partial p}{\partial z} + v( \frac{\partial^{2}v_{z}}{\partial x^{2}} + \frac{\partial^{2}v_{z}}{\partial y^{2}} + \frac{\partial^{2}v_{z}}{\partial z^{2}} ) + g
\end{aligned} \tag{B.9}
$$

This equation and others of frequent use to us can be found written out in several coordinate systems in Ref. [1].

A few definitions and identities are given in Table B.1. Vectors are denoted by boldface; Latin characters and tensors by boldface Greek characters. The directions $x, y$, and $z$ in rectangular coordinates are denoted 1, 2, and 3, so that $x_{2} = y, e_{2} = e_{y}$, and so on, and sums extend over the indices 1, 2, and 3.

REFERENCE

1. R.B. Bird, W.E. Stewart, and E.N. Lightfoot, Transport Phenomena, second edition (New York: Wiley, 2002).
