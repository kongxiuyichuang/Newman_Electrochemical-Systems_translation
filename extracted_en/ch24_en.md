# Chapter 24: Impedance

IMPEDANCE One can learn a lot about a system at equilibrium by perturbing it slightly from equilibrium and studying how it returns to equilibrium. The analysis becomes much simpler for a disturbance applied steadily at a single frequency, with the experiment repeated at different frequencies ranging from very low to very high. Different phenomena become important at different frequencies. Electrochemical systems are easy to study because it is easy to vary the electrode potential in a sinusoidal manner and electronic equipment is readily available to apply the signal and to analyze the system response.

The amplitude of the sine wave determines the smallness of the disturbance. At small amplitudes, the system behaves linearly, and one frequency does not interfere with another.

One way to proceed is with equivalent circuits, studied in electronics. The principal elements are resistors, capacitors, and inductors, although power sources can be added. Figure 24.1 is a rectifier designed to convert an alternating power source into a direct-current source. The rectifier allows current to flow only in the direction of the arrow. For the full-wave rectifier shown, the current flows in one direction, but it has a ripple, made up of many frequencies, as shown in Figure 24.2.

Better filtering can be obtained by making a more complicated network of inductors, capacitors, and resistors. However, the object here is not to design rectifier systems, but rather to introduce these current elements and the concept of the equivalent circuit.

The imagination of the investigator can be applied to create an equivalent circuit which represents the physical attributes of the system being studied. However, a better way to proceed is to write down complicated governing physical and chemical laws which describe what is going on. These are basically the laws of thermodynamics, electrochemical and chemical kinetics, and transport phenomena which constitute Parts A, $B$, and C of this book. This is the way to construct a system model for steady or transient processes based on physical principles. It is a straightforward process to construct an impedance model by linearizing the more complete model. There is probably no limit to the complexity of the physical model which can be treated. This chapter covers several systems, including:

1. A disk electrode like that shown in Figure 18.4 with an insulating plane surrounding the disk electrode and with a counterelectrode far away. For the first example, it is assumed that the electrolytic solution is so well stirred that it has no concentration gradients. This solution acts like a resistor, but constitutes a distributed-parameter system-all parts of the electrode are not $^{©2021JohnWiley&Sons,Inc.Published2021byJohnWiley&Sons,Inc.}$ 517 equivalent because some parts can send current more easily to the distant counterelectrode.

![Figure 24.1: Equivalent circuit with, from left to right, a power source, a rectifier, a capacitor, a resistor, an inductor, another capacitor, and a DC output.](images/Figure_24_1.png)

![Figure 24.2: Wave forms, with, from top to bottom, a 60-Hz sinusoidal alternating current (AC), direct current (DC) after half-wave rectification, DC after full-wave rectification, and DC at the outlet after some filtering.](images/Figure_24_2.png)

The surface phenomena (covered in Chapters 7 and 8) are simplified to linear kinetics with a double-layer capacitance. An equivalent circuit for the interface is represented in Figure 24.3.

The resistor represents the electrode kinetics (by means of linear kinetics, see equation 8.7), and the capacitor represents the double layer, with a constant capacitance. For very fast kinetics, the resistance would be zero. The system is already linear, but the elements are not simply connected. Current flows from all parts of the electrode, through the electrolytic solution, and to the counterelectrode.[1]

2. A second example has a rotating disk electrode, but now with fluid flow and concentration gradients added. Steady behavior is treated in Chapter 21. However, this example also treats the situation where the rotation speed can vary sinusoidally, but with a small amplitude of variation.

There are three levels of complexity, treatment of the hydrodynamic velocity profile with AC oscillation, treatment of the concentration profile(s) in this hydrodynamic flow, and treatment of the interface with its kinetics and double-layer capacitance.[2]

![Figure 24.3: Equivalent circuit of the interface, showing a resistor for electrochemical kinetics in parallel with a capacitor for the double-layer capacity.](images/Figure_24_3.png)

3. Chapter 22 treats porous electrodes with various levels of complexity. This has major applications in electrochemical energy storage (batteries). A complicated computer program (called dualfoil on the website http://www.cchem.berkeley.edu/jsngrp/) is available to treat discharge and cycling of lithium and lithium-ion and nickel/metal-hydride batteries. Again, it is straightforward to convert this program (based on detailed physical laws) to an impedance program.[3] (This has already been done, on the same website.)

To meet the requirements of starting with a steady state, the AC disturbance should be applied to the battery at open-circuit. However, it is evident that the impedance results are meaningful at frequencies where the battery, through its discharge process, does not change significantly during a single AC cycle. Such limitations also apply to impedance modeling of corroding systems or any system which eventually degrades.

The general procedure, or the key, for this form of impedance modeling is to represent all physical quantities (appearing in the physical model) as a sum of a steady part and a sinusoidally varying part. For the rotation speed $\Omega$ of the disk

$$
\Omega = \Omega+ \Delta\Omega Re{\exp (j\omega t)}, \tag{24.1}
$$

where $\omega$ is the angular frequency of the variation which is superposed on the steady rotation speed $\Omega$ and $j$ is the square root of -1. Thus, there is a frequency of rotation and a frequency of the superposed variation. Because the system is linear due to the small amplitude $\Delta\Omega$ of the disturbance, all parts of the system will vary with the same frequency $\omega$. Thus, for example, the potential at any point in the solution is

$$
\Phi = \Phi(r,z) + Re{\Phi\tilde(r, z)\exp (j\omega t)}. \tag{24.2}
$$

$\Phi\tilde$ is in general a complex quantity depending on position. This complex formulation is easier to handle than an equally valid but more cumbersome treatment where the amplitude and phase angle for any quantity are calculated as functions of position. A quantity like $\Phi$ remains real even though $\Phi\tilde$ is complex; that is the reason for taking the real part in equation 24.1.

Because the system is linear, only one frequency $\omega$ need be handled at a time. The amplitude $\Delta\Omega$ of the disturbance is kept small so that the system can be linearized around a steady state. In some cases, one can have an applied potential that varies as well as a variation in the rotation speed. When both disturbances are kept small, they do not interfere with each other.

## 24.1 FREQUENCY DISPERSION AT A DISK ELECTRODE

The physical model for the disk electrode embedded in an insulating plane is based on Chapters 7, 8, and 18. The potential in the solution satisfies Laplace’s equation

$$
\nabla^{2}\Phi = 0. \tag{24.3}
$$

Far from the disk electrode, the potential is taken to be zero.

$$
\Phi \rightarrow 0 as r^{2} + z^{2} \rightarrow \infty, \tag{24.4}
$$

where $r$ and $z$ are cylindrical coordinates. On the insulating plane, the normal component of the potential gradient is zero.

$$
\frac{\partial\Phi}{\partial z} = 0 at z = 0, r > r_{0}. \tag{24.5}
$$

On the electrode itself, the normal component of the current density relates to the potential, with kinetic and capacitive components.

$$
i_{n} = -\kappa \frac{\partial\Phi}{\partial z} = C \frac{d(V - \Phi_{0})}{dt} + (\alpha_{a} + \alpha_{c}) \frac{i_{0}F}{RT} (V - \Phi_{0}) at z = 0, r < r \tag{24.6}
$$

The kinetic part is already linearized from a more general Butler-Volmer equation.

As stated in the preceding section, all variables, such as $i_{n}, \Phi$, and $V$ need to be regarded as the real parts of complex variables, such as

$$
V = V + Re{̃V \exp (j\omega t)}. \tag{24.7}
$$

To obtain the AC problem, substitute equation 24.2 into equations 24.3 through 24.6. Thus $t$ is replaced by $\omega$, and $\omega$ has only one value at a time. Each equation in the physical model produces three equations in the impedance model, one for the steady problem (exemplified by $\Phi$ and treated in Section 18.3) and one each for the real and imaginary parts of the transient equations. Cancel $exp(j\omega t)$ from the latter.

For example, substitution into equation 24.6 gives (all at $z = 0$ and $r < r_{0}$)

$$
i_{n} = -\kappa \frac{\partial\Phi}{\partial z} = (\alpha_{a} + \alpha_{c}) \frac{i_{0}F}{RT} (V - \Phi_{0}), \tag{24.8}
$$

and

$$
i_{n} = -\kappa \frac{\partial\Phi\tilde}{\partial z} = j\omega C(Ṽ -̃ \Phi_{0}) + (\alpha_{a} + \alpha_{c}) \frac{i_{0}F}{RT} (Ṽ -̃ \Phi_{0}). \tag{24.9}
$$

Time derivatives in the physical problem are replaced by $j\omega$ times the complex parts of the variables. The real and imaginary parts of the last equation show that the real part of C(Ṽ -̃ $\Phi_{0}$) appears in the imaginary equation, and the imaginary part of C(Ṽ -̃ $\Phi_{0}$) appears in the real equation. Thus, these two equations are coupled.

The steady part is just like the steady part solved already in Section 18.3, and the current distribution on the disk is shown in Figure 18.5. With the original Butler-Volmer equation 16.10, the steady problem would be nonlinear, and the current distributions on the disk electrode for Tafel kinetics are in Figure 18.6. As an exercise for the student, formulate the impedance problem for Butler-Volmer kinetics (but keeping equations 24.3 through 24.5), develop the treatment of Section 18.3 for the steady part of the problem, but also linearize equation 24.6 or its generalization around the steady solution and arrive at an AC problem that is still linear. (See Problem 24.1.)

Solving the AC problem is still relatively straightforward. The governing differential equation comes from equation 24.3. For this geometry of the disk electrode there are three mathematical techniques which apply.[4] Separation of variables is generally used. Hankel transforms and a superposition integral are two other methods. Impedance problems usually yield to the same solution methods used in solving the steady part of the problem. Although the impedance problem is linear, it requires the solution for the steady part of the problem.

The main result from this analysis is the impedance of the system comprising the disk electrode and the solution. The problem does not usually require the detailed profiles of the real and imaginary parts of the potential in the solution, and probably not even the complex distribution of̃ $i_{n}$ on the electrode. The complex impedance of the system can be defined as

$$
Z =̃ V/Ĩ = R_{eff} + \frac{1}{j\omega\pi r_{0}^{2}C_{eff}} , \tag{24.10}
$$

which can be thought of as a series connection of the resistance $R_{eff}$ and a capacitance of $\pi r_{0}^{2}C_{eff}$ . $R_{eff}$ includes the solution resistance and also any contribution from the kinetics at the interface. $C_{eff}$ has the units ($F/m^{2}$) of a double-layer capacitance. However, $R_{eff}$ and $C_{eff}$ are best thought of as effective values which reflect what is happening due to the kinetics, double-layer capacitance, and the solution resistance, but taking into account the complex geometric relationship of the interface and the electrolytic solution. To get the result requires the analysis. $R_{eff}$ and $C_{eff}$ generally depend on the frequency $\omega$. Therefore, they do not represent simple resistive and capacitive elements.

Dimensionless groups can express how $4\kappa r_{0}R_{eff}$ and $C/C_{eff}$ depend on $\Omega = \omega Cr_{0}/\kappa$ and J $= (\alpha_{a} + \alpha_{c})i_{0}Fr_{0}/RT\kappa$. The first is the resistance of the system divided by the resistance $1/4\kappa r_{0}$ for the primary current distribution (see equation 18.9). The second is the double-layer capacity C divided by the effective value. These depend, for linear kinetics, on the parameter J defined in Section 18.3 and the dimensionless frequency $\Omega = \omega Cr_{0}/\kappa$.

When J is zero, there is no electrochemical reaction. Then, at low frequency the double-layer capacity is the main impediment to current flow, there is a uniform, but capacitive current density, $C/C_{eff} = 1$, and $4\kappa r_{0}R_{eff}$ is 1.081, the value corresponding to resistance with a uniform current density. At high frequency, the current density on the disk approaches a primary distribution, $4\kappa r_{0}R_{eff}$ becomes 1, and $C/C_{eff}$ approaches infinity. With a primary distribution, any impediment to current flow lies entirely within the solution.

When J is nonzero, the low-frequency behavior approaches that of the secondary current distribution discussed in Section 18.3. The current distribution becomes that given in Figure 18.5. $C/C_{eff}$ becomes zero, and $4\kappa r_{0}R_{eff}$ approaches the value given by the appropriate value of J. At high frequencies, the capacitive current density again approaches the primary distribution, $4\kappa r_{0}R_{eff}$ approaches 1, and $C/C_{eff}$ goes to infinity, much as it did when J was zero.

When the primary current distribution is approached, the current density becomes very large in a small region near the edge of the disk, as given by equation 18.8 and shown as the limit on Figure 18.5 as J becomes infinite. Reference [1] carries out a singular-perturbation analysis for large values of $\omega Cr_{0}/\kappa$, treating separately the edge region of the disk and the region away from the edge. Thereby it arrives at the asymptotic behavior

$$
C/C_{eff} \rightarrow 0.563 + 0.25 \ln (\Omega) as \Omega \rightarrow \infty. \tag{24.11}
$$

This asymptote and some calculated values for finite values of $\omega Cr_{0}/\kappa$ are shown in Figure 24.4.

A similar system is treated by Nis¸anciog˘lu and Newman[5] where a constant current or potential is applied to the disk electrode. They show how the distributions change from a primary distribution, particularly at short times. They also treat the steady problem at large exchange current densities. Smyrl and Newman[6] look at high current densities where Tafel kinetics is a valid approximation to the Butler-Volmer equation. Tribollet et al.[8] describe a method for measuring the diffusion coefficient of a reacting species from impedance data in the low-frequency range.

![Figure 24.4: Frequency dependence of apparent capacity on a smooth disk in the absence of faradaic reactions.](images/Figure_24_4.png)

## 24.2 MODULATED FLOW WITH A DISK ELECTRODE

Fluid flow to a rotating disk is treated in Section 15.4. It is a complex flow, having a swirling motion somewhat like a tornado. The rotating disk drags adjacent layers of fluid with it, in an angular direction. The centripetal force of this flow creates a radial flow away from the axis. An axial flow toward the disk arises to replace the fluid flowing radially outward. This flow is of interest in many applications because it can be calculated accurately and the flow toward the disk depends only on the distance from the disk and is independent of the radial and angular directions. This provides a means for measuring diffusion coefficients and for studying the kinetics of heterogeneous reactions.

Tokuda et al.[7] propose a then new impedance technique whereby the rotation speed of the disk is driven with a small perturbation, as in equation 24.1. The variation in the angular velocity can cause variations of the current or potential, which are also periodic and can be measured easily. The original theory treats the flow as quasisteady at the instantaneous rotation speed, a procedure which gives good results at low values of $p = \omega/\Omega$, but at higher values discrepancies between theory and experiment become apparent. This problem can be addressed by the method describes so far in this chapter.

Fluid flow.-Section 15.4 describes how the von Kármán transformation permits the governing hydrodynamic equations to be reduced to four ordinary differential equations in the distance $z$ from the disk. It turns out that the transient flow with a sinusoidal variation of the rotation speed $\Omega$ can still be reduced to ordinary differential equations by the von Kármán transformation, but now with inclusion of appropriate derivatives of the velocities with respect to time. Treatment of all variables, such as $v_{r}$, $v_{\theta}$ , $v_{z}$, and the dynamic pressure P, demonstrates the power of the impedance approach. Expansion in the parameter $\Delta\Omega/\Omega$ gives, in addition to the four steady equations 15.26, four complex equations for the perturbations in the velocity and the dynamic pressure. The latter equations yield eight equations for the real and imaginary parts.

The boundary conditions 15.17 are treated the same way, with the replacement of $\Omega$ by equation 24.1. The resulting ordinary differential equations for the perturbation quantities are linear and coupled and are solved by the technique detailed in Appendix C of this book. These equations also involve the functions for the steady velocity which were obtained by solving the nonlinear equations

15.26 (with the boundary conditions 15.27) as discussed in Section 15.4. See also Figure 15.2 and Problem 24.2.

For the subsequent parts of the problem, it is most useful to have the velocity profiles, or particularly that for $v_{z}$, close to the disk, since the diffusion layer is generally thin for the systems at high Schmidt numbers, Sc, encountered in electrochemical systems (see Sections 17.5 and 17.6). The necessary information can be found in the original reference.[2]

Mass-transport application.-The concentration of the critical species in the diffusion layer is governed by the unsteady equation of convective diffusion 17.2.

$$
\frac{\partial c_{i}}{\partial t} + v_{z} \frac{\partial c_{i}}{\partial z} = D_{i} \frac{\partial^{2}c_{i}}{\partial z^{2}} . \tag{24.12}
$$

This is appropriate for a solution with a lot of supporting electrolyte. It could also apply to a binary electrolyte (see equation 11.21). $v_{z}$ is assumed to be known and given by the preceding analysis. It is assumed that the disk is uniformly accessible, since $v_{z}$ is independent of $r$, and therefore $i_{n}$ is uniform and $c_{i}$ depends only on $z$. Thus the radial dependence of the potential $\Phi$ is ignored. See Chapter 21.

Equation 24.12 is linear in $c_{i}$, but it is nonlinear in the amplitude of the perturbation since both $v_{z}$ and $c_{i}$ have AC parts. Therefore, after linearization, the AC part of the problem reads

$$
j\omegãc_{i} + v_{z} \frac{\partial̃c_{i}}{\partial z} +̃ v_{z} \frac{\partial c_{i}}{\partial z} = D_{i} \frac{\partial^{2}̃c_{i}}{\partial z^{2}} . \tag{24.13}
$$

$c_{i}$ is determined as in Chapter 17. $i_{n}$ can be between zero and the limiting current density. The boundary conditions for̃ $c_{i}$ are taken to be

$$
c_{i} =̃ c_{i,0} at z = 0 and c_{i} \rightarrow 0 as z \rightarrow \infty. \tag{24.14}
$$

The objective of this subsection is to relatẽ $c_{i,0}$ to $\partial̃c_{i}/\partial z|_{z=0}$, so that the next subsection can address the interface and the hydrodynamic impedance.

√ The parameters involved have already been reduced by using the variable ς $= z \Omega/\nu$, which is essentially the axial distance $z$ divided by the thickness of the hydrodynamic boundary layer. The differential equation introduces the diffusion coefficient, and therefore the Schmidt number Sc $= \nu/D_{i}$ becomes a parameter. For the mass-transfer problem, it is convenient to replace $\zeta$ with

$$
\xi = ς( \frac{a\nu}{3D_{i}} )^{1/3}, \tag{24.15}
$$

which is in essence the ratio of $z$ to the diffusion-layer thickness (compare Problem 17.3). Thus $c_{i}$ depends on $c_{i,\infty} - c_{i,0}$, Sc, and $\xi$.

Since equation 24.13 is linear iñ $c_{i}$, one can determine first the solution of the homogeneous equation (i.e., without the term with $c_{i}$). This is termed the convective Warburg problem, which has been addressed in the literature. One homogeneous solution is called $\theta(\xi$, Sc). Then one can obtain a particular solution of the nonhomogeneous equation by reduction in order.

Reference [2] deals with these issues by expressing the result as

$$
\frac{d̃c_{i}}{d\xi} |_{\xi=0} =̃ c_{i,0}\theta'(0) + \frac{\Delta\Omega}{\Omega} \frac{dc_{i}}{d\xi} |_{\xi=0}W, \tag{24.16}
$$

where $\theta' (\xi) = d\theta/d\xi$ and W is a defined quantity. Both $\theta'$ (0) and W depend on Sc and $p = \omega/\Omega$ and are tabulated in Ref. [2]. This relationship betweeñ $c_{i,0}$ and $d̃c_{i}/d\xi|_{\xi=0}$ is necessary for unravelling the interfacial behavior, in the third part of the problem.

Electrochemical application.-The specifics of the behavior at the interface have not yet been introduced. Reference [2] utilizes an electrochemical redox reaction of ferricyanide and ferrocyanide

$$
Fe(CN)_{6}^{-3} + e^{-} \rightarrow Fe(CN)_{6}^{-4} \tag{24.17}
$$

as well as a double-layer capacity. The reaction itself is reasonably facile, and the system is well studied, including transport properties of the solution. The steady part of the current density could be anywhere between the anodic and cathodic limiting currents.

To do the problem right at this point would require solving first for the steady concentration profiles with the assumption of a large excess of supporting electrolyte. The concentration of the two minor ions at the surface ($z = 0$) as well as the double-layer capacitance C would be determined for the steady current.

These steady results provide the background for the hydrodynamic modulation. The boundary condition on the surface could be written as

$$
i_{n} = i_{f} + i_{c}, \tag{24.18}
$$

where

$$
i_{f} = i_{0}[ \frac{c_{4,0}}{c_{4,\infty}} \exp ( \frac{\alpha_{a}F\eta}{RT} ) - \frac{c_{3,0}}{c_{3,\infty}} \exp ( \frac{-\alpha_{c}F\eta}{RT} )] \tag{24.19}
$$

and

$$
i_{c} = C \frac{d(V - \Phi_{0})}{dt} \tag{24.20}
$$

are the faradaic and capacitive parts of the total current density at the electrode surface. The total overpotential $\eta$ is the sum of the surface and concentration overpotentials; see Problem 20.4 and equation 21.4.

$$
\eta = V - \Phi_{0} - U_{\infty}, \tag{24.21}
$$

where $U_{\infty}$ is the open-circuit potential for the reaction at the bulk conditions and $\Phi_{0}$ is the potential in the bulk of the solution extrapolated to the surface as though there were no concentration variations. ($\Phi_{0}$ would have got a tilde over it, as in Chapter 21, but this would have caused confusion with the tilde denoting AC quantities disturbed from steady values.) Equation 24.19 permits reaction orders of the product and reactant ions to be shown explicitly and permits $i_{0}$ and $U_{\infty}$ to be constants, because they are evaluated at the (steady) bulk concentrations. Its use should be restricted to solutions with an excess of supporting electrolyte. The authors of Ref. [2] include an $i_{n}R$ term, in case there is some solution resistance included in the measurement of $V$ relative to $\Phi_{0}$.

The ability to distinguish between faradaic and capacitive current, as in equation 24.18, has been questioned. See the discussion of Refs. [8 to 11] of Chapter 8, two paragraphs below equation 8.70. This problem needs to be ignored here.

Also among the boundary conditions at the electrode surface is the relationship of the flux densities of the reactant and product ions to the faradaic current density:

$$
-D_{i} \frac{\partial c_{i}}{\partial z} |_{z=0} = - \frac{s_{i}i_{f}}{nF} , \tag{24.22}
$$

where $s_{i}$ and $n$ are the stoichiometric coefficients and number of electrons involved in the single electrode reaction (see equation 16.8).

It is further assumed that $\Phi_{0}$ and $i_{n}$ are uniform over the disk surface. Treating their variation, as in Chapter 21, would be quite complicated. The migration contribution to the flux density in equation 24.22 is also neglected, in harmony with the assumption that there is excess supporting electrolyte, and double-layer adsorption of reactant and product is ignored.

Now that one has stated the boundary condition on the electrode surface and its assumptions, one is ready to proceed in the manner of this chapter, namely to substitute equation 24.2 for any variables, linearize all relevant equations, and identify the steady and AC parts of these equations. This involves $c_{i,0}$ and $d̃c_{i}/dz|_{z=0}$; the relationship of these two quantities to each other and the hydrodynamic and convective diffusion was developed in the preceding subsection (see equation 24.16).

There have been some essential approximations here, such as ignoring radial variation of $\Phi_{0}$. Some other approximations have been adopted for experimental verification of the theory of hydrodynamic modulation. These include use of a supporting electrolyte and adoption of a single electrochemical reaction. A high level of complexity can still be included. To verify the theory and bring out some of the essence, one can treat a facile reaction like the ferricyanide/ferrocyanide reaction so that the surface overpotential is negligible compared to the concentration overpotential.

In this section, it is the disk rotation speed that is modulated. One could also modulate either the electrode potential or the current (even at a different frequency). Here potentiostatic control is taken to mean that̃ $V = 0$ and one measures the response with̃ $i_{n}$. Galvanostatic control is taken to mean that̃ $i_{n} = 0$ and one measures the response with̃ $V$. Here, there are two species involved in the electrochemical reaction. One can focus on one of these by operating with the steady electrode potential set very positive or very negative. Figure 24.5 shows the measured response in galvanostatic control at half the limiting current. Part A shows the phase angle of the response, and Part $B$ shows the amplitude of the response divided by that at a very low frequency. It is remarkable that the theory electrolyte is $1\,\text{M}$ KCl, Sc $= 1200, \Omega = 120\,\text{rpm}$. (a) phase shift versus dimensionless frequency, (b) normalized amplitude versus dimensionless frequency.

![Figure 24.5: Comparison between the theoretical curve from equation 24.23 and the experimental data in galvanostatic mode. The data were obtained with the Fe(CN)-63/Fe(CN)-64 system at in = 0.5 ilim. Supporting](images/Figure_24_5.png)

and the experiment can follow each other through a decrease of the amplitude by a factor of 2000. The equation used to represent the theory is

$$
\frac{V}{\Delta\Omega} = - \frac{i}{\Omega} \frac{}{} Z_{D}W, \tag{24.23}
$$

where

$$
Z_{D} = \frac{-RT}{(nF)^{2}} \sum_{i=3}^{4} \frac{s_{i}^{2}\delta_{i}}{c_{i,0}D_{i}\theta_{i}'(0)} \tag{24.24}
$$

is the diffusion or convective Warburg impedance approximated for fast kinetics and W and $Z_{D}$ are evaluated as though the two diffusion coefficients were equal.

$$
\delta_{i} =^{√} \frac{\nu}{\Omega} \frac{}{} ( \frac{3D_{i}}{a\nu} )^{1/3}. \tag{24.25}
$$

## 24.3 POROUS ELECTRODES FOR BATTERIES

Battery systems typically utilize porous electrodes to facilitate contact between the solid phase and the electrolytic solution (see Chapter 22). Electrochemical reactions provide the energy for battery discharge but result in changes in the composition and possibly morphology. In addition, there can be double-layer charging and temperature changes and heat transfer. Models of batteries range from simple equivalent circuits to descriptions of the chemical and physical processes, including thermal effects. The message of this chapter is that almost any model designed to describe battery discharge and degradation can be modified slightly to handle impedance phenomena. (The impedance is frequently done with a disturbance around open-circuit in order to avoid problems with the conditions for the Kramers-Kronig relation, as developed in the next section.)

Impedance testing is relatively nonintrusive and can reveal a lot about the battery and its properties without destroying the battery. Such data are best interpreted with a fairly complete physical and chemical model because the changes in the response can be related to specific factors in the model. Another use of impedance measurements is to detect and interpret changes in the battery with age, and this applies to corroding and degrading systems in general. The changes can be detected from the measurements themselves over time, but their interpretation is compromised by using a model of resistors and capacitors which reflects poorly (or in an undefined manner) the actual system.

Models of lithium-ion, nickel/metal hydride, and lead/acid batteries have been developed in some detail, and many features can be incorporated to describe diffusion in solid and solution phases, the stoichiometry of the reactions, simultaneous reactions, etc. By these means the discharge behavior can be reproduced more accurately, understanding is enhanced, and impedance methods can be used. The steps for incorporating the impedance analysis into the model are straightforward. Express all quantities in terms of a steady part and a small AC perturbation as in equation 24.2. Substitute these into the model equations, including any transient terms which could reflect concentration changes, consumption of active material, double-layer charging, and heat generation. Linearize the equations so that they are expressed in terms of a (possibly nonlinear) steady part and a linear AC part. If the nonlinear problem for discharge is solved by iteration over the nonlinearities by a properly quadratically convergent method (see Appendix C), the matrix for the AC part is easily obtainable from the matrix used for solving the discharge behavior. The matrix is made up of four submatrices because there are now real and imaginary parts for each physical quantity treated. The upper left and lower right submatrices are identical to that used in iterating over the nonlinearities and can be thought of as describing how all the real parts affect all the other real parts (the upper left submatrix) and how the imaginary parts affect all the other imaginary parts. The time derivatives generate terms with $j\omega$ as in going from equations 24.6 to 24.9 and populate the other two submatrices and describe how the imaginary parts affect all the real parts, and vice versa.

In running the computer program, one would first solve for the steady part, iterating over nonlinearities as necessary. This steady part is independent of the frequency $\omega$, but if the problem is nonlinear, it will be necessary to use this steady part to solve the linear equations for the AC part. Problem 24.1 should help you understand how this works. Then, always with the same steady part, run through the entire desired frequency range with one frequency after another.

Reference [3] discusses this process in more detail, with examples from lithium-ion batteries. The model treats a binary electrolyte with concentrated-solution theory (see Chapter 12), ohmic potential drop, charge-transfer processes including double-layer charging, surface films, diffusion within spherical particles of active material including multiple diameters and different materials (like $Li_{y}CoO_{2}$ mixed with $Li_{y}Mn_{2}O_{4}$), conservation of charge, and radial diffusion in the pores. (It may be that the impedance analysis has not been updated with respect to some of these features because program modifications are made as the need arises and impedance may not be the focus.)

Figure 22.6 is a complex-impedance plot of the impedance response of a $Li/PEO_{18} LiCF_{3}SO_{3}/Li_{y}TiS_{2}$ system (see Ref. [3] for details) for a number of different values of the solid-phase diffusion coefficient for the $Li_{y}TiS_{2}$ material. The base case uses circles for symbols. Low frequencies start at the upper right and increase toward the lower left, ending up on the real axis. Note the units ($\Omega-cm^{2}$) reflecting the fact that the unit area of the system is what is important in modeling and scale up. Think of this as the potential̃ $V$ divided by the current densitỹ $i_{n}$.

There is a characteristic semicircle in the high-frequency region, related to the kinetics and the capacitance of the interface (see Figure 24.3 and Problem 24.3). Toward the low frequencies, the curves go off to the upper right, reflecting diffusion effects and also the limited capacity of the active material over the potential range of the AC perturbation.

Impedance people learn to recognize certain features on such a complex-impedance plot. However, the plot does not make clear what the frequency is as one follows along a curve. Some information is lost. The alternative is the Bode plot, where the magnitude of the impedance is plotted against the frequency $\omega$, both on a logarithmic scale. On an accompanying plot, the phase angle of the complex number is plotted against the logarithm of the frequency. Figure 24.5 is an example of a Bode plot. All information is clearly shown, but it should be remembered that the angle is the angle on the complex plane of a line drawn from a point to the origin. It is not a tangent to the curve on a complex-impedance plot (Figure 24.6).

Time constants, or characteristic frequencies for different processes (like double-layer capacity versus diffusion), may occur at widely different frequencies; for this reason they may show up in different parts of the diagram. Effects for the two electrodes may show up on top of each other, and it may be difficult to put a reference electrode into a practical cell. The model can help greatly in this regard because one can vary parameters to see where different effects show up on the plots.

Reference [3] looks in more detail at the interesting question of how well one can detect the value of a solid-state diffusion coefficient by looking at the computed impedance spectrum. A specific value is put into the model. Can it be recovered from the results? The paper examines three techniques developed in the literature to test the accuracy one can expect from an experiment. As $D_{s}$ increases, it ceases to be a limiting factor and cannot be recovered accurately from impedance data. However, even at lower values of $D_{s}$ other factors like the finite capacity of the system may obscure the results.

Reference [9] examines how far one can go in representing complicated phenomena by analytic models. The approach is to treat transient diffusion in a single spherical particle and then to add a surface film. The impedance response of a single such particle can be regarded as a building block which is used to construct a porous electrode and eventually a system with two porous electrodes and a separator. The authors find that they can build the complete system and include ohmic potential drop within the pore solution and still retain an analytic solution, but they could not include transient diffusion in the pore solution (a feature which was included in the computer analysis of Ref. [3]).

![Figure 24.6: Dependence of the impedance response on the diffusion coefficient Ds in the positive-electrode material LiyTiS2.](images/Figure_24_6.png)

de Levie[10] presents an early and complete treatment of dispersion effects at rough and porous electrodes. One feature noted is that a porous electrode tends to cut the phase angle by a factor of 2. Reference [3] observes that the computer model did not necessarily show this halving of the phase angle because that model, while including axial diffusion, did not include diffusion in the radial direction or in a direction perpendicular to the pores.

## 24.4 KRAMERS-KRONIG RELATION

Jakšic´ and Newman[11] aim to show the applicability of the Kramers-Kronig (K-K) relations for describing the behavior of impedance, to use these relations for calculating both the effective resistance ($R_{eff}$) and the effective double-layer capacity ($C_{eff}$) in Section 24.1 as functions of frequency, and thus to show the consistency of that theory and results with the K-K relations. The causality principle in physics leads to the result that the impedance of an electrode system is analytic in the lower half of the frequency plane. Consequently, if the simple pole point $\omega_{0} = \omega$ is excluded from the region of integration, the function $(Z(\omega_{0}) - Z_{\infty})/(\omega_{0} - \omega)$ is analytic everywhere within any closed contour C, and the contour integral along C is thereby zero. When part of the contour is a semicircle at infinity, the integral along this semicircle is also zero. These basic features are the main prerequisite for the application of the Kramers-Kronig (K-K) relation.[12-14] Thus, the effective double-layer capacity can be evaluated from the effective resistance, and vice versa, by means of the K-K relations while avoiding difficulties due to the singularity in the integrand.

Integration around the entire contour C leads to[14]

$$
\int_{-\infty}^{\infty} \frac{Z(\omega_{0}) - Z_{\infty} - j\sigma/\omega_{0}}{\omega_{0} - \omega} d\omega_{0} + \pi j[Z(\omega) - Z_{\infty} - j\sigma/\omega] = 0, \tag{24.26}
$$

where the integral is the Cauchy principal value of the integral. The second term results from the Cauchy integral formula for $\omega = \omega_{0}$. The terms in $Z_{\infty}$ and $\sigma$ are included so that the integrand will be well behaved at both zero and infinity. This is necessary even with simple elements like a resistor and a capacitor.

The above equation splits into two Kramers-Kronig relations for the electrode impedance:

$$
Z_{r}(\omega) - Z_{\infty} = \frac{-1}{\pi} \int_{-\infty}^{\infty} \frac{Z_{i}(\omega_{0}) - \sigma/\omega_{0}}{\omega_{0} - \omega} d\omega_{0}, \tag{24.27}
$$

and

$$
Z_{i}(\omega) = \frac{1}{\pi} \int_{-\infty}^{\infty} \frac{Z_{r}(\omega_{0}) - Z_{\infty}}{\omega_{0} - \omega} d\omega_{0} + \frac{\sigma}{\omega} , \tag{24.28}
$$

and recognition that the real and imaginary parts of the impedance are even and odd in the frequency, respectively, allows expressions with integration over positive frequencies.

$$
Z_{r}(\omega) - Z_{\infty} = \frac{-2}{\pi} \int_{0}^{\infty} \frac{\omega_{0}Z_{i}(\omega_{0})}{\omega_{0}^{2} - \omega^{2}} d\omega_{0}, \tag{24.29}
$$

and

$$
Z_{i}(\omega) = \frac{2\omega}{\pi} \int_{0}^{\infty} \frac{Z_{r}(\omega_{0}) - Z_{\infty}}{\omega_{0}^{2} - \omega^{2}} d\omega_{0} + \frac{\sigma}{\omega} . \tag{24.30}
$$

Since the real part of the impedance appears on the left and the imaginary part under the integral in the first equation, this formula permits the real part at a given frequency $\omega$ to be calculated from the imaginary part of the impedance over the entire frequency range. The reverse is true in the second equation. This ability to calculate one quantity from knowledge of another is somewhat analogous to the Gibbs-Duhem equation (see equation 2.36), where the osmotic coefficient can be calculated from data on the activity coefficient (of a single solute), and vice versa. A difference is that the K-K relation is inherently an integral relation, whereas the Gibbs-Duhem relation is a differential relation applying at a point. The K-K relation can act as a consistency check on experimental impedance data, just as the Gibbs-Duhem equation can act as a consistency check on the chemical potentials of two components of a binary system. Similarly, from knowledge of just one of the quantities, you can calculate the other. Both procedures find application in scientific work.

The K-K relation is quite general; it applies to any physical system as long as there is a steady state. It can apply to a fuel cell when operated at a steady state, but a battery under discharge conditions has no steady state. The K-K relation will automatically apply to any physically valid model perturbed around a steady state. Therefore, the analysis in Section 24.1 is valid since it is based on a physical model.

One of the main, hidden, reasons for using equivalent-circuit models may be that they assure that the resulting impedance will satisfy the K-K relation. On the other hand, separate empirical fits of the real and imaginary parts of the impedance would not generally be expected to obey the K-K relation.

There are times, as in the original work of Kramers and Kramer (who worked independently), when one part of the impedance function is easier to measure than the other. Then the K-K relation provides a means of calculating the missing function. The electrical conductivity and the dielectric constant relate to the real and imaginary parts of the same quantity. One is easier to measure than the other.

The general conclusion is that impedance data should satisfy the K-K relation, and the latter can be used as a check on consistency of data.

The remainder of Ref. [11] treats how to deal with the singularity in the integral in a straightforward way. Since

$$
\int_{0}^{\infty} \frac{d\omega_{0}}{\omega_{0}^{2} - \omega^{2}} = 0, \tag{24.31}
$$

the relations can be rewritten to avoid the singularities at $\omega_{0} = \omega$.

$$
Z_{r}(\omega) - Z_{\infty} = \frac{-2}{\pi} \int_{0}^{\infty} \frac{\omega_{0}Z_{i}(\omega_{0}) - \omega Z_{i}(\omega)}{\omega_{0}^{2} - \omega^{2}} d\omega_{0}, \tag{24.32}
$$

and

$$
Z_{i}(\omega) = \frac{2\omega}{\pi} \int_{0}^{\infty} \frac{Z_{r}(\omega_{0}) - Z_{r}(\omega)}{\omega_{0}^{2} - \omega^{2}} d\omega_{0} + \frac{\sigma}{\omega} . \tag{24.33}
$$

## PROBLEMS

24.1 Formulate the impedance problem for the system of Section 24.1 but with the linear kinetics in boundary condition 24.6 replaced by the Butler-Volmer equation 8.6. Discuss how this leads to the steady nonlinear problem treated in Section 18.3 for the steady part of the problem but still leads to a linear problem for the AC problem. How does the solution of the steady problem enter into the AC problem?

24.2 Obtain a complete and well defined problem statement for the fluid flow to a rotating disk with a modulated rotation speed as given by equation 24.1.

(a) What equations should you start with?

Answer: Equations 15.18 for the material balance and 15.19 through 15.21 for the momentum balance.

(b) What coordinate system should you use? (Answer: cylindrical coordinates as used in Section 15.4.)

(c) What boundary conditions are appropriate? (Answer: Equation 15.17.)

(d) Outline the subsequent procedure. (Answer: Substitute equations 24.2 for all variables into the equations and the boundary conditions. Expand these equations for small values of the parameter $\Delta\Omega/\Omega$ and linearize by dropping quadratic and higher terms. Separate these equations into those for the steady part of the problem and those for the transient part of the problem. You should have both differential equations and boundary conditions. It is suggested to use the notation $p = \omega/\Omega$ and $v_{r} = r\Omega$ F(ς) $+ r\Delta\Omega$ Re{̃f (ς) $exp(j\omega$ t)}, $v_{\theta} = r\Omega$ G(ς) $+ r\Delta\Omega$ Re{̃g(ς) $exp(j\omega$ t)}, √ $\Delta\Omega$ $v_{z} = \nu\Omega$ (H(ς) $+$ Re{̃h(ς) $exp(j\omega$ t)}) , $\Omega$ and $\Delta\Omega$ P $= \mu\Omega$ (P(ς) $+$ Re{̃p(ς) $exp(j\omega$ t)}) , $\Omega$ $√_{[2]}$ where ς $= z \Omega/\nu$. If you get into trouble, consult the original reference. )

(e) Propose a BAND map (see Appendix C) to indicate how all these equations and boundary conditions are to be fitted into the BAND(j) computer program. Since the steady problem can be solved, with iteration over nonlinearities, prior to addressing the AC problem, you may want to make two BAND maps. You can choose to do only one of these, that for the steady problem or that for the transient problem where the steady solution is already available and where one or a number of values of $\omega$ (or $p = \omega/\Omega$) are to be chosen and run sequentially.

24.3 Consider Figure 24.3 to be the entire system you want to analyze; that is, you want to place emphasis on the impedance [(Ṽ -̃ $\Phi_{0})/ĩ_{n}]$ of the interface. Equations 24.6 through 24.9 provide you all you need. Obtain an expression for the complex impedance and show that it would plot as a semicircle on a complex-impedance plot. What is the diameter of the semicircle, and what is the (characteristic) frequency at the top of the semicircle? In addition to expressions, give numerical values for this diameter and frequency when C $= 10\,\text{\muF}$/cm^{2}, $i_{0} = 10^{-3} A/cm^{2}$, and $T = 298.15\,\text{K}$. Assume that $\alpha_{a} + \alpha_{c} = 1, r_{0} = 5\,\text{mm}$, and $\kappa = 0.2\,\text{S/cm}$.

24.4 Use equations 24.32 and 24.33 to show that a resistor has no imaginary part of the impedance and that a capacitor has no real part of the impedance. Are the terms $Z_{\infty}$ and $\sigma$ important in the analysis?

(a) Take the real part of the impedance of the resistor to be $R_{eff}$. Use equation 24.32 to calculate the imaginary part of the impedance.

(b) Take the imaginary part of the impedance of the capacitor to be $1/j\omega\pi r_{0}^{2}C_{eff}$ . Use equation 24.33 to calculate the real part of the impedance.

## NOTATION

- $c_{i}$ concentration of species $i, mol/cm^{3}$

- C double-layer capacitance, $F/m^{2}$

- $C_{eff}$ double-layer capacitance (effective), $F$

- $D_{i}$ diffusion coefficient of species $i, cm^{2}/s$

- $D_{s}$ diffusion coefficient in solid battery material, $cm^{2}/s$

- $F$ Faraday’s constant, $96487\,\text{C}$/mol

- $F, G, H$ dimensionless velocity components

- $i$ current density, $A/cm^{2}$

- $i_{c}$ capacitive current density, $A/cm^{2}$

- $i_{f}$ faradaic current density, $A/cm^{2}$

- $i_{lim}$ limiting current density, $A/cm^{2}$

- $i_{n}$ normal current density, $A/cm^{2}$

- $i_{0}$ exchange current density, $A/cm^{2}$

- $I$ current or current density

- $j$ square root of -1

- J $(\alpha_{a} + \alpha_{c})i_{0}Fr_{0}/RT\kappa$, dimensionless exchange current density

- $n$ number of electrons involved in single electrode reaction

- $p \omega/\Omega$

- P dynamic pressure, $N/cm^{2}$

- $r$ radial distance, $\text{cm}$

- $r_{0}$ disk radius, $\text{cm}$

- $R$ universal gas constant, $8.3143\,\text{J/mol}$\cdot $K$

- $R_{eff}$ effective resistance, $\text{ohm}$

- $s_{i}$ stoichiometric coefficient of species $i$

- Sc $= \nu/D_{i}$, $\text{Schmidt number}$

- $t$ time, $s$

- $U_{\infty}$ open-circuit potential at bulk composition, $V$

- $V$ potential of electrode, $V$

- $v_{r}, v_{\theta,} v_{z}$ velocity components, $\text{cm/s}$

- $z$ axial distance, $\text{cm}$

- $Z$ impedance, $\text{ohm}$

- $\alpha_{a}, \alpha_{c}$ transfer coefficients

- $\delta$ dimensionless average current density

- $\delta_{i}$ diffusion layer thickness, $\text{cm}$

- $\eta$ total overpotential, $V$

- $\theta$ dimensionless concentration

- $\kappa$ conductivity, $\text{S/cm}$

- $\mu$ viscosity, mPa $s$

- $\nu$ kinematic viscosity, $cm^{2}/s$

- $\xi, \zeta$ dimensionless distance from electrode, see Eq. 24.15

- $\sigma$ resistance term

- $\Phi$ potential, $V$

- $\Phi_{0}$ potential in the bulk extrapolated to surface, $V$

- $\omega$ frequency of superposed variation, $\text{rad/s}$

- $\Omega$ rotation speed, $\text{rad/s}$

- Subscripts, Superscripts, and Special symbols

- AC alternating current

- DC direct current

- Re real

- Im imaginary

- overbar steady component

- tilde oscillating component

## REFERENCES

1. John Newman, “Frequency Dispersion in Capacity Measurements at a Disk Electrode,” Journal of the Electrochemical Society, 117 (1970), 198-203.

2. Bernard Tribollet and John Newman, “The Modulated Flow at a Rotating Disk Electrode,” Journal of the Electrochemical Society, 130 (1983), 2016-2026.

3. Marc Doyle, Jeremy P. Meyers, and John Newman, “Computer Simulations of the Impedance Response of Lithium Recharageable Batteries,” Journal of the Electrochemical Society, 147 (2000), 99-110.

4. John Newman, “The Fundamental Principles of Current Distribution and Mass Transport in Electrochemical Cells.” Allen J. Bard, ed., Electroanalytical Chemistry (New York: Marcel Dekker, Inc., 1973), 6, 187-352.

5. Kemal Nis¸anciog˘lu and John Newman, “The Short-Time Response of a Disk Electrode,” Journal of the Electrochemical Society, 121 (1974), 523-527.

6. William $H$. Smyrl and John Newman, “Current Distribution at Electrode Edges at High Current Densities,” Journal of the Electrochemical Society, 136 (1989), 132-139.

7. Bernard Tribollet, John Newman, and William $H$. Smyrl, “Determination of the Diffusion Coefficient from Impedance Data in the Low Frequency Range,” Journal of the Electrochemical Society, 135 (1988), 134-138.

8. Koichi Tokuda, Stanley Bruckenstein, and Barry Miller, “The Frequency Response of Limiting Currents to Sinusoidal Speed Modulation at a Rotating Disk Electrode,” Journal of the Electrochemical Society, 122 (1975), 1316-1322.

9. Jeremy P. Meyers, Marc Doyle, Robert $M$. Darling, and John Newman, “The Impedance Response of a Porous Electrode Composed of Intercalation Particles,” Journal of the Electrochemical Society, 147 (2000), 2930-2940.

10. Robert de Levie, “Electrochemical Response of Porous and Rough Electrodes,” in Paul Delahay, ed., Advances in Electrochemistry and Electrochemical Engineering (New York: Interscience Publishers), 6 (1967), pp. 329-397.

11. Milan $M$. Jakšic´ and John Newman, “The Kramers-Kronig Relations and Evaluation of Impedance for a Disk Electrode,” Journal of the Electrochemical Society, 133 (1986), 1097-1101.

12. $H$. A. Kramers, Physikalische Zeitschrift, 30 (1929), 522. Also Collected Scientific Papers (Amsterdam:

North-Holland Publishing Co., 1956), $p$. 347.

13. $R$. de $L$. Kronig, “On the Theory of the Dispersion of X-Rays,” Journal of the Optical Society of America Review of Scientific Instruments, 12 (1926), 547-557.

14. $L. D$. Landau and $E. M$. Lifshitz, Electrodynamics of Continuous Media, Vol. 8, Course of Theoretical Physics (New York: Pergamon Press, 1960), pp. 256-284.
