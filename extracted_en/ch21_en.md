# Chapter 21: Currents Below the Limiting Current

CURRENTS BELOW THE LIMITING CURRENT At currents below, but at an appreciable fraction of, the limiting current, it is necessary to consider concentration variations near electrodes, the surface overpotential associated with the electrode reaction, and the ohmic potential drop in the bulk of the solution. These problems are inherently of greater complexity than either the convective-transport problems or the potential-theory problems, treated in Chapters 17 and 18, in which one or more of these factors could be ignored.

In many electrolytic cells, the concentration variations are still restricted to thin diffusion layers near the electrodes, and Laplace’s equation still applies to the bulk of the solution outside these diffusion layers. This means that one can devote separate attention to these different regions. Since the diffusion layers are thin, the bulk region essentially fills the region of the electrolytic solution bounded by the walls of the cell and the electrodes. In this region, the potential is determined so as to satisfy Laplace’s equation and agree with the current density distribution on the boundaries of the region. In the diffusion layers, the concentrations are determined so as to satisfy the appropriate form of the transport equations, with a mass flux at the wall appropriate to the current density distribution on the electrodes and with the concentration approaching the bulk concentrations far from the electrode. The current distribution and concentrations at the electrode surface must adjust themselves so as to agree with the overpotential variation determined from the calculation of the potential in the bulk region. We are thus faced with a singular-perturbation problem, and the treatment of the two regions is coupled through the boundary conditions.

The thinness of the diffusion layers also allows one to separate the irreversible part of the cell potential into the sum of the surface overpotentials, the concentration overpotentials, and the ohmic potential drop in the solution (see Section 1.6). The surface overpotential has been defined and discussed in Sections 1.3 and 16.2 and Chapter 8. It is related to the concentrations and current density at the electrode surface by the polarization equation 16.9. The surface overpotential varies with position on the electrode unless the concentrations and current density are uniform on the electrode. The concentration overpotential was discussed in Section 1.5 and Chapter 20. In general, the concentration overpotential also depends upon position along the electrode surface.

Asada et al.[1] have used a separate treatment of the diffusion layers and the bulk solution to treat free convection in a rectangular cell with a vertical electrode at each end for currents below the limiting current. Newman has given a detailed justification for such a procedure for systems with laminar, forced convection[2] and has applied the method to the rotating-disk electrode.[3-5] References [6-12] reflect on the experimental verification of the results. The problem for two electrodes of length $L$ placed opposite each other at a distance $h$, embedded in the walls of a flow channel with steady, laminar flow, is formulated in Ref. [13] and has been worked out by Parrish and Newman.[5,14] Alkire and Mirarefi[15] treated an interior, tubular electrode with a downstream or upstream counterelectrode. Simultaneous reactions have been treated for the rotating disk by White and Newman[16] and for the channel flow geometry by Edwards and Newman[17] and by White et al.[18] Pierini and Newman applied these methods to a ring-disk geometry,[19] and Pierini et al. applied them to a redox reaction on a disk electrode,[20] while Nis¸anciogˇlu and Newman dealt with a rotating spherical electrode.[21]

## 21.1 THE BULK MEDIUM

We deal here with forced-convection systems where the hydrodynamic velocity distribution can be assumed to be known. When the Péclet number Pe $= UL/D_{R}$ (where $U$ is a characteristic velocity and $L$ is a characteristic length) is large, mass transfer by convection predominates over diffusion except in a thin diffusion layer near an electrode surface. Outside these diffusion layers, in the bulk solution, the concentrations are uniform; and the potential satisfies Laplace’s equation (see Section 18.1). We use a tilde to denote the potential and current distributions in this region. Thus, we have

$$
\nabla^{2}̃\Phi = 0. \tag{21.1}
$$

In the bulk medium, the current density is related to the potential gradient by Ohm’s law

$$
\mathbf{i} = -\kappa_{\infty}\nablã\Phi. \tag{21.2}
$$

In this singular-perturbation problem, the diffusion layers approach zero thickness as the Péclet number approaches infinity. Consequently, we solve Laplace’s equation in the region confined by the electrodes and the insulating walls of the cell, as though the diffusion layers were not present. At the walls, the current density in the bulk region must match with the current density in the outer limit of the diffusion layer. In Section 21.3, we argue that the normal component of the current density changes very little in the thin diffusion layer and is essentially equal to the value at the wall. Therefore, the boundary condition for Laplace’s equation is

$$
\frac{\partial̃\Phi}{\partial y} = - \frac{i_{n}}{\kappa_{\infty}} at y = 0, \tag{21.3}
$$

where $y$ is the distance from the wall and $i_{n}$ is the $y$ component of $i$ at the wall. Thus, $i_{n}$ represents the contribution to the external current flowing to an electrode and is zero on insulating surfaces. On electrodes, $i_{n}$ is not known until we have solved simultaneously for the bulk medium and the diffusion layers.

Laplace’s equation is to be solved for the bulk medium in much the same way as in Chapter 18, where there were no concentration variations; the same methods can be used, and geometric arrangements that proved intractable there would be equally difficult to treat here. For plane electrodes in the walls of a flow channel,[5,13,14] an integral equation can be used to relate the potential and the normal component of the potential gradient at the wall, for the solution of Laplace’s equation. For the disk electrode, the same thing can be accomplished by using the coefficients of an infinite series[3] obtained by the method of separation of variables, although an integral equation could also be used.[22] Where these methods can be used, they are superior, in terms of computational effort and accuracy, to a numerical solution of Laplace’s equation in the bulk medium by finite differences.

If $V_{met}$ is the potential of the electrode metal and̃ $\Phi$ in the bulk solution is that measured by a reference electrode of the same kind as the working electrode, then the total overpotential at the electrode is

$$
\eta = V_{met}(x) -̃ \Phi_{0}(x), \tag{21.4}
$$

where $x$ is distance measured along the electrode and̃ $\Phi_{0}$ is the value of̃ $\Phi$ evaluated at $y = 0$. This is the sum of the concentration overpotential $\eta_{c}$, associated with concentration changes in the diffusion layer, and the surface overpotential $\eta_{s}$, associated with the heterogeneous electrode reaction,

$$
\eta = \eta_{c} + \eta_{s}. \tag{21.5}
$$

We can see that this conforms to our previous definitions of $\eta_{c}$ and $\eta_{s}$ in terms of reference electrodes located outside the diffuse double layer and in the bulk solution. Sincẽ $\Phi_{0}$ is the value of̃ $\Phi$ at $y = 0$, subtracting it from $V_{met}$ in equation 21.4 corresponds to subtracting the ohmic potential drop in the bulk solution, calculated with the actual current distribution but extrapolated to the electrode surface with a constant conductivity $\kappa_{\infty}$, as though there were no concentration variations in the diffusion layer. Hence $\eta$, and $\eta_{c}$ in particular, includes only the ohmic potential drop associated with concentration variations in the diffusion layer.

## 21.2 THE DIFFUSION LAYERS

Because of the thinness of the diffusion layer, effects of curvature can be neglected, and we adopt the usual boundary layer coordinates: $x$, measured along the electrode from its upstream end, and $y$, the normal distance from the surface. In the diffusion layer, the transport equation simplifies to

$$
\frac{\partial c_{i}}{\partial t} + v_{x} \frac{\partial c_{i}}{\partial x} + v_{y} \frac{\partial c_{i}}{\partial y} = D_{i} \frac{\partial^{2}c_{i}}{\partial y^{2}} + z_{i}u_{i}F(c_{i} \frac{\partial^{2}\Phi}{\partial y^{2}} + \frac{\partial c_{i}}{\partial y} \frac{\partial\Phi}{\partial y} ). \tag{21.6}
$$

On the right side, derivatives with respect to $x$ have been ignored compared to the derivatives with respect to $y$.

We also assume that the Schmidt number Sc $= \nu/D_{R}$ is large. This means that the diffusion layer is thin even when compared with any hydrodynamic boundary layer that may be present, and, within the diffusion layer, the velocity components can be represented as (see equations 17.62 and 17.69)

$$
v_{x} = y\beta(x) and v_{y} = - \frac{1}{2} y^{2} \frac{(\mathcal{R}\beta)'}{\mathcal{R}} , \tag{21.7}
$$

where $\beta(x)$ is the velocity derivative at the solid wall, $\beta = \partial v_{x}/\partial y$ at $y = 0$, and the prime denotes the derivative with respect to $x$. These equations apply to two-dimensional and axisymmetric diffusion layers; for a two-dimensional diffusion layer, $\mathcal{R}(x)$ is to be set equal to 1.

In equations 21.6 for mass transfer in the diffusion layer, only derivatives of potential with respect to $y$ appear and not $\Phi$ itself or the $x$ derivative of $\Phi$. Consequently, we can introduce a new potential $\phi$ in the diffusion layer, defined as

$$
\phi = \Phi(x,y) -̃ \Phi_{0}(x), \tag{21.8}
$$

or we can even assign the zero of $\phi$ arbitrarily at each value of $x$. Then,̃ $\Phi_{0}(x)$ is important only in the determination of the total overpotential $\eta$.

Matters are simplified considerably if we are further willing to neglect migration in the diffusion layer, so that equation 21.6 becomes

$$
\frac{\partial c_{i}}{\partial t} + y\beta \frac{\partial c_{i}}{\partial x} - \frac{y^{2}(\mathcal{R}\beta)'}{2\mathcal{R}} \frac{\partial c_{i}}{\partial y} = D_{i} \frac{\partial^{2}c_{i}}{\partial y^{2}} . \tag{21.9}
$$

Even though the ohmic potential drop in the bulk solution has an important effect on the variation of the total overpotential along the electrode surface, migration within the diffusion layer does not have a crucial effect on the current distribution. We have seen that, at the limiting current, the effect of migration is to change the magnitude but not the distribution of the current.

Equation 21.9 applies if there is an excess of supporting electrolyte (see Section 11.5). However, the importance of the ohmic drop in the bulk solution depends on the ratio of a characteristic length to the conductivity $\kappa_{\infty}$, as brought out in Chapter 18, and this ratio can be large even in the presence of supporting electrolyte. Equation 21.9 also applies to the other extreme case, solutions of a binary electrolyte (see Section 11.4), where $D_{i}$ is to be replaced by $D$, the diffusion coefficient of the electrolyte.

Equations 21.6, one for each species, are to be solved along with the electroneutrality equation 16.3 for the concentrations and the potential. For the simplified case, equation 21.9 need be solved only for those species that participate in the electrode reaction.

The concentrations approach their bulk values as $y$ approaches infinity. At the electrode surface, the fluxes are related to the current density by equation 16.8:

$$
N_{in} = - \frac{s_{i}}{nF} i_{n} at y = 0. \tag{21.10}
$$

When migration can be ignored, this becomes

$$
\frac{\partial c_{i}}{\partial y} = \frac{s_{i}i_{n}}{nFD_{i}} at y = 0. \tag{21.11}
$$

The equations of Section 17.12 then allow us to solve the diffusion-layer equations 21.9 (in the steady state) and to relate the surface concentration to the concentration derivative at the surface. Further reference to the diffusion-layer equations is then unnecessary. Substitution of equation 21.11 into equation 17.95 gives

$$
\frac{s_{i}i_{n}(x)}{nFD_{i}} = - \frac{\sqrt{\mathcal{R}\beta}}{\Gamma(4/3)} \int_{0}^{x} \frac{dc_{i0}}{dx} |_{x=x_{0}} \frac{dx_{0}}{(9D_{i}\int_{x_{0}}^{x} \mathcal{R}\sqrt{\mathcal{R}\beta}dx)^{1/3}} , \tag{21.12}
$$

where $c_{i0}(x)$ is the surface concentration of species $i$. In applications, the fact that this is a Stieltjes integral should be borne in mind (see Problem 17.8).

## 21.3 BOUNDARY CONDITIONS AND METHOD OF SOLUTION

Certain boundary conditions have already been discussed in connection with the diffusion layers and the bulk medium. The solution for the potential̃ $\Phi$ in the bulk solution must satisfy the condition 21.3, relating the potential derivative to the external current density. It also provides the total overpotential through equation 21.4. The solution in the diffusion layer requires matching the fluxes and the current density through equation 21.10. This is already incorporated into equation 21.12.

The current densities for the diffusion layer and the bulk medium must match. The current density satisfies equation 11.14:

$$
\nabla\cdot\mathbf{i} = 0. \tag{21.13}
$$

In a two-dimensional diffusion layer, this can be written as

$$
\frac{\partial i_{x}}{\partial x} + \frac{\partial i_{y}}{\partial y} = 0 \tag{21.14}
$$

or

$$
i_{y} = i_{n} - \int_{0}^{y} \frac{\partial i_{x}}{\partial x} dy. \tag{21.15}
$$

Since the diffusion layer is thin, $i_{y}$ is approximately constant throughout the thickness of the diffusion layer, and, therefore, the value at the wall is appropriate to use in the boundary condition 21.3 for the solution of Laplace’s equation in the bulk medium.

It remains to adopt expressions for the concentration overpotential $\eta_{c}$ and the surface overpotential $\eta_{s}$. The former can be calculated from equation 20.7. However, equations 20.15 and 20.17 have the advantage of involving only the concentrations at the surface and not the concentration profiles in the diffusion layer. They are therefore appropriate to use if equation 21.12 has been adopted. For many electrodes, the surface overpotential can be related to the current density through equation 16.10:

$$
i_{n} = i_{0}[\exp ( \frac{\alpha_{a}F}{RT} \eta_{s}) - \exp (- \frac{\alpha_{c}F}{RT} \eta_{s})], \tag{21.16}
$$

where the exchange current density $i_{0}$ depends on the composition of the solution adjacent to the electrode.

The situation at this point may be confusing, particularly with regard to the diffusion layer, because we have presented several alternative equations. Let us suppose that we have only one reactant species and that we have adopted equation 21.12 as the diffusion-layer equation and either equation 20.15 or 20.17 for the concentration overpotential. The principal unknowns then are the current density and the concentration at the electrode surface. These must adjust themselves so as to agree with the total overpotential $\eta$ available after subtracting the ohmic potential drop from the electrode potential.

Suppose we know the distribution of $\eta$ along the electrode. Then $\eta_{s}$ in equation 21.16 can be replaced by $\eta - \eta_{c}$, where $\eta_{c}$ is related to the surface concentration by equation 20.15 or 20.17. Substitution of equation 21.16 into equation 21.12 then gives an integral equation for the surface concentration. The numerical solution of this integral equation is actually fairly simple since there is no upstream propagation of effects in the diffusion layer, and a nonlinear equation for $c_{i0}$ need be solved only once at each value of $x$.

The following procedure might be suggested for solving the problem:

1. Assume a distribution of $i_{n}(x)$ along the surfaces of the electrodes.

2. Calculate the potential in the bulk medium from Laplace’s equation and boundary condition 21.3.

There is an arbitrary, additive constant in the solution.

3. Calculate the distribution of total overpotential $\eta$ along an electrode.

4. Solve the integral equation for the surface concentration along this electrode. This integral equation is formed as described above from equations 21.12, 21.16, 20.15 or 20.17, and 21.5. In addition to the surface concentration, this calculation also yields the current distribution $i_{n}$ and the split of the total overpotential into $\eta_{c}$ and $\eta_{s}$.

5. In calculating the total overpotential in step 3, there is an uncertainty in the additive constant that is removed by specifying the electrode potential and the additive constant in step 2. In the case of a single electrode whose behavior is not influenced by the placement of the counterelectrode, a trial-and-error calculation can be avoided at this point by specifying the electrode potential relative to a suitably placed reference electrode, or the current density or total overpotential at the beginning of the diffusion layer. However, if the total current to the electrode is specified, it is now necessary to adjust the constant in step 3 until this current is reached. Thus, steps 3 and 4 must be repeated until this condition is satisfied. If there are two electrodes that directly influence each other, it is necessary to specify the total current (so that it will be the same on both electrodes), and repetition of steps 3 and 4 is necessary.

6. If there are two electrodes, steps 3 to 5 must now be carried out for the second electrode.

7. Steps 3 to 6 yield a new current distribution $i_{n}$ on the electrodes, which may be different from that used in step 2. Steps 2 to 6 must be repeated with a new current density distribution, and this must be continued until the distribution obtained from steps 3 to 6 agrees sufficiently well with that used in step 2. Convergence of this procedure can usually be accomplished if the new current distribution chosen is some average of the previous distribution used in step 2 and that produced by steps 3 to 6.

Other convergence methods have proved useful, including a multidimensional Newton-Raphson.

## 21.4 RESULTS FOR THE ROTATING DISK

Let us look at the current distribution on a rotating disk electrode[3,5] (see Figure 17.2) embedded in a larger insulating disk, both of which rotate about their axis in an electrolytic solution. The counterelectrode is supposed to be far enough away that it does not affect the current distribution on the disk electrode. The limiting current was treated in Sections 17.2, 17.13, and 19.2 and is distributed uniformly over the surface of the electrode. The primary and secondary current distributions were discussed in Sections 18.2 and 18.3.

It is assumed that there is one reactant whose concentration is important, and this concentration in the diffusion layer obeys the equation

$$
ay\Omega^{√} \frac{\Omega}{\nu} (r \frac{\partial c_{R}}{\partial r} - y \frac{\partial c_{R}}{\partial y} ) = D \frac{\partial^{2}c_{R}}{\partial y^{2}} , \tag{21.17}
$$

a form of equation 21.9. For a solution of a single salt, $D$ is the diffusion coefficient of the salt. For reaction of a minor component in a solution with excess supporting electrolyte, $D$ denotes the diffusion coefficient of the reactant. In both cases, the normal current density at the electrode surface is given by

$$
\frac{s_{R}i_{n}}{nF} = \frac{D}{1 - t} \frac{\partial c_{R}}{\partial y} at y = 0, \tag{21.18}
$$

where $t$ is the transference number of the reactant.

For the concentration overpotential we used the expression

$$
\eta_{c} = - \frac{RT}{ZF} [\ln ( \frac{c_{\infty}}{c_{0}} ) - t(1 - \frac{c_{0}}{c_{\infty}} )]. \tag{21.19}
$$

This corresponds to metal deposition from a solution of a single salt (see equation 20.15) if we take $t$ to be the transference number of the reacting cation and set

$$
Z = - \frac{z_{+}z_{-}}{z_{+} - z_{-}} . \tag{21.20}
$$

Equation 21.19 applies approximately to the reaction of a minor component from a solution with excess indifferent electrolyte (see equation 20.17) if we set $t = 0$ and $Z = - n/s_{R}$.

The electrode kinetics is expressed by equation 16.10 where we have set $\alpha_{a} = \alpha Z$ and $\alpha_{c} = \beta Z$ and have given the concentration dependence of the exchange current density the form

$$
i_{0}(c_{0}) = ( \frac{c_{0}}{c_{\infty}} )^{\gamma}i_{0}(c_{\infty}). \tag{21.21}
$$

The current distribution is then determined by seven dimensionless parameters. These are a dimensionless exchange current density J, a dimensionless average current density $\delta$, a dimensionless limiting current density $N$, the transference number $t$, the exponent $\gamma$ in the concentration dependence of the exchange current density, and $\alpha$ and $\beta$ in the kinetic equation. J, $\delta$, and $N$ are given by

$$
J = \frac{ZFr_{0}}{RT\kappa_{\infty}} i_{0}(c_{\infty}), \delta = \frac{ZFr_{0}}{RT\kappa_{\infty}} i_{avg}, \tag{21.22}
$$

and

$$
N = -( \frac{r_{0}^{2}\Omega}{\nu} )^{1/2}( \frac{a\nu}{3D} )^{1/3} \frac{nZF^{2}Dc_{\infty}}{s_{R}RT(1 - t)\kappa_{\infty}} , \tag{21.23}
$$

where $r_{0}$ is the radius of the disk electrode.

Figure 21.1 shows the distribution of the reactant concentration at the electrode surface. Due to the ohmic potential drop, there tends to be a higher current density near the edge of the disk, and this produces a decrease in the concentration. The distribution is more nonuniform for higher rotation speeds $N^{2}$, but the concentration cannot become negative. The disk becomes mass-transfer limited first near the edge. Figure 21.2 shows the corresponding current distribution, expressed as $i_{n}/i_{lim}$. The local current density can rise above the average limiting current density because of the nonuniform potential drop, but it is likely to decrease again toward the edge due to the limited rate of mass transfer by convection and diffusion. Higher values of $N$ lead again to a more nonuniform distribution.

The corresponding curves in Figures 21.1 and 21.2 can be identified by the fact that

$$
\frac{i_{n}}{i_{\lim }} = 1 - \frac{c_{0}}{c_{\infty}} \tag{21.24}
$$

at the center of the disk.

Figure 21.3 shows how the parameters of the system affect the nonuniformity of the current distribution (compare Figure 18.7), but this time the effect of concentration variations is included (N) along with the current level ($\delta$), while J is restricted to the reversible and Tafel cases. Notice that the mass-transfer limitations do not ensure a uniform current density except very close to the limiting current.

Figure 21.4 shows the polarization curve for copper deposition from a $0.1\,\text{M}$ cupric sulfate solution.[23] The concentration and surface overpotentials at the center of the disk contribute relatively little compared to the ohmic potential drop in this solution of low conductivity. The ohmic potential is not linear since the current distribution changes near the limiting current. Additional parameters for this system are $i_{0} = 1\,\text{mA/cm}^{2}$ and $\kappa_{\infty} = 0.00872\,\text{S/cm}$ for a $0.1\,\text{M}$ $CuSO_{4}$ solution at $25^\circ\text{C}$.

![Figure 21.1: SurfaceconcentrationforTafelkinetics.Source:JohnNewman1966.[3] Reproducedwithpermission of The Electrochemical Society, Inc.](images/Figure_21_1.png)

![Figure 21.2: Current distribution for Tafel kinetics with an appreciable fraction of the limiting current. Source: W. R. Parrish and John Newman 1969.[5] Reproduced with permission of The Electrochemical Society, Inc.](images/Figure_21_2.png)

![Figure 21.3: Currentdensityatthecenterofthedisk.Source:JohnNewman1966.[3] Reproducedwithpermission of The Electrochemical Society, Inc.](images/Figure_21_3.png)

![Figure 21.4: Overpotentials for copper deposition on a rotating disk. Dashed line is ohmic drop for the primary current distribution;̃ \Phi0,\etac, and \etas are evaluated at the center of the disk. Source: John Newman 1966.[3] Reproduced with permission of The Electrochemical Society, Inc.](images/Figure_21_4.png)

Figure 21.5 shows the total overpotential $\eta$ at the center of the disk, at the edge of the disk, and at $r = 0.898r_{0}$. The ohmic drop̃ $\Phi_{0}$ also depends on radial position in such a way that the electrode potential $V =̃ \Phi_{0} + \eta$ is uniform. Figure 21.5 shows that the overpotential at the edge can be $0.8\,\text{V}$, while that at the center is only $0.25\,\text{V}$. Thus, hydrogen may begin to be evolved at the edge before the center has reached the limiting current.

![Figure 21.5: Total overpotential at several positions on the disk.](images/Figure_21_5.png)

## PROBLEMS

21.1 Suppose that we wish to treat the current distribution in an electrochemical system involving a redox reaction and an excess of supporting electrolyte. Use equation 17.96 to show that the product concentration at the surface can be related to that of the reactant according to $c_{40} - c_{4\infty} s_{4} D_{R}^{2/3}$ $=$ ( ) $c_{R0} - c_{R\infty} s_{R} D_{4}$ (compare equation 19.19), where the product of the reaction is labeled as species 4. Use this result to show that the concentration overpotential according to equation 20.17 can be expressed, for ferricyanide reduction from a solution equimolar in ferricyanide and ferrocyanide, as $RT c_{R\infty} D_{R}^{2/3} c_{R\infty}$ $\eta = - ln$ [ $+$ ( ) ( $- 1)]$ .

$^{c} F c_{R0} D_{4} c_{R0}$ These results mean that only one diffusion-layer equation of the form 21.12 need be solved for each diffusion layer.

21.2 For the rotating-disk electrode, show that the parameter $N$ can be given as 4 $ZFr_{0}$ $N = -\Gamma$ ( ) $i$ , 3 $RT\kappa_{\infty}^{lim}$ thus substantiating that it is a dimensionless limiting-current density.

21.3 Consider here in more detail the plating of the inside of the holes of the circuit board of Problem 18.3. The convection in the bath is such that the flow through the holes is well approximated by Poiseuille flow:

$r^{2}$ $v_{z} = 2\langle v_{z}\rangle$ (1 $-$ ) , $v_{r} = v = 0$, $R^{2}^{\theta}$ with an average velocity of $5\,\text{cm/s}$. The solution contains $0.5\,\text{M}$ $CuSO_{4}$ and $1.5\,\text{M}$ $H_{2}SO_{4}$.

(a) Ignoring the effect of migration, calculate a numerical value for the limiting current for a single hole.

(b) Obtain a numerical correction to the limiting-current result in part (a) to account for the effect of migration.

(c) For the problem at an appreciable fraction of, but still below, the limiting current, set up but do not solve the governing equations for the current and potential distribution within a hole. For this purpose, assume that the concentration of copper has not been diminished by the reaction on the face.

21.4 An electrochemical reactor is to be designed to oxidize A to $B$ at the anode while reducing A to C at the cathode. C is insoluble, but $B$ is soluble and can eventually be transported from the anode, where it is produced, to the cathode surface where it would be reduced and thereby decrease the current efficiency and possibly the yield of the reactor.

To be specific, you can think of A as ferrous ions, $B$ as ferric ions, and C as metallic iron plated on the cathode-although examples in organic electrosynthesis may be equally important.

The reactor involves two plane electrodes embedded in the walls of a flow channel with fully developed laminar flow (see Figure 21.6). For this geometry and velocity profile, a student in a transport phenomena course suggests that it would be relatively easy to obtain the solution to the following problem:

![Figure 21.6: Channel flow cell, with diffusion layers shown for the two electrodes.](images/Figure_21_6.png)

$\partial c_{i} \partial^{2}c_{i}$ $v_{x} = D_{i}$ , $\partial x \partial y^{2}$ $c_{i} = 0$ at $x = 0$, $= 1$ at $y = 0, x > 0$.

$= 0$ at $y = h, x > 0$.

Discuss how this mathematical solution might be useful in the design of the electrochemical reactor, including the assessment of how much of the product is reacted back to A at the cathode.

## NOTATION

- a 0.51023

- $c_{i}$ concentration of species $i, mol/cm^{3}$

- $D$ diffusion coefficient of reactant or of binary electrolyte, $cm^{2}/s$

- $D_{i}$ diffusion coefficient of species $i, cm^{2}/s$

- $F$ Faraday’s constant, 96,$487\,\text{C}$/mol

- $h$ distance between walls of a flow channel, $\text{cm}$

- $i$ current density, $A/cm^{2}$

- $i_{n}$ normal current density at electrode surface, $A/cm^{2}$

- $i_{0}$ exchange current density, $A/cm^{2}$

- J dimensionless exchange current density

- $L$ electrode length, $\text{cm}$

- $L$ characteristic length, $\text{cm}$

- $n$ number of electrons transferred in electrode reaction

- $N$ dimensionless limiting current density

- $N_{in}$ normal component of the flux of species $i, mol/cm^{2}\cdot s$

- Pe Péclet number

- $r$ radial distance, $\text{cm}$

- $r_{0}$ radius of disk electrode, $\text{cm}$

- $R$ universal gas constant, $8.3143\,\text{J/mol}$\cdot $K$

- $\mathcal{R}$ distance of axisymmetric surface from axis of symmetry, $\text{cm}$

- $s_{i}$ stoichiometric coefficient of species $i$ in electrode reaction

- Sc Schmidt number

- $t$ time, $s$

- $t$ transference number of reactant

- $T$ absolute temperature, $K$

- $u_{i}$, mobility of species $i, cm^{2}\cdot mol/J\cdot s$

- $U$ characteristic velocity, $\text{cm/s}$

- $v$ fluid velocity, $\text{cm/s}$

- $V, V_{met}$ electrode potential, $V$

- $x$ distance along electrode from its upstream edge, $\text{cm}$

- $y$ distance from electrode surface, $\text{cm}$

- $z_{i}$ charge number of species $i$

- $Z -z_{+}z_{-}/(z_{+} - z_{-})$ for binary electrolyte

- $Z -n/s_{R}$ for excess supporting electrolyte

- $\alpha_{a}, \alpha_{c}$ transfer coefficients

- $\alpha, \beta$ transfer coefficients

- $\beta(x)$ velocity derivative $\partial v_{x}/\partial y$ at the wall, $s^{-1}$

- $\gamma$ exponent in concentration dependence of $i_{0}$

- $\Gamma(4/3)$ 0.89298, the gamma function of $4/3$

- $\delta$ dimensionless average current density

- $\eta$ total overpotential, $V$

- $\eta_{c}$ concentration overpotential, $V$

- $\eta_{s}$ surface overpotential, $V$

- $\kappa$ conductivity, $\text{S/cm}$

- $\nu$ kinematic viscosity, $cm^{2}/s$

- $\phi$ potential (see equation 21.8), $V$

- $\Phi$ electric potential, $V$

- $\Omega$ rotation speed, $\text{rad/s}$

- Subscripts and Superscripts

- $\sim$ in the bulk medium

- 0 at the electrode surface

- $\infty$ in the bulk solution

- $R$ reactant

## REFERENCES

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
