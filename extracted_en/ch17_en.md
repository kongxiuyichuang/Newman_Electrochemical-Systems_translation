# Chapter 17: Convective-Transport Problems

CONVECTIVE-TRANSPORT PROBLEMS

## 17.1 SIMPLIFICATIONS FOR CONVECTIVE TRANSPORT

For the reaction of minor ionic species in a solution containing excess supporting electrolyte, it should be permissible to neglect the contribution of ionic migration to the flux of the reacting ions (see Section 11.5), so that equation 16.1 becomes

$$
\mathbf{N}_{i} = -D_{i}\nabla c_{i} + \mathbf{v}c_{i}, \tag{17.1}
$$

and substitution into equation 16.2 yields

$$
\frac{\partial c_{i}}{\partial t} + \mathbf{v}\cdot\nabla c_{i} = D_{i}\nabla^{2}c_{i}. \tag{17.2}
$$

This may be called the equation of convective diffusion. A similar equation applies to convective heat transfer and convective mass transfer in nonelectrolytic solutions. Since these fields have been studied in detail, it is possible to apply many results to electrochemical systems that obey equation 17.2. At the same time, electrochemical systems sometimes provide the most convenient experimental means of testing these results or of arriving at new results for systems too complex to analyze.

Essential to the understanding of convective-transport problems is the concept of the diffusion layer. Frequently, due to the small value of the diffusion coefficient, the concentrations differ significantly from their bulk values only in a thin region near the surface of an electrode. In this region, the velocity is small, and diffusion is of primary importance to the transport process. The thinness of this region permits a simplification in the analysis, but it is erroneous to treat the diffusion layer as a stagnant region. Figure 17.1 shows the concentration profile in the diffusion layer, with the electrode surface at the left. Far from the surface, convective transport dominates, while at the surface itself, there is only diffusion.

The systems typically studied in heat and mass transfer involve laminar and turbulent flow with various geometric arrangements. The flow may be due to some more or less well-characterized stirring (forced convection) or may be the result of density differences created in the solution as part of the transfer process (free convection). We discuss a few examples, although there is no need to be exhaustive since convective heat and mass transfer are thoroughly treated in many texts and monographs.[1-4] There are also several reviews of mass transfer in electrochemical systems.[5-7] The examples selected are primarily those that have been studied with electrochemical systems. In addition, certain theoretical results of general validity are included because they are particularly applicable to electrolytic solutions, where the Schmidt numbers are invariably large.

![Figure 17.1: Concentration profile in the diffusion layer.](images/Figure_17_1.png)

## 17.2 THE ROTATING DISK

Our first example of a convective-transport problem, the rotating-disk electrode, is well-known to electrochemists. Imagine a large, or infinite, disk rotating about its axis in an infinite fluid medium, so that wall and end effects may be ignored. Actually, these edge effects can be neglected for a suitable design of the disk. Thus, we consider the electrode shown in Figure 17.2, a disk electrode embedded in a larger insulating plane that also rotates. This system has been reviewed by Riddiford.[8]

The rotation of the disk provides the stirring of the fluid. The hydrodynamic aspects of the problem are presented in Section 15.4. The pertinent feature of those results is that the velocity normal to the disk, which brings fresh reactant to the surface, depends on $z$ but not on $r$:

$$
v_{z} = \sqrt{\nu\Omega}H(z^{√} \frac{\Omega}{\nu} ). \tag{17.3}
$$

Consequently, there is no reason for the concentration to depend on anything besides the normal distance from the disk, and the equation of convective diffusion 17.2 reduces to

$$
v_{z} \frac{dc_{i}}{dz} = D_{i} \frac{d^{2}c_{i}}{dz^{2}} , \tag{17.4}
$$

with boundary conditions

$$
c_{i} = c_{0} at z = 0 and c_{i} = c_{\infty} at z = \infty. \tag{17.5}
$$

At the limiting current, $c_{0} = 0$. Thus, the fact that the convective velocity bringing fresh reactant to the electrode is the same over the entire surface of the disk has the mathematical advantage of reducing the equation of convective diffusion to an ordinary differential equation and the practical advantage that the reaction rate at the electrode will be everywhere the same, independent of the distance from the axis of rotation.

![Figure 17.2: Rotating-disk electrode.](images/Figure_17_2.png)

Levich[9] has analyzed the mass transfer to a rotating disk with the fluid motion described above. The analogous heat-transfer problem was not treated by Wagner[10] until 1948.

Equation 17.4 is a first-order differential equation for $dc_{i}/dz$ and can be integrated to give

$$
\ln \frac{dc_{i}}{dz} = \frac{1}{D_{i}} \int_{0}^{z}v_{z}dz + \ln K \tag{17.6}
$$

or

$$
\frac{dc_{i}}{dz} = K \exp ( \frac{1}{D_{i}} \int_{0}^{z}v_{z}dz). \tag{17.7}
$$

A second integration gives

$$
c_{i} = c_{0} + K \int_{0}^{z}\exp (\int_{0}^{z} \frac{v_{z}}{D_{i}} dz)dz. \tag{17.8}
$$

The constant $K$ is determined now from boundary condition 17.5:

$$
\begin{aligned}
\frac{c_{\infty} - c_{0}}{K} &= \int_{0}^{\infty}\exp (\int_{0}^{z} \frac{v_{z}}{D_{i}} dz)dz \\
&=^{√} \frac{\nu}{\Omega} \int_{0}^{\infty}\exp [Sc\int_{0}^{\eta} H(\zeta)d\zeta]d\eta,
\end{aligned} \tag{17.9}
$$

where the last expression is obtained with the use of equation 17.3 and the definition of the Schmidt number Sc $= v/D_{i}$. The solution thus can be expressed as

$$
\Theta = \frac{\int_{0}^{z}\exp (\int_{0}^{z} \frac{vz}{Di} dz)dz}{\int_{0}^{\infty}\exp (\int_{0}^{z} \frac{vz}{Di} dz)dz} , \tag{17.10}
$$

where $c - c$

$$
\Theta = \frac{i 0}{c_{\infty} - c_{0}} \tag{17.11}
$$

is a dimensionless concentration.

The flux density from the disk surface is

$$
N_{in} = -D_{i} \frac{dc_{i}}{dz} |_{z=0} = -D_{i}K, \tag{17.12}
$$

and by means of equation 16.8, the current density can be expressed as

$$
\frac{i_{n}s_{i}}{nF(c_{\infty} - c_{0})\sqrt{\nu\Omega}} = \frac{1}{Sc} \Theta'(0), \tag{17.13}
$$

where the prime denotes the derivative with respect to $\zeta$ and

$$
\frac{1}{Sc} \Theta'(0) = \frac{1}{Sc\int_{0}^{\infty}\exp Sc\int_{0}^{\eta} H(\zeta)d\zeta d\eta} . \tag{17.14}
$$

The dimensionless mass-transfer rate in equation 17.14 is seen to depend only on the Schmidt number Sc $= v/D_{i}$ and is plotted in Figure 17.3 (see Sparrow and Gregg[11]). If the mass flux or current density is known, then the ordinate is independent of the diffusion coefficient (see equation 17.13). Hence, this method of plotting is advantageous for the determination of diffusion coefficients by the rotating-disk method. From the limiting-current density, the ordinate can be calculated directly. The Schmidt number can then be obtained from the graph without a trial-and-error calculation, and the diffusion coefficient is then given by $D_{i} =$ v/Sc.

The asymptote for large Schmidt numbers was first derived by Levich in 1942. In this case, the diffusion coefficient $D_{i}$ is very small, and the concentration variation occurs very close to the surface of the disk (at small values of $\zeta$ in Figure 15.2). Therefore, it is appropriate to use in equation 17.14, the first term of the velocity profile for small values of $\zeta$ as given in equation 15.29. The behavior for large Schmidt numbers is particularly important for diffusion in liquids since here the Schmidt number is on the order of 1000. Corrections to this asymptote can be obtained by expansion of the mass-transfer rate for large Schmidt numbers, with the result[12]

$$
\frac{1}{Sc} \Theta'(0) = \frac{0.62045Sc^{-2/3}}{1 + 0.2980Sc^{-1/3} + 0.14514Sc^{-2/3} + O(Sc^{-1})} . \tag{17.15}
$$

![Figure 17.3: Dimensionless mass-transfer rates for a rotating disk. Source: Newman.[13] Copyright 1967. Reprinted with permission from John Wiley & Sons, Inc.](images/Figure_17_3.png)

This expression adequately represents the curve in Figure 17.3 for Sc $> 100$ (in this region, the maximum error is about 0.1%). See also Ref. [14].

On the other hand, for very low Schmidt numbers, the diffusion layer extends a large distance from the disk, and it is appropriate to use the velocity profile of equation 15.31. At very low Schmidt numbers, equation 17.14 becomes

$$
\frac{1}{Sc} \Theta'(0) = 0.88447e^{-1.611Sc}[1 + 1.961Sc^{2} + O(Sc^{3})]. \tag{17.16}
$$

The first term of equation 17.16 tells us that the maximum flux to the disk for very large diffusion coefficients is completely determined by the rate of convection of material from infinity:

$$
N_{imax} = -(c_{\infty} - c_{0})\sqrt{\nu\Omega}H(\infty) = 0.88447(c_{\infty} - c_{0})\sqrt{\nu\Omega}. \tag{17.17}
$$

Because of the well-defined fluid motion, the rotating-disk electrode has been used extensively for the determination of diffusion coefficients and the parameters of electrode kinetics. It can also be used for quantitative analysis (polarography) in electrolytic solutions. The edge effect for the rotating disk is treated in Ref. [15].

The rotating ring-disk system is popular because active intermediates produced on the disk electrode can be detected with the ring electrode.[16,17] The amount so detected can be compared with the theoretical collection efficiency[18,19] for the system.

## 17.3 THE GRAETZ PROBLEM

An important problem that received early analytic treatment is that of mass transfer to the wall of a tube in which Poiseuille flow is presumed to prevail:

$$
v_{z} = 2\langle v_{z}\rangle (1 - \frac{r^{2}}{R^{2}} ), \tag{17.18}
$$

$$
v_{r} = v_{\theta} = 0. \tag{17.19}
$$

Here $r, \theta$, and $z$ refer to cylindrical coordinates, with $z$ measured along the tube and $r$ being the radial distance from the center of the tube. Although the Reynolds number can attain values of 2000 before the flow becomes turbulent, this is not a boundary-layer flow.

The equation of convective diffusion is

$$
v_{z} \frac{\partial c_{i}}{\partial z} = D_{i}[ \frac{1}{r} \frac{\partial}{\partial r} (r \frac{\partial c_{i}}{\partial r} ) + \frac{\partial^{2}c_{i}}{\partial z^{2}} ]. \tag{17.20}
$$

We treat this for mass transfer to a section with a constant wall concentration,

$$
c_{i} = c_{0} at r = R, \tag{17.21}
$$

beginning at $z = 0$ after the Poiseuille flow is fully developed. At the limiting current, $c_{0} = 0$. For other boundary conditions, we may state

$$
c_{i} = c_{b} at z = 0 and \frac{\partial c_{i}}{\partial r} = 0 at r = 0. \tag{17.22}
$$

The inlet concentration is $c_{b}$, and symmetry dictates that the derivative should be zero at the center of the tube. The condition at $z = 0$ applies only after we have neglected axial diffusion when we reach equation 17.26.

Let us introduce dimensionless variables

$$
\xi = \frac{r}{R} , \Theta = \frac{c_{i} - c_{0}}{c_{b} - c_{0}} , \zeta = \frac{zD_{i}}{2\langle v_{z}\rangle R^{2}} . \tag{17.23}
$$

The equation of convective diffusion becomes

$$
(1 - \xi^{2}) \frac{\partial\Theta}{\partial\zeta} = \frac{1}{\xi} \frac{\partial}{\partial\xi} (\xi \frac{\partial\Theta}{\partial\xi} ) + \frac{1}{Pe^{2}} \frac{\partial^{2}\Theta}{\partial\zeta^{2}} , \tag{17.24}
$$

where

$$
Pe = Re\cdot Sc = \frac{2R\langle v_{z}\rangle}{D_{i}} = \frac{2R\langle v_{z}\rangle}{\nu} \frac{\nu}{D_{i}} \tag{17.25}
$$

is the Péclet number. On the assumption that the Péclet number is large, we discard the second derivative with respect to $\zeta$:

$$
\begin{aligned}
(1 - \xi^{2}) \frac{\partial\Theta}{\partial\zeta} &= \frac{\partial^{2}\Theta}{\partial\xi^{2}} + \frac{1}{\xi} \frac{\partial\Theta}{\partial\xi} , \\
\Theta^{\Theta} &== 0^{1} a^{a}t^{t} \xi^{\zeta} ==^{0}1 \\
\frac{\partial\Theta}{\partial\xi} &= 0 at \xi = 0.
\end{aligned} \tag{17.26}
$$

The total amount of material transferred to the wall in a length $z$ is

$$
J = -\int_{0}^{z}D_{i} \frac{\partial c_{i}}{\partial r} |_{r=R}2\pi Rdz \tag{17.27}
$$

or

$$
\frac{J}{\pi R^{2}(c_{b} - c_{0})\langle v_{z}\rangle} = 2 \frac{Nu_{avg}}{Pe} \frac{z}{R} = -4\int_{0}^{\zeta} \frac{\partial\Theta}{\partial\xi} |_{\xi=1}d\zeta, \tag{17.28}
$$

where $Nu_{avg}$ is the average Nusselt number based on the concentration difference at the inlet.

The Nusselt number is a dimensionless mass-transfer rate:

$$
Nu = - \frac{N_{in}2R}{D_{i}\Delta c_{i}} , \tag{17.29}
$$

where the flux $N_{i}$ is made dimensionless with a characteristic length, here 2R, the diffusion coefficient $D_{i}$, and a concentration difference $\Delta c_{i}$, here equal to the value at the inlet, $c_{b} - c_{0}$. For the local Nusselt number, the local flux is used; for the average Nusselt number, the average flux is used. For convective-transport problems where the contribution of ionic migration is negligible, the flux is related to the concentration derivative at the wall. For a single electrode reaction following equation 16.7, equation 16.8 allows the local Nusselt number to be related to the current density:

$$
Nu = \frac{s_{i}2R}{D_{i}\Delta c_{i}} \frac{i_{n}}{nF} . \tag{17.30}
$$

Solution by Separation of Variables Graetz,[20] followed by Nusselt,[21] treated this problem by the method of separation of variables:

$$
\Theta = \sum_{k=1}^{\infty}C_{k}e^{-\lambda_{k}^{2}\zeta}R_{k}(\xi), \tag{17.31}
$$

in which the $R_{k}$ satisfy the equation

$$
\frac{1}{\xi} \frac{d}{d\xi} (\xi \frac{dR_{k}}{d\xi} ) + \lambda_{k}^{2}(1 - \xi^{2})R_{k} = 0, \tag{17.32}
$$

with the boundary conditions

$$
\begin{aligned}
R_{k} &= 0 at \xi = 1. \\
R_{k} &= 1, \frac{dR_{k}}{d\xi} = 0 at \xi = 0.
\end{aligned} \tag{17.33}
$$

The solution of this Sturm-Liouville system has been calculated, and $R_{1}, R_{2}$ and $R_{3}$ are reproduced in Figure 17.4.

The total amount of material transferred to the wall can be calculated from the expression:

![Figure 17.4: Graetz functions.](images/Figure_17_4.png)

Table 17.1 Eigenvalues and coefficients for the Graetz series

| $k$ | $\lambda_{k}$ | $M_{k}$ |
| :---: | :---: | :---: |
| 1 | 2.7043644 | 0.8190504 |
| 2 | 6.6790315 | 0.0975269 |
| 3 | 10.6733795 | 0.0325040 |
| 4 | 14.6710785 | 0.0154402 |
| 5 | 18.6698719 | 0.0087885 |
| 6 | 22.6691434 | 0.0055838 |
| 7 | 26.6686620 | 0.0038202 |
| 8 | 30.6683233 | 0.0027564 |
| 9 | 34.6680738 | 0.0020702 |
| 10 | 38.6678834 | 0.0016043 |

where the values of $M_{k}$ and $\lambda_{k}$ are given for 10 terms in Table 17.1 (see Brown[22]).

Solution for Very Short Distances For small values of $\zeta$, Lévêque[23] recognized that there is a diffusion layer near the wall, and derivatives with respect to $\xi$ become large. Within the diffusion layer, the following approximations apply:

$$
1 - \xi^{2} = (1 - \xi)(1 + \xi) \approx 2(1 - \xi) \tag{17.35}
$$

and

$$
\frac{1}{\xi} \frac{\partial\Theta}{\partial\xi} \ll \frac{\partial^{2}\Theta}{\partial\xi^{2}} , \tag{17.36}
$$

and the diffusion equation becomes

$$
2(1 - \xi) \frac{\partial\Theta}{\partial\zeta} = \frac{\partial^{2}\Theta}{\partial\xi^{2}} \tag{17.37}
$$

with boundary conditions

$$
\Theta = 0 at \xi = 1 and \Theta = 1 at \zeta = 0. \tag{17.38}
$$

In addition, $\Theta$ approaches 1 outside the diffusion layer.

The similarity transformation

$$
\eta = (1 - \xi)(2/9\zeta)^{1/3} \tag{17.39}
$$

reduces the diffusion equation to an ordinary differential equation

$$
\Theta^{''} + 3\eta^{2}\Theta' = 0, \tag{17.40}
$$

with the solution

$$
\Theta = \frac{1}{\Gamma(4/3)} \int_{0}^{\eta} e^{-x^{3}}dx. \tag{17.41}
$$

In terms of the physical variables, the similarity variable $\eta$ is

$$
\eta = y( \frac{4\langle v_{z}\rangle}{9zD_{i}R} )^{1/3}, \tag{17.42}
$$

where

$$
y = R - r \tag{17.43}
$$

is the distance from the wall. The function given by equation 17.41 is plotted in Figure 17.1, where $\eta$ is rendered as $\xi$ on the abscissa.

The total amount of material transferred to the wall is given by

$$
\frac{J}{\pi R^{2}(c_{b} - c_{0})\langle v_{z}\rangle} = \frac{(48)^{1/3}}{\Gamma(4/3)} \zeta^{2/3} = 4.070\zeta^{2/3}. \tag{17.44}
$$

This result shows more clearly than the Graetz series how the mass-transfer rate becomes infinite near the beginning of the mass-transfer section.

Extension of the Lévêque Solution With an approximate solution for short distances, it should be possible[24] to obtain correction terms that account for approximations 17.35 and 17.36 and justify their validity. On this basis, the average Nusselt number referred to the concentration difference at the inlet can be expressed as

$$
\begin{aligned}
Nu_{avg} &= 1.6151( \frac{ScRe}{z/2R} )^{1/3} - 1.2 \\
&\quad - 0.28057( \frac{z/2R}{ScRe} )^{1/3} + O( \frac{z/2R}{ScRe} )^{2/3},
\end{aligned} \tag{17.45}
$$

and the local Nusselt number is

$$
\begin{aligned}
Nu(\zeta) &= -2 \frac{\partial\Theta}{\partial\xi} |_{\xi=1} \\
&= 1.3566\zeta^{-1/3} - 1.2 - 0.296919\zeta^{1/3} + O(\zeta^{2/3}).
\end{aligned} \tag{17.46}
$$

In contrast to the Graetz series, the Lévêque series cannot be expected to converge for all values of $z$. It is useful for small values of $z$.

Figure 17.5 shows the local Nusselt number, divided by the first term of the Lévêque series so that this ratio approaches one as $\zeta$ approaches zero. The dashed lines indicate how well the Lévêque series approximates the exact solution. The dimensionless cup-mixing concentration difference $\Theta_{m}$, related to the average Nusselt number by

$$
\Theta_{m} = 1 - 2 \frac{Nu_{avg}}{Pe} \frac{z}{R} , \tag{17.47}
$$

is also shown.

It is occasionally stated that the Lévêque solution should be good for $\zeta < 0.01$. At this value of $\zeta$, where 16% of the possible mass transfer has already occurred, the Lévêque solution predicts an average rate of mass transfer that is too high by 15.4%, while the three-term Lévêque series is accurate to 0.1%.

For a more detailed discussion of the Graetz problem, see Ref. [25].

![Figure 17.5: Dimensionless cup-mixing concentration difference \Thetam and the local Nusselt number (divided by Lévêque’s solution). For comparison with the latter, the corresponding form of the Lévêque series is shown for two and three terms.](images/Figure_17_5.png)

## 17.4 THE ANNULUS

Axial flow in the annular space between two concentric cylinders provides a convenient situation for experimental studies of mass transfer. In the work of Lin et al.,[26] the electrode of interest formed part of the inner cylinder, and the outer cylinder formed the counterelectrode. However, their experimental results and theoretical treatment have been severely criticized by Friend and Metzner.[27] Ross and Wragg[28] reviewed the problem and performed additional experiments with a similar arrangement. A circular tube with no inner cylinder is a limiting case of the annular geometry and has been studied by Van Shaw et al.[29] The theoretical treatment of this geometry in laminar flow constitutes the Graetz problem (see Section 17.3). Another limiting case investigated by Tobias and Hickman[30] is the flow between two plane electrodes.

Let the radius of the outer cylinder be $R$, and the radius of the inner cylinder be $\kappa R$. The electrode of interest is of length $L$ and is located far enough downstream in the annulus that the velocity distribution is fully developed before this electrode is reached. A limiting current is reached at this electrode when the concentration of the reactant drops to zero over the entire surface.

For laminar flow in the annulus, the local, limiting current density should follow the theoretical expression

$$
i_{n} = 0.8546 \frac{nFD_{i}c_{\infty}}{s_{i}} [ \frac{\langle v\rangle \phi}{(1 - \kappa)RD_{i}x} ]^{1/3}, \tag{17.48}
$$

where $c_{\infty}$ is the bulk concentration, $\langle v\rangle$ is the average velocity in the annulus, $x$ is the distance from the upstream edge of the electrode, and $\phi^{1/3}$ is a function of the geometric parameter $\kappa$ and is shown in Figure 17.6 for both the inner and the outer electrode.[27,28]

Mass transfer in laminar flow in annuli is very similar to the classical Graetz problem, discussed in Section 17.3. Equation 17.48 is analogous to the Lévêque solution, being useful for electrode lengths such that L/2R $\ll$ Sc $\cdot$ Re. Frequently, this covers the entire range of interest, particularly for electrolytic solutions where the Schmidt number is large. It is straightforward to apply the method of Lévêque to mass transfer in annular spaces by using the velocity derivative at the walls of the annulus instead of that for the tube. Thus,

![Figure 17.6: Coefficient for mass transfer in annuli.](images/Figure_17_6.png)

$$
\phi_{0} = \frac{1 - \kappa}{2} \frac{1 - \kappa^{2} - 2\ln (1/\kappa)}{1 - \kappa^{2} - (1 + \kappa^{2})\ln (1/\kappa)} \tag{17.49}
$$

for the outer electrode, and

$$
\phi_{i} = \frac{\kappa - 1}{2\kappa} \frac{1 - \kappa^{2} - 2\kappa^{2}\ln (1/\kappa)}{1 - \kappa^{2} - (1 + \kappa^{2})\ln (1/\kappa)} \tag{17.50}
$$

for the inner electrode (see also Problem 17.1).

It might be estimated[28] that equation 17.48 is valid for

$$
x < 0.005ReScd_{e}, \tag{17.51}
$$

where $d_{e} =$ 2(1 $- \kappa)R$ is the equivalent diameter of the annulus, Re $= d_{e}\langle v\rangle /v$ is the Reynolds number, and Sc $= v/D_{i}$ is the Schmidt number (see the remark below equation 17.47). For Sc $= 2000$ and Re $= 500$, this condition yields

$$
x < 5000d_{e}, \tag{17.52}
$$

and is usually satisfied in experiments.

To facilitate comparison of results for different systems and with the standard correlations of heat and mass transfer, equation 17.48 is frequently written in dimensionless form:

$$
Nu(x) = 1.0767( \frac{\phi ReScd_{e}}{x} )^{1/3}, \tag{17.53}
$$

where the Nusselt number is a dimensionless mass-transfer rate:

$$
Nu(x) = - \frac{N_{i}d_{e}}{c_{\infty}D_{i}} . \tag{17.54}
$$

The average value of the Nusselt number, corresponding to the average mass-transfer rate over the length $L$, is

$$
Nu_{avg} = 1.6151( \frac{\phi ReScd_{e}}{L} )^{1/3}. \tag{17.55}
$$

As $\kappa \rightarrow 1$, these results apply to the flow between two flat plates, parts of which form plane electrodes. Then $\phi = 1.5$, and equations 17.48, 17.53, and 17.55 become

$$
i_{n} = 0.9783 \frac{nFD_{i}c_{\infty}}{s_{i}} ( \frac{\langle v\rangle}{hD_{i}x} )^{1/3}, \tag{17.56}
$$

where $h = (1 - \kappa)R$ is the distance between the planes,

$$
Nu(x) = 1.2325( \frac{ReScd_{e}}{x} )^{1/3}, \tag{17.57}
$$

$$
Nu_{avg} = 1.8488( \frac{ReScd_{e}}{L} ) . \tag{17.58}
$$

In Figure 17.7, the curve denoted limited by convection and diffusion depicts the local current density as a function of position along the electrode. The geometric arrangement, the electrodes, and the diffusion layer near the cathode are shown in Figure 17.8. The mass-transfer rate is infinite at the upstream edge of the electrode where fresh solution is brought in contact with the electrode. The current decreases with increasing $x$, since the solution in the diffusion layer has already been depleted by the electrode reaction farther upstream. Later, it will be instructive to compare this current distribution with that which would be obtained when the ohmic potential drop in the solution is controlling.

![Figure 17.7: Current distribution on planar electrodes.](images/Figure_17_7.png)

![Figure 17.8: Plane electrodes in the walls of a flow channel.](images/Figure_17_8.png)

The results of Lin et al.[26] for laminar flow fall roughly 17% below the values predicted by equation 17.55. Part of this discrepancy can be attributed to the fact that some of the diffusion coefficients were determined by fitting the experimental results to an erroneous equation. Ross and Wragg’s[28] laminar results are 9 to 13% below those predicted, while those of Tobias and Hickman[30] scatter within 7% of the values predicted by equation 17.58.

Turbulent flow is characterized by rapid and apparently random fluctuations of the velocity and pressure about their average values. The turbulence is greater at a distance from solid walls, and the fluctuations gradually go to zero as the wall is approached. The fluctuations in velocity result in fluctuations in concentration and also in enhanced rates of mass transfer. Near the wall the fluctuations go to zero, and mass transfer at the wall is by diffusion. The details of the nature of the fluctuations are important in the region near the wall where diffusion and turbulent transport contribute roughly equally to the mass-transfer rate.

In the mass-transfer entry region in turbulent flow, Van Shaw et al.[29] expect the average Nusselt number in circular tubes to be given by

$$
Nu_{avg} = 0.276Re^{0.58}Sc^{1/3}( \frac{d_{e}}{L} )^{1/3}. \tag{17.59}
$$

The experimental results fall 7% below these values but exhibit the same dependence upon the Reynolds number and the electrode length. The data of Ross and Wragg[28] for the inner cylinder of an annulus with $\kappa = 0.5$ are correlated by equation 17.59. However, in this geometry, those authors expect the coefficient to be 9% higher.

The mass-transfer entry region where equation 17.59 applies is much shorter in turbulent flow than in laminar flow. The results of Van Shaw et al.[29] indicate that this length ranges from 2 diameters to 0.5 diameter as the Reynolds number ranges from 5000 to 75,000.

Beyond this short entry region, the Nusselt number rapidly approaches a constant value, corresponding to fully developed mass transfer. It is surprising that fully developed mass transfer has not been studied more extensively with electrochemical systems. The results of Lin et al.[26] agree well with the equation of Chilton and Colburn[31] for heat transfer:

$$
Nu_{avg} = 0.023Re^{0.8}Sc^{1/3}. \tag{17.60}
$$

Friend and Metzner[27] discuss critically the applicability of such an equation for Schmidt numbers as large as those encountered in electrochemical systems. However, Hubbard and Lightfoot[32] also obtained agreement with this equation. The concentration difference $\Delta c_{i}$ (see equation 17.29 or 17.30) used for this average Nusselt number is the logarithmic average rather than the value at the inlet.

## 17.5 TWO-DIMENSIONAL DIFFUSION LAYERS IN LAMINAR FORCED CONVECTION

In 1942, Levich,[9] in treating electrolytic mass transfer to a rotating disk, remarked that in the case of diffusion, particularly the diffusion of ions, the Schmidt number reaches the value of several thousands. “Thus, in this case we deal with a peculiar limiting case of hydrodynamics, which may be called the hydrodynamics of Prandtl’s (or Schmidt’s) large numbers.” Lighthill[33] developed a solution for the heat-transfer rate applicable when the region of temperature variation is thin compared to the region of velocity variation. Acrivos[34] realized that this method is applicable to a wide range of problems when the Schmidt number is large. Thus, for electrochemical systems where the Schmidt number is generally large, it is frequently possible to obtain the concentration distribution and the rate of mass transfer for steady problems when the velocity distribution near the electrode is known in advance. Many results for electrolytic mass transfer can be regarded as special cases of the application of this method.

The concentration distribution in a thin diffusion layer near an electrode is governed by the equation

$$
v_{x} \frac{\partial c_{i}}{\partial x} + v_{y} \frac{\partial c_{i}}{\partial y} = D_{i} \frac{\partial^{2}c_{i}}{\partial y^{2}} . \tag{17.61}
$$

This equation applies to two-dimensional flow past an electrode, with $x$ measured along the electrode from its upstream end and $y$ measured perpendicularly from the surface into the solution.

Due to the thinness of the diffusion layer compared to the region of variation of the velocity, it is permissible to approximate the velocity components by their first terms in Taylor’s expansions in the distance $y$ from the wall:

$$
v_{x} = y\beta(x) and v_{y} = - \frac{1}{2} y^{2}\beta'(x), \tag{17.62}
$$

where $\beta(x)$ is the velocity derivative $\partial v_{x}/\partial y$ evaluated at the wall ($y = 0$). These expressions for the velocity, thus, satisfy the applicable form of equation 16.6:

$$
\frac{\partial v_{x}}{\partial x} + \frac{\partial v_{y}}{\partial y} = 0, \tag{17.63}
$$

as well as the boundary conditions $v_{x} = v_{y} = 0$ at $y = 0$. With this approximation, equation 17.61 becomes

$$
y\beta \frac{\partial c_{i}}{\partial x} - \frac{1}{2} y^{2}\beta' \frac{\partial c_{i}}{\partial y} = D_{i} \frac{\partial^{2}c_{i}}{\partial y^{2}} . \tag{17.64}
$$

If the concentration at the surface is a constant $c_{0}$, then the concentration profiles at different values of $x$ are similar and depend only on the combined variable

$$
\xi = \frac{y\sqrt{\beta}}{(9D_{i}\int_{0}^{x}\sqrt{\beta}dx)^{1/3}} . \tag{17.65}
$$

In terms of this similarity variable, the concentration profile is given by

$$
\Theta = \frac{c_{i} - c_{0}}{c_{\infty} - c_{0}} = \frac{1}{\Gamma(4/3)} \int_{0}^{\xi} e^{-x^{3}}dx, \tag{17.66}
$$

where $\Gamma(4/3) = 0.89298$. This function is plotted in Figure 17.1 and has been tabulated.[35]

The limiting current density (for $c_{0} = 0$) is thus

$$
i_{n} = \frac{nFD_{i}c_{\infty}\sqrt{\beta}/s_{i}\Gamma(4/3)}{(9D_{i}\int_{0}^{x}\sqrt{\beta}dx)^{1/3}} . \tag{17.67}
$$

Equation 17.56 for flow between two plates is a special case of equation 17.67 for which $\beta$ is independent of $x$ and has the value $6\langle v\rangle /h$. Equation 17.67 gives the rate of mass transfer if $\beta$ is already known.

## 17.6 AXISYMMETRIC DIFFUSION LAYERS IN LAMINAR FORCED CONVECTION

Equation 17.61 also applies to steady mass transfer in axisymmetric diffusion layers, that is, where the electrode forms part of a body of revolution. Examples would be the annulus and the disk electrode considered earlier and a sphere. The coordinates $x$ and $y$ have the same meaning; $x$ is measured along the electrode from its upstream end, and $y$ is measured perpendicularly from the surface into the solution. It is also necessary to specify the normal distance $\mathcal{R}(x)$ of the surface from the axis of symmetry. An axisymmetric body is sketched in Figure 17.9.

The applicable form of equation 16.6 now is[36]

$$
\frac{\partial(\mathcal{R}v_{x})}{\partial x} + \mathcal{R} \frac{\partial v_{y}}{\partial y} = 0. \tag{17.68}
$$

Due to the thinness of the diffusion layer, it is still permissible to approximate the velocity components by their first terms in Taylor’s expansions in $y$. However, in view of equation 17.68, these now take the form

$$
v_{x} = y\beta(x) and v_{y} = - \frac{1}{2} y^{2} \frac{(\mathcal{R}\beta)'}{\mathcal{R}} , \tag{17.69}
$$

and equation 17.61 becomes

$$
y\beta \frac{\partial c_{i}}{\partial x} - \frac{1}{2} y^{2} \frac{(\mathcal{R}\beta)'}{\mathcal{R}} \frac{\partial c_{i}}{\partial y} = D_{i} \frac{\partial^{2}c_{i}}{\partial y^{2}} . \tag{17.70}
$$

The concentration profile is again given by equation 17.66, now in terms of the similarity variable

$$
\xi = \frac{y\sqrt{\mathcal{R}\beta}}{(9D_{i}\int_{0}^{x}\sqrt{\mathcal{R}\beta}dx)^{1/3}} , \tag{17.71}
$$

and the limiting current density is

$$
i_{n} = \frac{\frac{nFDic\infty√\mathcal{R}\beta}{si\Gamma(4/3)}}{(9D_{i}\int_{0}^{x}\mathcal{R}\sqrt{\mathcal{R}\beta} dx)^{1/3}} . \tag{17.72}
$$

The Lévêque solution for a pipe in Section 17.3 is an example of the application of this similarity transformation, and equation 17.48 for the annulus is a special case of equation 17.72 in which $\mathcal{R}$ and $\beta$ are independent of $x$ and $\beta$ is equal to $4\langle v\rangle \phi/(1 - \kappa)R$. For the rotating disk in Section 17.2, $\mathcal{R} = r = x$, and the value of the velocity derivative at the surface is (see equation 15.29 and the first of equations 15.26)

![Figure 17.9: Electrode on an axisymmetric body with axisymmetric flow.](images/Figure_17_9.png)

$$
\beta = a\Omega x^{√} \frac{\Omega}{\nu} . \tag{17.73}
$$

Substitution into equation 17.72 yields

$$
i_{n} = 0.62045 \frac{nFc_{\infty}}{s_{i}} \sqrt{\Omega\nu}( \frac{D_{i}}{\nu} )^{2/3}, \tag{17.74}
$$

which is seen to be the high-Schmidt-number limit obtained from Figure 17.3 or equation 17.15.

## 17.7 A FLAT PLATE IN A FREE STREAM

The steady, laminar hydrodynamic flow parallel to a flat plate, beginning at $x = 0$ and extending along the positive $x$ axis, has been treated extensively. The value of the velocity derivative at the surface is[37]

$$
\beta = 0.33206v_{\infty}^{√} \frac{v_{\infty}}{\nu x} , \tag{17.75}
$$

where $v_{\infty}$ is the value of $v_{x}$ far from the plate. Substitution into equation 17.67 yields

$$
i_{n} = 0.3387 \frac{nFD_{i}c_{\infty}}{s_{i}} ( \frac{v_{\infty}}{\nu x} )^{1/2}( \frac{\nu}{D_{i}} )^{1/3}. \tag{17.76}
$$

The average Nusselt number for an electrode of length $L$ is

$$
Nu_{avg} = \frac{s_{i}Li_{avg}}{nFD_{i}c_{\infty}} = 0.6774Re_{L}^{1/2}Sc^{1/3}, \tag{17.77}
$$

where $Re_{L} = Lv_{\infty}/v$. These results apply for laminar flow. The flow becomes turbulent at a Reynolds number of about $10^{5}$.

Electrochemical systems for which these results are directly applicable are not frequently encountered. Unfortunately, the analysis for a flat plate in a free stream has been applied to annular geometries and the flow between two flat plates,[38-40] which should follow equations 17.48 and 17.56.

![Figure 17.10: Sketch of Taylor vortices. Source: After H. Schlichting,[41] with permission of McGraw-Hill Book Company.](images/Figure_17_10.png)

## 17.8 ROTATING CYLINDERS

Mass transfer between concentric cylinders, the inner of which is rotating with an angular speed $\Omega$, has been studied by Eisenberg et al.[42] and by Arvia and Carrozza.[43] If the flow between the electrodes is tangential and laminar, it does not contribute to the rate of mass transfer since the flow velocity is perpendicular to the mass flux. At higher rotation speeds, the flow is still laminar but no longer tangential, and so-called Taylor vortices are formed. Superimposed on the tangential motion is a radial and axial motion, outward at one point and inward at a different axial position (see Figures 17.10 and 17.11). At still higher rotation speeds, the flow becomes turbulent. Mass transfer in this turbulent flow, which is achieved at lower rotation speeds if the inner cylinder rotates rather than the outer, has been studied and is reported in the above-mentioned works.

By the nature of the geometric arrangement, the current distribution is uniform. The results have been correlated by the equation

$$
i_{n} = 0.0791 \frac{nFD_{i}c_{\infty}}{s_{i}d_{R}} ( \frac{\Omega d_{R}^{3}}{2\nu d_{L}} )^{0.70}( \frac{\nu}{D_{i}} )^{0.356}, \tag{17.78}
$$

or, in dimensionless form,

$$
Nu = 0.0791( \frac{Red_{R}}{d_{L}} )^{0.70}Sc^{0.356}, \tag{17.79}
$$

![Figure 17.11: Photograph of Taylor vortices at a Reynolds number of 143 with r0/ri = 1.144. Source: From Donald Coles,[44] with permission of the author and of Cambridge University Press.](images/Figure_17_11.png)

where $d_{R}$ is the diameter of the inner, rotating cylinder, $d_{L}$ is the diameter of the cylinder with the limiting current, Nu $= i_{n}s_{i}d_{R}/nFD_{i}c_{\infty}$ is the Nusselt number, and Re $= \Omega d_{R}^{2}/2\nu$ is the Reynolds number.

In the work of Eisenberg et al.,[42] the limiting electrode was the inner, rotating electrode, and $d_{R} = d_{L}$. The results, for which the Reynolds number ranged from 112 to 162,000 and the Schmidt number from 2230 to 3650, agree with equations 17.78 and 17.79 within 8.3%. Arvia and Carrozza[43] measured the limiting rates of mass transfer at the stationary, outer electrode.

Rotating cylinders were chosen to illustrate the behavior of electrochemical systems in Chapter 1.

The behavior of the interface, particularly the electrode kinetics, is important in determining the behavior of an electrochemical system. In selecting a system for the study of electrode kinetics, care should be used to avoid complications not essential to the electrode kinetics.

The rotating-disk electrode has been popular for the study of moderately fast electrode reactions because the hydrodynamic flow is well defined, concentration variations can be calculated, and the surface is uniformly accessible from the standpoint of diffusion and convection (see Sections 15.4 and 17.2). However, it should be realized that the primary current distribution is not uniform; and this problem becomes more serious for faster reactions, larger current densities, and larger disks (see Sections 18.2 and 18.3 and Chapter 21).

Perhaps more attention should be devoted to the possibility of using rotating cylindrical electrodes. Here, both the primary and mass-transfer-limited current distributions are uniform on the electrodes, and both the ohmic potential drop and the concentration change at the electrodes can be accurately calculated even though the flow is turbulent. It might be more difficult to maintain cleanliness in such a system than with a rotating-disk electrode.

Another way to avoid concentration variations in studies of the kinetics of moderately fast electrode reactions is to use a step change in current and follow the change in electrode potential in the time before the concentration can change significantly. For studies of the electrodeposition of copper by this method, Mattsson and Bockris[45] used small spherical electrodes, where the primary current distribution should be uniform and the ohmic potential drop can be calculated. Current-step methods should not be used if the primary current distribution is not uniform.

## 17.9 GROWING MERCURY DROPS

The limiting diffusion current to a dropping mercury electrode finds important applications in the quantitative analysis of electrolytic solutions. Let the mercury flow at a constant rate from the capillary tube to the drop growing at the tip, so that the radius increases as

$$
r_{0} = \gamma t^{1/3}. \tag{17.80}
$$

The diffusion layer on the drop has a thickness proportional to √t. Ilkovicˇ[46,47] and also Mac Gillavry and Rideal[48] treated the problem with the assumption that the diffusion layer is thin compared to the radius of the drop.

For radial growth of the drop, without tangential surface motion, the limiting-current density is

$$
i_{n} = \frac{nFc_{\infty}}{s_{i}} ( \frac{7D_{i}}{3\pi t} )^{1/2}(1 + 1.0302 \frac{D_{i}^{1/2}t^{1/6}}{\gamma} ). \tag{17.81}
$$

This equation, without the correction term, was first derived by Ilkovicˇ. The correction term, which accounts for the greater thickness of the diffusion layer and for which at least three different values of the coefficient can be found in the literature, was first derived correctly by Koutecký.[49] We have carried this slightly further[50] to express the coefficient in terms of gamma functions:

$$
1.0302 = \frac{16}{11} ( \frac{3}{7} )^{1/2} \frac{\Gamma(15/14)}{\Gamma(11/7)} . \tag{17.82}
$$

The total current to the drop, averaged over the lifetime $T$ of the drop, then takes the form

$$
I_{avg} = 3.5723 \frac{nFc_{\infty}}{s_{i}} D_{i}^{1/2}m^{2/3}T^{1/6}[1 + 1.4530( \frac{D_{i}^{3}T}{m^{2}} )^{1/6}], \tag{17.83}
$$

where $m$ is the volumetric flow rate of the mercury ($cm^{3}/s$).

Since, in the absence of tangential surface motion, the convective flow is well defined, the dropping mercury electrode has frequently been used for the determination of diffusion coefficients.

## 17.10 FREE CONVECTION

Free convection is a hydrodynamic flow that results from density variations in the solutions produced, in the cases of interest here, by concentration variations near the electrode. Free convection at a vertical plate electrode has been studied extensively. For deposition of a metal, the solution density is lower near the electrode than in the bulk, and an upward flow near the electrode occurs. This upward flow provides convective transport of the reactant to the electrode diffusion layer. Ibl[51] has reviewed the experimental work on this problem and reports the limiting current density to an electrode of length $L$.

$$
i_{avg} = 0.66 \frac{nFD_{i}c_{\infty}}{s_{i}} [ \frac{g(\rho_{\infty} - \rho_{0})}{\rho_{\infty}D_{i}vL} ]^{1/4} \tag{17.84}
$$

or

$$
Nu_{avg} = \frac{s_{i}Li_{avg}}{nFD_{i}c_{\infty}} = 0.66(ScGr)^{1/4}, \tag{17.85}
$$

where

$$
Gr = \frac{g(\rho_{\infty} - \rho_{0})L^{3}}{\rho_{\infty}\nu^{2}} \tag{17.86}
$$

is the Grashof number. These results apply to values of ScGr between $10^{4}$ and $10^{12}$.

The problem of free convection in a binary solution for a vertical plate has been treated theoretically. The coefficient in equation 17.85 is expressed as a function of the Schmidt number in Table 17.2. Since the Schmidt number for electrolytic solutions is on the order of 1000, the agreement with equation 17.85 is good.

Free convection in solutions with an excess of supporting electrolyte is complicated by the fact that the concentration of the supporting electrolyte also varies in the diffusion layer and, therefore, contributes to the variation of the density. Approximate methods of estimating the interfacial density difference in the Grashof number consequently have been introduced, a popular method being that of Wilke et al.[52] This subject is considered further in Section 19.6.

For turbulent natural convection at a vertical plate, Fouad and Ibl[53] obtained the relation

$$
Nu_{avg} = 0.31(ScGr)^{0.28}, \tag{17.87}
$$

applicable in the range $4 \times 10^{13} <$ ScGr $< 10^{15}$.

Schütz[54] investigated experimentally free-convection mass transfer to spheres and horizontal cylinders and obtained for the average Nusselt number for spheres

$$
Nu_{avg} = 2 + 0.59(ScGr)^{1/4} \tag{17.88}
$$

in the range $2 \times 10^{8} <$ ScGr $< 2 \times 10^{10}$ and for cylinders

$$
Nu_{avg} = 0.53(ScGr)^{1/4} \tag{17.89}
$$

Table 17.2 Coefficient C expressing the rate of mass transfer for free convection at a vertical plate from a binary fluid with a uniform density difference between the vertical surface and the bulk solution

| Sc | C | Sc | C | Sc | C |
| :---: | :---: | :---: | :---: | :---: | :---: |
| 0.003 | 0.1816 | 0.72 | 0.5165 | 10 | 0.6200 |
| 0.01 | 0.2421 | 0.733 | 0.5176 | 100 | 0.6532 |
| 0.03 | 0.3049 | 1 | 0.5347 | 1000 | 0.6649 |
| $\infty$ | 0.670327 |  |  |  |  |

^aSource:Refs.[55-57].

for ScGr $< 10^{9}$. In forming these dimensionless groups, $L = d$, the diameter of the sphere or cylinder. Schütz also measured local Nusselt numbers using a sectioned-electrode technique.

Acrivos[58] has obtained a solution of the laminar free-convection boundary-layer equations for arbitrary two-dimensional and axisymmetric surfaces in the asymptotic limit Sc $\rightarrow \infty$. These results should be of some interest here since the Schmidt number is large for electrolytic solutions. The local limiting current density for two-dimensional surfaces is predicted to be

$$
i_{n} = 0.5029 \frac{nFD_{i}c_{\infty}}{s_{i}} [ \frac{g(\rho_{\infty} - \rho_{0})}{\rho_{\infty}D_{i}\nu} ]^{1/4} \frac{(\sin \epsilon)^{1/3}}{[\int_{0}^{x}(\sin \epsilon^{1/3}dx)]^{1/4}} , \tag{17.90}
$$

and the average limiting current density from $x = 0$ to $x = L$ is

$$
i_{avg} = 0.6705 \frac{nFD_{i}c_{\infty}}{Ls_{i}} (ScGr)^{1/4}[ \frac{1}{L} \int_{0}^{L}(\sin \epsilon)^{1/3}dx]^{3/4}, \tag{17.91}
$$

where $\epsilon(x)$ is the angle between the normal to the surface and the vertical. For a vertical electrode, sin $\epsilon = 1$, and the coefficient 0.6705 of equation 17.91 can be compared directly with the experimental coefficient of equation 17.84 (or with the theoretical value 0.670327 in Table 17.2).

For an axisymmetric surface, where $\mathcal{R}(x)$ is again the distance of the surface from the axis of symmetry, the local limiting current density is

$$
i_{n} = 0.5029 \frac{nFD_{i}c_{\infty}}{s_{i}} [ \frac{g(\rho_{\infty} - \rho_{0})}{\rho_{\infty}D_{i}\nu} ]^{1/4} \frac{(\mathcal{R}\sin \epsilon)^{1/3}}{[\int_{0}^{x}(\mathcal{R}^{4}\sin \epsilon)^{1/3}dx]^{1/4}} . \tag{17.92}
$$

The axis of symmetry should coincide with the direction of the gravitational acceleration in order to assure an axisymmetric velocity distribution.

From the results of Acrivos, the predicted coefficients of $(ScGr)^{1/4}$, in the expressions for the average Nusselt number for the sphere and the horizontal cylinder, are 0.58 and 0.50, respectively, which can be compared with the experimental coefficients in equations 17.88 and 17.89.

Free convection at a horizontal plate is essentially different from that discussed above since there is no chance for a laminar boundary layer to form and sweep fresh solution past the plate. At a horizontal electrode with a small density gradient, the solution at first remains stratified. With a higher density difference, a cellular flow pattern results; and for still higher density differences, the flow is turbulent. In the turbulent region, Fenech and Tobias[59] proposed the relation

$$
i_{n} = 0.19 \frac{nFD_{i}c_{\infty}}{s_{i}} [ \frac{g(\rho_{\infty} - \rho_{0})}{\rho_{\infty}\nu D_{i}} ]^{1/3}, \tag{17.93}
$$

for electrodes with a minimum dimension greater than $2\,\text{cm}$.

## 17.11 COMBINED FREE AND FORCED CONVECTION

When there is the possibility of effects of free convection superimposed on forced convection, the situation becomes essentially more complicated. Fortunately, it appears that one effect or the other predominates in the mass-transfer process, depending upon the values of the Reynolds and Grashof numbers. At horizontal electrodes, Tobias and Hickman[30] found that free convection predominates and the average rate of mass transfer is given by equation 17.93 if

$$
\frac{Ld_{e}g(\rho_{\infty} - \rho_{0})}{\langle v\rangle \nu\rho_{\infty}} > 923, \tag{17.94}
$$

where $L$ is the electrode length and $d_{e}$ is the equivalent diameter of the channel. Otherwise, forced convection predominates, and the average rate of mass transfer is given by equation 17.58. These results apply to laminar flow (Re $< 2100$). For turbulent flow, Tobias and Hickman found that forced convection predominates.

Acrivos[60] has analyzed the combined effect of free and forced convection for surfaces that are not horizontal and also found that the transition region between predominance of free convection and predominance of forced convection is usually narrow.

The rule to follow is to calculate the mass-transfer rate separately for free convection and again for forced convection and to assume that the higher value applies.

## 17.12 LIMITATIONS OF SURFACE REACTIONS

The work described above is restricted to processes at the limiting current where the concentration of the reactant at the surface has a constant value of zero. Most industrial processes are operated below the limiting current, and the kinetics of the surface reaction then influences the distribution of current. In this chapter on convective-transport problems, the ohmic potential drop is not considered. Thus, we must assume here that the ohmic potential drop is either negligible or constant for all parts of the electrode in question. The sum of the surface overpotential and the concentration overpotential is then constant, and the current distribution is determined by a balance of these overpotentials. The concentration and the current density at the surface vary with position on the electrode and must adjust themselves so that the total overpotential is constant. The more general problem involving the ohmic potential drop is discussed in Chapter 21.

Under these conditions, the reaction rate at the electrode can be expressed in terms of the concentration at the surface, and the problem is similar to nonelectrolytic catalytic problems.[61-64] The convective-transport problem can then be reduced to an integral equation relating the reaction rate to an integral over the surface concentration at points upstream in the diffusion layer. Other, approximate methods have also been developed for calculating the surface concentration and reaction rate as a function of position on the electrode. These methods, including the integral-equation method, should also provide a useful starting point for attacking the more general problem involving the ohmic potential drop.

On the basis of the Lighthill transformation (see Sections 17.5 and 17.6), one can express[19] the flux to the surface in terms of the (unknown) surface concentration

$$
\frac{\partial c_{i}}{\partial y} |_{y=0} = - \frac{\sqrt{\mathcal{R}\beta}}{\Gamma(4/3)} \int_{0}^{x} \frac{dc_{0}}{dx} |_{x=x_{0}} \frac{dx_{0}}{(9D_{i}\int_{x_{0}}^{x} \mathcal{R}\sqrt{\mathcal{R}\beta}dx)^{1/3}} \tag{17.95}
$$

$$
c_{0}(x) - c_{\infty} = - \frac{(D_{i}/3)^{1/3}}{\Gamma(2/3)} \int_{0}^{x} \frac{\partial c_{i}}{\partial y} |_{xy}==_{x0_{0}} \frac{\mathcal{R}(x_{0})dx_{0}}{(\int_{x_{0}}^{x} \mathcal{R}\sqrt{\mathcal{R}\beta}dx)^{2/3}} . \tag{17.96}
$$

In these equations, one can set $\mathcal{R} = 1$ for a two-dimensional surface. These integrals contain the important part of the appropriate solutions of the diffusion-layer equations 17.64 and 17.70 since they relate the reaction rate and the surface concentration. The solution of the integral equation resulting from the introduction of the rate expression can then be carried out without further reference to the original partial differential equation.

## 17.13 BINARY AND CONCENTRATED SOLUTIONS

It was shown in Section 11.4 that the concentration of a binary electrolyte also obeys the equation of convective diffusion, even during the passage of current. The diffusion coefficient $D$ of the electrolyte then is to be used (see equations 11.21 and 11.22). This means that many of the results of this chapter should be applicable to binary electrolytes. Two differences must be kept in mind. The first is that $D$ appears in the equation of convective diffusion, as noted above. The second is that migration makes a substantial contribution to the current density even at the limiting current. For deposition of the cation, this fact is reflected in the relationship 11.27 between the current density and the concentration derivative at the electrode (see also Problems 11.2 and 11.3).

Furthermore, the ohmic potential drop is much more important in a binary solution than in a solution with supporting electrolyte. This means that decomposition of the solvent may begin at one point on the electrode before a limiting current has been reached over all the remainder of the electrode. The limiting-current plateau on a current-potential plot is then difficult or impossible to discern.

Levich[9] originally treated the rotating disk for cation deposition from a binary electrolyte, his equation being

$$
i_{n} = -0.62 \frac{z_{+}\nu_{+}Fc_{\infty}}{1 - t_{+}} \frac{D^{2/3}\Omega^{1/2}}{\nu^{1/6}} . \tag{17.97}
$$

The Ilkovicˇ equation for a growing mercury drop has been extended to a binary electrolyte by Lingane and Kolthoff,[65] with the result

$$
i_{n} = - \frac{z_{+}\nu_{+}Fc_{\infty}}{1 - t_{+}} ( \frac{7D}{3\pi t} )^{1/2}, \tag{17.98}
$$

again for deposition of the $cation.^{*}$ For deposition of the cation from a binary electrolyte to a vertical electrode in free convection, the average limiting current density would be given by

$$
i_{avg} = -C \frac{z_{+}\nu_{+}FDc_{\infty}}{1 - t_{+}} [ \frac{g(\rho_{\infty} - \rho_{0})}{\rho_{\infty}D\nu L} ]^{1/4}, \tag{17.99}
$$

where C is to be taken from Table 17.2 with Sc $= v/D$. In all these equations, $c_{\infty}$ refers to the bulk concentration of the electrolyte, $v_{+}c_{\infty}$ being the bulk concentration of the reacting cation.

Transport theory valid for dilute solutions has been applied fruitfully to electrochemical systems. It should be pointed out, however, that equations valid for concentrated solutions and multicomponent transport are available and have been developed in Chapter 12. Transport theory for solutions of a single salt is moderately simple and has been applied to electrodeposition on a rotating-disk electrode[66,67] and deposition from a stagnant solution.[68] Furthermore, transport properties for such solutions are frequently available in the literature (see Chapter 14).

Multicomponent transport theory could be applied to certain simple geometries that would involve numerical solution of ordinary differential equations for the concentration profiles. However, in most cases, data for all the necessary transport properties are incomplete,[69] and a rigorous treatment is precluded.

The properties of the solution ($\rho, v, D_{i}$, etc.) have been treated largely as constant in this chapter. This is not completely valid since they depend on the composition. However, there is something to be said for such constant-property solutions. As soon as one accounts for variations of properties, one is faced with numerical solutions for each particular case; this means each particular concentration difference and temperature for each electrolytic system. One could produce an encyclopedia of results that would be of little general interest. The constant-property solutions, on the other hand, are much simpler, have approximately the correct behavior, and show more clearly the consequences of the physical phenomena. They illustrate the analogy between heat and mass transfer and allow the results to be used in both fields. On the whole, the constant-property solutions are superior from a pedagogic point of view. Empirical or theoretical corrections to constant-property solutions will have to be fairly simple in order to have any permanent value. (Of course, the determination and explanation of how the properties vary with composition are important matters of great interest.)

One then uses the constant-property solutions with the best average properties available. Fortunately, there is reason to believe that integral diffusion coefficients measured, say, with a rotating-disk electrode at the limiting current, would also be applicable to other geometries even though there is migration in the diffusion layer[70] and the transport properties vary with composition in the diffusion layer.[34] Similarly, integral diffusion coefficients for polarography with growing mercury drops should be the same as those measured with an electrode at the limiting current at the end of a stagnant capillary. This possibility is discussed in Section 14.4.

## PROBLEMS

17.1 The equation of convective diffusion for mass transfer in laminar flow in an annulus is given by equation 17.20. Neglect the axial diffusion term in the following analysis. The velocity profile is given by $v_{z} = Cr^{2} + B ln r +$ A.

The constants A and $B$ can be selected so that the velocity vanishes at $r = \kappa R$ and $r = R$:

$1 - \kappa^{2} 1 - \kappa^{2}$ $B = -CR^{2}$ ( ) , A $= CR^{2} (-1 + ln R)$ .

$ln(1/\kappa) ln(1/\kappa)$ The average velocity in the annulus is then given by $CR^{2} 1 - \kappa^{2}$ $\langle v\rangle =$ ( $- 1 - \kappa^{2}$) .

2 $ln(1/\kappa)$

(a) Show that the velocity profile near the outer wall $r = R$ can be expressed as $y y^{2}$ $v = \beta y [1 - \gamma +$ O ( )] $^{z}^{0}^{0} R R^{2}$ where $y = R - r$ is the distance from the wall, and $4\langle v\rangle 1 - \kappa 1 - \kappa^{2} - 2 ln(1/\kappa)$ $\beta_{0} = \phi_{0}, \phi_{0} =$ , $(1 - \kappa)R$ 2 $1 - \kappa^{2} - (1 + \kappa^{2}) ln(1/\kappa)$ $1 - \kappa^{2} + 2 ln(1/\kappa)$ $2\gamma_{0} = -$ .

$1 - \kappa^{2} - 2 ln(1/\kappa)$

(b) Show that the velocity profile near the inner wall $r = \kappa R$ can be expressed as $y y^{2}$ $v = \beta y [1 - \gamma +$ O ( )] $^{z}^{i}^{i} R R^{2}$ where $y = r - \kappa R$ is the distance from the wall, and $4\langle v\rangle \kappa - 1 1 - \kappa^{2} - 2\kappa^{2} ln(1/\kappa)$ $\beta_{i} = \phi_{i}, \phi_{i} =$ , $(1 - \kappa)R 2\kappa 1 - \kappa^{2} - (1 + \kappa^{2}) ln(1/\kappa)$ $1 - \kappa^{2} + 2\kappa^{2} ln(1/\kappa)$ $2\kappa\gamma_{i} =$ .

$1 - \kappa^{2} - 2\kappa^{2} ln(1/\kappa)$

(c) By the substitution $\beta_{i} 9zD_{i} c_{i} - c_{0}$ $\eta = y($ ) , $Z =$ ( ) , $\Theta =$ , $9D_{i}z \beta_{i}R^{3} c_{b} - c_{0}$ transform the equation of convective diffusion for the diffusion layer near the inner electrode to $\partial\Theta \partial\Theta \partial^{2}\Theta Z \partial\Theta$ $3\eta[1 - \gamma \eta Z + O(\eta^{2}Z^{2})] (Z - \eta$ ) $= +$ .

$^{i} \partial Z \partial\eta \partial\eta^{2} \kappa + \eta Z \partial\eta$ The boundary conditions for this equation are $\Theta = 0$ at $\eta = 0, \Theta = 1$ at $\eta = \infty$

(d) Assume a solution of the form $\Theta = \Theta_{0}(\eta) + Z\Theta_{1}(\eta) + O(Z^{2})$.

By substituting this form into the equation of part (c), expanding for small values of $Z$, and setting the coefficient of each power of $Z$ equal to zero, show that $\Theta_{0}$ and $\Theta_{1}$ satisfy the equations $\Theta_{0}^{''} + 3\eta^{2}\Theta_{0}' = 0$.

$\Theta^{''} + 3\eta^{2}\Theta' - 3\eta\Theta = (3\gamma \eta^{3} -$ ) $\Theta'$ .

$^{1}^{1}^{1}^{i} \kappa^{0}$

(e) Show that the appropriate solutions of the equations of part (d) are $1^{\eta}$ $\Theta_{0} = \int e^{-x^{3}} dx$, $\Gamma(4/3)_{0}$ $\gamma_{i}/5 2\gamma_{i} - 5/\kappa^{\infty}$ $\Theta_{1} = \eta^{2}e^{-\eta^{3}} - \eta \int e^{-x^{3}} dx$, $\Gamma(4/3) 10\Gamma(4/3)_{\eta}$ so that 1 $2\gamma_{i} - 5/\kappa$ $\Theta' (0) =$ and $\Theta' (0) = -$ .

$^{0} \Gamma(4/3)^{1}$ 10

(f) Show that the average Nusselt number for the inner electrode is $\phi_{i}ReScd_{e}^{1/3} 2\gamma_{i} - 5/\kappa L^{1/3}$ Nu $= 1.6151($ ) $- (1 - \kappa) -$ O( ) .

$^{avg} L$ 5 $d_{e}ReSc$

(g) In a similar manner, show that the average Nusselt number for the outer electrode is $\phi_{0}ReScd_{e} 2\gamma_{0} + 5 L^{1/3}$ Nu $= 1.6151($ ) $- (1 - \kappa) +$ O( ) .

$^{avg} L$ 5 $d_{e}ReSc$

(h) Show that as $\kappa$ approaches 1, both $\gamma_{i}$, and $\gamma_{0}$ approach 1/(1 $- \kappa$) and the average Nusselt number for flow between two plane electrodes can be expressed as $ReScd_{e}^{1/3} L^{1/3}$ Nu $= 1.8488($ ) $- 0.4 +$ O( ) .

$^{avg} L d_{e}ReSc$ Estimate the error in equation 17.58 when $L = 0.005ReScd_{e}$.

(i) Show that $\gamma_{0} approaches_{2}^{1}$ as $\kappa$ approaches zero and that the average Nusselt number for a circular pipe can be expressed as $ReScd_{e}^{1/3} L^{1/3}$ Nu $= 1.6151($ ) $- 1.2 +$ O( ) .

$^{avg} L d_{e}ReSc$ (Compare equation 17.45.)

(j) Show that as $\kappa$ approaches zero, $\gamma_{i}$ approaches $1/2\kappa$ and $\phi_{i}$ approaches $1/2\kappa ln(1/\kappa)$.

Discuss how the error in equation 17.55 behaves for small values of $\kappa$.

17.2 Derive equation 17.15 by means of the velocity profile for distances close to the disk. Note that $\Gamma(4/3) = 0.89298$ and $\Gamma(5/3) = 0.90275$.

17.3 Show that the concentration profile in the diffusion layer near a rotating disk is given, at high Schmidt numbers, by Figure 17.1 when the dimensionless variable $\xi$ is given by $a\nu^{1/3}√ \Omega aSc^{1/3}$ $\xi = z($ ) $= \zeta($ ) .

$3D_{i} \nu$ 3 Figure 17.1 is a plot of equation 17.66.

17.4 It is shown in Section 11.4 that a binary electrolyte also obeys the equation of convective diffusion with the diffusion coefficient $D$ of the electrolyte. Show that Figure 17.3 applies to metal ion deposition on a rotating disk from such a solution (see equation 11.27), if the ordinate is taken to represent $-i_{n}t_{-}$ $z_{+}\nu_{+}F(c_{\infty} - c_{0})√\nu\Omega$ and the abscissa is taken to represent $v/D$. The concentration $c$ of the electrolyte is taken to be $c_{0}$ at the electrode surface and $c_{\infty}$, in the bulk solution.

17.5 Use the development in Section 17.6 to show that the limiting current density to a ring electrode, of inner radius $r_{1}$, embedded in a rotating, insulating disk is given by $nFc_{\infty} D_{i}^{2/3} r$ $i_{n} = 0.62045 √\Omega\nu($ ) .

$s_{i} \nu (r^{3} - r_{1}^{3})^{1/3}$

17.6 (a) Show that the average current density to a two-dimensional electrode of length $L$ and obeying equation 17.67 is $nFc_{\infty}^{L}$ $i_{avg} = [9D_{i} \int √\beta dx]$ .

$6Ls_{i}\Gamma(4/3)_{0}$ Use this equation and $\beta = 6\langle v\rangle /h$ to obtain equation 17.58.

(b) Show that the total current to an axisymmetric electrode obeying equation 17.72 is $nFc_{\infty} \pi^{L}$ $I = [9D_{i} \int \mathcal{R}√\mathcal{R}\beta dx]$ .

$s_{i}\Gamma(4/3) 3_{0}$

(c) Show that the total current to an axisymmetric electrode obeying equation 17.92 is $nFD_{i}c_{\infty} g(\rho_{\infty} - \rho_{0})^{L}$ $I = 1.341$ [ ] $\pi[\int (\mathcal{R}^{4}$ sin $\epsilon)^{1/3}dx]$ .

$s_{i} \rho_{\infty}D_{i}v_{0}$

17.7 One can derive limiting-current expressions for the binary electrolyte by writing $(1/c_{\infty})\partial c_{i}/\partial y$ at $y = 0$ from the results given for solutions with supporting electrolyte. With $D_{i}$ replaced by $D$, the same expression must apply to $(1/c_{\infty})\partial c/\partial y$ at $y = 0$ for the binary electrolyte. Use this procedure to show that equation 17.99 is the correct expression for free convection from a binary electrolyte to a vertical electrode and to show that the limiting current density for cation deposition from a binary electrolyte in the rotating-cylinder system is $z_{+}\nu_{+}FDc_{\infty}$ $0.0791\,\text{\Omega}$ $d_{R}^{3}$ ( $\nu )^{0.356}$ $i = -$ ( ) .

$^{n} 1 - t_{+} d_{R} 2\nu d_{L} D$

17.8 Equation 17.95 involves a Stieltjes integral and should perhaps be written as $\partial c_{i}$ || $√\mathcal{R}\beta^{x_{0}=x} dc_{0}$ ||| $= - \int$ .

$\partial y$ || $\Gamma(4/3) (_{x} )^{1/3}$ $^{y=0}^{x_{0}=0} 9D_{i} \int_{x_{0}} \mathcal{R}√\mathcal{R}\beta dx$ Derive the Levich formula for the rotating disk by pretending that $c_{0}$ changes discontinuously from $c_{\infty}$, to 0 at $r = 0$. (For the rotating disk, $\mathcal{R} = r$ and $\beta = a\Omega r√\Omega/\nu.$) Derive the result of Problem 17.5 by assuming that $c_{0}$ changes discontinuously from $c_{\infty}$ to 0 at $r = r_{1}$ and that $dc_{0}/dx = 0$ elsewhere.

$17.9\,\text{A}$ flat-blade impeller is used to stir the solution above a stationary plane and thereby creates a cyclone flow. This flow is rotating at a distance above the plane and therefore has a radial (centrifugal) pressure gradient, the pressure being lower in the center. Adjacent to the stationary plane, the fluid cannot rotate as fast. Consequently, the pressure gradient causes the fluid to flow inward near the plane. An axial flow, away from the stationary plane, is also generated by the radial flow. The velocity derivatives at the surface of the plane can be expressed as $\partial v$ || $\partial v$ || $^{r}$ ||| $= -Ar,^{\theta}$ ||| $=$ Br, $\partial z ||_{z=0} \partial z ||_{z=0}$ where A is a positive constant, related to the kinematic viscosity and the rotation speed of the fluid above the plane. A disk electrode of radius $r_{0}$ is embedded in the plane and is centered with the centrifugal flow described above. The remainder of the stationary plane is insulating.

We wish to investigate the limiting-current distribution for a species that reacts at the disk electrode.

(a) Write down the governing differential equation that we should wish to solve for the diffusion layer on the disk electrode in an electrolytic solution. Be sure to specify the coordinate system you are using, and make relevant substitutions for the velocity profiles.

(b) What boundary conditions should be applied to the differential equation of part (a)?

(c) Obtain a quantitative expression for the distribution of limiting current density on the disk electrode.

(d) Describe qualitatively the distribution of limiting current density on the disk electrode. Is it uniform or nonuniform?

17.10 In connection with Figure 17.3, it is stated that the diffusion coefficient can be obtained graphically from the limiting current density on a rotating-disk electrode without a trial-and-error calculation. Following Bruckenstein,[71] show how the diffusion coefficient can be obtained analytically from the limiting current density when equation 17.15 (valid for high Schmidt numbers) is applicable.

17.11 Small amounts of mercuric ions are to be removed from a sodium chloride solution by plating at the limiting current on the inside of tubes $0.05\,\text{cm}$ in diameter. The mercury concentration is to be reduced from 5 to 0.002 ppm. The average velocity in each tube is $0.15\,\text{cm/s}$, and the counterelectrode is located upstream of the tubular electrode. The molar mass of mercury is $200.59\,\text{g/mol}$.

(a) Should fully developed, laminar flow within the tubes be expected in this particular situation?

(b) How long should the tubes be in order to meet the design specifications? The diffusion coefficient of mercuric ions can be taken to be $8.5 \times 10^{-6} cm^{2}/s$.

(c) How much current flows to each tube, assuming no side reactions, and what is the current density per unit of cross-sectional area of the tube? In principle, does one need to know the answer to part (b) in order to answer part (c)?

(d) Discuss the likelihood of side reactions in this electrode.

17.12 In a pulsed plating apparatus, the diffusion layer can be approximated as a stagnant region of thickness $\delta$. The reactant moves in this region by diffusion alone (migration is negligible).

Successive durations of time $\tau_{1} = 1$ second with no current flow are interspersed with durations of time $\tau_{2} = 0.1$ second, where plating is carried out at a limiting-current condition. Sketch the current density that you would expect as a function of time, and indicate also on the sketch the magnitude of the steady limiting current density that would result if the electrode were maintained at a limiting current all the time. Suggest a formula for this steady limiting current density. Under conditions of pulsed plating, compare the magnitude of the limiting current density averaged over all time with the steady limiting current density. Also compare the limiting current density averaged over the time of $\tau_{2}$ of the pulse to the steady limiting current density. (Qualitative comparisons only.)

17.13 An aqueous solution contains $0.02\,\text{M}$ potassium ferricyanide and $0.05\,\text{M}$ potassium ferrocyanide, $K_{4}Fe(CN)_{6}$, and the supporting electrolyte is $1\,\text{M}$ sodium hydroxide.

(a) Estimate the limiting current density for cathodic reduction of the ferricyanide ion on a disk electrode rotating in this solution at $600\,\text{rpm}$ ($10\,\text{Hz}$).

(b) Estimate the value of the concentration of ferrocyanide ion at the electrode surface under the limiting-current conditions of part (a).

For this problem, assume that dilute-solution theory applies, that the temperature is $25^\circ\text{C}$, and that the kinematic viscosity of the solution is $0.01\,\text{cm}^{2}$/s.

17.14 Describe the principles and methods by which you would estimate the rate of corrosion of a copper disk rotating in sea water that is saturated with oxygen.

## NOTATION

- a 0.51023

- $c_{i}$ concentration of species $i, mol/cm^{3}$

- $d_{e}$ equivalent diameter of annulus, $\text{cm}$

- $D$ diffusion coefficient of electrolyte, $cm^{2}/s$

- $D_{i}$ diffusion coefficient of species $i, cm^{2}/s$

- $F$ Faraday’s constant, 96,$487\,\text{C}$/mol

- $g$ acceleration of gravity, $cm/s^{2}$

- Gr Grashof number

- $h$ distance between walls of a flow channel, $\text{cm}$

- $H$ dimensionless normal velocity for rotating disk

- $i_{n}$ normal component of current density at an electrode, $A/cm^{2}$

- J amount of material transferred to the wall, $\text{mol/s}$

- $L$ length of electrode, $\text{cm}$

- $m$ volumetric flow rate of mercury, $cm^{3}/s$

- $M_{k}$ coefficient in Graetz series

- $n$ number of electrons transferred in electrode reaction

- $N_{i}$ flux density of species $i, mol/cm^{2}\cdot s$

- Nu Nusselt number

- O of order

- Pe Péclet number

- $r$ radial position coordinate, $\text{cm}$

- $r_{0}$ radius of growing mercury drop, $\text{cm}$

- $R$ radius of outer cylindrical electrode, $\text{cm}$

- $R_{k}$ Graetz function

- Re Reynolds number

- $\mathcal{R}$ defines position of surface for an axisymmetric body, $\text{cm}$

- $s_{i}$ stoichiometric coefficient of species $i$ in electrode reaction

- Sc Schmidt number

- $t$ time, $s$

- $t_{+}$ cation transference number

- $T$ life time of drop, $s$

- $v$ fluid velocity, $\text{cm/s}$

- $\langle v\rangle$ average velocity, $\text{cm/s}$

- $x$ distance measured along an electrode surface, $\text{cm}$

- $y$ normal distance from surface, $\text{cm}$

- $z$ axial distance in cylindrical coordinates, $\text{cm}$

- $z_{i}$ charge number of species $i$

- $\beta$ velocity derivative at the solid electrode, $s^{-1}$

- $\gamma$ constant in rate of growth of mercury drops, $cm/s^{1/3}$

- $\Gamma(4/3)$ 0.89298, the gamma function of $4/3$

- $\epsilon$ angle between the normal to a surface and vertical, $\text{rad}$

- $\zeta$ dimensionless axial distance for rotating disk or Graetz problem (see equation 15.25 or

- 17.23)

- $\eta$ similarity variable for Lévêque solution

- $\Theta$ dimensionless concentration

- $\kappa$ ratio of radii of inner to outer cylinder

- $\lambda_{k}$ eigenvalues for Graetz problem

- $v$ kinematic viscosity, $cm^{2}/s$

- $v_{+}$ number of cations produced by dissociation of one molecule of electrolyte

- $\xi$ dimensionless radial distance

- $\xi$ dimensionless similarity variable (see equations 17.65 and 17.71)

- $\rho$ density, $g/cm^{3}$

- $\phi$ dimensionless velocity derivative at the surface

- $\Omega$ rotation speed, $\text{rad/s}$

- Subscripts

- avg average

- $b$ inlet

- 0 at the electrode surface

- $\infty$ in the bulk solution

## REFERENCES

1. $R$. Byron Bird, Warren $E$ Stewart, and Edwin $N$. Lightfoot, Transport Phenomena, 2nd edition (New York:

John Wiley, 2002).

2. W. $M$. Kays, Convective Heat and Mass Transfer (New York: McGraw-Hill, 1966).

3. Veniamin $G$. Levich, Physicochemical Hydrodynamics (Englewood Cliffs, NJ: Prentice-Hall, 1962).

4. Hermann Schlichting, Boundary-Layer Theory (New York: McGraw-Hill, 1979).

5. C. W. Tobias, $M$. Eisenberg, and C. $R$. Wilke, “Diffusion and Convection in Electrolysis: a Theoretical Review,” Journal of the Electrochemical Society, 99 (1952), 359C-365C.

6. Wolf Vielstich, “Der Zusammenhang zwischen Nernstscher Diffusionsschicht und Prandtischer Strömungsgrenzschicht,” Zeitschrift für Elektrochemie, 57 (1953), 646-655.

7. $N$. Ibl, “Probleme des Stofftransportes in der angewandten Elektrochemie,” Chemieingenieur-Technik, 35 (1963), 353-361.

8. A. C. Riddiford, “The Rotating Disk System,” Advances in Electrochemistry and Electrochemical Engineering, 4 (1966), 47-116.

9. $B$. Levich “The Theory of Concentration Polarization,” Acta Physicochimica URSS, 17 (1942), 257-307.

10. Carl Wagner, “Heat Transfer from a Rotating Disk to Ambient Air,” Journal of Applied Physics, 19 (1948), 837-839.

11. $E. M$. Sparrow and J. $L$. Gregg, “Heat Transfer from a Rotating Disk to Fluids of Any Prandtl Number,” Journal of Heat Transfer, 81C (1959), 249-251.

12. John Newman, “Schmidt Number Correction for the Rotating Disk,” Journal of Physical Chemistry, 70 (1966), 1327-1328.

13. J. Newman, “Transport Processes in Electrolytic Solutions,” in C. W. Tobias, ed., Advances in Electrochemistry and Electrochemical Engineering, Vol. 5 (Wiley, 1967).

14. $D$. P. Gregory and A. C. Riddiford, “Transport to the Surface of a Rotating Disc,” Journal of the Chemical Society (1956), 3756-3764.

15. William $H$. Smyrl and John Newman, “Limiting Current on a Rotating Disk with Radial Diffusion,” Journal of the Electrochemical Society, 118 (1971), 1079-1081.

16. A. $N$. Frumkin and $L. I$. Nekrasov, “O kol’tsevom Diskovom Elektrode,” Doklady Akademii Nauk SSSR, 126 (1959), 115-118.

17. Yu. $B$. Ivanov and $V. G$. Levich, “Izuchenie nestoˇıkikh promezhutochnykh produktov elektrodnykh reaktsiˇı $s$ pomoshch’yu vrashchayushchegosya diskovogo elektroda,” Doklady Akademii Nauk SSSR, 726 (1959), 1029-1032.

18. W. J. Albery and $S$. Bruckenstein, “Ring-Disc Electrodes. Part 2. Theoretical and Experimental Collection Efficiences,” Transactions of the Faraday Society, 62 (1966), 1920-1931.

19. William $H$. Smyrl and John Newman. “Ring-Disk and Sectioned Disk Electrodes,” Journal of the Electrochemical Society, 119 (1972), 212-219.

20. $L$. Graetz, “Ueber die Wärmeleitungsfahigkeit von Flüssigkeiten,” Annalen der Physik und Chemie, 18 (1883), 79-94, 25 (1885), 337-357.

21. Wilhelm Nusselt, “Die Abhängigkeit der Wärmeübergangszahl von der Rohrlänge,” Zeitschrift des Vereines deutscher Ingenieure, 54 (1910), 1154-1158.

22. George Martin Brown, “Heat or Mass Transfer in a Fluid in Laminar Flow in a Circular or Flat Conduit,” AIChE Journal, 6 (1960), 179-183.

23. $M$. A. Lévêque, “Les Lois de la Transmission de Chaleur par Convection,” Annales des Mines, Memoires, ser. 12, 13 (1928), 201-299, 305-362, 381-415.

24. John Newman, “Extension of the Lévêque Solution,” Journal of Heat Transfer, 91C (1969), 177-178.

25. John Newman, “The Fundamental Principles of Current Distribution and Mass Transport in Electrochemical Cells,” in Allen J. Bard, ed., Electroanalytical Chemistry, Vol. 6 (New York: Marcel Dekker, 1973), pp. 187-352.

26. C. $S$. Lin, $E. B$. Denton, $H. S$. Gaskill, and $G. L$. Putnam, “Diffusion-Controlled Electrode Reactions,” Industrial and Engineering Chemistry, 43 (1951), 2136-2143.

27. W. $L$. Friend and A. $B$. Metzner, “Turbulent Heat Transfer Inside Tubes and the Analogy Among Heat, Mass, and Momentum Transfer,” AIChE Journal, 4 (1958), 393-402.

28. $T. K$. Ross and A. A. Wragg, “Electrochemical Mass Transfer Studies in Annuli,” Electrochimica Acta, 70 (1965), 1093-1106.

29. P. Van Shaw, $L$. Philip Reiss, and Thomas J. Hanratty, “Rates of Turbulent Transfer to a Pipe Wall in the Mass Transfer Entry Region,” AIChE Journal, 9 (1963), 362-364.

30. Ch. W. Tobias and $R. G$. Hickman, “Ionic Mass Transport by Combined Free and Forced Convection,” Zeitschrift für physikalische Chemie (Leipzig), 229 (1965), 145-166.

31. $T. H$. Chilton and A. P. Colburn, “Mass Transfer (Absorption) Coefficients. Prediction from Data on Heat Transfer and Fluid Friction,” Industrial and Engineering Chemistry, 26 (1934), 1183-1187.

32. Davis W. Hubbard and $E. N$. Lightfoot, “Correlation of Heat and Mass Transfer Data for High Schmidt and Reynolds Numbers,” Industrial and Engineering Chemistry Fundamentals, 5 (1966), 370-379.

33. $M$. J. Lighthill, “Contributions to the Theory of Heat Transfer through a Laminar Boundary Layer,” Proceedings of the Royal Society, A202 (1950), 359-377.

34. Andreas Acrivos, “Solution of the Laminar Boundary Layer Energy Equation at High Prandtl Numbers,” Physics of Fluids, 3 (1960), 657-658.

35. Milton Abramowitz and Irene A. Stegun, eds., Handbook of Mathematical Functions, (Washington, D.C.:

National Bureau of Standards, 1964), $p$. 320.

36. Schlichting, op. cit., $p$. 235.

37. Ibid., $p$. 139.

38. J. C. Bazán and A. J. Arvía, “Ionic Mass Transfer in the Electrolysis of Flowing Solutions: the Electrodeposition of Copper under Mass-Transfer Control on Tubular Electrodes,” Electrochimica Acta, 9 (1964), 17-30.

39. J. C. Bazán and A. J. Arvía, “Ionic Mass Transfer in Flowing Solutions: Electrochemical Reactions under Ionic Mass-Transfer Rate Control on Cylindrical Electrodes,” Electrochimica Acta, 9 (1964), 667-684.

40. $G$. Wranglén and O. Nilsson, “Mass Transfer under Forced Laminar and Turbulent Convection at Horizontal Plane Plate Electrodes,” Electrochimica Acta, 7 (1962), 121-137.

41. $H$. Schlichting, Boundary-Layer Theory, 1968, $p$. 501.

42. $M$. Eisenberg, C. W. Tobias, and C. $R$. Wilke, “Ionic Mass Transfer and Concentration Polarization at Rotating Electrodes,” Journal of the Electrochemical Society, 101 (1954), 306-319.

43. A. J. Arvia and J. $S$. W. Carrozza, “Mass Transfer in the Electrolysis of $CuSO_{4}-H_{2}SO_{4}$ in Aqueous Solutions under Limiting Current and Forced Convection Employing a Cylindrical Cell with Rotating Electrodes,” Electrochimica Acta, 7 (1962), 65-78.

44. Donald Coles, “Transition in Circular Couette Flow,” Journal of Fluid Mechanics, 21 (1965), 385-425.

45. $E$. Mattsson and J. O’M Bockris, “Galvanostatic Studies of the Kinetics of Deposition and Dissolution in the Copper $+$ Copper Sulphate System,” Transactions of the Faraday Society, 55 (1959), 1586-1601.

46. $D$. Ilkovicˇ, “Polarographie Studies with the Dropping Mercury Kathode. Part XLIV. The Dependence of Limiting Currents on the Diffusion Constant, on the Rate of Dropping and on the Size of Drops,” Collection of Czechoslovak Chemical Communications, 6 (1934), 498-513.

47. $D$. Ilkovicˇ, “Sur la valeur des courants de diffusion observés dans l’électrolyse à l’aide de l’électrode a gouttes des mercure: Étude polarographique,” Journal de Chimie Physique, 55 (1938), 129-135.

48. $D$. Mac Gillavry and $E. K$. Rideal, “On the Theory of Limiting Currents. $I$. Polarographie Limiting Currents,” Recueil des Travaux Chimiques des Pays-Bas, 56 (1937), 1013-1021.

49. Jaroslav Koutecký, “Correction for Spherical Diffusion to the Ilkovicˇ Equation,” Czechoslovak Journal of Physics, 2 (1953), 50-55.

50. John Newman, “The Koutecký Correction to the Ilkovicˇ Equation,” Journal of Electroanalytical Chemistry and Interfacial Electrochemistry, 15 (1967), 309-312.

51. $N$. Ibl, “The Use of Dimensionless Groups in Electrochemistry,” Electrochimica Acta, 1 (1959), 117-129.

52. C. $R$. Wilke, $M$. Eisenberg, and C. W. Tobias, “Correlation of Limiting Currents under Free Convection Conditions ,” Journal of the Electrochemical Society, 100 (1953), 513-523.

53. $M. G$. Fouad and $N$. Ibl, “Natural Convection Mass Transfer at Vertical Electrodes under Turbulent Flow Conditions,” Electrochimica Acta, 3 (1960), 233-243.

54. $G$. Schütz, “Natural Convection Mass-transfer Measurements on Spheres and Horizontal Cylinders by an Electrochemical Method,” International Journal of Heat and Mass Transfer, 6 (1963), 873-879.

55. Simon Ostrach, “An Analysis of Laminar Free-Convection Flow and Heat Transfer about a Flat Plate Parallel to the Direction of the Generating Body Force,” , Report 1111. Thirty-Ninth Annual Report of the National Advisory Commitee for Aeronautics, 1953, including Technical Reports Nos. 1111 to 1157 (Washington, DC: US Government Printing Office, 1955).

56. $E. M$. Sparrow and J. $L$. Gregg, “Details of Exact Low Prandlt Number Boundary Layer Solutions for Forced and for Free Convection,” NASA Memo 2-27-59E (1959).

57. $E$. J. LeFevre, “Laminar Free Convection from a Vertical Plane Surface,” Actes, IX Congrès International de Mécanique Appliquée (Brussels), 4 (1957), 168-174.

58. Andreas Acrivos, “A Theoretical Analysis of Laminar Natural Convection Heat Transfer to Non-Newtonian Fluids,” A.l.Ch.E. Journal, 6 (1960), 584-590.

59. $E$. J. Fenech and C. W. Tobias, “Mass Transfer by Free Convection at Horizontal Electrodes,” Electrochimica Acta, 2 (1960), 311-325.

60. Andreas Acrivos, “On the combined effect of forced and free convection heat transfer in laminar boundary layer flows,” Chemical Engineering Science, 21 (1966), 343-352.

61. $D$. A. Frank-Kamenetskiˇı, Diffusion and Heat Exchange in Chemical Kinetics, translated by $N$. Thon (Princeton, NJ: Princeton University Press, 1955).

62. Andreas Acrivos and Paul $L$. Chambré, “Laminar Boundary Layer Flows with Surface Reactions,” Industrial and Engineering Chemistry, 49 (1957), 1025-1029.

63. Daniel $E$. Rosner, “Reaction Rates on Partially Blocked Rotating Disks-Effect of Chemical Kinetic Limitations,” Journal of the Electrochemical Society, 113 (1966), 624-625.

64. Daniel $E$. Rosner, “Effects of convective diffusion on the apparent kinetics of zeroth order surface-catalysed chemical reactions,” Chemical Engineering Science, 21 (1966), 223-239.

65. James J. Lingane and $I. M$. Kolthoff, “Fundamental Studies with the Dropping Mercury Electrode. II. The Migration Current,” Journal of the American Chemical Society, 61 (1939), 1045-1051.

66. J. Newman and $L$. Hsueh, “The Effect of Variable Transport Properties on Mass Transfer to a Rotating Disk,” Electrochimica Acta, 12 (1967), 417-427.

67. $L$. Hsueh and J. Newman, “Mass Transfer and Polarization at a Rotating Disk Electrode,” Electrochimica Acta, 12 (1967), 429-438.

68. $L$. Hsueh and J. Newman, “Concentration Profile at the Limiting Current in a Stagnant Diffusion Cell,” Electrochimica Acta, 16 (1971), 479-485.

69. Donald $G$. Miller, “Application of Irreversible Thermodynamics to Electrolyte Solutions. II. Ionic Coefficients $l_{ij}$ for Isothermal Vector Transport Processes in Ternary Systems,” Journal of Physical Chemistry, 71 (1967), 616-632.

70. John Newman, “The Effect of Migration in Laminar Diffusion Layers,” International Journal of Heat and Mass Transfer, 10 (1967), 983-997.

71. $S$. Bruckenstein, “Calculation of Diffusion Coefficients from Rotating Disk Electrode Data,” Journal of the Electrochemical Society, 122 (1975), 1215.
