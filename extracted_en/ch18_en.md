# Chapter 18: Applications of Potential Theory

APPLICATIONS OF POTENTIAL THEORY The formulation of governing relations for electrochemical systems leads to complex coupled nonlinear problems that are not generally amenable to analytic solutions except with stringent restrictions and approximations and a loss of generality. The last chapter developed the situation when migration can be ignored and similar solutions and methodology can be adopted from heat transfer and nonionic mass transfer. Another classic approach is to consider current and potential distributions when concentration gradients can be ignored and the potential is governed by Laplace’s equation. The motivation could be to achieve a uniform metal distribution in electrodeposition. Solutions of Laplace’s equation are developed in the present chapter.

Intermediate cases between the extremes of Chapters 17 and 18 can be developed. Chapter 19 extends Chapter 17 by showing how the limiting current is modified when the solution is between a binary electrolyte and a well-supported solution, and Chapter 21 shows how to treat situations where it is not possible to assure either the lack of migration (as in Chapter 17) or the lack of concentration gradients (as in this chapter).

In this chapter on solutions of Laplace’s equation, we first treat the approximation of neglecting the surface overpotential $\eta_{s}$. This leads to the so-called primary distribution (of current or potential) where the potential in solution adjacent to an electrode is uniform along the surface of the electrode. One becomes interested in the current distributions on electrodes and the resistances of electrochemical cells.

The primary current distribution is the most nonuniform approximation to an actual current distribution. One wants to relax this approximation by next considering the effects of electrode polarization. This requires us to adopt an explicit form of the electrode kinetics, and it leads to greater complexity, both in how to solve the problem and how to deal with a large number of physical parameters. However, it could still be regarded as simple in that the geometry and use of Laplace’s equation remain. Some solution methods are still valid or can be extended to cover the modification of the boundary conditions. We should also realize that the concept of the potential remains well defined because the solution is of uniform composition.

One last case deserves mention in this chapter, that of a uniform current density. This case focuses us on the maximum potential variation that can occur along the surface of an electrode. This can be expanded into an important principle of electrochemical engineering. Although the primary distribution focuses on nonuniform current density and cell resistance, the relative current density distribution is independent of the scale (size) of the system and of the conductivity of the solution. But at uniform current density, the maximum potential variation over the surface of an electrode is proportional to the size $L$ of the system and inversely proportional to the conductivity $\kappa$ of the solution.

## 18.1 SIMPLIFICATIONS FOR POTENTIAL-THEORY PROBLEMS

When concentration gradients in the solution can be ignored, substitution of equation 16.1 into equation 16.4 yields

$$
\mathbf{i} = -\kappa\nabla\Phi, \tag{18.1}
$$

where

$$
\kappa = F^{2}\sum_{i}z_{i}^{2}u_{i}c_{i} \tag{18.2}
$$

is the conductivity of the solution and where the convective transport terms sum to zero by the electroneutrality relation 16.3. Equation 16.2 when multiplied by $z_{i}$ and summed over $i$ yields

$$
\nabla^{2}\Phi = 0, \tag{18.3}
$$

that is, the potential satisfies Laplace’s equation.

The boundary conditions are determined with equation 18.1. On insulators

$$
\frac{\partial\Phi}{\partial y} = 0, \tag{18.4}
$$

where $y$ is the normal distance from the surface. On electrodes, equation 18.1 relates this potential derivative to the surface overpotential through equation 16.9 or 16.10. If the potential $\Phi$ in the solution is measured with a reference electrode of the same kind as the working $electrode,^{*}$ then the surface overpotential is given by

$$
\eta_{s} = V - \Phi at y = 0, \tag{18.5}
$$

where $V$ is the potential of the metal electrode. The resulting boundary condition is a nonlinear relationship between the potential and the potential derivative not commonly encountered in other applications of potential theory.

As formulated above, the potential-distribution problem is similar to the problem of the steady temperature distribution in solids, with the potential playing the role of the temperature, the current density that of the heat flux density, and the electrical conductivity that of the thermal conductivity. Consequently, it is useful to be familiar with treatises on heat conduction, such as that of Carslaw and Jaeger.[1] A knowledge of electrostatics[2] and of the flow of inviscid fluids[3] is helpful since they are also involved with the solution of Laplace’s equation.

Rousselot[4] presents an interesting discussion of potential-distribution problems. Kronsbein[5] gives a historical account of the literature, and Fleck[6] reviews the available analytic solutions of such problems. Recent reviews include that of West and Newman.[7]

![Figure 18.1: Two plane electrodes opposite each other in the walls of an insulating flow channel, showing equipotential surfaces (- - -) and current lines (-).](images/Figure_18_1.png)

## 18.2 PRIMARY CURRENT DISTRIBUTION

The primary current and potential distributions are defined as the ideal situation in which the surface overpotential can be neglected altogether. The solution adjacent to an electrode is then taken to be an equipotential surface. Laplace’s equation is not trivial to solve, even for relatively simple geometries.

Moulton[8] gives a classical solution for the primary current distribution for two electrodes placed arbitrarily on the boundary of a rectangle. This is an example of one way to solve Laplace’s equation, that of conformal mapping,[9] using in this case the Schwarz-Christoffel transformation.

Consider a special case of this geometry, two plane electrodes placed opposite each other in the walls of a flow channel (see Figure 17.8). The potential distribution is sketched in Figure 18.1 for $L =$ 2h. Here, current lines are represented by solid curves and equipotential surfaces by dashed curves. These two sets of curves are perpendicular to each other everywhere in the solution. The equipotential lines are close together near the edge of the electrode, and, at this point, the primary current density is infinite.

The primary current distribution on the electrode is shown in Figure 18.2 for $L =$ 2h and is given by the equation

$$
\frac{i_{n}}{i_{avg}} = \frac{\epsilon \cosh \epsilon/K(\tanh ^{2}\epsilon)}{\sqrt{\sinh ^{2}\epsilon - \sinh ^{2}(2x\epsilon/L})} , \tag{18.6}
$$

where $\epsilon = \pi$ L/2h, $x$ is measured from the center of the electrode, and K(m) is the complete elliptic integral of the first kind, tabulated in Ref. [10]. From the complexity of this expression for the current density, one can perhaps appreciate the difficulty involved in obtaining the potential distribution. For contrast, the mass-transfer limiting current distribution for laminar flow is also shown in Figure 18.2 (see Section 17.4).

The primary current distribution shown in Figure 18.2 is independent of the flow rate since convection is great enough to eliminate concentration variations, and hence the distribution is symmetric. The current density is infinite at the ends of the electrodes since the current can flow through the solution beyond the ends of the electrodes (see Figure 18.1). This is a general characteristic of primary current distributions. The current density where an electrode meets an insulator is either infinite or zero unless they form a right angle (see Figure 18.3 and Problem 18.5). When the electrode and the insulator lie in the same plane, the primary current density is inversely proportional to the square root of the distance from the edge for positions sufficiently close to the edge. This behavior is exhibited by equation 18.6 for the current density. Generally, the primary current distribution shows that the more inaccessible parts of an electrode receive a lower current density.

The primary current distribution is determined by geometric factors alone. Thus, only the geometric ratios of the cell enter into the parameter $\epsilon$, but the conductivity of the solution does not enter. The resistance for this cell is

![Figure 18.2: Current distribution on planar electrodes. Here x is measured from the edge of the electrode, not the center.](images/Figure_18_2.png)

![Figure 18.3: Behavior of the primary current distribution near the edge of an electrode.](images/Figure_18_3.png)

$$
R = \frac{1}{\kappa W} \frac{K(1/\cosh ^{2}\epsilon)}{K(\tanh ^{2}\epsilon)} , \tag{18.7}
$$

where W is the width of electrodes perpendicular to the length of the channel.

Kasper[11] gives the primary current distribution for a point electrode and a plane electrode, for line electrodes parallel to plane electrodes and plane insulators, and for cylindrical electrodes in various configurations. These systems illustrate the application of the method of images. Hine et al.[12] describe the primary current distribution for two plane electrodes of infinite length and finite width confined between two infinite, insulating planes perpendicular to, but not touching, the electrodes. Wagner[13] gives the primary current distribution for a two-dimensional slot in a plane electrode. These are further examples of the Schwarz-Christoffel transformation. Kojima[14] collected various expressions for the resistance between two electrodes in various configurations. The primary current distribution is analogous to calculations of heat-transfer resistance with fixed temperatures at some boundaries[15] and to calculations of dielectric capacitance.

For a disk electrode of radius $r_{0}$ embedded in an infinite insulating plane and with the counterelectrode far away, the primary current distribution is given by[16]

$$
\frac{i_{n}}{i_{avg}} = \frac{0.5}{\sqrt{1 - r^{2}/r}_{02}} , \tag{18.8}
$$

and the equipotential and current lines in the solution are shown in Figure 18.4. Again, the equipotential lines are close together near the edge of the electrode; and, at this point, the current density is infinite, being proportional to the reciprocal of the square root of the distance from the edge near this point. Only geometric factors enter into the current distribution, and the resistance to a hemispherical counterelectrode at infinity is This is a simple example of the application of the method of separation of variables leading to Fourier series and integrals.[17,18]

![Figure 18.4: Current (- - -) and potential (-) lines for a disk electrode. Source: John Newman 1966.[16] Reproduced with permission of The Electrochemical Society, Inc.](images/Figure_18_4.png)

For two electrodes embedded in an insulating plane, the inverse-square-root law applies near the edges of the electrodes. However, the coefficient becomes infinite, as the width of the separator approaches zero, in such a way that the total current flowing between the electrodes is infinite with no separation. Consequently, the solution for the primary distribution when two electrodes of different potentials meet has no physical meaning.

## 18.3 SECONDARY CURRENT DISTRIBUTION

When slow electrode kinetics is taken into account, the electrolytic solution near the electrode is no longer an equipotential surface, and the result of the calculations is the so-called secondary current distribution. The general effect of electrode polarization is to make the secondary current distribution more nearly uniform than the primary distribution and to restrict infinite current densities at electrode edges to finite values. This can be regarded as the result of imposing an additional resistance at the electrode interface. The mathematical problem now involves the solution of Laplace’s equation, subject to a more complicated, perhaps even nonlinear, boundary condition.

A variety of expressions for the electrode polarization has been used, which reflects the variety of electrode kinetics as well as a variety of approximations. In practice, the electrode kinetic equation is frequently replaced by a linear or a logarithmic (Tafel) relation between the surface overpotential and the potential derivative at the electrode. In any case, additional parameters besides geometric ratios are required to specify the current distribution. The advantage of the linear and logarithmic approximations is that they add only one new parameter. Thus, fairly realistic cases can be treated without excessive complication.

For sufficiently small surface overpotentials, equation 16.10 can be linearized to read

$$
i_{n} = \eta_{s} \frac{di_{n}}{d\eta_{s}} |_{\eta_{s}=0} = (\alpha_{a} + \alpha_{c}) \frac{i_{0}F}{RT} \eta_{s} = -\kappa \frac{\partial\Phi}{\partial y} at y = 0. \tag{18.10}
$$

This provides a linear boundary condition for Laplace’s equation and has been popular in the literature since there is some hope of solving the resulting linear problem. Furthermore, if the range of current densities at the electrode is sufficiently narrow, as one wants to achieve in electroplating, it is, of course, justified to linearize the polarization equation about some other, nonzero value of the surface overpotential. Finally, with linear polarization, one achieves an economy of parameters needed to determine the current distribution, and the calculation of a family of curves representing the current distribution for a particular geometry is justified.

The secondary current distribution $i_{n}/i_{avg}$ depends upon the same geometric ratios as the primary distribution and, in addition, for linear polarization, depends on the parameter $(L/\kappa)di_{n}/d\eta_{s}$, where $L$ is a length characteristic of the system. This parameter has been identified by Hoar and Agar[19] for the characterization of the influence of electrolytic resistance, polarization, and cell size on current distribution. When both electrodes are polarized, there are two such parameters involving the slope of the polarization curve on both the anode and the cathode.

For a disk electrode, the additional parameter for linear polarization is[20]

$$
J = (\alpha_{a} + \alpha_{c}) \frac{i_{0}Fr_{0}}{RT\kappa} . \tag{18.11}
$$

The secondary current distribution for linear polarization on a disk electrode is shown in Figure 18.5, where $N = \infty$ means that the rotation speed is so high that concentration variations can be ignored.

![Figure 18.5: Secondary current distribution for linear polarization at a disk electrode. Source: John Newman 1966.[20] Reproduced with permission of The Electrochemical Society, Inc.](images/Figure_18_5.png)

For J $\rightarrow \infty$, one obtains the primary current distribution. Then, the ohmic resistance dominates over the kinetic resistance at the interface. For any finite value of J, the distribution is more nearly uniform and is finite at the edge of the disk. For J $\rightarrow 0$, the distribution is uniform, but the average current must then be small for the linear law still to apply. Except for this, the current distribution $i_{n}/i_{avg}$ is independent of the magnitude of the current.

The Tafel polarization law, where one of the exponential terms in equation 16.10 is negligible, is also popular in the literature. For a cathodic reaction, we have

$$
\eta_{s} = - \frac{RT}{\alpha_{c}F} [\ln (-i_{n}) - \ln i_{0}]. \tag{18.12}
$$

This is popular because, while being a fairly realistic polarization law, Tafel’s equation introduces a minimum of additional parameters into the problem. In addition to depending on the same geometric ratios as the primary current distribution, the current distribution $i_{n}/i_{avg}$ now depends on the parameter $|i_{avg}|\alpha_{c}FL/RT\kappa$. The current distribution now depends on the magnitude of the current, but it is independent of the value of the exchange current density $i_{0}$, insofar as Tafel polarization is applicable only for current densities appreciably above the exchange current density.

The secondary current distribution for Tafel polarization on a disk electrode[20] is shown in Figure 18.6. This is similar to the secondary current distribution with linear polarization, but the parameter $|i_{avg}|\alpha_{c}Fr_{0}/RT\kappa$ now plays the role of the parameter J (the characteristic length $r_{0}$ being appropriate for the disk electrode). In particular, the primary current distribution is still approached as this parameter approaches infinity.

![Figure 18.6: Secondary current distribution for Tafel polarization at a disk electrode. Source: John Newman 1966.[20] Reproduced with permission of The Electrochemical Society, Inc.](images/Figure_18_6.png)

The parameter for polarization is always proportional to a characteristic length and inversely proportional to the conductivity $\kappa$ and involves the nature of the polarization. Therefore, we may state as a general rule that for large systems and small conductivities the primary current distribution will be approached, independent of the nature of the polarization law.

If we are unwilling to make either the linear or the Tafel approximation to the full Butler-Volmer equations, then the secondary current distribution on a disk electrode depends on the parameters $\alpha_{a}/\alpha_{c}$, J (defined by equation 18.11), and

$$
\delta = \frac{(\alpha_{a} + \alpha_{c})Fr_{0}}{RT\kappa} i_{avg}. \tag{18.13}
$$

General plots of the current distribution now become unwieldy. Consequently, we select as a measure of the nonuniformity the ratio of the current density at the center of the disk to the average current density. This ratio has the value 1 for the uniform distribution and the value 0.5 for the extremely nonuniform primary distribution.

To illustrate how J and $\delta$ jointly affect the nonuniformity,[20] we plot this ratio in Figure 18.7 for $\alpha_{a} = \alpha_{c}$. For large currents ($|\delta| \gg$ J), the Tafel results apply. As the current is decreased, the distribution becomes more nearly uniform but approaches at low currents the linear results for the given value of J rather than a completely uniform current density. For larger values of J, the linear results apply to larger current densities.

The quantity $\kappa/(Ldi_{n}/d\eta_{s})$, recognized to be important by Hoar and Agar,[19] has come to be called the Wagner number Wa as an honor to a researcher who has refined its use and understanding.[21]

![Figure 18.7: Current density at the center of the disk when concentration polarization is absent. Source: John Newman 1966.[20] Reproduced with permission of The Electrochemical Society, Inc.](images/Figure_18_7.png)

Historically, its use may have been restricted to situations of linearization of the electrode kinetics (see remark below equation 18.10), but both J and $|i_{avg}|\alpha_{c}FL/RT\kappa$ can be regarded as reciprocals of Wagner numbers. As the Wagner number approaches zero, the primary distribution is approached.

Kasper[11] has treated the effect of linear polarization on some line-plane systems and for cylindrical electrodes. Wagner has treated the secondary current distribution for a plane electrode with a two-dimensional slot,[13] two cases of plane electrodes in the walls of an insulating channel, and a nonplanar electrode with a triangular profile.[21] One of the cases treated by Wagner for linear polarization, that of a plane electrode of finite width embedded in an insulating plane and with the counterelectrode at infinity, has been treated by Gnusin et al.[22] for Tafel polarization. Parrish and Newman[23,24] discuss this case and the case of two plane electrodes opposite each other in the walls of a flow channel (see Figure 17.8).

Some of these cases illustrate the use of current sources distributed along the electrode surface as a method of reducing the problem to an integral equation. This integral equation, which may be linear or nonlinear depending on the polarization law used, frequently requires a numerical solution.

The primary current distribution for a disk electrode, shown again in Figure 18.8, can be contrasted with the uniform distribution found in Section 17.2 when convection and diffusion are governing. The nonuniform ohmic potential drop to the disk spoils the uniform accessibility from the mass-transfer standpoint. The polarization of the electrode promotes a uniform distribution to a degree determined by the parameters $\delta$ and J. How the resistive, diffusive, and convective factors interact is treated in Chapter 21. The potential distribution near the disk for a uniform current distribution[20] is also shown in Figure 18.8 (see also Nanis and Kesselman[25]). This curve is normalized in such a way that it can be compared conveniently with the value $\Phi_{0}4\kappa r_{0}/I = 1$ for the primary current distribution. These extreme cases of uniform potential and uniform current density are clearly incompatible.

The uniform current density represents the extreme case of the variation of potential in the solution adjacent to the disk. The maximum potential difference between the center of the disk and the edge is

$$
\Delta\Phi_{0} = \frac{0.363r_{0}i_{avg}}{\kappa} . \tag{18.14}
$$

![Figure 18.8: Primary current distribution and potential distribution for a uniform current density on a disk electrode. Source: John Newman 1966.[20] Reproduced with permission of The Electrochemical Society, Inc.](images/Figure_18_8.png)

This formula has important implications in regard to the shape of limiting-current curves,[26] the sizes of disks that can be protected from corrosion anodically or cathodically,[27] the conditions for controlled-potential electrolysis,[28] and the determination of electrode kinetic parameters.[29] In each case, there is a maximum permissible variation of potential that governs the allowable values of $r_{0}$ and $i_{avg}$ for a solution of given conductivity (see also equation 22.56). Cathodic protection of a metal surface, to keep it from corroding, is a useful application of the concept of a uniform current distribution and consequently is treated separately in Section 18.5.

## 18.4 NUMERICAL SOLUTION BY FINITE DIFFERENCES

Analytic solutions of current-distribution problems are usually restricted to simple geometric arrangements and to no polarization or linear polarization. The use of some analytic solutions is facilitated by computer evaluation of certain integrals and infinite series. Some methods, such as Wagner’s integral-equation method or solutions in infinite series with undetermined coefficients, require numerical evaluation of the current distribution on the electrodes or of the coefficients. When such methods can be used, the labor is less and the results are more accurate than a numerical solution of Laplace’s equation by finite-difference methods.

Finite-difference and finite-element methods have been developed for heat-conduction problems, for example, and extended to electrolytic cells. The widespread availability of commercial finite-element packages makes this technique convenient for analyzing the current distribution on complex geometries.

## 18.5 PRINCIPLES OF CATHODIC PROTECTION

Corrosion of iron occurs by electrochemical dissolution:

$$
Fe \rightarrow Fe^{2+} + 2e^{-}. \tag{18.15}
$$

The ferrous ions have a tendency to precipitate as ferrous hydroxide:

$$
Fe^{2+} + 2H_{2}O \rightarrow Fe(OH)_{2} + 2H^{+}. \tag{18.16}
$$

Thus, the soil or medium near the corroding surface tends to become more acidic. Or the soil becomes less basic if hydroxyl ions are consumed:

$$
Fe^{2+} + 2OH^{-} \rightarrow Fe(OH)_{2}. \tag{18.17}
$$

The dissolution of iron is an anodic process. In corrosion, where the electrons do not flow to an external electrical circuit, the electrons must be consumed in another electrochemical process, frequently occurring on the same metal surface. A common oxidizing agent is oxygen, and we can write

$$
O_{2} + 4e^{-} + 2H_{2}O \rightarrow 4OH^{-} \tag{18.18}
$$

or

$$
O_{2} + 4e^{-} + 4H^{+} \rightarrow 2H_{2}O. \tag{18.19}
$$

In this process, the medium becomes more basic or less acidic. Thus, if the reactions 18.15, 18.16, and 18.19 or 18.15, 18.17, and 18.18 occur together on the same surface, the metal corrodes,

$$
2Fe + O_{2} + 2H_{2}O \rightarrow 2Fe(OH)_{2}, \tag{18.20}
$$

without an imbalance in acid or base and without the external flow of an electric current.

For a metal as active as iron, acid can also appear as an oxidizing agent. The cathodic reaction can be written as

$$
2H^{+} + 2e^{-} \rightarrow H_{2}. \tag{18.21}
$$

The overall corrosion reaction could be written as

$$
Fe + 2H^{+} \rightarrow Fe^{2+} + H_{2} \tag{18.22}
$$

or

$$
Fe + 2H_{2}O \rightarrow Fe(OH)_{2} + H_{2}. \tag{18.23}
$$

The relationship of these reactions can be visualized with a Pourbaix diagram, or potential-pH diagram; see Figure 18.9. Such diagrams are also discussed in the text related to Figure 2.2. On such diagrams, it is convenient to indicate, by the dashed lines, the stability window for water.

At electrode potentials above the line labeled $O_{2}$, there is a tendency to evolve oxygen by the reverse of reaction 18.18 or 18.19. The potential depends on pH because $H^{+}$ and $OH^{-}$ ions are involved, but the two reactions merge into one line on the diagram. One thinks of reaction 18.18 occurring toward the right on the diagram where hydroxyl ions predominate, while reaction 18.19 is a natural way to write the reaction toward the left where hydrogen ions predominate. Below the line, oxygen tends to be consumed by the electrochemical reactions 18.18 and 18.19 proceeding in the direction in which they are written. The potential line also depends on the partial pressure or fugacity of oxygen; it is customary to draw the curve for a value of $1\,\text{bar}$ or $1\,\text{atm}$. Thus, bubbles of $O_{2}$ could not form unless the electrode potential is above this line (when the solution is maintained at a total pressure of $1\,\text{bar}$).

![Figure 18.9: Simplified Pourbaix diagram for iron in water at 25 C. The oxide phases Fe2O3 and Fe3O4 are not shown.](images/Figure_18_9.png)

It may be necessary to hold the electrode potential substantially above the $O_{2}$ line before bubbles appear because a significant thermodynamic driving force then exists to drive the reaction. The vertical distance from the $O_{2}$ line is the overpotential for the reaction, a positive (or anodic) overpotential for points above the line and a negative (or cathodic) overpotential for points below the line. The relationship of the rate of the electrochemical reaction to the overpotential is the subject of electrochemical kinetics. The oxygen reaction is relatively slow, and its degree of slowness will be different on different metals and at different temperatures.

Similarly, the line labeled $H_{2}$ describes the equilibrium potentials for reaction 18.21. Hydrogen tends to be evolved at electrode potentials below this line and consumed at potentials above the line. Just like the oxygen reaction, there is a pH dependence and partial-pressure (of hydrogen) dependence of the equilibrium potential, and a nonzero overpotential is necessary to drive the reaction at appreciable rates.

Thus, one can say that water is stable between the $O_{2}$ and $H_{2}$ lines on the Pourbaix diagram. It is susceptible to $O_{2}$ evolution above the upper line and susceptible to $H_{2}$ evolution below the lower line.

The thermodynamic equilibrium potential for iron dissolution according to equation 18.15 is the horizontal line at about -$0.409\,\text{V}$ (for many years the standard electrode potential was taken to be -$0.440\,\text{V}$). To the right of a pH of 5.84, the ferrous ions precipitate according to reaction 18.16. To the right of this value, we would logically write the reaction as

$$
Fe + 2OH^{-} \rightarrow Fe(OH)_{2} + 2e^{-}. \tag{18.24}
$$

A separate equilibrium potential is shown on the diagram for this reaction; it has the same slope as the lines labeled $O_{2}$ and $H_{2}$ because these reactions all have one electron per $OH^{-}$ or $H^{+}$ ion involved in the reaction. Thus, we can conclude that an electrode reaction, like equation 18.15, involving no $H^{+}$ or $OH^{-}$ ions is a horizontal line on the diagram, whereas a reaction, like equation 18.16, involving no electrons is a vertical line. Other reactions will have a slope depending on the number of hydrogen or hydroxyl ions involved per electron transferred.

The oxidation of ferrous ions to ferric ions,

$$
Fe^{2+} \rightarrow Fe^{3+} + e^{-}, \tag{18.25}
$$

is represented on the diagram by a horizontal line at $U = 0.770\,\text{V}$. This line depends also on the concentrations of the two ions; it is drawn for equal concentrations. The line moves up for an increase in the concentration of ferric ions and moves down for an increase in the concentration of ferrous ions. The line for reaction 18.15 also depends on the ferrous ion concentration; it is drawn for an “ideal $1\,\text{m}$ solution.”

The Pourbaix diagram indicates that iron is unstable with respect to oxidation by $H^{+}$ and that this is particularly true at the left side of the diagram. There is a strong driving force for oxygen to oxidize iron at any pH, and the reaction in aqueous medium is generally limited only by the rate of transport of $O_{2}$ to the iron surface. We also see that $O_{2}$ is strong enough to oxidize ferrous ions to ferric ions. A lot of chemistry is represented on this diagram.

The strategy for cathodic protection can now be stated very simply. We want to hold, by means of an external power supply, the electrode potential of iron low enough so that reactions 18.15 and 18.24 are suppressed. Then the iron will not corrode, but electrons will need to be supplied so that any oxygen transported to the surface will be reduced according to reaction 18.18 and any hydrogen ions will be reduced according to reaction 18.21. This leads to an interesting design problem for the placement of anodes to supply the ionic component of the current, while the negative terminal of the power supply is directly connected to the iron to be cathodically protected (see Figure 18.10).

Anions and cations migrate in the soil to balance the current flow required to reduce the $O_{2}$. This might at first appear to lower the pH near the protected cathode. However, the cathodic reactions 18.18 or 18.19 or 18.21 counteract this tendency and actually cause the pH to rise near the iron cathode. In fact, this change in chemical environment may be as important to the protection process as the direct flow of charge.

Figure 18.9 is drawn with the potentials referred to a hydrogen electrode in an ideal $1\,\text{m}$ solution. For soil applications, the saturated $Cu/CuSO_{4}$ reference electrode, lying at a potential of $0.316\,\text{V}$ relative to the hydrogen electrode, is generally used. Figure 18.11 shows some relevant potentials relative to the $Cu/CuSO_{4}$ electrode on a Pourbaix diagram. On this figure are some possible positions for the anode and the cathode of a cathodic-protection system, both shown at a nominal pH of 7. (The meaning of near and far sides will be explained shortly. The meaning of $x = 0$ and $x = L$ is explained in Figure 18.15; $x$ is the axial distance from the power-supply lead along the pipe.)

A specific example is a long, cylindrical, buried pipeline, to be protected by means of a smaller, cylindrical anode that runs parallel to the pipe, sketched in Figure 18.12. The design problem involves determining how far away to place the anode. We might proceed as follows:

![Figure 18.10: Cathodic protection system.](images/Figure_18_10.png)

![Figure 18.11: PotentialrelativetoanadjacentsaturatedCu/CuSO4 referenceelectrode.Arrowsindicatedirection of pH shift induced by the expected electrochemical reactions.](images/Figure_18_11.png)

1. Calculate or estimate the rate of transport of oxygen to the surface. Since oxygen is not ionic, only diffusion and convection through the soil are involved. Convert this mass-transfer rate, by Faraday’s law, to a current density that must be supplied through the soil from the anode(s) to reduce the oxygen and prevent the dissolution of iron. We know that this can be stated as the current density flowing to a properly protected surface because

![Figure 18.12: Protected pipeline and parallel, cylindrical anode that provides the required current. Source: Ref. 30. Reproduced with permission of The Electrochemical Society, Inc.](images/Figure_18_12.png)

(a) Virtually all oxygen will be reduced (at the limiting current) at any potential near the iron potential. Figure 18.13 describes the current-potential characteristics for three possible electrode reactions and the sum of these currents.

(b) The current density for the iron dissolution reaction should be negligible because this is the purpose of the cathodic protection.

(c) The current density for hydrogen evolution should be maintained at a low value because any hydrogen evolution permitted is a waste of current, can lead to undesired hydrogen embrittlement of the steel, and distorts the current flow so that insufficient current flows to the more distant parts of the steel surface.

The required current density for oxygen reduction may frequently be stated as a uniform value $i_{avg}$ for the entire surface, unless more detailed transport calculations have led to a specified distribution. The total current required is given by the analysis of oxygen transport.

2. Place one or more anodes in the soil to supply the total current without overprotecting the steel surface near the anode, resulting in hydrogen evolution there and necessarily leaving some more remote part of the surface underprotected. On the basis of Figure 18.13, one requires that the potential of any part of the cathode be maintained more negative than -$0.850\,\text{V}$ relative to an adjacent $Cu/CuSO_{4}$ reference electrode in order to provide adequate protection while at the same time maintaining all parts of the surface more positive than -$1.20\,\text{V}$ to prevent excessive hydrogen evolution. Consequently, the potential in the soil next to the cathode can vary by no more than $350\,\text{mV}$, and this becomes an important design criterion for the placement of the anodes and for determining how large a surface can be cathodically protected.

3. Determine the potential drop in the soil between the anode and the near part of the cathode, since it is an important component of the cell potential that must be provided by the rectifier. (A sacrificial anode such as Zn or Mg can also provide only a limited potential.)

4. Calculate the potential variation in the anode and the cathode and in lead wires connecting the electrodes to the power supply. These considerations have an impact on whether the cathode surface relative to the adjacent soil is maintained within the 350-mV window.

Figure 18.11 also shows some hypothetical electrode potentials (relative to the adjacent soil). The anode evolves oxygen and is shown with a $0.5\,\text{V}$ overpotential. The electrochemical reaction tends to lower the pH, as indicated by the horizontal arrow. The “near” side of the cathode at $x = 0$ (opposite a point where the power supply is connected to the anode) is shown at -$1.20\,\text{V}$, as negative as possible subject to the limitation on hydrogen evolution. The “far” side at $x = 0$ is shown at -$0.907\,\text{V}$. Thus, in this example, there are $293\,\text{mV}$ of potential variation in the soil between the near side and the far side.

![Figure 18.13: Current-potential curve for a local element. The electrode potential is the potential of the protected surface minus that of the adjacent soil, as assessed with a Cu/CuSO4 reference electrode. The current density for oxygen is shown constant at -1, corresponding to the limiting current density in this range of potentials. Source: Ref. 30. Reproduced with permission of The Electrochemical Society, Inc.](images/Figure_18_13.png)

In Figure 18.12 one can see the near and far sides of the cathode pipeline. How do we get the required current density to the far side without overprotecting the near side? Qualitatively, placement of the anode at a great distance means that the current can flow out in all directions from the anode and eventually approach the cathode from all directions, producing only a small potential variation in the soil next to the cathode. However, a large value of $d$ will require a high overall cell potential. Furthermore, it will produce an electric field in the soil at some distance from the cathode, and this can interfere with other steel structures and cathodic protection systems in the area. This can be quite detrimental because another structure can provide an alternative path so that current flows in the soil to a near part of the third structure, through the third structure to a point near the cathode, and thence through the soil to the cathode. However, when the current leaves the third structure, there will be an anodic reaction that will lead to augmented corrosion and eventually failure of the third structure.

Finally, there is a limited right-of-way for placement of the anode, and it would be desirable to have uniform conductivity everywhere the current flows in the soil.

We can also ask how the proper distance $d$ depends on the parameters of the problem. As formulated in the preceding discussion, these parameters include the current density $i_{avg}$ required for protection, the size of the structure to be protected (here $r_{c}$), and the soil conductivity $\kappa$. In addition, there is the allowed window for proper protection, $\Delta\Phi_{max} = 350\,\text{mV}$, and the radius $r_{a}$ of the anode. Some results of dimensional analysis will emerge as we treat the problem.

When concentration variations and nonuniformity in the soil can be ignored, the potential in the soil satisfies Laplace’s equation 18.3. This is a nice equation because it is homogeneous and introduces no characteristic length or potential, and there is a wealth of experience in solving it by both analytic and numerical methods. For boundary conditions, we can say that the potential approaches zero at infinity. More particularly, we should say that no current flows to infinity (or to distant ground) from the anode-cathode system. The reduction of oxygen on the cathode has led us to the uniform-current-density condition there,

$$
\kappa \frac{\partial\Phi}{\partial n} = i_{avg} onthe cathode, \tag{18.26}
$$

where $n$ is the normal distance pointing from the protected surface into the soil and $i_{avg}$ is taken to be a positive number (see step 1 above). If the anode is relatively small, the current density will be fairly uniform on it while at the same time the potential in the soil is little dependent on the angle. We shall take

$$
\Phi = constantonthe anode, \tag{18.27}
$$

where the constant is a value we wish to find in order to determine the rectifier voltage.

We now have a well-defined problem. The values of $r_{c}, r_{a}$, and $d$ enter through the specification of “on the cathode” and “on the anode.” If we use $\kappa\Phi/i_{avg} r_{c}$ as a dimensionless potential, then $\kappa$ and $i_{avg}$ will disappear as separate parameters in the problem. If we make lengths and position coordinates dimensionless with the cathode radius $r_{c}$, then only geometric length ratios will remain in the problem. One of these is $d/r_{c}$, whose value we need to find so that the constraint $\Delta\Phi < 0.350\,\text{V}$ is satisfied, where $\Delta\Phi$ is the magnitude of the potential variation in the soil adjacent to the protected surface. This condition is, of course, applied with the potentials made dimensionless with $\kappa, i_{avg}$, and $r_{c}$ as described above. The remaining length ratio is $r_{a}/r_{c}$. Since this quantity is small, it will have a barely noticeable effect on $\Delta\Phi$, but it will still have a significant effect on the potential drop in the soil between the anode and the near part of the cathode because the resistance becomes very large for a very small anode radius.

Figure 18.14 shows equipotential contours in the soil for the geometric lengths depicted in Figure 18.12. The anode is the small dot toward the left, the cathode is the smallest semicircle toward the right, and the contour for $\Phi = 0$ extends to infinity. Current is being driven through the soil from the anode to the cathode, and thus the potentials, which satisfy Laplace’s equation, decrease in this direction. The dimensionless normal potential gradient on the cathode is unity.

Laplace’s equation was solved[30] by separation of variables in a coordinate system of bipolar circles in which the anode and cathode surfaces form natural boundaries. We can see that the potential on the cathode is not uniform because the contour for $\kappa\Phi/i_{avg}r_{c} = - 2$ does not coincide with the surface. The equipotential contours are approximately circles in this problem. The student can sketch in current lines going from the anode to the cathode by making them perpendicular to the potential contours. The current lines are approximately circles also.

![Figure 18.14: Equipotentialcontours(ofthequantity\kappa\Phi/iavgrc)forthecathodicprotectionsystemwithrc/ra =24 and d/rc = 8 and for a uniform current density on the cathode. Source: Ref. 30. Reproduced with permission of The Electrochemical Society, Inc.](images/Figure_18_14.png)

In this problem, $i_{avg}$ was set at $1.1\,\text{mA}$/m^{2}, and $\kappa = 10^{-3} S/m$. Consequently, the dimensionless potentials depicted in Figure 18.14 must be multiplied by

$$
i_{avg}r_{c}/\kappa = 1.1 \times 10^{-3} \times 0.6/10^{-3} = 0.66 V \tag{18.28}
$$

to obtain the actual potentials in the soil. This produces the potentials in the last column of Table 18.1 (with the exception of the value for the Mg anode). Thus, the potential variation in the soil between the near and far sides (from Figure 18.14) is $(2.412 - 1.967) \times 0.66 = 0.293\,\text{V}$, and that between the anode and the near side of the cathode is $(5.392 + 1.967) \times 0.66 = 4.856\,\text{V}$. Figure 18.11 explains the first two entries in column 2 of Table 18.1; based on other experiments, we add a $0.5\,\text{V}$ kinetic overpotential to the anode, yielding a potential of $0.999\,\text{V}$, and the near part of the cathode is set at -$1.2\,\text{V}$, the extreme limit defined earlier for proper cathodic protection. The values in the first column follow from those in columns 2 and 3. Thus, a potential difference of $7.056\,\text{V}$ needs to be applied between the anode and the cathode at $x = 0$. About $2.2\,\text{V}$ of “back EMF” (electromotive force) needs to be added to the potential difference in the soil between the anode and the near side of the cathode.

To understand the values at $x = L$, one needs to look at the method of powering the anode as shown in Figure 18.15. The anode has a resistance per unit length of $\rho' = 1.07\,\text{m}$\Omega/m, and the potential drop over a length $L$ is

$$
\Delta V = \rho'\pi r_{c} i_{avg}L^{2}. \tag{18.29}
$$

Because the current is flowing from the anode to the cathode all along the length $L$, this value $\Delta V$ is half the value obtained if the total current flowed the entire length $L$ along the anode. Figure 18.15 calls for an anode connection every $300\,\text{m}$, selected so that the potential variation within the anode is about $50\,\text{mV}$. With $L = 150\,\text{m}$ and the values already given for the other parameters, $\Delta V = 0.050\,\text{V}$. The consequence of the potential drop along the anode is that the cathode is less well protected at $x = L$ than at $x = 0$. Note that the $50\,\text{mV}$ drop in the anode is not added to the rectifier requirement; that remains $7.056\,\text{V}$. The potential applied between the anode and the cathode at $x = L$ is reduced to $7.006\,\text{V}$, but the pipe is still adequately protected there because the cathode to far-side soil potential is still -$0.857\,\text{V}$, less than the required -$0.85\,\text{V}$. When designing the system, we must assure that the sum of the potential drop in the anode and the variation in the soil around the cathode remains less than $350\,\text{mV}$, the allowable potential window to prevent both iron dissolution and hydrogen evolution. This rule carries over to other geometries for cathodic protection.

Table 18.1 Supplemental potential map for the base case

| Location | Metal to $\infty$ | Metal to soil | Soil to $\infty$ |
| :---: | :---: | :---: | :---: |
| Anode | 4.558 | 0.999 | 3.558 |
| Cathode, near side, $x = 0$ | -2.498 | -1.2 | -1.298 |
| Cathode, far side, $x = 0$ | -2.498 | -0.907 | -1.592 |
| Cathode, near side, $x = L$ | $-2.448^{a}$ | -1.15 | -1.298 |
| Cathode, far side, $x = L$ | $-2.448^{a}$ | -0.857 | -1.592 |
| Mg anode (1.0V overpotential) | -2.498 | -1.686 | -0.812 |

![Figure 18.15: Potentials in the conductors of the system. Variable resistors are suggested between the anode and the power supply cable. Source: Ref. 30. Reproduced with permission of The Electrochemical Society, Inc.](images/Figure_18_15.png)

Figure 18.16 presents the basis for design as a function of the geometric ratio $d/r_{c}$. The lower curve shows the dimensionless potential variation in the soil around the cathode. While shown for a particular value of $r_{c}/r_{a}$, this curve is not particularly sensitive to the value of the anode radius $r_{a}$. The upper curve for the dimensionless potential difference in the soil between the anode and the cathode is more sensitive to $r_{a}$ because the current and potential lines are concentrated near a small anode.

![Figure 18.16: Variation of potential in the soil around the cathode and the average potential drop in the soil between the anode and the cathode. Note the logarithmic scales. For comparison, the points show the potential difference between the anode and the cathode when the soil potential near the cathode is uniform (corresponding to the primary current distribution in this system). Source: Ref. 30. Reproduced with permission of The Electrochemical Society, Inc.](images/Figure_18_16.png)

(It would be somewhat more useful if the near point on the cathode were used instead of the average of the near and far points because then we could get the necessary applied potential by adding $2.2\,\text{V}$. See Figure 18.20.)

How do we use this design graph? First calculate $\kappa\Delta\Phi_{max}/i_{avg}r_{c}$ to find the allowed dimensionless potential variation around the cathode. You might want to use $300\,\text{mV}$ for $\Delta\Phi_{max}$ instead of $350\,\text{mV}$ to permit some potential variation within the anode itself. The calculated value constitutes the ordinate in Figure 18.16. Read across to the lower curve to find the distance $d$ necessary to place the anode from the cathode. Then, read up to the appropriate upper curve to get the potential drop in the soil between the anode and the cathode as part of finding the required rectifier potential. A more difficult job, as governed by a larger value of the required current density $i_{avg}$ or pipeline size $r_{c}$ or soil resistivity $1/\kappa$ (or a smaller allowed potential variation $\Delta\Phi_{max}$), requires a greater distance of separation and correspondingly a larger rectifier potential. In the opposite extreme (of low soil resistivity, etc.), the anode could be placed very near the protected pipeline with little concern. There can be no rule of thumb for how many pipe diameters away to place the anode.

In some cases, it may be necessary or desirable to use two anodes instead of one. For example, the life of the anode may be longer if it carries less current. Or it may be desirable to reduce the rectifier potential or reduce the spacing to confine the electric field to a region closer to the protected pipeline. If we ignore the interaction of the anodes, we can superpose the current and potential distributions due to single anodes placed at different positions.

![Figure 18.17: Equipotential contours for two symmetrically placed anodes, with rc/ra = 24 and d/rc = 1. Source: Ref. 30. Reproduced with permission of The Electrochemical Society, Inc.](images/Figure_18_17.png)

Let us illustrate this with the two anodes placed symmetrically on opposite sides of the pipeline to be protected. Figure 18.17 shows potential contours for a spacing of $d/r_{c} = 1$. The potential distribution due to a single anode at this distance, shown in Figure 18.18, is reflected about a vertical plane through the center of the cathode to get the distribution due to the second anode placed to the right of the cathode. To get the distribution due to the two anodes, add the two distributions and divide by 2, since each anode now carries half the current of the cathode. The dimensionless potential at the near position of the cathode, thus, is (0.6329 $-$ 1.5109)/2 $= - 0.439$, as shown in Figure 18.17. The top of the pipeline now becomes the “far” point, with a dimensionless potential of -0.929.

With the same values of $i_{avg}, r_{c}$, and $\kappa$ as before, the potential variation in the soil around the cathode at this anode spacing is $(0.929 - 0.439) \times 0.66 = 0.323\,\text{V}$, still within the window for proper protection. At the same time, the potential difference in the soil from the anode to the near part of the cathode is $(1.629 + 0.439) \times 0.66 = 1.365\,\text{V}$ (and the required applied potential has dropped from $7.056\,\text{V}$ for one anode to $3.564\,\text{V}$ for two anodes).

In this manner, one can construct a design diagram for two anodes placed symmetrically on either side of the pipeline. This is shown in Figure 18.19 along with the potential variation for a single anode and asymptotic forms. For two anodes, the potential variation is less and decreases more rapidly with separation distance than for one anode. Similar plots could be developed for more anodes symmetrically, or perhaps even unsymmetrically, placed by paying more attention to the details of the potential distribution, for example, in Figure 18.18, for a single anode. The superposition method is approximate in the sense that the anodes do not remain equipotential surfaces, but the approximation is good for small anodes. The cathode does retain its uniform current density since two solutions are being superposed and each has a uniform current density on the cathode.

The potential difference in the soil between the anode and the near part of the cathode, which enters directly into the potential required of the rectifier, depends logarithmically on the anode radius.

![Figure 18.18: Equipotential contours for one anode, rc/ra = 24 and d/rc = 1. Source: Ref. 30. Reproduced with permission of The Electrochemical Society, Inc.](images/Figure_18_18.png)

By subtracting logarithmic terms, one can develop a method of plotting that shows predominantly a dependence on $d/r_{c}$. This is shown in Figure 18.20 for one anode and in Figure 18.21 for two anodes symmetrically placed. ($\kappa(\Phi_{a} - \Phi_{near})/i_{avg}r_{c}$ is the desired quantity and in Figure 18.20 is approximately equal to $ln(D^{2}/r_{a}r_{c})$. The correction to this approximation is what is actually plotted in the figure, and similarly for Figure 18.21.)

It is a simple matter to develop a design spreadsheet based on the asymptotes in Figures 18.19 to 18.21; see Table 18.2. The first column is supposed to emphasize the one-anode case shown in Figures 18.12, 18.14, and 18.16; column 2 treats the two-anode case illustrated in Figures 18.17, 18.19, and 18.21. The first block of rows shows the input design parameters for each case; the only difference here is the distance of the anode from the pipeline, $d$ being 4.8 and $0.6\,\text{m}$ in these two columns.

The second block of rows shows aspects of the one-anode design, including key potential differences in the soil. Column 1 is fine, but column 2 shows that the anode spacing of $0.6\,\text{m}$ is too small and the potential window is exceeded ($1320\,\text{mV}$), although the required anode-to-cathode potential is reduced (to $4.58\,\text{V}$).

The third block of rows has the same results but for the two-anode design. Here, the anode spacing of $0.6\,\text{m}$ yields a potential variation near the cathode ($330\,\text{mV}$) that is within the specification.

The bottom five rows summarize the rectifier requirements, showing that most of the ohmic potential drop occurs in the anode leads (see Figure 18.15). Fortunately, all of this drop does not appear as potential variation in the soil around the protected cathode.

The dashed lines in Figures 18.19 to 18.21 are used to obtain $\Phi_{near} - \Phi_{far}$ and $\Phi_{anode} - \Phi_{near}$. The potential drop in the anode comes from equation 18.29, and that in the anode leads comes from a similar equation.

![Figure 18.19: Variation of potential in the soil around the cathode for one or two anodes. Asymptotes of values of \kappa\Delta\Phi/iavgrc for large d/rc are also shown (dashed lines). Source: Ref. 30. Reproduced with permission of The Electrochemical Society, Inc.](images/Figure_18_19.png)

Sacrificial Anodes Instead of using an anode and an external power source, it is sometimes possible to use a metal that tends to be very negative by its own chemical nature. Zinc and magnesium are commonly used in this role.

Zinc finds itself at about -$1.15\,\text{V}$ relative to a $Cu/CuSO_{4}$ electrode in the adjacent soil. Directly connecting it electrically to a steel surface will protect the steel without any danger of overprotection. Hence, it is frequently used as a covering layer on the surface, for example by dipping in molten zinc, electroplating steel with zinc, or otherwise coating (galvanized steel). Even though there are small holes in the coating, the exposed steel is still cathodically protected. Zinc dissolves in preference to iron when electrons are required to reduce oxygen molecules arriving at the surface.

Because it is so negative, zinc would be expected to dissolve in water, with the liberation of hydrogen. However, the overpotential for $H_{2}$ evolution on pure Zn is quite high, and the intended application of zinc is practical.

Because zinc is only as negative as -$1.15\,\text{V}$, it is limited in how large a surface can be protected by a remote zinc anode. It could not be used in the above pipeline example because there was required a $1.365\,\text{V}$ potential drop in the soil between the anode and the near part of the pipe even in the two-anode system.

![Figure 18.20: Correction for the potential difference in the soil between the anode and the near part of the cathode, for a cylindrical cathode with a single anode.](images/Figure_18_20.png)

Magnesium has a theoretical open-circuit potential of about -$2.7\,\text{V}$ relative to a $Cu/CuSO_{4}$ reference electrode, but because of spontaneous reaction (producing hydrogen) it instead finds itself at about -$1.7\,\text{V}$.[31] This means that the Mg has a limited life even if there is no additional current flow to protect a surface.

The more negative (than Zn) potential means that Mg could overprotect a surface. On the other hand, there is a greater possibility to place the anodes at a small distance in the soil from the surface to be protected. It is estimated[30] that the pipe treated above could be protected with 6 Mg anode wires ($1.5\,\text{cm}$ diameter) symmetrically placed around the pipe at a distance of $30\,\text{cm}$.

Passivation and Localized Corrosion Figure 18.13 sketched the passivation of iron at a potential of about -$0.4\,\text{V}$ relative to a $Cu/CuSO_{4}$ reference electrode. The rate of dissolution drops to a negligible value because of the formation at this potential of a protective oxide film.

This passivation means that anodic protection could be used; apply a potential to the steel structure so that all parts stay within, say, -0.3 and +$0.5\,\text{V}$ relative to a $Cu/CuSO_{4}$ reference electrode by means of a power supply and an auxiliary cathode. In addition, the current density under passivation conditions may be small, for example, $1\,\text{mA/cm}^{2}$. These two factors combined yield a larger value of the design parameter $\kappa\Delta\Phi_{max}/i_{avg}r_{c}$. However, failure to achieve proper protection on all parts of the surface could lead to catastrophic failure.

The phenomenon of passivation also leads to localized corrosion, of which pitting corrosion is a good example to discuss. A tiny fracture of the protective oxide can occur on a stochastic basis. Subsequently, an approximately hemispherical pit can form. Oxygen transport continues to the surrounding surface, which remains passivated. The anodic current required to balance this oxygen reduction is concentrated on the growing pit surface, and the resulting corrosion can be much more devastating than one might expect for conditions of uniform corrosion. Ionic migration into the anodic pit increases the chloride ion concentration, which enhances the instability of the passive oxide beyond that due to the lack of oxygen transport in this region.

![Figure 18.21: Correction for the potential difference in the soil between the anode and the near part of the cathode, for a cylindrical cathode with two anodes symmetrically placed.](images/Figure_18_21.png)

Water-line corrosion and crevice corrosion are other forms of localized corrosion resulting from differential aeration of the surface.

Stainless steels achieve greater corrosion resistance by passivating more easily-that is, by being able to sustain only a small anodic current density before the passive oxide film appears.

## PROBLEMS

18.1 The inner radius of a capillary tube is $r_{0}$, and its length is $L$. An electrode entirely fills the cross section at one end. The outer radius of the capillary tube can be taken to be very large, and the counterelectrode is placed a great distance from the open mouth of the capillary tube.

(a) Describe in words or with a sketch the primary distribution of current on the electrode at the end of the capillary. Consider explicitly the cases where $L$ is very large or very small.

Table 18.2 Design spreadsheet

| Protection of one pipeline with parallel cylindrical anodes |  |  |
| 4.8 | 0.6 | $m$, distance of anode from pipeline, $d$ |
| 100,000 | 100,000 | $\Omega$ cm, soil resistivity |
| :---: | :---: | :---: |
| 0.00107 | 0.00107 | $\Omega/m$, anode resistance per unit length |
| 1.1 | 1.1 | $mA/m^{2}$, pipe current density |
| 26 | 26 | mA/m, maximum allowed anode current per unit length |
| 150 | 150 | $m$, half the distance between anode connections, $L$ |
| 2.5 | 2.5 | cm, anode radius, $r_{a}$ |
| 0.6 | 0.6 | $m$, pipe radius, $r_{c}$ |
| One-anode design |  |  |
| 0.44444 | 2 | dimensionless potential, near-far |
| 7.35952 | 3.60559 | dimensionless potential, anode-near |
| 293.33 | 1320 | mV, soil potential difference, near-far |
| 4.86 | 2.38 | $V$, soil potential difference, anode-near |
| 4.15 | 4.15 | mA/m, anode current per unit length |
| 49.92 | 49.92 | mV, ohmic drop in anode |
| 1.24 | 1.24 | A, required current per anode connection |
| 7.06 | 4.58 | $V$, applied potential at $x = 0$ |
| Two-anode design |  |  |
| 0.02469 | 0.5 | dimensionless potential, near-far |
| 4.53287 | 2.0631 | dimensionless potential, anode-near |
| 16.30 | 330.00 | mV, soil potential difference, near-far |
| 2.99 | 1.36 | $V$, soil potential difference, anode-near |
| 2.07 | 2.07 | mA/m, anode current per unit length |
| 24.96 | 24.96 | mV, ohmic drop in anode |
| 0.62 | 0.62 | A, required current per anode connection |
| 5.19 | 3.56 | $V$, applied potential at $x = 0$ |
| 3600.00 | 3600.00 | $m$, pipe length to be protected with one rectifier |
| 0.0042 | 0.0042 | $\Omega/m$, lead wire resistance per unit length |
| 28.22 | 28.22 | $V$, lead wire potential drop |
| 14.93 | 14.93 | A, rectifier current |
| 35.27 | 32.80 | $V$, rectifier potential (one anode) |

^aBoldnumberscallattentiontocriticalnumbersinthedesignwithrespecttotheallowedpotentialvariationof 350mVinthesoiladjacenttotheprotectedstructure.

(b) Tell how the secondary current distribution on the electrode might be different from that described in part (a).

(c) For a capillary length several times the capillary diameter, the resistance of the system can be approximated by the value $L/\pi r_{0}^{2}\kappa$, where $\kappa$ is the conductivity of the electrolytic solution. This expression does not include an end effect corresponding to the gathering together of the current lines as they enter the capillary tube from the bulk solution.

To assess this end effect, what differential equation should be solved to determine the potential distribution in the region near the mouth of the capillary tube? Ignore concentration variations. Write out the equation and state its name. If you write out the equation in a particular coordinate system, be sure to define that coordinate system.

(d) Indicate carefully the boundary conditions to be satisfied by the solution of the differential equation of part (c). Phrase the problem so that the length $L$ of the capillary tube will not be involved in the determination of the end-effect correction. That is, take $L$ to be so large that its value does not affect the potential distribution in the region near the open mouth of the tube. Be sure to state enough boundary conditions to determine the potential distribution in this region, but do not state any extra boundary conditions.

![Figure 18.22: Ring-disk electrode, frequently rotated to provide a known hydrodynamic flow.](images/Figure_18_22.png)

(e) If you had before you the solution to the problem posed in parts (c) and (d), how would you evaluate the end-effect correction to the resistance?

(f) From dimensional considerations state the order of magnitude of the end-effect correction as a resistance to be added to the value stated in part (c).

$18.2\,\text{A}$ sectioned electrode is to be used to test the efficacy of plating baths. In an insulating plane, there is a disk electrode of radius $r_{0}$ surrounded by an insulated surface from $r = r_{0}$ to $r = r_{1}$, which in turn is surrounded by a ring electrode from $r = r_{1}$ to $r = r_{2}$ (see Figure 18.22). This device is rotated just like a conventional rotating-disk electrode. The ring and disk electrodes are maintained at the same potential (with a distant counterelectrode), but the current can be measured separately to each.

(a) Describe the limiting-current distribution on this two-electrode system. What happens as the gap distance $r_{1} - r_{0}$ goes to zero?

(b) If the exchange current density is about $10^{-3} A/cm^{2}$ and the solution conductivity is about $0.01\,\text{S/cm}$ at $35^\circ\text{C}$, how large should the ring-disk system be for the ring electrode to have an average current density about 1.5 times that of the disk electrode? Assume that the areas of the ring and disk are about equal and that the gap is of negligible width. To measure approximately the exchange current density by this technique, it is desirable to operate under conditions such that linear electrode kinetics applies.

(c) What is the maximum current that should be passed to ensure that the system is operated in the linear range and not in the Tafel range? State your criterion clearly before calculating the result.

(d) At this current, estimate the difference in ohmic potential drop to the ring and disk electrodes. State clearly the assumptions you make as you arrive at a numerical value.

(e) At this current, it is desired to operate at 10% (or less) of limiting current. What minimum rotation speed does this imply if the gold reactant (in the form of $KAu(CN)_{2}$) is at a concentration of $0.02\,\text{mol}$/liter in the bulk? Assume values of any other physical properties you need.

![Figure 18.23: A section of a plate of thickness L with a two-dimensional slot of width h through its thickness.](images/Figure_18_23.png)

18.3 It is desired to copper plate the faces of printed-circuit boards that are $20\,\text{cm}$ long, $10\,\text{cm}$ wide, and $0.02\,\text{cm}$ thick. Not only are the faces to be plated, but also the holes, which are $0.004\,\text{cm}$ in diameter, are to have a thin coating of copper. A circuit board is in a well-stirred plating bath between two counterelectrodes placed $3\,\text{cm}$ from each face.

(a) Sketch the primary distribution of the current across the entire face of the circuit board.

Sketch also the primary distribution within a hole and on the adjacent part of the face.

(b) Describe how the secondary current distribution would be expected to differ from the primary distribution.

(c) Set up, but do not solve, the equations and boundary conditions for the secondary distribution on the face of the circuit board. For this purpose, ignore the holes in the board.

Polypropylene holders position the board in the middle of the tank, but at the same time they mask off $0.5\,\text{cm}$ on two opposite edges of the board. Otherwise, the boards fill the entire cross section of the cell.

$18.4\,\text{A}$ plate of thickness $L$ has a two-dimensional slot of width $h$ through its thickness (see Figure 18.23). The origin of rectangular coordinates is at the centerline of the plate and the centerline of the slot. Two counterelectrodes are equally spaced on either side of the plate. We want to consider the possibility that deep within the slot the potential distribution is given by $\lambda z \lambda y$ $\Phi =$ A $cosh cos$ , $h h$ where A is a constant.

(a) Does this potential distribution satisfy Laplace’s equation?

(b) What boundary condition would be satisfied along the centerline of the plate ($z =$ 0)?

Is this reasonable from the point of view of the symmetry conditions prevailing for this system? Is this reasonable from the point of view of the suggested analytic form for the potential?

(c) What boundary condition would be satisfied along the centerline of the slot ($y =$ 0)? Is this reasonable from the point of view of the symmetry conditions prevailing for this system?

Is this reasonable from the point of view of the suggested analytic form for the potential?

(d) Is there a saddle point in the potential at the origin?

(e) Along the electrode surface (within the slot), what is the distribution of the current density that contributes to the overall electrode current?

(f) For a deep slot, what is the penetration depth according to the suggested analytic solution?

(When quantities vary exponentially with distance, the penetration depth is the distance over which such quantities vary by a factor of $e.$)

(g) For the primary current and potential distribution, determine the parameter $\lambda$ and a numerical value for the penetration depth. (The plate potential is zero.)

(h) For the secondary distribution, where linear electrode kinetics is obeyed with an exchange current density of $i_{0} = 5 \times 10^{-4} A/cm^{2}$, discuss how to determine the parameter $\lambda$ and a numerical value for the penetration depth. A clear graphical method for determining $\lambda$ and an indication of how its value depends on the magnitude of $i_{0}$ would be sufficient.

![Figure 18.24: An electrode at angle \theta = 0 meets an insulator at angle \theta = \alpha.](images/Figure_18_24.png)

18.5 An electrode at angle $\theta = 0$ meets an insulator at angle $\theta = \alpha$ (see Figure 18.24). Show how the primary current and potential distributions vary in this corner region by solving Laplace’s equation in an appropriate coordinate system with appropriate boundary conditions. Assume that the potential shows a power dependence on the distance $r$ from the corner itself.

18.6 Pitting corrosion involves the growth of a hemispherical pit in a ferrous alloy. The hemispherical surface dissolves in the active region at a current density of $5\,\text{A/cm}^{2}$, while the surrounding plane is passivated and can be approximated as an insulator (with the counterelectrode far away, at infinity). When the pit has grown to a diameter of $0.2\,\text{mm}$, estimate the potential in the solution at two positions-the lip of the pit and the base of the pit-both relative to the solution far away. Use an order-of-magnitude estimate. The electrolytic solution has a conductivity of $0.07\,\text{S/cm}$.

18.7 The Hull cell (see Figure 18.25) is used to test the “throwing power” of plating baths by assessing how nonuniform a deposit will form on an electrode, all parts of which are not equally accessible. There are two planar electrodes at opposite ends of the cell; one electrode is perpendicular to four insulating boundaries of the cell, but the other is at an angle $\alpha$ with one of the insulating walls, as shown. The cell also reveals the nature of the deposit that will form at the different current densities that occur along its surface.

![Figure 18.25: Top view of the Hull cell.](images/Figure_18_25.png)

As an extreme case, it is desired to calculate the maximum potential variation that can occur in the solution adjacent to each electrode, and it is assumed that this occurs when there is a uniform current density on each electrode. Determine this distribution of potential in the solution under this condition and evaluate the maximum potential variation in the solution adjacent to each electrode. Further assume for this calculation that the solution is very well stirred and that the metal of each electrode is a very good electrical conductor.

Obtain numerical values for the case where the anode is $10\,\text{cm}$ by $10\,\text{cm}$ and is $10\,\text{cm}$ from the cathode at the nearest point, the angle $\alpha$ is $45^\circ$, the current density on the anode is $20\,\text{mA/cm}^{2}$, and the solution conductivity is $0.06\,\text{S/cm}$.

18.8 The primary current distribution frequently represents the opposite extreme of being nonuniform on electrodes. Sketch the primary distributions on the two electrodes of the Hull cell and discuss any salient features shown on the sketch.

18.9 The solution placed in the Hull cell has $0.1\,\text{mol}$/liter of $AgNO_{3}$ with more or less supporting electrolyte of $HNO_{3}$, and the electrodes are both silver. In the absence of any overt stirring in the cell, which electrode would be expected to reach a limiting current first? Cite formulas, principles, and methods by which you would estimate the average limiting-current density on this electrode.

$18.10\,\text{A}$ copper disk rotated in seawater is observed to corrode preferentially near the periphery.

An iron disk, on the other hand, is observed to corrode preferentially near the center. Discuss qualitatively these observations.

18.11 Two plane insulators meet at an angle $\alpha$. It is desired to ascertain the distributions of current and potential near such a corner. In particular, how much current penetrates into an acute corner, and might current densities reach infinity for some large angles? Write down Laplace’s equation in cylindrical coordinates, where the $z$ axis is the line of intersection of the insulating planes. Seek the simplest, nontrivial solution for the potential $\Phi$ with no $z$ dependence and satisfaction of the correct boundary conditions on the insulators.

18.12 In Problem 18.5, the primary potential distribution near an electrode edge was determined. This distribution is strictly valid only when the polarization parameter (J or $\delta$) is infinite. For large, finite values of the polarization parameter, this distribution is a good approximation for large $r$, where for linear kinetics $r = r(\alpha_{a} + \alpha_{c})Fi_{0}/RT\kappa$ and for Tafel kinetics $r = r(\alpha_{a}FP_{0}/RT\kappa)^{2\beta/\pi}$ and where $\beta$ is the angle between the insulator and the electrode (written as $\alpha$ in Problem 18.5).

Near the corner, the primary current density on the electrode varies as $i_{n} \rightarrow P_{0}r^{\beta}$ , where $P_{0}$ is a parameter which depends on the overall geometry and current.

(a) Substitute $r$ and a stretched potential, $\alpha_{a}F 2\beta \alpha_{a}FP_{0} \alpha_{a}Fi_{0}$ $\varphi = (V - \Phi) - ln + ln$ , $RT \pi RT\kappa RT\kappa$ into a Tafel kinetics boundary condition and a matching condition, $2\beta \pi\theta$ $\Phi(r \rightarrow \infty) = -$ P $r^{\pi/2\beta}$ sin , $\pi\kappa^{0} 2\beta$ to show that the resulting problem statement, in terms of the stretched variables, is free of parameters. (Assume that $V = 0.$) Use the stretched variables to predict how the current density at the electrode edge depends on $P_{0}$ for large $P_{0}$.

(b) For linear kinetics, how must the potential be stretched for the problem statement to be free of parameters? How does $i_{edge}/i_{avg}$ depend on $i_{0}$ for large exchange current densities?

In both cases, the results should show that $i_{edge}/i_{avg}$ approaches an infinite value for obtuse angles and a zero value for acute angles.

18.13 Calculate the potential and pH values in Figure 18.9 from the following thermodynamic data (at $25^\circ\text{C}$):

Substance State $\mu_{i}^{0}(kJ/mol)$ Fe Solid 0 $Fe^{2+}$ Dilute -78.90 $Fe(OH)_{2}$ Solid -486.5 $OH^{-}$ Dilute -157.244 $Fe^{3+}$ Dilute -4.7 $H^{+}$ Dilute 0 $H_{2}$ Gas 0 $O_{2}$ Gas 0 $H_{2}$ Liquid -237.129

18.14 What is the $p_{O_{2}}$ value at the position of the $H_{2}$ line on Figure 18.9?

Answer: exp(-1.229 $\times 96487/2 \times 8.3143 \times 298.15) = 4.1 \times 10^{-11}$ bar.

18.15 Compare and contrast the parameter analysis below equation 18.27 with the dimensional analysis in Sections 18.2 and 18.3 for primary and secondary current distribution problems.

$18.16\,\text{A}$ large horizontal steel surface (the bottom of a storage tank) is to be cathodically protected by a series of horizontal anodes of radius $r_{a}$ buried at a depth $h$ below the protected surface and spaced (center to center) at a distance $d$ from each other.

(a) Draw a clear sketch of the geometric situation. Emphasize a repeating section. Label clearly the “near” point and the “far” point on the protected surface.

(b) Define the dimensionless design correlation that should be put together to cover this situation, if the protected surface can be assumed to require a uniform cathodic protection current density $i_{avg}$ (taken to be positive for convenience), the soil can be assumed to have a uniform conductivity $\kappa$, and the protected surface is required to be maintained between -0.85 and -$1.20\,\text{V}$ relative to an adjacent $Cu/CuSO_{4}$ reference electrode. What geometric ratios govern the problem?

(c) What differential equation and boundary conditions should govern the potential distribution in this problem? Make liberal use of the sketch developed in part (a).

(d) Discuss qualitatively how the design criteria would depend on a critical geometric ratio.

Use a sketch to illustrate this result.

18.17 Discuss using $\kappa\Delta\Phi_{max}/i_{avg}$ as a length characteristic of how large a cathode can be protected cathodically.

18.18 Derive equation 18.29.

18.19 The cathode current density shown in Figure 18.13 is not strictly constant in the range from -0.85 to -$1.20\,\text{V}$ relative to a saturated $Cu/CuSO_{4}$ reference electrode. Discuss as quantitatively as possible whether the design procedure using the constant oxygen reduction current density is conservative if the criterion for proper design remains as stated in terms of the cathode potential relative to the adjacent soil.

18.20 Develop Problem 18.19 more fully and discuss the greater complexity, not in terms of computation but in terms of expressing the results in simple design plots.

18.21 The criterion of potential range is frequently applied in a current-off or interruption method.

Is this the same as looking at the potential with the current on? (See Ref. [32].) Do ohmic drops really disappear when the current is interrupted, or should the same care be exercised to extrapolate the soil potential to the surface of the cathode? Estimate a time constant, based on the double-layer capacity ($r_{c}C/\kappa$).

18.22 Interpret the Pourbaix diagram (Figure 18.9) to determine whether reaction 18.23 occurs spontaneously. Indicate your reasoning.

18.23 Sketch current lines on an equipotential diagram such as Figure 18.14 or 18.17.

## NOTATION

- $c_{i}$ concentration of species $i, mol/cm^{3}$

- $F$ Faraday’s constant, 96,$487\,\text{C}$/mol

- $h$ distance between walls of flow channel, $\text{cm}$

- $i_{n}$ normal component of current density at an electrode, $A/cm^{2}$

- $i_{0}$ exchange current density, $A/cm^{2}$

- $I$ total current, $\text{A}$

- J dimensionless exchange current density

- $K$ complete elliptic integral of the first kind

- $L$ length of electrodes, $\text{cm}$

- $L$ characteristic length, $\text{cm}$

- $r$ radial position coordinate, $\text{cm}$

- $r_{0}$ radius of disk electrode, $\text{cm}$

- $R$ universal gas constant, $8.3143\,\text{J/mol}$\cdot $K$

- $R$ resistance, $\Omega$

- $T$ absolute temperature, $K$

- $u_{i}$ mobility of species $i, cm^{2} mol/J\cdot s$

- $V$ potential of an electrode, $V$

- W width of electrodes, $\text{cm}$

- Wa Wagner number

- $x$ distance measured along an electrode surface, $\text{cm}$

- $y$ normal distance from the surface, $\text{cm}$

- $z_{i}$ charge number of species $i$

- $\alpha_{a}, \alpha_{c}$ transfer coefficients

- $\delta$ dimensionless average current density

- $\epsilon \pi$ L/2h

- $\eta_{s}$ surface overpotential, $V$

- $\kappa$ conductivity, $\text{S/cm}$

- $\Phi$ electric potential, $V$

- Subscripts

- avg average

- 0 at the electrode surface

## REFERENCES

1. $H. S$. Carslaw and J. C. Jaeger, Conduction of Heat in Solids (Oxford: Clarendon Press, 1959).

2. John David Jackson, Classical Electrodynamics (New York: Wiley, 1975).

3. $L. M$. Milne-Thomson, Theoretical Hydrodynamics (New York: Macmillan, 1960).

4. Robert $H$. Rousselot, Répartition du potentiel et du courant dans les électrolytes (Paris: Dunod, 1959).

5. John Kronsbein, “Current and Metal Distribution in Electrodeposition. $I$ Critical Review of the Literature,” Plating, 37 (1950), 851-854.

6. $R. N$. Fleck, Numerical Evaluation of Current Distribution in Electrochemical Systems, MS thesis, University of California, Berkeley, September 1964 (UCRL-11612).

7. Alan C. West and John Newman, “Determining Current Distributions Governed by Laplace’s Equation,” Modem Aspects of Electrochemistry, 23 (1992), 101-147.

8. $H$. Fletcher Moulton, “Current Flow in Rectangular Conductors,” Proceedings of the London Mathematical Society (ser. 2), 3 (1905), 104-110.

9. Ruel $V$. Churchill, Complex Variables and Applications (New York: McGraw-Hill, 1960).

10. Milton Abramowitz and Irene A. Stegun, eds., Handbook of Mathematical Functions, (Washington, DC:

National Bureau of Standards, 1964), $p$. 608.

11. Charles Kasper, “The Theory of the Potential and the Technical Practice of Electrodeposition,” Transactions of the Electrochemical Society, 77 (1940), 353-384; 78 (1940), 131-160; 82 (1942), 153-184.

12. Fumio Hine, Shiro Yoshizawa, and Shinzo Okada, “Effect of Walls of Electrolytic Cells on Current Distribution,” Journal of the Electrochemical Society, 103 (1956), 186-193.

13. Carl Wagner, “Calculation of the Current Distributions at Electrodes Involving Slots,” Plating, 48 (1961), 997-1002.

14. Kaoru Kojima, “Engineering Analysis of Electrolytic Cells: Electric Resistance between Electrodes,” Research Reports of the Faculty of Engineering. Niigata University, No. 13 (1964).

15. Ulrich Grigull, Die Grundgesetze der Wärmeübertragung (Berlin: Springer, 1955), $p$. 117.

16. John Newman, “Resistance for Flow of Current to a Disk,” Journal of the Electrochemical Society, 113 (1966), 501-502.

17. Ruel $V$ Churchill, Fourier Series and Boundary Value Problems (New York: McGrawHill, 1963).

18. Parry Moon and Domina Eberle Spencer, Field Theory Handbook (Berlin: Springer, 1961).

19. $T$. P. Hoar and J. $N$. Agar, “Factors in Throwing Power Illustrated by Potential-Current Diagrams,” Discussions of the Faraday Society, No. 1 (1947), 162-168.

20. John Newman, “Current Distribution on a Rotating Disk below the Limiting Current,” Journal of the Electrochemical Society, 113 (1966), 1235-1241.

21. Carl Wagner, “Theoretical Analysis of the Current Density Distribution in Electrolytic Cells,” Journal of the Electrochemical Society, 98 (1951), 116-128.

22. $N$. P. Gnusin, $N$. P. Poddubnyˇı, $E. N$. Rudenko, and A. $G$. Fomin, “Raspredelenie toka na katode $v$ vide polosy $v$ poluprostranstve elektrolita $s$ polyarizatsionnoˇı krivoˇı vyrazhaemoˇı formulaˇı Tafelya,” Elektrokhimiya, 1 (1965), 452-459.

23. W. $R$. Parrish and John Newman, “Current Distribution on a Plane Electrode below the Limiting Current,” Journal of the Electrochemical Society, 116 (1969), 169-172.

24. W. $R$. Parrish and John Newman, “Current Distributions on Plane, Parallel Electrodes in Channel Flow,” Journal of the Electrochemical Society, 117 (1970), 43-48.

25. Leonard Nanis and Wallace Kesselman, “Engineering Applications of Current and Potential Distributions in Disk Electrode Systems,” Journal of the Electrochemical Society, 118 (1971), 454-461.

26. Ralph White and John Newman, “Simultaneous Reactions on a Rotating-Disk Electrode,” Journal of Electroanalytical Chemistry, 82 (1977), 173-186.

27. Sonny Xiao-zhe Li and John Newman, “Cathodic Protection for Disks of Various Diameters,” Journal of the Electrochemical Society, 148 (2001), B157-B162.

28. John Newman and J. $E$. Harrar, “Potential Distribution in Axisymmetric Mercury-Pool Electrolysis Cells at the Limiting Current,” Journal of the Electrochemical Society, 120 (1973), 1041-1044.

29. William $H$. Smyrl and John Newman, “Detection of Nonuniform Current Distribution on a Disk Electrode,” Journal of the Electrochemical Society, 119 (1972), 208-212.

30. John Newman, “Cathodic Protection with Parallel Cylinders,” Journal of the Electrochemical Society, 138 (1991), 3554-3560.

31. Mars $G$. Fontana and Norbert $D$. Greene, Corrosion Enginering (New York: McGrawHill, 1978).

32. John Newman, “Ohmic Potential Measured by Interrupter Techniques,” Journal of the Electrochemical Society, 117 (1970), 507-508.
