# Chapter 9: Electrokinetic Phenomena

ELECTROKINETIC PHENOMENA This chapter deals with the effects observed when the diffuse double layer and an external electric field interact in relation to a hydrodynamic flow. A tangential electric field can produce a small change in velocity over the very small thickness of the double layer, and a shear stress or velocity gradient at the surface can produce electrical effects.

This subject is important in the study of colloids. It also yields some information on the structure of the electrical double layer at a solid-solution interface, which cannot be studied with the aid of the interfacial tension. The treatment here is incomplete, particularly with regard to experimental results for specific interfaces, and the reader is referred to the literature.[1-3]

## 9.1 DISCONTINUOUS VELOCITY AT AN INTERFACE

Suppose that we have a planar, solid dielectric in contact with an electrolytic solution and that there is a tangential electric field (see Figure 9.1). A double layer can exist at the surface due to the specific adsorption of ions, and this means that there will be a counterbalancing charge in a diffuse layer. The structure of this diffuse layer is discussed in Section 7.4. The tangential electric field exerts a force on the charge in the diffuse layer. This layer, being part of the solution, is mobile and can be expected to move relative to the solid as a result of the electric field.

The tangential electric field is taken to be uniform throughout the dielectric and the solution. The structure of the double layer will then not be disturbed from that treated in Section 7.4. The resulting motion of the solution will be described by the Navier-Stokes equation 15.10 with the electrical force included (see equation 15.5). This equation is simplified by the fact that the velocity is only in the $x$ direction and depends only on the distance $y$ from the dielectric. In the steady state and with no significant gradient of the dynamic pressure, we have (see equation B.9 in Appendix $B$)

$$
\mu \frac{\partial^{2}v_{x}}{\partial y^{2}} + \rho_{e}E_{x} = 0. \tag{9.1}
$$

![Figure 9.1: Velocity produced by a tangential electric field in the diffuse charge layer. A positive charge in the diffuse layer will produce a negative zeta potential and will result in a positive value of v0 if Ex is also positive.](images/Figure_9_1.png)

Substitution of Poisson’s equation 3.8 gives

$$
\mu \frac{\partial^{2}v_{x}}{\partial y^{2}} - \epsilon \frac{\partial^{2}\Phi}{\partial y^{2}} E_{x} = 0, \tag{9.2}
$$

and integration gives

$$
\mu \frac{\partial v_{x}}{\partial y} = \epsilon \frac{\partial\Phi}{\partial y} E_{x}, \tag{9.3}
$$

the integration constant being evaluated from the fact that both $\partial v_{x}/\partial y$ and $\partial\Phi/\partial y$ are zero outside the diffuse layer. A second integration gives

$$
\mu(v_{x} - v_{0}) = \epsilon(\Phi - \Phi_{\infty})E_{x}, \tag{9.4}
$$

where $v_{0}$ is the value of the velocity outside the diffuse layer.

If we take $\zeta$ to be the value of $\Phi - \Phi_{\infty}$ at the plane where $v_{x} = 0$, equation 9.4 yields

$$
v_{0} = - \frac{\epsilon\zeta E_{x}}{\mu} . \tag{9.5}
$$

The zeta potential $\zeta$ can be roughly associated with the potential $\Phi_{2}$ at the inner limit of the diffuse layer, since this is the plane where we should expect the velocity $v_{x}$ to become zero. However, we are unlikely to have an independent determination of $\Phi_{2}$ at a solid-solution interface.

The zeta potential is a property of the dielectric-solution interface and is due to the amount of specific adsorption at that interface. Because $\mu$ and $\epsilon$ are unlikely to be constant through the diffuse layer, $\zeta$ should more be regarded as a macroscopic variable relating the velocity $v_{0}$ to the tangential electric field $E_{x}$, and its relationship to the potential $\Phi_{2}$ thereby becomes more remote.

Because of the thinness of the diffuse layer compared to macroscopic dimensions, equation 9.5 can be regarded as a relation between the local slip velocity $v_{0}$ and the local tangential field $E_{t}$, even though the dielectric-solution interface is not planar, the tangential electric field is not uniform, and the gradient of the dynamic pressure is not zero. We shall attempt to clarify the meaning of this approximation in the context of a straight capillary through a dielectric; and this approximation will be applied to spherical, colloidal particles in the treatment of electrophoretic velocities and sedimentation potentials.

Small metal particles behave much like small dielectric particles if the metal behaves like an ideally polarizable electrode (see Section 7.1). Then, the electric field is essentially zero within the metal, and the local polarization varies because of the tangential electric field. As long as the polarization does not become so great as to violate the condition of ideal polarizability, equation 9.5 can be applied to relate the local slip velocity $v_{0}$ to the local tangential electric field $E_{t}$. With metal particles, one has the possibility to vary the charge density on the metal side of the interface.

Levich[4] preferred to replace the zeta potential by the charge density $q_{2}$ in the diffuse layer. With the Debye-Hückel approximation we can relate $\zeta$ and $q_{2}$ by

$$
q_{2} = - \frac{\epsilon\zeta}{\lambda} , \tag{9.6}
$$

(see Problem 7.6) so that equation 9.5 becomes

$$
v_{0} = \frac{q_{2}\lambda E_{x}}{\mu} . \tag{9.7}
$$

A zeta potential can be on the order of $0.1\,\text{V}$. For a relative dielectric constant $\epsilon/\epsilon_{0}$ of 78.3, a viscosity $\mu$ of 0.89 mPa $s$, and an electric field of $10\,\text{V/cm}$, equation 9.5 yields

$$
v_{0} = -7.8 \times 10^{-3} cm/s. \tag{9.8}
$$

This is a relatively small value and can be neglected in many applications.

## 9.2 ELECTRO-OSMOSIS AND THE STREAMING POTENTIAL

Let us consider a capillary of radius $r_{0}$ in a dielectric material. The capillary is filled with an electrolytic solution, and there is a uniform electric field in the direction $z$ along the axis of the capillary. However, the electric field is not zero in the radial direction. Instead, Poisson’s equation is obeyed in the form

$$
\frac{1}{r} \frac{\partial}{\partial r} (r \frac{\partial\Phi}{\partial r} ) = - \frac{\rho_{e}}{\epsilon} . \tag{9.9}
$$

The term $\partial^{2}\Phi/\partial z^{2}$ is zero since the axial electric field $E_{z}$ is constant. The momentum equation (see Chapter 15) can be written

$$
- \frac{dp}{dz} + \frac{\mu}{r} \frac{\partial}{\partial r} (r \frac{\partial v_{z}}{\partial r} ) + E_{z}\rho_{e} = 0, \tag{9.10}
$$

the electric force $E_{z}\rho_{e}$ appearing in the force balance.

Substitution of equation 9.10 into equation 9.9 and integration twice with respect to $r$, subject to the conditions that $v_{z} = 0$ at $r = r_{0}$ and $v_{z}$ and $\Phi$ are finite at $r = 0$, give

$$
v_{z} = E_{z} \frac{\epsilon}{\mu} (\Phi - \Phi_{r=r_{0}}) - \frac{dp}{dz} \frac{r_{0}^{2} - r^{2}}{4\mu} . \tag{9.11}
$$

Hence, the volumetric flow rate $Q$ can be expressed as

$$
\begin{aligned}
\frac{Q}{2\pi} &= \int_{0}^{r_{0}} rv_{z}dr = E_{z} \frac{\epsilon}{\mu} \int_{0}^{r_{0}} r(\Phi - \Phi_{r=r_{0}})dr - \frac{dp}{dz} \int_{0}^{r_{0}} r \frac{r_{0}^{2} - r^{2}}{4\mu} dr \\
&= -E_{z} \frac{\epsilon}{2\mu} \int_{0}^{r_{0}} r^{2} \frac{\partial\Phi}{\partial r} dr - \frac{r_{0}^{4}}{16\mu} \frac{dp}{dz} .
\end{aligned} \tag{9.12}
$$

Now, let us turn our attention to the electric current. We express the flux density of a species as (see equation 11.1)

$$
N_{iz} = z_{i}u_{i}Fc_{i}E_{z} + c_{i}v_{z}. \tag{9.13}
$$

The concentrations do not vary in the $z$ direction for a given value of $r$; hence, there is no diffusion term in equation 9.13. The current density in the solution becomes

$$
i_{z} = F\sum_{i}z_{i}N_{iz} = F^{2}E \sum_{zi}z_{i}^{2}u_{i}c_{i} + Fv \sum_{zi}z_{i}c_{i} = \kappa E_{z} + v_{z}\rho_{e}, \tag{9.14}
$$

where

$$
\kappa = F^{2}\sum_{i}z_{i}^{2}u_{i}c_{i} \tag{9.15}
$$

is the conductivity (see equation 11.7) and

$$
\rho_{e} = F\sum_{i}z_{i}c_{i} \tag{9.16}
$$

is the charge density. The total current $I$ can be expressed as

$$
\frac{I}{2\pi} = \int_{0}^{r_{0}} ri_{z}dr = E_{z}\int_{0}^{r_{0}} r\kappa dr + \int_{0}^{r_{0}} rv_{z}\rho_{e}dr. \tag{9.17}
$$

Now substitute equation 9.11 for $v_{z}$ and equation 9.9 for $\rho_{e}$.

$$
\begin{aligned}
\frac{I}{2\pi} &= E_{z}\int_{0}^{r_{0}} r\kappa dr - \frac{E_{z}\epsilon}{\mu} \int_{0}^{r_{0}}(\Phi - \Phi_{r=r_{0}}) \frac{\partial}{\partial r} (r \frac{\partial\Phi}{\partial r} )dr \\
&\quad +\epsilon \frac{dp}{dz} \int_{0}^{r_{0}} \frac{r_{0}^{2} - r^{2}}{4\mu} \frac{\partial}{\partial r} (r \frac{\partial\Phi}{\partial r} )dr \\
&= E_{z}\int_{0}^{r_{0}} r\kappa dr + E_{z} \frac{\epsilon^{2}}{\mu} \int_{0}^{r_{0}} r( \frac{\partial\Phi}{\partial r} )^{2}dr + \frac{dp}{dz} \frac{\epsilon}{2\mu} \int_{0}^{r_{0}} r^{2} \frac{\partial\Phi}{\partial r} dr.
\end{aligned} \tag{9.18}
$$

Notice that the coefficient of $E_{z}$ in equation 9.12 is identical to the coefficient of -dp/dz in equation 9.18. This is an example of the Onsager reciprocal relation.

To obtain explicit expressions for the potential distribution within the capillary, let us use the Debye-Hückel approximation 4.7:

$$
c_{i} = c_{i}^{0}e^{-z_{i}F\phi/RT} \approx c_{i}^{0}(1 - \frac{z_{i}F\phi}{RT} ), \tag{9.19}
$$

where $\phi = \Phi - \Phi_{r=0}$ and $c_{i}^{0}$ is the concentration of species $i$ on the center line of the capillary.

Now equation 9.9 becomes

$$
\frac{1}{r} \frac{\partial}{\partial r} (r \frac{\partial\phi}{\partial r} ) = - \frac{F}{\epsilon} \sum_{i}z_{i}c_{i}^{0} + \frac{F}{\epsilon} \sum_{i}z_{i}^{2}c_{i}^{0} \frac{F\phi}{RT} \tag{9.20}
$$

or

$$
\frac{1}{x} \frac{d}{dx} (x \frac{d\psi}{dx} ) = -\Gamma + \psi, \tag{9.21}
$$

where

$$
\psi = \frac{F\Phi}{RT} , x = \frac{r}{\lambda} , \Gamma = \frac{\sum_{i}z_{i}c_{i}^{0}}{\sum_{i} z_{i}^{2}c_{i}^{0}} , \tag{9.22}
$$

and

$$
\lambda = ( \frac{\epsilon RT}{F^{2}\sum_{i}z_{i}^{2}c_{i}^{0}} )^{1/2} \tag{9.23}
$$

is the Debye length.

The solution to equation 9.21 is

$$
\psi = \Gamma - \Gamma I_{0}(x), \tag{9.24}
$$

where $I_{0}$ is the modified Bessel function of the first kind, of order zero. The coefficient of $I_{0}$ is evaluated from the condition that $\psi = 0$ at $x = 0$. The other solution, $K_{0}(x)$, of the homogeneous form of equation 9.21 is unbounded at $x = 0$ and must be discarded.

The approximate expression for the charge density now is

$$
\rho_{e} = F(\Gamma - \psi)\sum_{i}z_{i}^{2}c_{i}^{0} = \Gamma I_{0}(x)F\sum_{i}z_{i}^{2}c_{i}^{0} = \frac{\Gamma I_{0}(x)\epsilon RT}{F\lambda^{2}} . \tag{9.25}
$$

Note that the charge density on the center line of the capillary is not exactly zero. We should now like to relate the constant $\Gamma$ to the surface charge density $q_{2}$ per unit of circumferential area of the capillary:

$$
\int_{0}^{r_{0}} 2\pi r\rho_{e}dr = 2\pi r_{0}q_{2} \tag{9.26}
$$

or

$$
\frac{\Gamma\epsilon RT}{F} \int_{0}^{R_{0}} xI_{0}(x)dx = r_{0}q_{2} \tag{9.27}
$$

or

$$
\Gamma = \frac{q_{2}F\lambda}{\epsilon RTI_{1}(R_{0})} , \tag{9.28}
$$

where $R_{0} = r_{0}/\lambda$ and $I_{1}$ is the modified Bessel function of the first kind, of order one. Also,

$$
\rho_{e} = \frac{q_{2}I_{0}(x)}{\lambda I_{1}(R_{0})} , \tag{9.29}
$$

and

$$
\frac{\partial\Phi}{\partial r} = \frac{RT}{\lambda F} \frac{d\psi}{dx} = - \frac{q_{2}}{\epsilon} \frac{I_{1}(x)}{I_{1}(R_{0})} . \tag{9.30}
$$

We are now in a position to evaluate the integrals in equations 9.12 and 9.18:

$$
\begin{aligned}
\frac{\epsilon}{2\mu} \int_{0}^{r_{0}} r^{2} \frac{\partial\Phi}{\partial r} dr &= - \frac{\lambda^{3}q_{2}}{2\mu I_{1}(R_{0})} \int_{0}^{R_{0}} x^{2}I_{1}(x)dx \\
&= - \frac{\lambda q_{2}r_{0}^{2}}{2\mu} \frac{I_{2}(R_{0})}{I_{1}(R_{0})} = - \frac{\lambda q_{2}r_{0}^{2}}{2\mu} [ \frac{I_{0}(R_{0})}{I_{1}(R_{0})} - \frac{2}{R_{0}}
\end{aligned} \tag{9.31}
$$

$^{r_{0}} \partial\Phi^{2} \lambda^{2}q_{2}^{2}^{R_{0}}$ $\int$ ( ) rdr $= \int I^{2}(x)x dx$ $_{0} \partial r \epsilon^{2}I_{1}^{2}(R_{0})_{0}^{1}$

$$
\begin{aligned}
&= \frac{q_{2}^{2}\lambda r_{0}}{\epsilon^{2}} { \frac{I_{0}(R_{0})}{I_{1}(R_{0})} - \frac{R_{0}}{2} [ \frac{I_{0}^{2}(R_{0})}{I_{1}^{2}(R_{0})} - 1]} \\
&= \frac{q_{2}^{2}r_{0}^{2}}{2\epsilon^{2}} [1 - \frac{I_{0}(R_{0})I_{2}(R_{0})}{I_{1}^{2}(R_{0})} ],
\end{aligned} \tag{9.32}
$$

$$
\int_{0}^{r_{0}} rc_{i}dr = \frac{c_{i}^{0}r_{0}^{2}}{2} {1 + z_{i} \frac{q_{2}\lambda F}{\epsilon RT} [ \frac{2}{R_{0}} - \frac{1}{I_{1}(R_{0})} ]}, \tag{9.33}
$$

and

$$
\int_{0}^{r_{0}} r\kappa dr = \frac{r_{0}^{2}}{2} \kappa_{avg}, \tag{9.34}
$$

where

$$
\kappa_{avg} = \kappa^{0}{1 + \frac{q_{2}\lambda F}{\epsilon RT} [ \frac{2}{R_{0}} - \frac{1}{I_{1}(R_{0})} ] \frac{\sum_{i}z_{i}^{3}u_{i}c_{i}^{0}}{\sum_{i}z_{i}^{2}u_{i}c_{i}^{0}} } \tag{9.35}
$$

and

$$
\kappa^{0} = F^{2}\sum_{i}z_{i}^{2}u_{i}c_{i}^{0} \tag{9.36}
$$

is the conductivity on the centerline of the capillary.

Equation 9.18 now becomes

$$
\frac{I}{\pi r_{0}^{2}} = \langle i_{z}\rangle = E_{z}{\kappa_{avg} + \frac{q_{2}^{2}}{\mu} [1 - \frac{I_{0}(R_{0})I_{2}(R_{0})}{I_{1}^{2}(R_{0})} ]} - \frac{dp}{dz} \frac{\lambda q_{2}}{\mu} \frac{I_{2}(R_{0})}{I_{1}(R_{0})} , \tag{9.37}
$$

and equation 9.12 becomes

$$
\frac{Q}{\pi r_{0}^{2}} = \langle v_{z}\rangle = E_{z} \frac{\lambda q_{2}}{\mu} \frac{I_{2}(R_{0})}{I_{1}(R_{0})} - \frac{r_{0}^{2}}{8\mu} \frac{dp}{dz} . \tag{9.38}
$$

Figure 9.2 shows the velocity profile in the capillary when there is no pressure drop, $dp/dz = 0$. This can be obtained from equation 9.11, which now becomes

$$
v_{z} = \frac{\lambda q_{2}E_{z}}{\mu I_{1}(R_{0})} [I_{0}(R_{0}) - I_{0}(x)] - \frac{dp}{dz} \frac{r_{0}^{2} - r^{2}}{4\mu} . \tag{9.39}
$$

In the absence of a pressure drop, an axial electric field can induce a flow in the capillary, and this is known as electro-osmosis. The average velocity or flow rate is then given by equation 9.38 as

$$
\frac{\mu\langle v_{z}\rangle}{\lambda q_{2}E_{z}} = \frac{I_{2}(R_{0})}{I_{1}(R_{0})} when \frac{dp}{dz} = 0 \tag{9.40}
$$

and is tabulated in Table 9.1 as a function of $R_{0}$, the ratio of the radius of the capillary to the Debye length. For large values of $R_{0}$, the diffuse layer is relatively thin, and the velocity variation occurs near the wall. This velocity change is given approximately as $\lambda q_{2}E_{z}/\mu$ and is essentially the same as that given by equation 9.7.

![Figure 9.2: Velocity profile in the capillary when there is no pressure drop; this is the case of electro-osmosis.](images/Figure_9_2.png)

Table 9.1 Dimensionless flow rate $\mu\langle \mathbf{v}z\rangle /\lambdaq2Ez$ as function of R0 in the absence of a pressure drop

| $R_{0}$ | $I_{2}(R_{0})/I_{1}(R_{0})$ | $R_{0}$ | $I_{2}(R_{0})/I_{1}(R_{0})$ |
| :---: | :---: | :---: | :---: |
| 0 | 0 | 10 | 0.85419 |
| 0.1 | 0.02499 | 20 | 0.92599 |
| 0.2 | 0.04992 | 50 | 0.97015 |
| 0.5 | 0.12372 | 100 | 0.98504 |
| 1 | 0.24019 | 250 | 0.99401 |
| 2 | 0.43313 | 500 | 0.99700 |
| 5 | 0.71934 | $\infty$ | 1.0 |

The second term on the right in equation 9.39 corresponds to the usual velocity profile induced by a pressure gradient $dp/dz$. The experiment might be constrained by a condition of no net flow, $Q = 0$, rather than no pressure drop. In this case, the axial electric field induces a pressure drop rather than a flow, and this pressure drop is given according to equation 9.38 as

$$
\frac{r_{0}^{2}}{8\lambda q_{2}E_{z}} \frac{dp}{dz} = \frac{I_{2}(R_{0})}{I_{1}(R_{0})} when Q = 0, \tag{9.41}
$$

also tabulated in Table 9.1. The velocity is not zero throughout the capillary; the second term in equation 9.39 now assumes a magnitude such that the average velocity is zero. The local velocity profile is shown in Figure 9.3. For large values of $R_{0}$, there appears to be a velocity discontinuity at the wall of magnitude $v_{0} = \lambda q_{2}E_{z}/\mu$, in agreement with equation 9.7. This velocity change actually occurs over the thickness of the diffuse layer, which is now very small compared to the radius of the capillary. Superimposed on this is a parabolic Poiseuille velocity profile given by the last term in equation 9.39.

![Figure 9.3: Velocity profile in the capillary when there is no net fluid flow.](images/Figure_9_3.png)

Equation 9.12 or 9.38 shows how an axial electric field can give rise to fluid flow or a pressure drop, that is, how electrical phenomena can produce fluid mechanical phenomena. On the other hand, equation 9.18 or 9.37 shows how a pressure drop can produce an electric current or a potential drop. Suppose that the electrolytic solution is forced by a pressure drop to flow through the capillary and that the electrical conditions impose a zero net current. Then, the fluid flow generates the so-called streaming potential, given by equation 9.37 as

$$
\frac{\mu E_{2}\kappa_{eff}}{\lambda q_{2}(dp/dz)} = \frac{I_{2}(R_{0})}{I_{1}(R_{0})} with I = 0, \tag{9.42}
$$

where

$$
\kappa_{eff} = \kappa_{avg} + \frac{q_{2}^{2}}{\mu} [1 - \frac{I_{0}(R_{0})I_{2}(R_{0})}{I_{1}^{2}(R_{0})} ]. \tag{9.43}
$$

One may prefer to relate the streaming potential to the flow rate rather than the pressure drop. Elimination of $dp/dz$ between equations 9.37 and 9.38 then gives

$$
- \frac{\pi r_{0}^{4}E_{z}\kappa_{eff}'}{8\lambda q_{2}Q} = \frac{I_{2}(R_{0})}{I_{1}(R_{0})} with I = 0, \tag{9.44}
$$

where

$$
\kappa_{eff}' = \kappa_{avg} + \frac{q_{2}^{2}}{\mu} [1 - \frac{I_{0}(R_{0})I_{2}(R_{0})}{I_{1}^{2}(R_{0})} - \frac{8}{R_{0}^{2}} \frac{I_{2}^{2}(R_{0})}{I_{1}^{2}(R_{0})} ]. \tag{9.45}
$$

If the electrical conditions impose a zero potential drop, for example, by having large reversible electrodes at the ends of the capillary and shorting these electrodes together, then the resulting streaming current can be expressed according to equations 9.37 and 9.38 as

$$
\frac{-I\mu}{\pi r_{0}^{2}\lambda q_{2}(dp/dz)} = \frac{Ir_{0}^{2}}{8\lambda q_{2}Q} = \frac{I_{2}(R_{0})}{I_{1}(R_{0})} with E_{z} = 0. \tag{9.46}
$$

The above development shows how a unified treatment can be given to the phenomena of electro-osmosis and the streaming potential. In the former, electrical effects can give rise to fluid flow, and in the latter fluid flow gives rise to electrical effects. In reality, the two are interrelated by equations 9.37 and 9.38, in which there are two driving forces, $E_{z}$ and $dp/dz$, and two flow quantities, $I$ and $Q$. However, the electrical effects and the fluid flow phenomena are not separated in these equations.

Let us take an example of pure water in a capillary of radius $r_{0} = 20\,\text{\mum}$ $= 0.002\,\text{cm}$. We assume the ionic species to be $H^{+}$ and $OH^{-}$ ions with concentrations $c_{+}^{0} = c_{-}^{0} = 10^{-7}mol/liter$ at $25^\circ\text{C}$. Then the Debye length is $\lambda = 0.96\,\text{\mum}$, and $R_{0}$ is about 20. We take $q_{2} = 0.01 \mu C/cm^{2}$, corresponding to a zeta potential of about -$138\,\text{mV}$. From these values, we find $q F\lambda_{-8} q^{2}$ $^{2} = 5.4, \kappa^{0} = 5.5 \times 10\,\text{S/cm}$,^{2} $= 2.05$, $\epsilon RT \mu\kappa^{0}$ $\kappa_{avg} \kappa \kappa'$ $\Gamma = 1.3 \times 10^{-7}, = 1.15,^{eff} = 1.089,^{eff} = 1.059$.

$\kappa^{0} \kappa_{avg} \kappa_{avg}$ Under these conditions, the application of $100\,\text{V}$ across the capillary, with no net fluid flow, should generate a pressure difference equivalent to a column of water $7.3\,\text{cm}$ high.

Frequently, the diffuse layer is very thin compared to other geometric lengths, and we want to develop an approximate method of analysis that recognizes this fact. For large values of $R_{0}$, the diffuse layer is confined to a region close to the wall where the cylindrical geometry is not important. Outside this region, the solution is electrically neutral. We consider first the fluid flow and then the current flow.

For large values of $R_{0}$, equation 9.39 reduces to

$$
v_{z} = v_{0} - \frac{dp}{dz} \frac{r_{0}^{2} - r^{2}}{4\mu} , \tag{9.47}
$$

where

$$
v_{0} = \frac{\lambda q_{2}E_{z}}{\mu} . \tag{9.48}
$$

Equation 9.47 applies outside the diffuse layer and corresponds to the solution of equation 9.10 with zero charge density and with the boundary condition that $v_{z} = v_{0}$ at $r = r_{0}$. This value of $v_{0}$ comes from the treatment of the thin diffuse layer according to Section 9.1.

Thus, one treats the fluid mechanical problem by solving the momentum equation as though the solution were electrically neutral, but with a slip velocity at a solid wall which is related to the tangential component of the electric field by equations 9.48, 9.7, or 9.5. Figures 9.2 and 9.3 show how this situation is approximated more closely as $R_{0}$ increases.

Equation 9.47 yields the flow rate as

$$
\frac{Q}{\pi r_{0}^{2}} = \langle v_{z}\rangle = E_{z} \frac{\lambda q_{2}}{\mu} - \frac{r_{0}^{2}}{8\mu} \frac{dp}{dz} , \tag{9.49}
$$

which is also obtained from equation 9.38 as $R_{0}$ becomes infinite.

The situation for the current relationships is simple at first sight. As $R_{0}$ approaches infinity, $\kappa_{avg}$, $\kappa_{eff}$, and $\kappa_{eff}'$ all approach $\kappa^{0}$, and equation 9.37 becomes

$$
\frac{I}{\pi r_{0}^{2}} = \langle i_{z}\rangle = \kappa^{0}E_{z} - \frac{\lambda q_{2}}{\mu} \frac{dp}{dz} . \tag{9.50}
$$

This yields the correct asymptotic forms for the streaming potential and the streaming current according to equations 9.42, 9.44, and 9.46. Outside the diffuse layer, the solution is taken to be electrically neutral with the conductivity $\kappa^{0}$, and this region obviously contributes the term $\kappa^{0}E_{Z}$ to equation 9.50. The last term must come then from the diffuse layer.

For the purpose of examining the contribution of the diffuse layer, we want to define a surface current density $j_{s}$, attributed to the diffuse layer, so that the total current is expressed as

$$
I = \pi r_{0}^{2}\kappa^{0}E_{z} + 2\pi r_{0}j_{s}, \tag{9.51}
$$

the surface current density being multiplied by the circumference in order to obtain the contribution to the total current. Substitution of equation 9.51 into equation 9.37 yields, in the limit of large $R_{0}$,

$$
j_{s} = \kappa_{s}E_{z} + \beta\lambda q_{2}, \tag{9.52}
$$

where

$$
\kappa_{s} = \frac{q_{2}\lambda^{2}F^{3}}{\epsilon RT} \sum_{i}z_{i}^{3}u_{i}c_{i}^{0} + \frac{\lambda q_{2}^{2}}{2\mu} \tag{9.53}
$$

is the surface conductivity and $\beta$ is the velocity derivative $\partial v_{z}/\partial y$ just outside the diffuse layer ($y$ being the distance from the surface). In the present case,

$$
\beta = - \frac{r_{0}}{2\mu} \frac{dp}{dz} \tag{9.54}
$$

(see equation 9.47).

The terms in equations 9.52 and 9.53 are subject to physical interpretation. The first term on the right in equation 9.53 might be termed the surface excess conductivity, due to the fact that the ionic concentrations within the diffuse layer differ from their bulk values. This quantity can be positive or negative and is zero for a symmetric electrolyte with equal cation and anion mobilities. In the Debye-Hückel approximation (again for a symmetric electrolyte), $c_{+} + c_{-}$ is uniform within the diffuse layer. Therefore, replacing less mobile ions by more mobile counterions would increase the local conductivity. If this approximation were relaxed, one should expect the ionic strength to increase in the diffuse layer, and this would lead to more positive values of the surface excess conductivity.

The last term in equation 9.53 might be called the surface convective conductivity and is due to the motion of the fluid in the diffuse layer as it is induced by the electric field. Since the induced velocity is proportional to $q_{2}$ and the charge density is proportional to $q_{2}$, the surface convective conductivity is proportional to the square of $q_{2}$ and is always positive.

A shear stress in the fluid near the surface induces further fluid motion in the diffuse layer and leads to an additional convective contribution to the surface current density. This term is written in terms of $\beta$ in order to refer to a quantity relevant to the local conditions at the interface. In some cases, erosion corrosion may be related to this last term in equation 9.52 because the shear stress may vary over the surface.[5,6] This causes the surface current density to vary, and if this current cannot be supplied by the bulk solution because of its low conductivity, it can lead to a corrosion reaction at a metal surface.

If the solid surface itself were moving, it would be necessary to include an additional convective term in equation 9.52 when the surface current density includes only the current on the mobile side of the double layer. The interface as a whole remains electrically neutral.

Equations 9.51 and 9.52 lead to the expression

$$
\frac{I}{\pi r_{0}^{2}} = E_{z}(\kappa^{0} + \frac{2\kappa_{s}}{r_{0}} ) - \frac{dp}{dz} \frac{\lambda q_{2}}{\mu} \tag{9.55}
$$

for the total current. Comparison with equation 9.50 shows that the surface conductivity can be neglected for large values of $r_{0}/\lambda$.

Equation 9.52 and equation 9.48 or 9.5 are vector equations relating to the surface current density, the slip velocity at the surface, the tangential electric field, and the shear stress. They can be applied in other geometric situations where the diffuse layer can be taken to be thin compared to other characteristic lengths. In this approximation, the diffuse layer is essentially planar, and these equations could be refined to account for the fact that the planar diffuse layer can be solved without the Debye-Hückel approximation.

## 9.3 ELECTROPHORESIS

Electrophoresis means the motion of a dielectric particle in an electrolytic solution under the influence of an electric field. The electric field interacts with the diffuse layer to produce a relative motion of the solid and the fluid, as discussed in Section 9.1. This relative motion serves to propel the particle through the fluid. The analysis applies equally well to a metallic particle, if the potential jump across the interface is in a range where the surface is ideally polarizable and the charge in the diffuse layer is essentially uniform over the surface of the particle.

Consider a spherical particle of radius $r_{0}$, and let the origin of a spherical coordinate system be fixed in the center of the particle. With this convention, the fluid moves past the particle in a steady manner, and, far from the particle, the $z$ component of the velocity is $v_{\infty}$. Let the $z$ component of the electric field be $E_{\infty}$ far from the particle. The objective is to relate $v_{\infty}$ to $E_{\infty}$. Gravitational forces are neglected.

Outside the diffuse layer, the solution is electrically neutral, the fluid motion satisfies the Navier-Stokes equation 15.10 and the continuity equation 15.3, and the electric potential satisfies Laplace’s equation 11.16. With the assumption that the diffuse layer is thin compared to the radius of the particle, the fluid mechanical equations are to be solved with the boundary conditions that the velocity approaches the uniform velocity at infinity, that the fluid exerts no net force on the particle including the diffuse layer, and that the slip velocity at the surface matches the tangential electric field according to equation 9.48

$$
v_{\theta} = \frac{\lambda q_{2}E_{\theta}}{\mu} at r = r_{0}. \tag{9.56}
$$

The potential is to satisfy Laplace’s equation subject to the conditions that the electric field approaches the uniform field at infinity and there is a charge balance at the interface

$$
\kappa \frac{\partial\Phi}{\partial r} = \nabla_{s} \cdot \mathbf{j}_{s} at r = r_{0}, \tag{9.57}
$$

where $\nabla_{s} \cdot j_{s}$ is the surface divergence of the surface current density.

An exact solution of the Navier-Stokes equation satisfying the condition at infinity and the condition of zero net force on the particle plus the diffuse layer is

$$
v_{r} = (1 - \frac{r_{0}^{3}}{r^{3}} )v_{\infty}\cos \theta, \tag{9.58}
$$

$$
v_{\theta} = -(1 + \frac{r_{0}}{2r^{3}} )v_{\infty}\sin \theta. \tag{9.59}
$$

It is not always realized that this is an exact solution of the Navier-Stokes and continuity equations.

From these results,

$$
\beta = \frac{3}{2} \frac{v_{\infty}}{r_{0}} \sin \theta, \tag{9.60}
$$

and the surface current density from equation 9.52 becomes

$$
j_{s} = \frac{3}{2} \frac{v_{\infty}\lambda q_{2}}{r_{0}} (1 - \frac{\kappa_{s}\mu r_{0}}{\lambda^{2}q_{2}^{2}} )\sin \theta. \tag{9.61}
$$

where $E_{\theta}$ has been eliminated by means of equation 9.56. The surface divergence of the surface current density therefore is

$$
\nabla_{s} \cdot \mathbf{j}_{s} = \frac{1}{r_{0}\sin \theta} \frac{\partial}{\partial\theta} (j_{s}\sin \theta) = \frac{3v_{\infty}\lambda q_{2}}{r_{0}^{2}} (1 - \frac{\kappa_{s}\mu r_{0}}{\lambda^{2}q_{2}^{2}} )\cos \theta, \tag{9.62}
$$

and boundary condition 9.57 becomes

$$
\frac{\partial\Phi}{\partial r} = \frac{3v_{\infty}\lambda q_{2}}{r_{0}^{2}\kappa} (1 - \frac{\kappa_{s}\mu r_{0}}{\lambda^{2}q_{2}^{2}} )\cos \theta. \tag{9.63}
$$

The solution of Laplace’s equation satisfying condition 9.63 and giving the proper electric field at infinity is

$$
\Phi = -[r + ( \frac{1}{2} + A) \frac{r_{0}^{3}}{r^{2}} ]E_{\infty}\cos \theta, \tag{9.64}
$$

where

$$
A = \frac{3v_{\infty}\lambda q_{2}}{2r_{0}^{2}\kappa E_{\infty}} (1 - \frac{\kappa_{s}\mu r_{0}}{\lambda^{2}q_{2}^{2}} ). \tag{9.65}
$$

Equation 9.64 yields the tangential electric field at the surface of the particle:

$$
E_{\theta} = -( \frac{3}{2} + A)E_{\infty}\sin \theta. \tag{9.66}
$$

Substitution of this result into equation 9.56 yields the final expression for the electrophoretic velocity in terms of the applied field:

$$
v_{\infty} = \frac{\frac{E_{\infty}\lambda q_{2}}{\mu}}{1 -^{\lambda^{2}q_{2}^{2}} +^{\kappa_{s}}} . \tag{9.67}
$$

$r_{0}^{2}\kappa\mu \kappa r_{0}$ The second term in the denominator in equation 9.67 is of order $\lambda^{0}/r_{0}^{2}$ and is small compared to the last term, which is of order $\lambda/r_{0}$. Both terms should be negligible compared to the first term, and the electrophoretic velocity can be expressed in terms of the zeta potential as

$$
v_{\infty} = - \frac{E_{\infty}\epsilon\zeta}{\mu} . \tag{9.68}
$$

Recall that $v_{\infty}$ is the velocity of the fluid with respect to the particle. Therefore, a particle with a positive zeta potential moves in the direction of the electric field.

## 9.4 SEDIMENTATION POTENTIAL

Small particles will fall through an electrolytic solution in a gravitational field with essentially a Stokes velocity profile. This is not an exact solution of the Navier-Stokes equation; rather, it applies for small values of the Reynolds number Re $= 2v_{\infty}r_{0}/v$. If the particle has a positive zeta potential, then the charge in the diffuse layer is negative. The shear stress near the particle will cause a surface current density to flow from the back of the particle to the front. This current must then flow through the bulk of the solution from the front to the back. This means that the potential behind a particle with a positive zeta potential will be negative relative to the potential in front of the particle. A number of particles falling through the solution then establishes an electric field whose magnitude is given by

$$
E_{z} = \frac{\frac{-6\pi nv_{\infty}r_{0}\lambda q_{2}}{\kappa}}{1 +^{\kappa_{s}} - 2^{\lambda^{2}q_{2}^{2}}} , \tag{9.69}
$$

$\kappa r_{0} r_{0}^{2}\kappa\mu$ where $n$ is the number of particles per unit volume of the system. $E_{z}$ is in the direction opposite to the velocity $v_{\infty}$, of the particles. The same remarks apply to the terms in the denominator of this equation as to those in equation 9.67.

By means of a force balance, the velocity of fall is given as

$$
v_{\infty} = \frac{2(\rho' - \rho)gr_{0}^{2}}{9\mu} \frac{1 + \frac{\kappa_{s}}{\kappa r_{0}} - 2 \frac{\lambda q_{2}}{r_{0}^{2}\kappa\mu}}{1 +^{\kappa_{s}} -^{\lambda^{2}q_{2}^{2}}} , \tag{9.70}
$$

$\kappa r_{0} r_{0}^{2}\kappa\mu$ which differs insignificantly from the velocity for an uncharged particle

$$
v_{\infty} = \frac{2(\rho' - \rho)gr_{0}^{2}}{9\mu} \tag{9.71}
$$

given by Stokes’s law since $\lambda^{2}q_{2}^{2}/r_{0}^{2}\kappa\mu$ is of order $\lambda^{2}/r_{0}^{2}$. In equations 9.70 and 9.71, $\rho'$ is the density of the particle, $\rho$ is the density of the electrolytic solution, and $g$ is the magnitude of the gravitational acceleration.

The sedimentation potential is analogous to the streaming potential discussed in Section 9.2. In both cases, the relative motion of a solid and an electrolytic solution gives rise to electrical effects. However, the sedimentation potential is not much studied because it is difficult to obtain an appreciable magnitude experimentally.

By adding shorted reversible electrodes to the system, one could maintain a zero electric field. One should then observe a sedimentation current analogous to the streaming current discussed in Section 9.2.

## PROBLEMS

9.1 (a) For a diffuse layer, the electrokinetic slip velocity is given by equation 9.5, $\epsilon\zeta E_{x}$ $v = -$ , $^{0} \mu$ equation 9.7 being valid only when the Debye-Hückel approximation is applicable. The second basic electrokinetic equation is equation 9.52. Show that in general this equation should be replaced by $j_{s} = \kappa_{s}E_{x} - \epsilon\beta\zeta$, where the surface conductivity is $\epsilon^{2}^{\zeta}$ $\kappa = F^{2} \sum z^{2}u \Gamma + \int E d\Phi$.

$^{s}_{i}^{i}^{i}^{i,d} \mu_{0}^{y}$ Here $E_{y}$ is given as a function of $\Phi$ by equation 7.37, and $q_{2}$ can be determined in terms of $\zeta$ from equation 7.38.

(b) For a solution of a binary, symmetric electrolyte, $q_{2}$ and $\zeta$ are related by $2\epsilon RT zF\zeta$ $q = - sinh$ .

$^{2} zF\lambda$ 2RT Show that the expression for the surface conductivity becomes $\lambda q_{2}^{2}$ $\kappa\lambda^{2}zFq_{2} zF\zeta \mu$ $\kappa = (t - t - tanh$ ) $+$ , $^{s} \epsilon RT^{+}^{-} 4RT_{2}$ √ $zF\lambda q$ $1 + 1 + (^{2}$ ) $2\epsilon RT$ where $\kappa$ is the conductivity of the bulk solution and $u_{+}$ $t = 1 - t =$ $^{+}^{-} u_{+} + u_{-}$ is the cation transference number.

(c) Show that when the Debye-Hückel approximation is valid, that is, when $zF\zeta/RT \ll$ 1, the results in part (b) reduce to equations 9.6 and 9.53. Notice that the surface excess conductivity in part (b) is higher than that in equation 9.53, while the surface convective conductivity is lower.

9.2 Show on the basis of Problem 9.1 that equation 9.55 should be written as $I 2\kappa_{s} \epsilon\zeta dp$ $= E_{z} (\kappa^{0} +$ ) $+$ $\pi r_{0}^{2} r_{0} \mu dz$ and that consequently, for large values of $r_{0}/\lambda$, the streaming potential (equations 9.42 and 9.44) should be written $\mu E_{z}\kappa^{0} \pi r^{4}E_{z}\kappa^{0}$ $- =^{0} = 1$ with $I = 0$, $dp 8\epsilon\zeta Q$ $\epsilon\zeta$ $dz$ and the streaming current (equation 9.46) should be written $I\mu -Ir^{2}$ $=^{0} = 1$ with $E_{z} = 0$.

$dp 8\epsilon\zeta Q$ $\pi r^{2}\epsilon\zeta$ $^{0} dz$ Make the corresponding changes in equation 9.49 and in the expressions for pressure drop at zero flow (equation 9.41) and flow at zero pressure drop (equation 9.40).

9.3 Show on the basis of Problem 9.1 that the electrophoretic velocity, equation 9.67, should be written $E_{\infty}\epsilon\zeta$ $-$ $\mu$ $v_{\infty} =$ $\kappa_{s} \epsilon^{2}\zeta^{2}$ $1 + -$ $\kappa r_{0} r_{0}^{2}\kappa\mu$ or, for practical purposes, as equation 9.68. The sedimentation potential, equation 9.69, should be written $6\pi nv_{\infty}r_{0}\epsilon\zeta$ $E =$ .

$^{z} \kappa$ These equations are written in the form in the text for easier comparison with the corresponding results in Chapter 10.

9.4 (a) Is the normal component of the current density continuous at an interface if the normal component is to be evaluated just outside the interface?

(b) Rationalize or convince yourself of the validity of equation 9.57.

(c) Obtain an estimate of the magnitude of $\nabla_{s} \cdot j_{s}$ from equation 9.62 by using the values $v_{\infty} = 0.3\,\text{cm/s}$, $\lambda = 1\,\text{nm}$, $r_{0} = 20\,\text{\mum}$, $\mu = 0.89$ mPa $s, \kappa_{s}/\lambda = 0.01\,\text{S/cm}$, and $q_{2} = 7 \mu C/cm^{2}$.

9.5 Justify the material balance for a species at an interface:

$\partial\Gamma_{i}$ $+ \nabla \cdot \mathbf{J} = N^{0} - N^{\infty}$, $\partial t^{s}^{is}^{iy}^{iy}$ where $J_{is}$ is the surface flux of species $i, N_{iy}^{0}$ is the normal component of the flux at the surface, involved in faradaic electrode reactions, and $N_{iy}^{\infty}$ is the normal component of the flux evaluated just outside the diffuse layer. Use this equation to derive equation 9.57.

## NOTATION

- $c_{i}$ concentration of species $i, mol/cm^{3}$

- $E$ electric field, $\text{V/cm}$

- $E_{\infty}$ electric field far from the particle, $\text{V/cm}$

- $F$ Faraday’s constant, 96,$487\,\text{C}$/mol

- $g$ magnitude of the gravitational acceleration, $cm/s^{2}$

- $i$ current density, $A/cm^{2}$

- $I$ total current, $\text{A}$

- $j_{s}$ surface current density, $\text{A/cm}$

- $n$ number of particles per unit volume of the system, $cm^{-3}$

- $N_{i}$ flux of species $i, mol/cm^{2}\cdot s$

- $p$ pressure, $N/cm^{2}$

- $q_{2}$ surface charge density in the diffuse layer, $C/cm^{2}$

- $Q$ volumetric flow rate, $cm^{3}/s$

- $r$ radial distance in spherical or cylindrical coordinates, $\text{cm}$

- $r_{0}$ radius of particle or capillary, $\text{cm}$

- $R$ universal gas constant, $8.3143\,\text{J/mol}$\cdot $K$

- $R_{0} r_{0}/\lambda$

- Re $2v_{\infty}r/v$, $\text{the Reynolds number}$

- $T$ absolute temperature, $K$

- $u_{i}$ mobility of species $i, cm^{2}\cdot mol/J\cdot s$

- $v$ fluid velocity, $\text{cm/s}$

- $v_{0}$ electrokinetic velocity discontinuity, $\text{cm/s}$

- $v_{\infty}$ velocity far from the particle, $\text{cm/s}$

- $x$ distance along a surface, $\text{cm}$

- $x r/\lambda$

- $y$ distance from surface, $\text{cm}$

- $z$ distance along capillary or in direction of particle motion, $\text{cm}$

- $z_{i}$ charge number of species $i$

- $\beta$ velocity derivative outside diffuse layer, $s^{-1}$

- $\Gamma$ dimensionless charge density on axis of capillary

- $\epsilon$ permittivity, $\text{F/cm}$

- $\epsilon_{0}$ permittivity of free space, $8.8542 \times 10^{-14}$ F/cm

- $\zeta$ zeta potential, $V$

- $\theta$ angle from the axis of particle motion

- $\kappa$ solution conductivity, $\text{S/cm}$

- $\kappa_{s}$ surface conductivity, $S$

- $\lambda$ Debye length, $\text{cm}$

- $\mu$ viscosity, $mPa\cdot s$

- $v$ kinematic viscosity, $cm^{2}/s$

- $\rho$ density, $g/cm^{3}$

- $\rho_{e}$ electric charge density, $C/cm^{3}$

- $\phi \Phi - \Phi_{r=0}$

- $\Phi$ electric potential, $V$

- $\psi F\phi/RT$, dimensionless potential

## REFERENCES

1. J. Th. $G$. Overbeek, “Electrokinetic Phenomena,” in $H. R$. Kruyt, ed., Colloid Science, Vol. $I$ (Amsterdam:

Elsevier, 1952), pp. 194-244.

2. A. J. Rutgers and $M$. De Smet, “Electrokinetic Researches in Capillary Systems and in Colloidal Solutions,” in Electrochemical Constants, National Bureau of Standards (U.S.) Circular 524 (1953), pp. 263-279.

3. A. Klinkenberg and J. $L$. van der Minne, eds., Electrostatics in the Petroleum Industry (Amsterdam: Elsevier, 1958).

4. Veniamin $G$. Levich, Physicochemical Hydrodynamics, section 94 (Englewood Cliffs, NJ: Prentice-Hall, 1962).

5. $T. R$. Beck, $D$. W. Mahaffey, and J. $H$. Olsen, “Wear of Small Orifices by Streaming Surrent Driven Corrosion,” Journal of Basic Engineering, 92 (1970), 782-788.

6. $T. R$. Beck, $D$. W. Mahaffey, and J. $H$. Olsen. “Pitting and Deposits with an Organic Fluid by Electrolysis and by Fluid Flow,” Journal of the Electrochemical Society, 119 (1972), 155-160.
