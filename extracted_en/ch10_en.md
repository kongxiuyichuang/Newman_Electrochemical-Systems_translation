# Chapter 10: Electrocapillary Phenomena

ELECTROCAPILLARY PHENOMENA The motion of charged mercury drops in an electrolytic solution can lead to much larger electrophoretic velocities and sedimentation potentials than with solid particles because the drop can develop an internal circulation. The motion of the surface leads to larger surface current densities and hence larger sedimentation potentials. In electrophoresis, the electric force is not applied close to a solid surface, and larger velocities result.

For mercury drops, we can ignore the usual electrokinetic effects since the surface velocity itself is much larger than the electrokinetic velocity discontinuity discussed in Section 9.1. Instead, we treat the mercury drop as an ideally polarizable electrode, where the surface tension varies with the local electrode potential on the drop. These variations of surface tension serve to propel the drop through the solution in the electrophoretic case. They can also affect the velocity of fall in a gravitational field in the sedimentation case.

The mechanism and observations of electrocapillary motion were described by Christiansen[1] in 1903. Frumkin and Levich[2-4] presented a detailed theoretical analysis of the phenomena.

## 10.1 DYNAMICS OF INTERFACES

The force balance at an interface is treated in Section 15.3. For a spherical drop, equation 15.14 reads

$$
\tau_{r\theta}' - \tau_{r\theta} + \frac{1}{r_{0}} \frac{\partial\sigma}{\partial\theta} = 0, \tag{10.1}
$$

where $\tau_{r\theta}'$ is the force in the $\theta$ direction exerted on the interface by the fluid within the drop and $-\tau_{r\theta}$ is the force exerted by the fluid outside the drop. The shear stress is related to the velocity derivatives for a Newtonian fluid:

$$
\tau_{r\theta} = -\mu[r \frac{\partial}{\partial r} ( \frac{v_{\theta}}{r} ) + \frac{1}{r} \frac{\partial v_{r}}{\partial\theta} ]. \tag{10.2}
$$

Surface-tension-driven flows can lead to a variety of interesting phenomena. The surface tension generally depends on the composition of the solution near the interface. In mass-transfer studies, nonuniformities of surface tension can develop, resulting in what is called interfacial turbulence.[5,6] In the Marangoni effect, a nonuniform surface tension arises from differential evaporation of the components of the solution. In the fall of a drop in a solution with surface-active agents, nonuniformities of surface tension can hinder the internal circulation, so that the drop falls like a solid sphere.[7,8] Similar circumstances can hinder the formation of ripples on a falling liquid film.

In the electrocapillary motion of mercury drops, the surface tension can vary due to the nonuniform potential in the solution. This can produce a motion, like electrophoresis, if there is an applied electric field, or it can hinder the fall of drops in a manner similar to the surface-active agents referred to above. Electrocapillary motion can also lead to some maxima observed in polarographic currents with a dropping mercury electrode.[9,10]

If proper account is taken of the variation of surface tension at a fluid-fluid interface, the concept of the surface viscosity becomes of dubious value.

## 10.2 ELECTROCAPILLARY MOTION OF MERCURY DROPS

The electrocapillary motion of mercury drops in an external electric field is very similar to the electrophoretic motion of solid particles treated in Section 9.3. The velocity distribution outside the drop is again given by equations 9.58 and 9.59, so that

$$
v_{\theta} = - \frac{3}{2} v_{\infty}\sin \theta at r = r_{0} \tag{10.3}
$$

and

$$
\tau_{r\theta} = - \frac{3\mu v_{\infty}}{r_{0}} \sin \theta at r = r_{0}. \tag{10.4}
$$

Since the interface as a whole now moves, the surface current density is

$$
j_{s} = -qv_{\theta} at r = r_{0}, \tag{10.5}
$$

with -q being the charge density on the solution side of the double layer. We take $q$ to be essentially constant over the surface of the drop so that the surface divergence is

$$
\nabla_{s}\cdot\mathbf{j}_{s} = \frac{3qv_{\infty}}{r_{0}} \cos \theta. \tag{10.6}
$$

For an ideally polarizable drop, the current entering and leaving the surface cannot come from within the drop. Consequently, the current comes from the electrolytic solution, and equation 9.57 applies:

$$
\frac{\partial\Phi}{\partial r} = \frac{3qv_{\infty}}{r_{0}\kappa} \cos \theta atr = r_{0}. \tag{10.7}
$$

This forms one of the boundary conditions for Laplace’s equation, the other being the uniform field far from the drop. Consequently, the potential in the solution outside the drop is again given by equation 9.64, where now

$$
A = \frac{3qv_{\infty}}{2r_{0}\kappa E_{\infty}} . \tag{10.8}
$$

The velocity distribution inside the drop is

$$
v_{r}' = \frac{3}{2} ( \frac{r^{2}}{r_{0}^{2}} - 1)v_{\infty}\cos \theta, \tag{10.9}
$$

$$
v_{\theta}' = - \frac{3}{2} (2 \frac{r^{2}}{r_{0}^{2}} - 1)v_{\infty}\sin \theta. \tag{10.10}
$$

This is not an exact solution of the Navier-Stokes equation. It is a solution of the approximate form of the equation of motion for creeping flow. Equations 10.9 and 10.10 yield

$$
\tau_{r\theta}' = \frac{9}{2} \frac{\mu'v_{\infty}}{r_{0}} \sin \theta at r = r_{0}. \tag{10.11}
$$

The motion of the surface also creates a surface current density on the metal side of the double layer. However, this current can easily be supplied from within the drop because of the high conductivity of the metal, and the potential in the drop remains uniform. Consequently, the Lippmann equation 7.26 allows the variation in surface tension to be related to the variation of the potential in the solution near the drop:

$$
\frac{\partial\sigma}{\partial\theta} = -q \frac{\partial U}{\partial\theta} = q \frac{\partial\Phi}{\partial\theta} at r = r_{0}. \tag{10.12}
$$

With equation 9.64, we have

$$
\frac{\partial\sigma}{\partial\theta} = qr_{0}E_{\infty}( \frac{3}{2} + A)\sin \theta. \tag{10.13}
$$

Finally, substitution of equations 10.4, 10.8, 10.11, and 10.13 into the force balance equation 10.1 allows us to determine the velocity $v_{\infty}$ in terms of the electric field $E_{\infty}$:

$$
v_{\infty} = \frac{-qE_{\infty}r_{0}}{2\mu + 3\mu' + \frac{q^{2}}{\kappa}} . \tag{10.14}
$$

As in the case of equations 9.67 and 9.68, a positively charged drop moves in the direction of the electric field, $v_{\infty}$ being the velocity of the fluid with respect to the particle.

Levich[11] cites from the Russian literature examples of the experimental verification of equation 10.14. This can be done with some thoroughness, since it is possible to vary the surface charge on the drop (see Figure 7.9). One notices that the velocity in equation 10.14 can be larger than the usual electrophoretic velocities given by equation 9.67 or 9.68 by a factor of the order of $r_{0}/\lambda$. Again in contrast to equation 9.67, the last term in the denominator of equation 10.14 generally is not negligible, and in media of low conductivity the velocity of electrocapillary motion can be small.

The charge in the double layer is the origin of the electrocapillary motion and gives rise to the numerator in equation 10.14. The tangential electric field produces a variation in surface tension that propels the drop (see equation 10.12). However, if the double layer has too great an ability to carry a surface current compared to the bulk solution, it can reduce the tangential electric field and hence the variation of surface tension around the drop. This will lower the velocity of electrophoretic motion, as represented by the last term in the denominator of equation 10.14.

## 10.3 SEDIMENTATION POTENTIALS FOR FALLING MERCURY DROPS

Mercury drops falling through an electrolytic solution will establish a sedimentation potential in much the same manner as solid particles, as discussed in Section 9.4. In this case, equation 9.69 is replaced by

$$
E_{z} = \frac{2\pi nv_{\infty}r_{0}^{2} \frac{q\mu}{\kappa}}{\mu + \mu' + \frac{q^{2}}{3\kappa}} , \tag{10.15}
$$

where $E_{z}$ is in the direction opposite to the velocity $v_{\infty}$ of the particles. The velocity of fall of the drops is now given by

$$
v_{\infty} = \frac{2(\rho' - \rho)gr_{0}^{2}}{3\mu} \frac{\mu + \mu' + \frac{q^{2}}{3\kappa}}{2\mu + 3\mu' + \frac{q^{2}}{\kappa}} . \tag{10.16}
$$

Now, both the sedimentation potential and the velocity of fall are subject to experimental verification, as presented by Levich.[12] For large values of $q^{2}/\kappa$, the drop falls like a solid particle according to Stokes’s law:

$$
v_{\infty} = \frac{2(\rho' - \rho)gr_{0}^{2}}{9\mu} . \tag{10.17}
$$

The motion of the charge in the double layer then establishes a potential distribution around the drop that determines the variation of surface tension so as to retard strongly the motion of the surface. For a small surface charge, on the other hand, the internal circulation of the drop is not retarded, and it falls with the somewhat larger velocity

$$
v_{\infty} = \frac{2(\rho' - \rho)gr_{0}^{2}}{3\mu} \frac{\mu + \mu'}{2\mu + 3\mu'} . \tag{10.18}
$$

For a small viscosity $\mu'$ of the drop compared to the viscosity $\mu$ of the solution, this velocity can be 50% larger than the Stokes velocity.

The sedimentation potential for falling drops is much greater than that given by equation 9.69 for solid particles, by a factor of order $r_{0}/\lambda$. The terms involving $q^{2}/\kappa$ in the denominator in equations 10.15 and 10.16 are, in general, not negligible, in contrast to the corresponding terms in equations 9.69 and 9.70.

## NOTATION

- $E_{\infty}$ electric field far from the drop, $\text{V/cm}$

- $g$ magnitude of the gravitational acceleration, $cm/s^{2}$

- $j_{s}$ surface current density, $\text{A/cm}$

- $n$ number of drops per unit volume of the system, $cm^{-3}$

- $q$ surface charge density on the mercury side of the double layer, $C/cm^{2}$

- $r$ radial distance from the center of the drop, $\text{cm}$

- $r_{0}$ radius of the mercury drop, $\text{cm}$

- $U$ electrode potential, $V$

- $v_{r}$ velocity in the $r$ direction, $\text{cm/s}$

- $v_{\theta}$ velocity in the $\theta$ direction, $\text{cm/s}$

- $v_{\infty}$ velocity far from the drop, $\text{cm/s}$

- $\theta$ angle from the axis of drop motion

- $\kappa$ solution conductivity, $\text{S/cm}$

- $\lambda$ Debye length, $\text{cm}$

- $\mu$ viscosity, $mPa\cdot s$

- $\rho$ density, $g/cm^{3}$

- $\sigma$ surface tension, $\text{mN/m}$

- $\tau_{r\theta}$ shear stress, $N/cm^{2}$

- $\Phi$ electric potential in the solution, $V$

- Superscript

- ' in the drop

## REFERENCES

1. C. Christiansen, “Kapillarelektrische Bewegungen,” Annalen der Physik, ser. 4, 12 (1903), 1072-1079.

2. A. Frumkin and $B$. Levich, “The Motion of Solid and Liquid Metallic Bodies in Solutions of Electrolytes. I,” Acta Physicochimica URSS, 20 (1945), 769-808.

3. A. Frumkin and $B$. Levich, “The Motion of Solid and Liquid Metallic Bodies in Solutions of Electrolytes. II.

Motion in the Field of Gravity.” Acta Physicochimica URSS, 2I (1946), 193-212.

4. $V$. Levich, “Dvizhenie tverdykh $i$ zhidkikh metallicheskikh chastits $v$ rastvorakh elektrolitov. III. Obshchaya teoriya,” Zhumal Fizicheskoi Khimii, 21 (1947), 689-701.

5. Thomas $K$. Sherwood and James C. Wei, “Interfacial Phenomena in Liquid Extraction,” Industrial and Engineering Chemistry, 49 (1957), 1030-1034.

6. C. $V$. Sternling and $L. E$. Scriven, “Interfacial Turbulence: Hydrodynamic Stability and Marangoni Effect,” AIChE Journal, 5 (1959), 514-523.

7. A. Frumkin and $V$. Levich, “O vliyanii poverkhnostno-aktivnykh veshchestv na dvizhenie na granitse zhidkikh sred,” Zhurnal Fizicheskoi Khimii, 21 (1947), 1183-1204.

8. John Newman, “Retardation of falling drops,” Chemical Engineering Science, 22 (1967), 83-85.

9. A. Frumkin and $B$. Bruns, “Über Maxima der Polarisationskurven von Quecksilberkathoden,” Acta Physicochimica URSS, $I$ (1934), 232-246.

10. A. Frumkin and $V$. Levich, “Dvizhenie tverdykh $i$ zhedkikh metallicheskikh chastits $v$ rastvorakh elektrolitov.

$IV$. Maksimumy na krivy tok-napryazhenie kapel’ nogo elektroda,” Zhumal Fizicheskoi Khimii, 21 (1947), 1335-1349.

11. Veniamin $G$. Levich, Physiecochemical Hydrodynamics, Section 10.1 (Englewood Cliffs, NJ: Prentice-Hall, 1962).

12. Ibid., Sections 10.2 and 10.3.

## PART C

TRANSPORT PROCESSES IN ELECTROLYTIC SOLUTIONS Frequently, the rate of an electrochemical process is governed by the transport of a reactant species to the electrode surface by diffusion and convection. In other processes, the ohmic potential drop in the solution is decisive. This part of the book treats the transport processes, migration and diffusion, in electrolytic solutions from a descriptive point of view. For example, it is recognized that electric conduction is a manifestation of the movement of charged species, but the quantitative characterization of conduction in terms of the molecular properties of the species is not considered vital. Engineering applications do not require values of transport properties predicted from molecular theory if measured values are available.

Basic diffusion laws for dilute solutions are presented in Chapter 11 and are modified for concentrated solutions in Chapter 12. The dilute-solution theory has been applied fruitfully to many electrochemical problems; it is adequate for approximate analysis. It is more or less familiar to all electrochemists. Nevertheless, a careful definition of transport properties requires modifications of that theory except at infinite dilution. Furthermore, there are questions for which the dilute-solution theory promotes circular or incorrect reasoning. A classic example is the question of liquid-junction potentials and individual ionic activity coefficients. Such questions can be clarified or avoided in the theory for concentrated solutions.

One should be aware that the consequences of dilute-solution theory developed in Chapter 11 are subject to qualification or reinterpretation as a result of the theory of concentrated solutions. It is not always indicated in the text whether a particular result has a strong analogy or is of little meaning in the concentrated-solution theory.

Thermal effects and transport properties are developed in Chapters 13 and 14. The fluid mechanics necessary to calculate the convective velocity is introduced in Chapter 15.

Transport equations are given in vector notation for generality and brevity. A short statement of the information needed to comprehend such equations is found in Appendix $B$.

Chapters 11 and 12 are taken largely from J. Newman, “Transport Processes in Electrolytic Solutions,” in C. W. Tobias, Advances in Electrochemistry and Electrochemical Engineering, Vol. 5; copyright ©1967 by John Wiley & Sons, Inc., and reprinted by permission.
