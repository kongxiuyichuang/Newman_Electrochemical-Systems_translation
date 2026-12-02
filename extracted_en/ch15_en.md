# Chapter 15: Fluid Mechanics

FLUID MECHANICS Since diffusion and migration fluxes are expressed relative to an average velocity of the fluid, mass-transfer calculations require a previous or a simultaneous determination of the velocity. In many systems, the velocity distribution is governed by momentum considerations. The mechanical behavior of fluids is briefly described in this chapter. For more details, one should consult the literature.[1,2] The velocity profiles for various specific systems will be taken as a basis for determining mass-transfer rates in Part $D$.

## 15.1 MASS AND MOMENTUM BALANCES

The mass-average velocity is defined as

$$
\mathbf{v} = \frac{1}{\rho} \sum_{i}c_{i}M_{i}\mathbf{v}_{i}, \tag{15.1}
$$

where $c_{i}v_{i}$ is the molar flux density of species $i, M_{i}$ is the molar mass, and $\rho$ is the density of the medium. The mass-average velocity is useful in fluid mechanics because $\rho v$ is both the mass-flux density and the momentum density in the fluid. The law of conservation of mass can be expressed in a differential form as

$$
\frac{\partial\rho}{\partial t} = -\nabla \cdot (\rho\mathbf{v}). \tag{15.2}
$$

This equation can be obtained from the species material balance, equation 11.3, by multiplying that equation by the molar mass $M_{i}$ and summing over species. When the density is constant in space and time, equation 15.2 reduces to

$$
\nabla \cdot \mathbf{v} = 0. \tag{15.3}
$$

This is frequently an adequate approximation for dilute liquid solutions.

The law of conservation of momentum can be expressed in a differential form as

$$
\frac{\partial\rho\mathbf{v}}{\partial t} + \nabla \cdot (\rho\mathbf{v}\mathbf{v}) = \rho( \frac{\partial\mathbf{v}}{\partial t} + \mathbf{v} \cdot \nabla\mathbf{v}) = -\nabla p - \nabla \cdot \tau + \rho\mathbf{g}, \tag{15.4}
$$

where $p$ is the thermodynamic pressure, $\tau$ is the stress tensor, and $g$ is the acceleration due to gravity. This equation is an expression of Newton’s second law of motion; the rate of change of momentum of a fluid element is equal to the force applied. Here, the forces are the pressure gradient, the stress in the fluid, and the force of gravity. The divergence of the stress appears because one needs the net force-the difference between the forces on opposite sides of the fluid element (compare Figure 11.1). The stress tensor will be considered in the following section.

Other forces could be included in the momentum balance. If the fluid is not electrically neutral, we should add to the right side of equation 15.4 the electrical force

$$
\rho_{e}\mathbf{E} = \epsilon(\nabla \cdot \mathbf{E})\mathbf{E} = \epsilon(\nabla^{2}\Phi)\nabla\Phi. \tag{15.5}
$$

This term is usually omitted because electrolytic solutions are electrically neutral to a very good approximation. However, this conclusion was arrived at on the basis of the large magnitude of electrical forces, and it is not immediately obvious that the electrical force can be omitted from the momentum balance. This question will be reconsidered in Section 15.5. In some electrochemical systems, the magnetic force $\mathbf{i} \times \mathbf{B}$ should also be included on the right side of equation 15.4. Here, $i$ is the current density within the solution, and $B$ is the magnetic induction ($Wb/m^{2}$). The magnetic field may itself be due to the flow of current in the system.

For a fluid of constant density, it may be advantageous to define the dynamic pressure P by

$$
\nabla P = \nabla p - \rho\mathbf{g}. \tag{15.6}
$$

Essentially, this equation subtracts the hydrostatic pressure from the thermodynamic pressure to yield the dynamic pressure, changes in which are directly related to the fluid motion.

## 15.2 STRESS IN A NEWTONIAN FLUID

The stress $\tau$ is related to velocity gradients within the fluid. For Newtonian fluids, which include most electrolytic solutions, the appropriate expression is

$$
\tau = -\mu[\nabla\mathbf{v} + (\nabla\mathbf{v})^{*}] + \frac{2}{3} \mu\mathbf{I}\nabla \cdot \mathbf{v}, \tag{15.7}
$$

where $I$ is the unit tensor and $\mu$ is the viscosity, a transport property that depends on temperature, pressure, and composition. A basic physical law requires the stress to be symmetric; this is assured by the presence in equation 15.7 of the transpose $(\nabla v)^{*}$ of the velocity gradient.

To be specific, a diagonal element of the stress looks like

$$
\tau_{xx} = -2\mu \frac{\partial v_{x}}{\partial x} + \frac{2}{3} \mu\nabla \cdot \mathbf{v}, \tag{15.8}
$$

while an off-diagonal element looks like

$$
\tau_{xy} = \tau_{yx} = -\mu( \frac{\partial v_{x}}{\partial y} + \frac{\partial v_{y}}{\partial x} ). \tag{15.9}
$$

For a fluid of constant density and viscosity, substitution of equation 15.7 into equation 15.4 yields

$$
\frac{\partial\mathbf{v}}{\partial t} + \mathbf{v} \cdot \nabla\mathbf{v} = - \frac{1}{\rho} \nabla p + \nu\nabla^{2}\mathbf{v} + \mathbf{g}, \tag{15.10}
$$

where $\nu = \mu/\rho$ is the kinematic viscosity of the fluid. This equation, known as the Navier-Stokes equation, is written out in rectangular coordinates in Appendix $B$ and in cylindrical coordinates in Section 15.4.

## 15.3 BOUNDARY CONDITIONS

On solid surfaces the velocity $v$ is zero, or, more generally, the velocity is continuous at an interface. An exception to this was encountered in electrokinetic phenomena (see Section 9.1), where the discontinuity in velocity was related to the tangential electric field. However, this was after taking account of the behavior of the diffuse double layer, and in the details of the analysis the velocity was continuous. Electrokinetic phenomena do not need to be considered in all processes.

For a fluid-fluid interface, the velocity at the surface may not be known in advance, and then the relationship between the shear stress in the two phases must be considered. If the interface is of negligible mass (see remark below equation 7.6), the forces at the interface must balance. In the simplest case, this means that the tangential (shear) stress is continuous.

Let the two phases be denoted by superscripts $\alpha$ and $\beta$, and let the force per unit area exerted by these phases on the interface be $f^{\alpha}$ and $f^{\beta}$ , respectively. These forces $f$ are the product of the stress $\tau$ with the unit normal vector of the interface:

$$
\mathbf{f}^{\alpha} = \mathbf{n} \cdot \tau^{\alpha} + \mathbf{n}p^{\alpha} \tag{15.11}
$$

and

$$
\mathbf{f}^{\beta} = -\mathbf{n} \cdot \tau^{\beta} - \mathbf{n}p^{\beta}, \tag{15.12}
$$

where $n$ points into phase $\beta$. (The stress $\tau$ is expressed in various coordinate systems in Ref. [2].)

Figure 15.1 shows a surface element lying in the plane of the paper. A force balance in the $x$ direction yields

$$
(f_{x}^{\alpha} + f_{x}^{\beta})\Delta x\Delta z + \Delta z(\sigma|_{x+\Delta x} - \sigma|_{x}) = 0, \tag{15.13}
$$

where $\sigma$ is the interfacial tension (mN/m). If we divide by $\Delta x \Delta z$ and let $\Delta x$ approach zero, we obtain

$$
f_{x}^{\alpha} + f_{x}^{\beta} + \frac{\partial\sigma}{\partial x} = 0. \tag{15.14}
$$

A similar equation applies in the $z$ direction. Together, we have

$$
\mathbf{f}_{s}^{\alpha} + \mathbf{f}_{s}^{\beta} + \nabla_{s}\sigma = 0, \tag{15.15}
$$

where $\mathbf{f}_{s}^{\alpha}$ and $\mathbf{f}_{s}^{\beta}$ denote the components of $f^{\alpha}$ and $f^{\beta}$ lying in the surface and $\nabla_{s}$ denotes the surface gradient.

![Figure 15.1: Tangential forces on an interfacial element lying in the x, z plane. Source: Newman.[3] Copyright 1967. Reprinted with permission from John Wiley & Sons, Inc.](images/Figure_15_1.png)

The tangential parts of the forces $f^{\alpha}$ and $f^{\beta}$ are viscous in nature, and, if the interfacial tension is independent of position in the surface, equation 15.15 says that the tangential viscous stress is continuous.

For the normal component of the force balance we have

$$
f_{n}^{\alpha} + f_{n}^{\beta} = \sigma( \frac{1}{r_{1}} + \frac{1}{r_{2}} ), \tag{15.16}
$$

where $r_{1}$ and $r_{2}$ are the principal radii of curvature of the surface. The normal components $f_{n}^{\alpha}$ and $f_{n}^{\beta}$ include the thermodynamic pressure $p$ as well as the normal viscous stress. The appropriate signs on the radii of curvature in equation 15.16 would be such that the pressure inside a drop or bubble is greater than the pressure outside.

These elements of surface dynamics enter into the treatment of electrocapillary phenomena (see Chapter 10).

Only the gradient of the pressure appears in equation 15.4 or 15.10. Consequently, it is sometimes possible to solve a problem in terms of this gradient without ever requiring the pressure itself. Then it is sufficient to specify the pressure at only one point.

## 15.4 FLUID FLOW TO A ROTATING DISK

The rotating-disk electrode is very popular in electrochemical studies, partly because the hydrodynamic conditions are well known and partly because the experimental setup is small and simple. The rotating disk is also one of the few systems for which a nontrivial solution of the equations of fluid mechanics is possible.

We consider the steady flow of an incompressible fluid caused by the rotation of a large disk about an axis through its center. For this purpose we use cylindrical coordinates $r, \theta$, and $z$, where $z$ is the perpendicular distance from the disk and $r$ is the radial distance from the axis of rotation. The velocity on the surface of the disk is

$$
v_{r} = 0, v_{z} = 0, v_{\theta} = r\Omega. \tag{15.17}
$$

The last condition expresses the fact that the rotating disk drags the adjacent fluid with it at an angular velocity $\Omega$ (rad/s).

Because of the rotation, there is a centrifugal effect that tends to throw the fluid out in a radial direction. This will result in a radial component of the velocity which is zero at the surface, has a maximum value near the surface, and then goes to zero again at greater distances from the disk. In order to replace the liquid flowing out in the radial direction, it is necessary to have a $z$ component of the velocity, which brings fluid toward the disk from far away. This gives us a qualitative picture of the flow field in which none of the velocity components is zero.

In cylindrical coordinates, the equation of continuity 15.3 is[2]

$$
\frac{1}{r} \frac{\partial}{\partial r} (rv_{r}) + \frac{1}{r} \frac{\partial v_{\theta}}{\partial\theta} + \frac{\partial v_{z}}{\partial z} = 0, \tag{15.18}
$$

and the components of the equation of motion 15.10 are[2] ($r$ component)

$$
\begin{aligned}
&\quad \frac{\partial v_{r}}{\partial t} + v_{r} \frac{\partial v_{r}}{\partial r} + \frac{v_{\theta}}{r} \frac{\partial v_{r}}{\partial\theta} - \frac{v_{\theta}^{2}}{r} + v_{z} \frac{\partial v_{r}}{\partial z} \\
&= - \frac{1}{\rho} \frac{\partial P}{\partial r} + \nu[ \frac{\partial}{\partial r} ( \frac{1}{r} \frac{\partial}{\partial r} (rv_{r})) + \frac{1}{r^{2}} \frac{\partial^{2}v_{r}}{\partial\theta^{2}} - \frac{2}{r^{2}} \frac{\partial v_{\theta}}{\partial\theta} + \frac{\partial^{2}v_{r}}{\partial z^{2}} ],
\end{aligned} \tag{15.19}
$$

($\theta$ component)

$$
\begin{aligned}
&\quad \frac{\partial v_{\theta}}{\partial t} + v_{r} \frac{\partial v_{\theta}}{\partial r} + \frac{v_{\theta}}{r} \frac{\partial v_{\theta}}{\partial\theta} + \frac{v_{r}v_{\theta}}{r} + v_{z} \frac{\partial v_{\theta}}{\partial z} \\
&= - \frac{1}{\rho} \frac{\partial P}{\partial\theta} + \nu[ \frac{\partial}{\partial r} ( \frac{1}{r} \frac{\partial}{\partial r} (rv_{\theta})) + \frac{1}{r^{2}} \frac{\partial^{2}v_{\theta}}{\partial\theta^{2}} + \frac{2}{r^{2}} \frac{\partial v_{r}}{\partial\theta} + \frac{\partial^{2}v_{\theta}}{\partial z^{2}} ],
\end{aligned} \tag{15.20}
$$

($z$ component)

$$
\begin{aligned}
&\quad \frac{\partial v_{z}}{\partial t} + v_{r} \frac{\partial v_{z}}{\partial r} + \frac{v_{\theta}}{r} \frac{\partial v_{z}}{\partial\theta} + v_{z} \frac{\partial v_{z}}{\partial z} \\
&= - \frac{1}{\rho} \frac{\partial P}{\partial z} + \nu[ \frac{1}{r} \frac{\partial}{\partial r} (r \frac{\partial v_{z}}{\partial r} ) + \frac{1}{r^{2}} \frac{\partial^{2}v_{z}}{\partial\theta^{2}} + \frac{\partial^{2}v_{z}}{\partial z^{2}} ],
\end{aligned} \tag{15.21}
$$

where we have used the dynamic pressure P introduced in equation 15.6. In our problem with axial symmetry and steady flow, the derivatives with respect to $t$ and $\theta$ are zero in these equations.

In 1921, von Kármán[4] suggested that these partial differential equations could be reduced to ordinary differential equations by seeking a solution of the form

$$
v_{\theta} = rg(z), v_{r} = rf(z), v_{z} = h(z), P = P(z), \tag{15.22}
$$

which is a separation of variables. If these expressions are substituted into equations 15.18 to 15.21, one obtains

$$
\begin{aligned}
f^{2} -_{2}g_{fg}^{2_{2}f}+_{h}^{+}h_{g}^{h}f^{'''} &==^{0}\nu^{,}f_{g}^{''''}, \\
\rho hh^{_{'}+}+ P' &==^{\nu}\mu h^{_{''},},
\end{aligned} \tag{15.23}
$$

where the primes denote differentiation with respect to $z$.

The boundary conditions are

$$
^{h}f == g^{f}==^{0}0^{,} a^{g}t =z^{\Omega}= \infty^{at}.^{z} =^{0.} \tag{15.24}
$$

In addition, the value of P needs to be specified at one point.

The von Kármán transformation is successful in reducing the problem to ordinary differential equations. It should be noted, however, that this solution does not take into account the fact that the radius of the disk might be finite. In practice, these edge effects can frequently be neglected, and the resulting solution is quite useful.[5]

The remaining parameters, $v, \rho, \Omega$, can be eliminated by introducing a dimensionless distance, dimensionless velocities, and a dimensionless pressure as follows:

$$
\begin{aligned}
\zeta &= z^{√} \frac{\Omega}{\nu} , P = \mu\Omega P, v_{\theta} = r\Omega G, \\
v_{r} &= r\Omega F, v_{z} = \sqrt{\nu\Omega}H.
\end{aligned} \tag{15.25}
$$

The differential equations 15.23 become

$$
\begin{aligned}
F^{2} -_{F}G_{G}^{2_{2}F}+_{H}^{+}H_{G}^{H}F^{'''} &==^{0}F_{G}^{,_{''''}}, \\
^{2} HH^{+_{'}}+ P' &== H^{_{''},},
\end{aligned} \tag{15.26}
$$

where the primes now denote differentiation with respect to $\zeta$. The boundary conditions are

$$
^{H}F ==^{F}G==^{0}0^{,} a^{G}t =\zeta^{1}= \infty^{at}.^{\zeta} =^{0.} \tag{15.27}
$$

Since these equations are nonlinear, it seems necessary to obtain the solution numerically. Cochran[6] originally solved these equations by forming series expansions for small values of $\zeta$ and for large values of $\zeta$ and then adjusting the unknown coefficients in the series until agreement between the two sets of series was obtained at an intermediate value of $\zeta$. However, it is fairly simple to solve coupled, nonlinear, ordinary differential equations by direct numerical techniques (see Appendix C). The solution to equations 15.26 subject to conditions 15.27 is shown in Figure 15.2. After the velocity profiles have been determined, the pressure can be obtained by integrating the last of equations 15.26:

$$
P = P(0) + H' - \frac{1}{2} H^{2}. \tag{15.28}
$$

The normal component $v_{z}$ of the velocity will be important for the calculation of rates of mass transfer to the rotating disk (see Section 17.2). For small distances from the disk, the dimensionless velocity can be expressed as a power series:

$$
H = -a\zeta^{2} + \frac{1}{3} \zeta^{3} + \frac{b}{6} \zeta^{4} + · · ·, \tag{15.29}
$$

![Figure 15.2: Velocity profiles for a rotating disk.](images/Figure_15_2.png)

with the coefficients[6,7]

$$
a = 0.51023 and b = -0.616. \tag{15.30}
$$

On the other hand, for large distances from the disk, the dimensionless velocity can be expressed as

$$
H = -\alpha + \frac{2A}{\alpha} e^{-\alpha\zeta} + · · ·, \tag{15.31}
$$

where

$$
\alpha = 0.88447 and A = 0.934. \tag{15.32}
$$

The fact that the normal component of the velocity $v_{z}$ depends only on the normal distance $z$ and not on the radial distance $r$ is another reason for the popularity of the rotating-disk electrode among electrochemists.

The flow in the boundary layer remains laminar for a Reynolds number, Re $= r^{2}\Omega/\nu$, up to about $2 \times 10^{5}$. For larger radial distances, the flow becomes turbulent.

## 15.5 MAGNITUDE OF ELECTRICAL FORCES

Let us now include the electrical force, equation 15.5, in the momentum balance, equation 15.4. For a rotating disk we might at first imagine that $E$ lies in the $z$ direction because of the uniform accessibility of the surface (see Section 17.2). Then

$$
\epsilon(\nabla \cdot \mathbf{E})E_{z} = \frac{1}{2} \epsilon \frac{dE_{z}^{2}}{dz} . \tag{15.33}
$$

This enters only into the $z$ component of the equation of motion; that is, the last of equations 15.26 becomes

$$
\begin{aligned}
\frac{dP}{d\zeta} &= \frac{d^{2}H}{d\zeta^{2}} - H \frac{dH}{d\zeta} + \frac{1}{2} \frac{\epsilon}{\mu\Omega} \frac{dE_{z}^{2}}{d\zeta} \\
&= \frac{d}{d\zeta} ( \frac{dH}{d\zeta} - \frac{1}{2} H^{2} + \frac{1}{2} \frac{\epsilon}{\mu\Omega} E_{z}^{2}).
\end{aligned} \tag{15.34}
$$

For $\Omega = 300\,\text{rpm}$, $\epsilon = 78.3\epsilon_{0}$, and $\mu = 0.8903 mPa\cdot s, √\mu\Omega/\epsilon = 63.5\,\text{V/cm}$. This gives us a basis for evaluating the relative importance of electrical forces since, for example, $H^{2}$ is of order unity. With $i = 0.1\,\text{A/cm}^{2}$ and $\kappa = 0.01\,\text{S/cm}$, we can expect electric fields of the order of $i/\kappa = 10\,\text{V/cm}$. If the variation in the field were small compared to $√\mu\Omega/\epsilon$, we could neglect the electrical force altogether.

From equation 11.5, we can express the electric field as

$$
\mathbf{E} = \frac{\mathbf{i}}{\kappa} + \frac{F}{\kappa} \sum_{i}z_{i}D_{i}\nabla c_{i}, \tag{15.35}
$$

and hence the electric charge density is

$$
\frac{\rho_{e}}{\epsilon} = -(\mathbf{i} + F\sum_{i}z_{i}D_{i}\nabla c_{i}) \cdot \frac{\nabla\kappa}{\kappa^{2}} + \frac{F}{\kappa} \sum_{i}z_{i}D_{i}\nabla^{2}c_{i}. \tag{15.36}
$$

From these equations, we can make several observations. The electric charge density is different from zero only in the thin diffusion layers near electrodes, since it is only in these regions that the concentrations and conductivity vary. The charge density here is still small (see Section 11.8) since $\epsilon$ is small, but outside these regions it is identically zero. The electric effect will also be largest with a binary electrolyte since, with a supporting electrolyte, $\kappa$ will be large compared to the variations in $\kappa$.

Furthermore, equation 15.35 shows that in the diffusion layers, where $\rho_{e}$ is different from zero, $E$ lies mainly in the direction perpendicular to the electrode. This means that the electric force enters most dominantly into the normal component of the equation of motion, where it affects the pressure distribution without altering the velocity distribution. This effect is relatively unimportant since it is the velocity profiles that determine the mass-transfer rates. This we can see clearly in the case of the rotating disk where, as formulated above, the entire electrical effect can be absorbed into the variation of the dynamic pressure P, and the velocity profiles are not affected at all.

Any part of $\rho_{e}E$ that can be expressed as the gradient of some quantity can, in general, be absorbed into P. This is the part of $\rho_{e}E$ whose curl is zero.

$$
\nabla \times \rho_{e}\mathbf{E} = \rho_{e}\nabla \times \mathbf{E} + (\nabla\rho_{e}) \times \mathbf{E} = (\nabla\rho_{e}) \times \mathbf{E}. \tag{15.37}
$$

The curl of $E$ is zero since $E$ is minus the gradient of the potential (see entry 5b of Table B.1). In this manner, we arrive at the conclusion that it is the quantity in equation 15.37 that affects the velocity profiles. As observed above, $\rho_{e}$ is nonzero only in the diffusion layers, and here we can expect that $E$ and $\nabla\rho_{e}$ are nearly parallel to each other so that their cross product is small. This reinforces the conclusion that the electrical force will have most of its effect on the pressure and less effect on the velocity.

Furthermore, the diffusion layer is much thinner than the hydrodynamic boundary layer at high Schmidt numbers. Here the viscous forces are important, and the electric force might be expected to have less effect on the velocity profile if exerted here than if exerted farther from the wall. On the other hand, the velocities are much smaller here and are important in determining the mass-transfer rate. Consequently, the effect could still be important.

The way to ascertain the effect of the electrical force on the velocity profiles, while excluding the effect on the dynamic pressure, is to take the curl of the equation of motion 15.10. This eliminates the pressure. We assume that the von Kármán transformation 15.25 is still valid and examine the magnitude of the neglected electrical force. Taking the curl of the equation of motion now yields

$$
2FG + H \frac{\partial G}{\partial\zeta} = \frac{\partial^{2}G}{\partial\zeta^{2}} , \tag{15.38}
$$

$$
\frac{d}{d\zeta} (F^{2} - G^{2} + H \frac{dF}{d\zeta} - \frac{d^{2}F}{d\zeta^{2}} )r\Omega^{2} = \frac{E_{r}}{\rho} \frac{\partial\rho_{e}}{\partial\zeta} - \frac{E_{z}}{\rho} √ \frac{\nu}{\Omega} \frac{\partial\rho_{e}}{\partial r} , \tag{15.39}
$$

and the continuity equation 15.3 becomes

$$
2F + \frac{dH}{d\zeta} = 0. \tag{15.40}
$$

The term on the right in equation 15.39 comes from the cross product of $\nabla\rho_{e}$ and $E$ (see equation 15.37). As observed before, $E_{r}$ should be much less than $E_{z}$ and $\partial\rho_{e}/\partial r$ should be much less than $\partial\rho_{e}/\partial z$. This makes it difficult to assess the magnitude of these terms. In order to continue the analysis, let us take $\rho_{e}$ to be independent of $r$ and take $E_{r}$ to be independent of $\zeta$ in the diffusion layer and given by

$$
E_{r} = A \frac{ir}{\kappa_{\infty}r_{0}} , \tag{15.41}
$$

where A is approximately equal to 0.73. This is an approximation to the radial dependence of the tangential electric field just outside the diffusion layer when a uniform current density $i$ prevails over the surface of a disk electrode embedded in an insulating plane (see Figure 18.8). The importance of the tangential electric field here finds analogy in the electrokinetic phenomena treated in Chapter 9.

Equation 15.39 can now be integrated to read

$$
F^{2} - G^{2} + H \frac{dF}{d\zeta} = \frac{d^{2}F}{d\zeta^{2}} + \frac{Ai\rho_{e}}{\rho\kappa_{\infty}r_{0}\Omega^{2}} , \tag{15.42}
$$

the integration constant being zero since $F, G$, and $\rho_{e}$ approach zero as $\zeta$ approaches infinity.

For a binary electrolyte, equation 15.36 becomes

$$
\frac{\rho_{e}}{\epsilon} = - \frac{\mathbf{i} \cdot \nabla c}{z_{+}\nu_{+}\Lambda c^{2}} + \frac{RT}{F} ( \frac{t_{+}}{z_{+}} + \frac{t_{-}}{z_{-}} )\nabla^{2}\ln c, \tag{15.43}
$$

where $\Lambda$ is the equivalent conductance (see equation 11.48) and is taken to be constant. We can take the solution of the equation of convective diffusion 11.21 to be

$$
c = c_{0} + \frac{c_{\infty} - c_{0}}{\Gamma(4/3)} \int_{0}^{\xi} e^{-x^{3}}dx, \tag{15.44}
$$

where

$$
\xi = ( \frac{a\nu}{3D} )^{1/3}\zeta \tag{15.45}
$$

and a is given by equation 15.30. This is the appropriate form of equation 17.10 for high Schmidt numbers $\nu/D, c_{0}$ and $c_{\infty}$ being the concentrations at the electrode surface and in the bulk solution, respectively. We shall restrict ourselves to a metal deposition reaction where the current density is given by equation 11.27.

With these assumptions, the last term in equation 15.42 becomes

$$
\begin{aligned}
\frac{Ai\rho_{e}}{\rho\kappa_{\infty}r_{0}\Omega^{2}} &= \frac{Ai\epsilon}{r_{0}\kappa_{\infty}\mu\Omega} \frac{RT}{-z_{+}z_{-}F} ( \frac{a\nu}{3D} )^{2/3}[ \frac{c_{\infty} - c_{0}}{c\Gamma(4/3)} ]^{2}e^{-\xi^{3}} \\
&\quad \times {z_{+} - (z_{+}t_{-} + z_{-}t_{+})[1 + e^{-\xi^{3}} + 3\xi^{2} \frac{c\Gamma(4/3)}{c_{\infty} - c_{0}} ]}.
\end{aligned} \tag{15.46}
$$

The coefficient in this expression can be estimated to be

$$
\frac{Ai\epsilon}{r_{0}\kappa_{\infty}\mu\Omega} \frac{RT}{F} ( \frac{a\nu}{3D} )^{2/3} = 0.0057, \tag{15.47}
$$

where we have used, in addition to the values below equation 15.34, $r_{0} = 0.25\,\text{cm}$ for the electrode radius and Sc $= \nu/D = 1000$ for the Schmidt number.

The factor $(a\nu/3D)^{2/3}$ in equation 15.46 or 15.47 accounts for the fact that the electrical force is applied only within the diffusion layer, which is much thinner than the hydrodynamic boundary layer. The coefficient in equation 15.47 suggests that the neglected electrical force is only 0.6 percent as large as the terms that were retained in equation 15.42 when it was solved in Section 15.4 (the retained term $G^{2}$ being equal to 1 at $\zeta = 0$). The factor involving $(c_{\infty} - c_{0})/c$ in equation 15.46 indicates that the electrical effect becomes relatively more important near the limiting current since $c$ then becomes zero at the electrode. (This remark does not, of course, apply when a supporting electrolyte is present.)

## 15.6 TURBULENT FLOW

Turbulent flow is characterized by rapid and apparently random fluctuations of velocity, pressure, and concentration about their average values. One usually is interested in these fluctuations only in a statistical sense. Consequently, a first step in the study of turbulent flow usually involves an average of the equations presumed to describe the flow. This yields differential equations for certain average quantities, but with the involvement of higher order averages. This procedure thus does not lead to any straightforward means of calculating any average quantities. The problem has a strong analogue in the kinetic theory of gases, where one is not interested in the details of the random motion of the molecules, but only in certain average, measurable quantities.

There are many situations for which a simple, laminar solution of the equation of motion 15.10 can be found, but the actual flow is observed to be turbulent. This has led people to investigate the stability of the laminar flow; if the flow is disturbed by an infinitesimal amount, will the disturbance grow in time or distance or will the disturbance die away and leave the laminar flow? This analysis usually proceeds by linearizing the problem about the basic laminar solution. Sometimes the results agree with experimentally observed conditions of transition to turbulence or a more complex laminar flow, as in the case of Taylor vortices in the flow between rotating cylinders (see Section 17.8); but sometimes there is a considerable discrepancy, as in the case of Poiseuille flow in a pipe.

Mean values in turbulent flow can be defined by a time average, for example,

$$
v_{z} = \frac{1}{t_{0}} \int_{t}^{t+t_{0}} v_{z} dt. \tag{15.48}
$$

The time $t_{0}$ over which the average is taken should be long compared to the period of the fluctuations, which might be estimated as $0.01\,\text{s}$.

In laminar flow, the stress is given by Newton’s law of viscosity, equation 15.7. However, in turbulent flow there is an additional mechanism of momentum transfer. The random fluctuations of velocity tend to carry momentum toward regions of lower momentum. Thus, the total mean stress or momentum flux is the sum of a viscous stress and a turbulent momentum flux:

$$
\tau = \tau^{(l)} + \tau^{(t)}, \tag{15.49}
$$

where the viscous momentum flux $\tau$ is given by the time average of equation 15.7 and the turbulent momentum flux $\tau$ will be derived later in this section.

Far from a solid wall, momentum transfer by the turbulent mechanism predominates. However, near a solid wall the turbulent fluctuations are damped, and viscous momentum transfer predominates, so that the shear stress at the wall is still given by

$$
\tau_{0} = -\mu \frac{\partial v_{z}}{\partial r} |_{r=R} \tag{15.50}
$$

for flow in a pipe of radius $R$. It seems reasonable that the turbulent fluctuations should be damped near the wall since the fluid cannot penetrate the wall.

The origin of the turbulent momentum flux is revealed by taking the time average of the equation of motion 15.4

$$
\frac{\partial\rho\mathbf{v}}{\partial t} = -\nabla \cdot (\rho\mathbf{v}\mathbf{v}) - \nabla p - \nabla \cdot \tau^{(l)} + \rho\mathbf{g}. \tag{15.51}
$$

Here $\tau^{(l)}$ denotes the same stress tensor that had previously been called $\tau$ and is given by equation 15.7 for Newtonian fluids.

The deviation of a flow quantity from its time average is defined as follows for the velocity and pressure:

$$
^{\mathbf{v}}p== \frac{\mathbf{v}}{p} +^{+}p^{\mathbf{v}_{'}'}.^{.} \tag{15.52}
$$

We call $v'$ the velocity fluctuation or the fluctuating part of the velocity. Several rules of time averaging follow simply from definition 15.48. The time average of a sum is equal to the sum of the time averages:

A $+ B =$ A $+ B$.

The time average of a derivative is equal to the derivative of the time average: $dA/dx = dA/dx$. In general, the time average of a nonlinear term gives more than one term. For example, AB $=$ A $B +$ A'B'. Of course, the time average of a fluctuation is zero, $A' = 0$.

In this discussion, the fluid is assumed to have constant properties ($\rho, \mu$, etc.) since, even with this assumption, the turbulent-flow problem remains intractable and since incompressible fluids do exhibit turbulent flow. In fact, a compressible, laminar boundary layer may be more stable than an incompressible one. With this assumption, the time average of the equation of motion 15.51 yields

$$
\frac{\partial\rho\mathbf{v}}{\partial t} = -\nabla \cdot (\rho\mathbf{v} \mathbf{v}) - \nabla p - \nabla \cdot (\tau^{(l)} + \rho\mathbf{v}'\mathbf{v}') + \rho\mathbf{g}. \tag{15.53}
$$

The time-averaged continuity equation 15.3 is

$$
\nabla \cdot \mathbf{v} = 0. \tag{15.54}
$$

The mean viscous stress is given by the time average of equation 15.7:

$$
\tau^{(l)} = -\mu[\nabla\mathbf{v} + (\nabla\mathbf{v})^{*}]. \tag{15.55}
$$

These equations are the same as the equations before averaging, except for the appearance of the term $-\nabla \cdot (\rho\mathbf{v}'\mathbf{v}')$ in the equation of motion 15.53. If we identify the turbulent momentum flux as

$$
\tau^{(t)} = \rho\mathbf{v}'\mathbf{v}' \tag{15.56}
$$

and write the total mean stress according to equation 15.49, then the equation of motion becomes

$$
\frac{\partial\rho\mathbf{v}}{\partial t} = -\nabla \cdot (\rho\mathbf{v} \mathbf{v}) - \nabla p - \nabla \cdot \tau + \rho\mathbf{g} \tag{15.57}
$$

and bears a strong resemblance to the equation before averaging.

These maneuvers illustrate the origin of the turbulent momentum flux, or so-called Reynolds stress, given by equation 15.56. The turbulent mechanism of momentum transfer is somewhat similar to the molecular mechanism in gases; one is due to random motion of molecules, and the other is due to random motion of larger, coherent aggregations of molecules.

The averaging process provides no reliable route to the prediction of the Reynolds stress. In the absence of a fundamental theory, many people have written empirical expressions for $\tau$ with various degrees of success. It should, perhaps, be emphasized that there is no simple relationship between turbulent stress and velocity derivatives, as there is for the viscous stress in a Newtonian fluid, where $\mu$ is a state property depending only on temperature, pressure, and composition.

Many practical problems of turbulence involve the region near a solid wall since this is, in a sense, the origin of the turbulence and because it is in this region that we want to calculate shear stresses and rates of mass transfer. Experimental data have been studied extensively in order to draw some generalization about the behavior near the wall of the turbulent transport terms, these being the higher-order averages, such as the Reynolds stress, resulting from the averaging of the equations of motion and convective diffusion. This generalization takes the form of a universal law of velocity distribution near the wall, and the results can also be expressed in terms of the eddy viscosity and the eddy kinematic viscosity-coefficients relating the turbulent transport terms to gradients of velocity. These coefficients are strong functions of the distance from the wall and, thus, are not fundamental fluid properties. This type of information is frequently deduced from studies of fully developed pipe flow or certain simple boundary layers.

In studying turbulent flow near the wall, it is found that a correlation called the universal velocity profile results if the mean tangential velocity is plotted against the distance from the wall as shown in Figure 15.3. This describes fully developed turbulent flow near a smooth wall and applies both to pipe flow and to turbulent boundary layers. The information is correlated by means of the shear stress $\tau_{0}$ at the wall:

$$
v^{+} = \frac{v_{x}}{v_{*}} , y^{+} = \frac{yv_{*}}{\nu} , v_{*} =^{√} \frac{\tau_{0}}{\rho} . \tag{15.58}
$$

![Figure 15.3: Universal velocity profile for fully developed turbulent flow.](images/Figure_15_3.png)

Note that away from the wall the mean velocity depends linearly on the logarithm of the distance, while near the wall it increases linearly with the distance. The essential features of the curve are represented by the rough approximations

$$
v^{+} \approx y^{+} for y^{+} < 20 \tag{15.59}
$$

and

$$
v^{+} \approx 2.5\ln y^{+} + 5.5 for y^{+} > 20. \tag{15.60}
$$

In the logarithmic region,

$$
v_{x} = 2.5^{√} \frac{\tau_{0}}{\rho} \ln y + (2.5\ln \frac{\sqrt{\tau_{0}/\rho}}{\nu} + 5.5)^{√} \frac{\tau_{0}}{\rho} . \tag{15.61}
$$

Here, the term with the $y$ dependence of the velocity profile is independent of the viscosity; the viscosity of the fluid enters only into the additive constant.

From the data summarized in Figure 15.3, it should be apparent that the Reynolds stress depends strongly on the distance from the wall. A common way to express this is to introduce an eddy viscosity $\mu^{(t)}$ by the relation

$$
\tau_{xy}^{(t)} = -\mu^{(t)} \frac{\partial v_{x}}{\partial y} . \tag{15.62}
$$

The empirical results for $\tau_{xy}$ are then expressed in terms of the eddy viscosity. Since the turbulent shear flow near a wall should not be expected to be isotropic, other components of the Reynolds stress probably require different values of the eddy viscosity, even at the same distance from the wall.

The universal velocity profile of Figure 15.3 probably applies only to a region near the wall where the shear stress is essentially constant but not to the region near the center of a pipe, say, where the stress goes to zero. If we assume that the shear stress is constant over the region where the universal velocity profile is applicable, then we can obtain an idea of the variation of $\mu^{(t)}$ with distance from the wall.

![Figure 15.4: Representation of the eddy viscosity as a “universal” function of the distance from the wall.](images/Figure_15_4.png)

$\partial v_{x} \mu + \mu^{(t)} \partial v^{+}$ $\tau \approx -\tau = -(\mu + \mu^{(t)}) = - \tau$ $^{xy}^{0} \partial y \mu^{0} \partial y^{+}$ or

$$
1 = [1 + \frac{\mu^{(t)}}{\mu} ] \frac{\partial v^{+}}{dy^{+}} . \tag{15.63}
$$

This result shows that the ratio $\mu^{(t)}/\mu$ should also be a universal function of the wall variable $y^{+}$. Figure 15.4 is obtained by differentiation of the universal velocity profile of Figure 15.3. It is not possible to obtain accurate values near the wall by this method because in this region $\mu^{(t)} \ll \mu$. However, this problem should not be of immediate concern since it is the sum $\mu + \mu^{(t)}$ that enters into problems of fluid mechanics.

The universal velocity profile is one of the few generalizations possible in turbulent shear flow, and it is widely applied in the analysis of problems for which experimental observations are not available. Thus, it is the basis of a semi-empirical theory of turbulent flow that can be applied to the hydrodynamics of turbulent boundary layers, mass transfer in turbulent boundary layers, and the beginning of a mass-transfer section in fully developed pipe flow.

## 15.7 MASS TRANSFER IN TURBULENT FLOW

For the consideration of mass transfer in turbulent flow, one can average the equation of convective diffusion 11.31. The nonlinear term $v\cdot\nabla c_{i}$ again yields a new term in the averaged equation:

$$
\frac{\partial c_{i}}{\partial t} + \mathbf{v} \cdot \nabla c_{i} = D_{i}\nabla^{2}c_{i} - \nabla \cdot \mathbf{J}_{i}^{(t)}, \tag{15.64}
$$

where

$$
\mathbf{J}_{i}^{(t)} = \mathbf{v}'c_{i}' \tag{15.65}
$$

represents the mean turbulent mass flux due to the fluctuations of the concentration and the velocity about their mean values.

Next, one might address the problem of estimating mass-transfer rates in turbulent flow, but with the use of as little additional information as possible. One usually starts with the assumption that the eddy diffusivity $D^{(t)}$, defined by the relation

$$
\mathbf{J}_{iy}^{(t)} = c_{i}'v_{y}' = -D^{(t)} \frac{\partial c_{i}}{\partial y} , \tag{15.66}
$$

is related to or equal to the eddy kinematic viscosity

$$
D^{(t)} = \nu^{(t)} = \frac{\mu^{(t)}}{\rho} , \tag{15.67}
$$

although such a simple relation is disputed. This is based on the idea that transfer of momentum and mass is similar, whether it is by a molecular or by a turbulent mechanism. Thus, Figure 15.4 can be used to get information about the variation of the eddy diffusivity in fully developed, turbulent flow near a wall. As stated earlier, $\nu^{(t)}$ is much smaller than $\nu$ very close to the wall, and Figure 15.4 gives no information about it. But for mass transfer at large Schmidt numbers, it is necessary to know $D^{(t)}$ closer to the wall. Thus, even if $\nu^{(t)} = D^{(t)}$, we can have at some distance $D^{(t)} \gg D_{i}$ even where $\nu^{(t)} \ll \nu$ if Sc $= \nu/D_{i}$ is large.

Thus, much of our information about $D^{(t)}$ and possibly $\nu^{(t)}$ near the wall comes from mass-transfer experiments. Actually it probably results more from fitting average mass-transfer rates at the wall than from examination in detail of actual concentration profiles. If, for mass transfer in a pipe, we measure the rate by means of the Stanton number

$$
St = \frac{D_{i}}{\langle v_{z}\rangle \Delta c_{i}} \frac{\partial c_{i}}{\partial r} |_{r=R}, \tag{15.68}
$$

then the dependence of the Stanton number on the Schmidt number at large Schmidt numbers is determined by the variation of the eddy diffusivity close to the wall as follows:

$D^{(t)}$ near the wall St for large Sc D(t) $\propto y^{2}$ St $\propto Sc^{-1/2}$ $y^{3} Sc^{-2/3}$ $y^{4} Sc^{-3/4}$ It is easy to show that $\nu^{(t)}$ must go to zero as $y^{3}$ or a higher power of $y$ but cannot vary as $y^{2}$. If $v_{x}'$ and $v_{y}'$ are expanded in power series near the wall, then $v_{x}'$ is proportional to $y$ and, by the continuity equation, $v_{y}'$ is proportional to $y^{2}$. Hence $\tau_{xy} = \rho v_{x}'v_{y}'$ is proportional to $y^{3}$, and the same must be true of $\nu^{(t)}$. A controversy between $y^{3}$ and $y^{4}$ remains. Levich[8] had $D^{(t)}$ proportional to $y^{3}$ but later[9] changed this to $y^{4}$. Murphee[10] preceded Levich by a decade and favored a $y^{3}$ dependence.

Sherwood[11] has reviewed the attempts at describing $D^{(t)}$. The goal of such work is to determine how the eddy diffusivity depends on distance from the wall, that is, to relate $D^{(t)}/v$ to $y^{+}$, the dimensionless distance from the wall. This is based on the universal velocity profile and on information gleaned from mass-transfer experiments. Following Wasan et al.,[12] we write

$$
^{v}v^{++} ==^{y}2^{+}.5^{-}\ln ^{A}y^{1+}(^{y}+^{+}5)^{4}.5^{+A}f^{2}o(r^{y^{+}})y^{5+} \geq^{fo}2^{r}0.^{y^{+}\leq20,} \tag{15.69}
$$

The constants $A_{1}$ and $A_{2}$ are selected so that $v^{+}$ and its derivative are continuous at $y^{+} = 20$:

$$
A_{1} = 1.0972 \times 10^{-4} and A_{2} = 3.295 \times 10^{-6}. \tag{15.70}
$$

The corresponding expressions for the eddy diffusivity are

$$
\begin{aligned}
\frac{D^{(t)}}{\nu} &= \frac{4A_{1}(y^{+})^{3} - 5A_{2}(y^{+})^{4}}{1 - 4A_{1}(y^{+})^{3} + 5A_{2}(y^{+})^{4}} for y^{+} \leq 20, \\
\frac{D^{(t)}}{\nu} &= \frac{y^{+}}{2.5} - 1 for y^{+} \geq 20.
\end{aligned} \tag{15.71}
$$

The concept of the universal velocity profile and the variation of eddy diffusivity with distance from the wall as given in Figure 15.5 form the basis of a semiempirical theory widely used to calculate mass-transfer rates in turbulent boundary layers, near the beginning of a mass-transfer section in a pipe, and for similar problems (see, e.g., Ref. [13]).

## 15.8 DISSIPATION THEOREM FOR TURBULENT PIPE FLOW

It is proposed[14] that certain local statistical turbulent quantities, such as the Reynolds stress, the eddy viscosity, the turbulent energy, and the volumetric dissipation are related to each other. We need to The volumetric dissipation $\mathcal{D}_{V}$ is appealing in this regard because it can be related to the eddy viscosity and because it is directly related to the losses in a system, such as the torque on rotating cylinders and the pressure drop in pipe flow. $\mathcal{D}_{V}$ is defined as

![Figure 15.5: Variation of the eddy diffusivity near a wall for fully developed turbulent flow.](images/Figure_15_5.png)

$$
\mathcal{D}_{V} = -\tau ∶ \nabla\mathbf{v}, \tag{15.72}
$$

and it generally describes conversion of mechanical energy into thermal energy. With few approximations, it can be written as

$$
\mathcal{D}_{V} \approx -\tau ∶ \nabla\mathbf{v} = \tau^{2}/(\mu + \mu^{(t)}) = (\mu + \mu^{(t)})(\nabla\mathbf{v})^{2}. \tag{15.73}
$$

This provides one relationship between $\mathcal{D}_{V}$ and $\nu^{(t)}$.

It is postulated[14] that $\mathcal{D}_{V}$ obeys an equation such as

$$
\frac{\partial\mathcal{D}_{V}}{\partial t} + \mathbf{v} \cdot \nabla\mathcal{D}_{V} = \nabla \cdot [(\nu + \nu^{(t)})\nabla\mathcal{D}_{V}] - Decay, \tag{15.74}
$$

that is, the rate of change of $\mathcal{D}_{V}$ at a point is related to convection, diffusion with a diffusion coefficient of $\nu + \nu^{(t)}$, and decay as turbulence disappears eventually if left alone. A possible form for the Decay is

$$
Decay = k(\mathcal{D}_{V}^{2} + \epsilon\mathcal{D}_{V}), \tag{15.75}
$$

saying that at high values of dissipation the decay is quadratic but at low levels the decay becomes linear in $\mathcal{D}_{V}$ . $k$ and $\epsilon$ are constants.

Equation 15.74 does not have a solid basis, and one needs to study several systems experimentally to establish empirical coefficients and even modify forms where necessary. Several systems are appealing because of their simplicity and a wealth of available information on both friction and mass transfer. These systems include steady rotation of disks and cylinders, flow in pipes, and flow along a semiinfinite flat plate in a uniform stream at zero incidence. All these systems are operated at steady state, but two of them involve flow developing along a flat plate or a rotating disk.

Nikuradse[15] gives us detailed experimental distributions of eddy viscosity in pipe flow at 16 Reynolds numbers from 4000 to $3.2 \times 10^{6}$. These show a limiting form at very high Reynolds numbers. Figure 15.6 shows data points for the four lowest Reynolds numbers as well as the limiting profile for high Reynolds numbers as a dashed curve. At low Reynolds numbers, the data lie somewhat above the limit curve, but they approach the limit curve as Re increases. To bring out this behavior, $\nu^{(t)}/\nu$ is divided by $R^{+}$, an independent parameter depending on the shear stress at the wall.

$$
R^{+} = \frac{R}{\nu} √ \frac{\tau_{0}}{\rho} , \tag{15.76}
$$

where $R$ is the inner radius of the pipe and $\tau_{0}$ is the shear stress at the wall. In this geometry the stress $\tau$ decreases linearly from $\tau = \tau_{0}$ at $r = R$ to $\tau = 0$ at $r = 0$.

One can calculate the velocity profile and most flow properties from knowledge of $\nu^{(t)}$ by means of the equations in Section 15.6, from the momentum equation 15.57 and the continuity equation 15.54 and suitable boundary conditions. The friction factor $f$ can be calculated from the formula[16]

$$
√ \frac{2}{f} = R^{+}\int_{0}^{1} \frac{\xi^{3}d\xi}{1 + R^{+}M(\xi)} , \tag{15.77}
$$

![Figure 15.6: The eddy-viscosity profiles of Nikuradse for his lowest 4 Reynolds numbers. The dashed line is the limit curve for large Reynolds numbers. Points for the lower Reynolds numbers generally lie slightly higher than the limit curve. Here, the Reynolds numbers are 4000, 6100, 9200, and 16,700.](images/Figure_15_6.png)

where

$$
f = \frac{2\tau_{o}}{\rho\langle v_{z}^{2}\rangle} , \xi = r/R, and M = \frac{\nu^{(t)}}{\nu R^{+}} . \tag{15.78}
$$

$M$ is the quantity plotted in Figure 15.6.

The dissipation theorem equation 15.74 provide a means of recovering the eddy kinematic viscosity. Then, the limit curve in Figure 15.6 is reproduced if the Decay is modified to read

$$
decay = \frac{\rho R^{2}}{\tau_{0}^{2}} Decay = \frac{\Lambda(D^{2} + \epsilon D/R^{+})}{\xi^{2}(R^{+})^{2}} , \tag{15.79}
$$

where $\Lambda = 0.17, \epsilon = 0.3$, and $D = \mu\mathcal{D}_{V} /\tau_{0}^{2}$.

Eisenberg[17] provides mass-transfer data at high Sc for systems of rotating cylinders with five different values of $\kappa = R_{i}/R_{o}$, the ratio of the inner rotating cylinder to that of the outer stationary cylinder. Mohr[18] provides additional mass-transfer data for four thinner gaps, with $\kappa$ closer to 1. Some of Eisenberg’s data are covered by equation 17.78. More information should be able to be extracted, but the results of Eisenberg and of Mohr are not in adequate harmony.[14,19]

## PROBLEM

15.1 Show that equation 15.6 implies that $\nabla \times \mathbf{g} = 0$.

This condition is satisfied by most gravitational fields.

## NOTATION

- a constant $= 0.51023$

- A constant

- $B$ magnetic induction, $Wb/m^{2}$

- $c$ molar concentration of a single electrolyte, $mol/cm^{3}$

- $c_{i}$ concentration of species $i, mol/cm^{3}$

- $D$ diffusion coefficient of electrolyte, $cm^{2}/s$

- $D$ dimensionless volumetric dissipation

- $D^{(t)}$ eddy diffusivity, $cm^{2}/s$

- $D_{i}$ diffusion coefficient of species $i, cm^{2}/s$

- $\mathcal{D}_{V}$ volumetric dissipation, $J/cm^{3}\cdot s$

- $E$ electric field, $\text{V/cm}$

- $f$ friction factor

- $f$ function for radial velocity, $s^{-1}$

- $f$ force per unit area, $N/cm^{2}$

- $F$ dimensionless radial velocity

- $F$ Faraday’s constant, 96,$487\,\text{C}$/mol

- $g$ function for velocity in $\theta$ direction, $s^{-1}$

- $g$ acceleration of gravity, $cm/s^{2}$

- $G$ dimensionless velocity in $\theta$ direction

- $h$ axial velocity, $\text{cm/s}$

- $H$ dimensionless axial velocity

- $i$ uniform current density on disk electrode, $A/cm^{2}$

- $i$ current density, $A/cm^{2}$

- $I_{(t)}$ unit tensor

- $\mathbf{J}_{i}$ mean turbulent mass flux of species $i, mol/cm^{2}\cdot s$

- $k$ parameter in Decay, $cm^{3}/J$

- $M v^{(t)}/vR^{+}$

- $M_{i}$ molar mass of species $i$, $\text{g/mol}$

- $n$ unit vector normal to surface

- $p$ pressure, $N/cm^{2}$

- P dimensionless dynamic pressure

- P dynamic pressure, $N/cm^{2}$

- $r$ radial distance, $\text{cm}$

- $r_{0}$ radius of disk electrode, $\text{cm}$

- $r_{1}, r_{2}$ principal radii of curvature of surface, $\text{cm}$

- $R$ universal gas constant, $8.3143\,\text{J/mol}$\cdot $K$

- $R^{+}$ stress parameter

- Re Reynolds number

- Sc Schmidt number

- St Stanton number

- $t$ time, $s$

- $t_{0}$ time over which quantities are averaged, $s$

- $t_{i}$ transference number of species $i$

- $T$ absolute temperature, $K$

- $v$ mass-average velocity, $\text{cm/s}$

- $v_{i}$ velocity of species $i$, $\text{cm/s}$

- $\langle v_{z}\rangle$ average velocity in a pipe, $\text{cm/s}$

- $x$ tangential distance, $\text{cm}$

- $y$ distance from surface, $\text{cm}$

- $z$ axial distance, $\text{cm}$

- $z_{i}$ charge number of species $i$

- $\Gamma(4/3)$ 0.89298, the gamma function of $4/3$

- $\epsilon$ permittivity, $\text{F/cm}$

- $\epsilon$ parameter in decay

- $\epsilon$ parameter in formula for decay of turbulence

- $\epsilon_{0}$ permittivity of free space, $8.8542 \times 10^{-14}$ F/cm

- $\zeta$ dimensionless axial distance from disk

- $\theta$ angle in cylindrical coordinates, $\text{rad}$

- $\kappa$ ratio of cylinder radii

- $\kappa$ conductivity, $\text{S/cm}$

- $\Lambda$ equivalent conductance of binary electrolyte, $S\cdot cm^{2}/mol$

- $\Lambda$ parameter in decay of turbulence

- $\mu$ viscosity, $mPa\cdot s$

- $\mu^{(t)}$ eddy viscosity, $mPa\cdot s$

- $\nu$ kinematic viscosity, $cm^{2}/s$

- $\nu^{(t)}$ eddy kinematic viscosity, $cm^{2}/s$

- $\nu_{+}, \nu_{-}$ numbers of cations and anions into which a molecule of electrolyte dissociates

- $\xi$ dimensionless axial distance from disk

- $\xi r/R$

- $\rho$ density, $g/cm^{3}$

- $\rho_{e}$ electric charge density, $C/cm^{3}$

- $\sigma$ interfacial tension, $\text{mN/m}$

- $\tau$ stress, $N/cm^{2}$

- $\Phi$ electric potential, $V$

- $\Omega$ rotation speed of disk, $\text{rad/s}$

- Subscripts

- 0 at electrode surface

- $\infty$ in bulk solution

- $s$ surface

- Superscripts

- ' fluctuation or derivative

- (l) viscous

- (t) turbulent

- $+$ related to universal velocity profile

- overbar time average

## REFERENCES

1. Hermann Schlichting, Boundary-Layer Theory (New York: McGraw-Hill, 1979).

2. $R$. Byron Bird, Warren $E$ Stewart, and Edwin $N$. Lightfoot, Transport Phenomena, 2nd edition (New York:

Wiley, 2002).

3. J. Newman, “Transport Processes in Electrolytic Solutions,” in C. W. Tobias, ed., Advances in Electrochemistry and Electrochemical Engineering, Vol. 5 (Wiley, 1967).

4. Th. $v$. Kármán, “Über laminare und turbulente Reibung,” Zeitschrift für angewandte Mathematik und Mechanik, 1 (1921), 233-252.

5. A. C. Riddiford, “The Rotating Disk System,” Advances in Electrochemistry and Electrochemical Engineering, 4 (1966), 47-116.

6. W. $G$. Cochran, “The Flow Due to a Rotating Disc,” Proceedings of the Cambridge Philosophical Society, 30 (1934), 365-375.

7. $M. H$. Rogers and $G. N$. Lance, “The Rotationally Symmetric Flow of a Viscous Fluid in the Presence of an Infinite Rotating Disk,” Journal of Fluid Mechanics, 7 (1960), 617-631.

8. $B$. Levich, “The Theory of Concentration Polarization, I,” Acta Physicochimica U.R.S.S., 17 (1942), 257-307.

9. $B$. Levich, “The Theory of Concentration Polarization, II,” Acta Physicochimica U.R.S.S., 19 (1944), 117-132.

10. $E. V$. Murphee, “Relation between Heat Transfer and Fluid Friction,” Industrial and Engineering Chemistry, 24 (1932), 726-736.

11. $T. K$. Sherwood, “Mass, Heat, and Momentum Transfer between Phases,” Chemical Engineering Progress Symposium Series, no. 25, 55 (1959), 71-85.

12. $D. T$. Wasan, C. $L$. Tien, and C. $R$. Wilke, “Theoretical Correlation of Velocity and Eddy Viscosity for Flow Close to a Pipe Wall,” AIChE Journal, 9 (1963), 567-568.

13. $B. T$. Ellison and $I$. Comet, “Mass Transfer to a Rotating Disk,” Journal of the Electrochemical Society, 118 (1971), 68-72.

14. John Newman, “Theoretical Analysis of Turbulent Mass Transfer with Rotating Cylinders,” Journal of the Electrochemical Society, 163 (2016), E191-E198.

15. J. Nikuradse, “Gesetzmässigkeiten der turbulenten Strömung in glatten Rohren,” Forschungsheft 356, Beilage zu Forschung auf dem Gebiete des Ingenieurwesens, Edition $B$, Volume 3, September/October, 1932 (Berlin NW7: VDI-Verlag GMBH, 1932),” Laws of Turbulent Flow in Smooth Pipes, NASA TT F-10, 359 (Washington: National Aeronautics and Space Administration, October 1966).

16. John Newman, “Further Thoughts on Turbulent Flow in a Pipe,” Russian Journal of Electrochemistry, 55 (2019), 33-43.

17. Morris Eisenberg, Studies of Rates of Solid Dissolution and of Electrode Reactions at Rotating Cylindrical Bodies, dissertation, Berkeley: University of California, 1953.

18. Charles Milton Mohr, Jr., Mass Transfer in Rotating Electrode Systems, dissertation, Berkeley: University of California, 1975.

19. John Newman, Turbulent Flow with the Inner Cylinder Rotating, Russian Journal of Electrochemistry, 55 (2018), 44-51.

## PART D

CURRENT DISTRIBUTION AND MASS TRANSFER IN ELECTROCHEMICAL SYSTEMS Electrochemical systems find widespread technical application. Industrial electrolytic processes include electroplating and refining, electropolishing and machining, and the electrochemical production of chlorine, caustic soda, aluminum, and other products. Energy conversion in fuel cells and in primary and secondary batteries has received increasing attention. Electrochemical corrosion should not be neglected, and some systems for desalting water involve electrochemical processes. Electrochemical methods are used for qualitative and quantitative analysis. Idealized electrochemical systems are also of interest for studies of mass-transfer processes and the mechanisms of electrode reactions and for the determination of basic data on transport properties.

Engineering design procedures for electrochemical systems have not been developed as thoroughly as for mass-transfer operations such as distillation. Nevertheless, the fundamental laws governing electrochemical systems are known and have been developed in Parts A, $B$, and C of this book. The purpose of Part $D$ is to review the analysis of certain electrochemical systems in relation to these fundamental laws. To a greater or lesser extent, one is concerned with fluid flow patterns, ohmic potential drop in solutions, restricted rates of mass transfer, and the kinetics of electrode reactions. The situation is complicated as well by the variety of specific chemical systems. These examples provide some of the main tools of the electrochemical engineer.

Application of the fundamental laws has followed two main courses. There are systems where the ohmic potential drop can be neglected. The current distribution is then determined by the same principles that apply to heat transfer and nonelectrolytic mass transfer. This usually involves systems operated at the limiting current with an excess of supporting electrolyte because, below the limiting current, neglecting the ohmic potential drop is usually not justified and because the presence of the supporting electrolyte allows the effect of ionic migration in the diffusion layer to be ignored. Furthermore, the concentration of the limiting reactant is zero at the electrode surface, and the treatment becomes simplified. Let us call these convective-transport problems, treated in Chapter 17.

At currents much below the limiting current, it is possible to neglect concentration variations near the electrodes. The current distribution is then determined by the ohmic potential drop in the solution and by electrode overpotentials. Mathematically, this means that the potential satisfies Laplace’s equation, and many results of potential theory, developed in electrostatics, the flow of inviscid fluids, and steady heat conduction in solids are directly applicable. Let us call these potential-theory problems, treated in Chapter 18. The electrode kinetics provides boundary conditions that are usually different from those encountered in other applications of potential theory.

Existing work on current distribution and mass transfer in electrochemical systems is reviewed here, with emphasis being placed on how each contribution is related to these limiting cases of convective-transport problems and applications of potential theory. This framework can be compared with Wagner’s discussion[1] of the scope of electrochemical engineering. Much work either fits into the extreme cases or takes into account phenomena neglected in the extreme cases.

We also discuss problems that do not fall into either of these two classes. Some problems can be regarded as an extension of the convective-transport problems. At the limiting current, the ohmic potential drop in the bulk of the solution may still be negligible, but the electric field in the diffusion layer near electrodes may lead to an enhancement of the limiting current. The current density is then distributed along the electrode in the same manner as when migration is neglected, but the magnitude of the current density at all points is increased or diminished by a constant factor that depends upon the bulk composition of the solution (see Chapter 19). Free convection in a supported electrolytic solution also involves this migration effect. In addition, the nonuniform concentration of the added electrolyte affects the density distribution and hence the velocity profiles in the system. This effect, which does not disappear with a large excess of supporting electrolyte, is treated in the last section of Chapter 19.

At currents below, but at an appreciable fraction of, the limiting current, diffusion and convective transport are essential, but neither concentration variations near the electrode nor the ohmic potential drop in the bulk solution can generally be neglected. These problems are complex because all the factors are involved at once. They span the limiting cases of convective-transport problems and applications of potential theory and are treated in Chapter 21. Prior to this, the concept of the concentration overpotential is further developed in Chapter 20.

In technical electrochemical systems, the ohmic potential drop is of great importance, and potential-theory problems find applications here. Nevertheless, concentration variations near electrodes frequently provide limitations on reaction rates and current efficiencies in industrial operations. In view of the complexity of simultaneously treating concentration variations and ohmic potential drop, qualitative or semiquantitative application of these concepts may have to suffice for some time. Thus, only a limited number of systems can be discussed in Chapter 21.

Many electrodes found in fuel cells and primary and secondary batteries are porous in order to provide an extensive surface area for electrochemical reactions. In such electrodes, convection may not be present, but it is usually necessary to consider the ohmic potential drop, concentration variations, and electrode kinetics. Most treatments adopt a macroscopic model that does not take account of the detailed, random geometry of the porous structure. Results of potential theory are then not applicable since Laplace’s equation does not hold. Porous-electrode problems thus do not fall within the framework of convective-transport problems and applications of potential theory. Flooded porous electrodes are treated in Chapter 22.

Chapter 23 deals with semiconductor electrodes, including solar energy conversion, in a manner that uses the fundamental principles as developed earlier in the book. Here we have macroscopic regions where electroneutrality is not obeyed.

Impedance involves the application of alternating current or potential to electrochemical systems and finds importance by providing a nondestructive diagnostic tool and an additional means to understand the physics and chemistry. Chapter 24 gives specific examples of electrochemical impedance modeled by application of the topics treated throughout the book, thereby going beyond equivalent circuits.

Earlier reviews of current distribution and mass transfer in electrochemical systems are given in Refs. [2-6]. Ref. [7] contains more mathematical development than is included here.

Significant parts of Chapter 22 are taken from Newman and Tiedemann,[8] reproduced by permission of the American Institute of Chemical Engineers.

## REFERENCES

1. Carl Wagner, “The Scope of Electrochemical Engineering,” in Charles W. Tobias, ed., Advances in Electrochemistry and Electrochemical Engineering, 2 (1962), 1-14.

2. John Newman, “Engineering Design of Electrochemical Systems,” Industrial and Engineering Chemistry, 60 (1968), 12-27.

3. C. W. Tobias, $M$. Eisenberg, and C. $R$. Wilke, “Diffusion and Convection in Electrolysis: A Theoretical Review,” Journal of the Electrochemical Society, 99 (1952), 359C-365C.

4. Wolf Vielstich, “Der Zusammenhang zwischen Nernstscher Diffusionsschicht und Prandtlscher Strömungsgrenzschicht,” Zeitschrift für Elektrochemie, 57 (1953), 646-655.

5. $N$. Ibl, “Probleme des Stofftransportes in der angewandten Elektrochemie,” ChemieIngenieur-Technik, 35 (1963), 353-361.

6. $N$. Ibl, “Current Distribution,” in Ernest Yeager, J. O.’M. Bockris, Brian $E$. Conway, and $S$. Sarangapani, eds., Comprehensive Treatise of Electrochemistry (New York: Plenum, 1963), Vol. 6, pp. 239-315.

7. John Newman, “The Fundamental Principles of Current Distribution and Mass Transport in Electrochemical Cells,” in Allen J. Bard, ed., Electroanalytical Chemistry (New York: Marcel Dekker 1973), Vol. 6, pp. 187-352.

8. John Newman and William Tiedemann, “Porous-electrode Theory with Battery Applications,” AIChE Journal, 21 (1975), 25-41.
