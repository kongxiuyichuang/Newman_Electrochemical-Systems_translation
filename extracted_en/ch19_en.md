# Chapter 19: Effect of Migration on Limiting Currents

EFFECT OF MIGRATION ON LIMITING CURRENTS Chapter 17 treated convective-transport problems, mostly at the limiting current and with an excess of supporting electrolyte. A relatively simple problem results if the current is maintained at a limiting value, but the concentration of supporting electrolyte is reduced relative to the concentration of the reacting ions. Since the current is at its limiting value, the ohmic potential drop in the bulk of the solution is still $negligible,^{*}$ and the current distribution is determined by mass transfer in the diffusion layer. However, the presence of an electric field in the diffusion layer can lead to an increase or a decrease in the limiting current due to migration of the reacting ions.

Let us regard Figure 17.1 as the concentration profile of $CuSO_{4}$ for deposition at the limiting current. Within the diffusion layer, migration and diffusion contribute to mass transfer. The electric field is then very high at the electrode surface because the concentration is zero there. If we now add an inert electrolyte, such as $H_{2}SO_{4}$, the electric field will be greatly diminished, particularly at the electrode surface. The contribution of migration decreases, and the limiting current is reduced.

Because of the electroneutrality condition 16.3, solutions of only two ions also satisfy the equation of convective diffusion 17.2 but with $D_{i}$, replaced by the diffusion coefficient $D$ of the electrolyte (see Section 11.4). Consequently, it is relatively simple to solve convective-transport problems at the limiting current for these solutions (see Section 17.13). These results indicate an enhancement of the limiting current compared to the same discharging ions in a solution with excess inert electrolyte, and this can be attributed to the effect of migration in the diffusion layer.

There is some interest in calculating the limiting current for intermediate cases where there is some inert electrolyte but not a large excess. Eucken[1] gave the solution for three ion types in systems that could be represented by a stagnant Nernst diffusion layer (see also reference [2]). Because experimental data[3] for the discharge of hydrogen ions on growing mercury drops did not agree with Eucken’s formula, Heyrovský[4] rejected his method and introduced a correction factor involving the transference number of the discharging ion. This transference-number correction is not based on quantitative arguments, but it has become entrenched in the electrochemical literature.

Okada et al.[5] have considered the effect of ionic migration on limiting currents for a growing mercury drop, and Gordon et al.[6] for a rotating-disk electrode. Newman[7] has treated the effect for four cases: the rotating disk, the growing mercury drop, penetration into a semi-infinite medium, and the stagnant Nernst diffusion layer. The ratio $I_{L}/I_{D}$ of the limiting current to the limiting diffusion current, calculated as in Chapter 17 on convective-transport problems with excess supporting electrolyte, is a convenient measure of the effect of migration and depends on the ratios of concentrations in the bulk solution.

The effect of migration on limiting currents is a simple example of a phenomenon that does not occur in nonelectrolytic systems, in contrast to the convective-transport problems that have direct analogs in heat transfer and nonelectrolytic mass transfer.

## 19.1 ANALYSIS

For the rotating disk, the normal component of the velocity depends only on $y$, the distance from the disk (see Section 15.4). Consequently, $c_{i}$, and $\Phi$ also depend only on $y$ in the diffusion layer, and the limiting-current density is uniform over the surface of the disk. Equations 16.1 and 16.2 can be combined to yield

$$
D_{i} \frac{d^{2}c_{i}}{dy^{2}} - v_{y} \frac{dc_{i}}{dy} + z_{i}u_{i}F(c_{i} \frac{d^{2}\Phi}{dy^{2}} + \frac{dc_{i}}{dy} \frac{d\Phi}{dy} ) = 0. \tag{19.1}
$$

We further approximate the velocity by the first term of its power series expansion in $y$:

$$
v_{y} = -a\Omega^{√} \frac{\Omega}{\nu} y^{2}, \tag{19.2}
$$

where a $= 0.51023$. This approximation should be valid within the diffusion layer at high Schmidt numbers. With the new variable

$$
\xi = y( \frac{a\nu}{3D_{R}} )^{^{1/3}√} \frac{\Omega}{\nu} , \tag{19.3}
$$

where $D_{R}$ is the diffusion coefficient of the limiting reactant, equation 19.1 becomes

$$
\frac{D_{i}}{D_{R}} c_{i}^{''} + 3\xi^{2}c_{i}' + \frac{z_{i}u_{i}F}{D_{R}} (c_{i}\Phi^{''} + c_{i}'\Phi') = 0, \tag{19.4}
$$

where primes denote differentiation with respect to $\xi$.

There is one equation of the form of equation 19.4 for each solute species. These equations are to be solved in conjunction with the electroneutrality equation 16.3 for the solute concentrations $c_{i}$ and the potential $\Phi$.

For boundary conditions we can state

$$
c_{i} = c_{i\infty} at\xi = \infty, \Phi = 0 at\xi = \xi_{\max }, \tag{19.5}
$$

where $\xi_{max}$, the zero of potential, can be chosen arbitrarily. Let the electrode reaction be represented by equation 16.7. Then, the normal component of the flux density of a species at the electrode is related to the normal component of the current density by equation 16.8. Since we do not know the current density in advance, we instead relate the flux density of a species to the flux of the limiting reactant:

$\partial\Phi \partial c_{i} s_{i} \partial\Phi \partial c_{R}$ $z$ ̇u Fc $+ D = (z u$ Fc $+ D$ ) (19.6) $^{i}^{i}^{i} \partial y^{i} \partial y s_{R}^{R}^{R}^{R} \partial y^{R} \partial y$ at $y = 0$. In terms of the variable $\xi$, this becomes

$$
z_{i}u_{i}Fc_{i}\Phi' + D_{i}c_{i}' = \frac{s_{i}}{s_{R}} (z_{R}u_{R}Fc_{R}\Phi' + D_{R}c_{R}') at\xi = 0. \tag{19.7}
$$

The boundary condition for the limiting reactant at the limiting current is

$$
c_{R} = 0 at\xi = 0. \tag{19.8}
$$

These boundary conditions should be sufficient for the problem at hand. Equations 19.4 and 16.3 constitute a set of coupled, nonlinear, ordinary differential equations with boundary conditions at zero and infinity. These can be solved readily by the numerical method described in Appendix C. In fact, the computer program for this particular problem is reproduced there. The results are discussed in the next few sections. After the concentration and potential profiles are calculated, the limiting current density can be obtained from the flux of the limiting reactant. The ratio $I_{L}/I_{D}$ of the limiting current to the limiting diffusion current is a convenient measure of the effect of migration.

The problem is similar for the effect of migration in other hydrodynamic situations. For a mercury drop growing in a solution that initially had a uniform composition, the transient transport equations can be reduced to

$$
\frac{D_{i}}{D_{R}} c_{i}^{''} + 2\xi c_{i}' + \frac{z_{i}u_{i}F}{D_{R}} (c_{i}\Phi^{''} + c_{i}'\Phi') = 0, \tag{19.9}
$$

if we make the same approximations as are used in the derivation of the Ilkovicˇ equation 17.81 (without the correction term). Equation 19.9 replaces equation 19.4 for the disk. For a mercury drop growing at a constant volumetric rate, $\xi$ has the meaning

$$
\xi = y( \frac{7}{12D_{R}t} )^{1/2}, \tag{19.10}
$$

although the analysis is not restricted to this case.

For mass transfer to a plane electrode from an infinite, stagnant medium, the transient transport equations also reduce to equation 19.9, where $\xi$ now has the meaning

$$
\xi = \frac{y}{\sqrt{4D_{R}t}} . \tag{19.11}
$$

For steady mass transfer in a fictitious, stagnant, Nernst diffusion layer of thickness $\delta$, the transport equations are

$$
\frac{D_{i}}{D_{R}} c_{i}^{''} + \frac{z_{i}u_{i}F}{D_{R}} (c_{i}\Phi^{''} + c_{i}'\Phi') = 0, \tag{19.12}
$$

where $y$

$$
\xi =_{\delta}. \tag{19.13}
$$

These several cases are very similar and can all be handled by the same computer program, particularly since the boundary conditions 19.5, 19.7, and 19.8 apply to all cases at the limiting current (except that condition 19.5 is applied at $\xi = 1$ for the Nernst diffusion layer).

Since the mathematical problems are identical for the growing mercury drops and penetration into an infinite stagnant medium, the correction factor $I_{L}/I_{D}$ is exactly the same for these two transient processes. One can also use the Lighthill transformation (see Sections 17.5 and 17.6) to show[8] that the correction factor for steady transfer in arbitrary two-dimensional and axisymmetric diffusion layers is exactly the same as that calculated for the rotating disk. This means that the current density is distributed along the electrode in the same manner as when migration is neglected (see Chapter 17), but the magnitude of the current density at all points is increased or diminished by a constant factor, $I_{L}/I_{D}$, which depends upon the bulk composition of the solution.

## 19.2 CORRECTION FACTOR FOR LIMITING CURRENTS

Figure 19.1 shows[7] the ratio $I_{L}/I_{D}$ for metal deposition on a rotating disk electrode. Consider the solid curve for the $CuSO_{4}-H_{2}SO_{4}$ system. The so-called diffusion limiting current is that which exists when there is a small amount of $CuSO_{4}$ in a great excess of $H_{2}SO_{4}$, since migration should then make no contribution. Hence, the abscissa is the square root of the ratio of the normality of the added ion to that of the counterion, and the ordinate shows how the limiting current is enhanced by the effect of migration. For $r = 0$, we have a solution of the single salt $CuSO_{4}$. We see that it makes little difference whether we add $MgSO_{4}$ or $H_{2}SO_{4}$. A curve for the deposition of silver from solutions of $AgNO_{3}$ and $HNO_{3}$ is also shown.

The square-root scale is used on the abscissa since the addition of only a small amount of supporting electrolyte to the solution of a single salt causes a considerable reduction of the limiting current because it strongly affects the electric field at the electrode surface where the reactant concentration goes to zero.

We have also been able to calculate this effect of migration for several other hydrodynamic situations; a growing mercury drop as encountered in polarography; a fictitious, stagnant, Nernst diffusion layer; and penetration into a semi-infinite stagnant medium. The differences in the effect of migration, among these situations, are pronounced only when the reactant ion has a diffusion coefficient considerably different from the other ions present, as shown in Figure 19.2 for hydrogen ion discharge from HCl-KCl solutions. Here, the polarographic data of Šlendyk[3] are shown for comparison. Theory and experiment agree well for the $0.001\,\text{N}$ HCl solutions. The discrepancy for the $0.01\,\text{N}$ HCl solutions can be attributed[9] to the fact that the solubility limit for the hydrogen produced in the electrode reaction is exceeded and the gas bubbles stir the solution in a way not accounted for in the theory.

The effect of migration does not always enhance the limiting current. For cathodic reduction of an anion, such as ferricyanide in KOH solutions, migration reduces the limiting current because the direction of the electric field is then such as to tend to drive the anions away from the electrode. This is shown in Figure 19.3 for equimolar bulk concentrations of ferricyanide and ferrocyanide. The effect of ionic migration is always relatively small in redox systems because the product ion is always present at the electrode surface. Thus, in the absence of both the supporting electrolyte and the product ion in the bulk solution, $I_{L}/I_{D} = 0.866$ for the cathodic $process,^{†}$ and $I_{L}/I_{D} = 1.169$ for the anodic process on a rotating-disk electrode.

![Figure 19.1: Effect of migration on limiting currents for metal deposition on a disk electrode. Source: Newman 1966.[7] Reproduced with permission of the American Chemical Society.](images/Figure_19_1.png)

![Figure 19.2: Effect of migration on limiting currents in discharge of hydrogen ions from KCl solutions. Lines represent values calculated with the present theory. Source: Newman 1966.[7] Reproduced with permission of the American Chemical Society.](images/Figure_19_2.png)

We find that the correction factor for the effect of migration on limiting currents for unsteady transfer from a stagnant, semi-infinite fluid to a plane electrode follows exactly the curve for unsteady transfer to a growing mercury drop. Also, the effect is exactly the same[8] for steady transfer in arbitrary two-dimensional and axisymmetric diffusion layers as that shown for the rotating disk. The quasi-potential transformation[10] permits many interesting problems with one electrode reaction and stagnant conditions to be treated like the Nernst stagnant diffusion layer. The geometry-dependent part of the problem reduces to Laplace’s equation for the quasi-potential in the given geometry (solved by the methods described in Chapter 18), and the chemical part is identical to treating a Nernst diffusion layer, with even the possibility of variation of physical properties and any number of equilibrated homogeneous reactions.[11-13] Microelectrodes can also fall into this category.

![Figure 19.3: Effect of migration on limiting currents for a redox reaction. Equimolar potassium ferrocyanide and ferricyanide in KOH, for a disk electrode. Source: Newman 1966.[7] Reproduced with permission of the American Chemical Society.](images/Figure_19_3.png)

## 19.3 CONCENTRATION VARIATION OF SUPPORTING ELECTROLYTE

For many of the discharge reactions, the concentration of supporting electrolyte is higher at the electrode surface than in the bulk solution. This difference is calculated as a by-product in the calculations of the effect of migration on limiting currents. The value, however, is of considerable interest in free-convection problems since the convective velocity is due to the density differences in the solution produced by the electrode reaction, and these density differences are affected by the concentration of the supporting electrolyte to roughly the same extent as by the concentration of the reactant (see Section 17.10).

Figure 19.4 shows some of these concentrations at the electrode surface for two systems (discharge of $Ag^{+}$ from $AgNO_{3}-HNO_{3}$ solutions and $H^{+}$ discharge from HCl-KCl solutions) and for several hydrodynamic situations. For these ions of valence 1, the concentration difference for the added ion is roughly half that of the reactant ion when an excess of supporting electrolyte is present. The difference, of course, goes to zero when there is no supporting electrolyte, but it rises rapidly for even small amounts of impurities (note the square-root scale on the abscissa).

For the redox systems, one must be concerned with both the added ion and the product ion. Figure 19.5 shows these concentration differences for the anodic oxidation of ferrocyanide ions, and Figure 19.6 for the cathodic reduction of ferricyanide. In the latter case, the added hydroxide ion is depleted near the electrode. For these graphs, the ferrocyanide and ferricyanide ions have equal concentrations in the bulk solution, and the counterion is $K^{+}$. The abscissa scale is defined in Figure 19.3. Results for the copper sulfate-sulfuric acid system are reserved for the next section.

![Figure 19.4: Concentration difference of the added ion divided by that of the reactant. The abscissa scale is defined in Figures 19.1 and 19.2.](images/Figure_19_4.png)

In Section 11.5 we treated systems with supporting electrolyte, showing how one can calculate the concentration profile of the supporting electrolyte as well as those of the minor species. Let us now use this method to calculate the surface concentration of the added ion and a product ion in the limit $r \rightarrow 1$, that is, with a large excess of supporting electrolyte. This procedure should yield the ordinate values in Figures 19.4 to 19.6 for $r = 1$.

With the use of the Nernst-Einstein relation 11.41, equation 19.4 for the rotating disk becomes

$$
3\xi^{2} \frac{dc_{i}}{d\xi} + \frac{D_{i}}{D_{R}} [ \frac{d^{2}c_{i}}{d\xi^{2}} + z_{i} \frac{d}{d\xi} (c_{i} \frac{d\phi}{d\xi} )] = 0, \tag{19.14}
$$

where $\phi = F\Phi/RT$. Let the added ions and counterions be species 1 and 2, the reactant be $R = 3$, and the product be species 4, also present in small amount.

For the reactant, we can neglect ionic migration in the limit $r \rightarrow 1$, and the concentration profile is given by

$$
c_{R} = \frac{c_{R}^{\infty}}{\Gamma(4/3)} \int_{0}^{\xi} e^{-x^{3}} dx. \tag{19.15}
$$

For the product, migration can also be neglected, and equation 19.14 becomes

$$
3\xi^{2} \frac{dc_{4}}{d\xi} + \frac{D_{4}}{D_{R}} \frac{d^{2}c_{4}}{d\xi^{2}} = 0, \tag{19.16}
$$

![Figure 19.5: Surface concentrations for the anodic reaction in the K3Fe(CN)6-K4Fe(CN)6-KOH system.](images/Figure_19_5.png)

and the boundary condition 19.7 at the electrode reduces to

$$
D_{4} \frac{dc_{4}}{d\xi} = \frac{s_{4}}{s_{R}} D_{R} \frac{dc_{R}}{d\xi} at\xi = 0. \tag{19.17}
$$

The solution therefore is

$$
c_{4} = c_{4}^{\infty} + \frac{s_{4}}{s_{R}} \frac{D_{R}}{D_{4}} \frac{c_{R}^{\infty}}{\Gamma(4/3)} \int_{\infty}^{\xi}e^{-x^{3}D_{R}/D_{4}} dx, \tag{19.18}
$$

from which we obtain

$$
\frac{c_{4}^{0} - c_{4}^{\infty}}{c_{R}^{\infty}} = - \frac{s_{4}}{s_{R}} ( \frac{D_{R}}{D_{4}} )^{2/3}. \tag{19.19}
$$

After linearization, the equations for the counterion and the added ion are

$$
3\xi^{2} \frac{dc_{1}}{d\xi} + \frac{D_{1}}{D_{R}} [ \frac{d^{2}c_{1}}{d\xi^{2}} + z_{1} \frac{d}{d\xi} (c_{1}^{0} \frac{d\phi}{d\xi} )] = 0, \tag{19.20}
$$

$$
3\xi^{2} \frac{dc_{2}}{d\xi} + \frac{D_{2}}{D_{R}} [ \frac{d^{2}c_{2}}{d\xi^{2}} + z_{2} \frac{d}{d\xi} (c_{2}^{0} \frac{d\phi}{d\xi} )] = 0, \tag{19.21}
$$

![Figure 19.6: Surface concentrations for the cathodic reaction in the K3Fe(CN)6-K4Fe(CN)6-KOH system.](images/Figure_19_6.png)

where $c_{1}^{0}$ and $c_{2}^{0}$ are the uniform concentrations of these ions that prevail in the absence of the reactant and product species (see Section 11.5).

The concentrations satisfy the electroneutrality relation in the forms

$$
z_{1}c_{1} + z_{2}c_{2} + z_{3}c_{3} + z_{4}c_{4} = 0, \tag{19.22}
$$

$$
z_{1}c_{1}^{0} + z_{2}c_{2}^{0} = 0. \tag{19.23}
$$

Elimination of $\phi$ and $c_{2}$ from equations 19.20 and 19.21 therefore yields

$$
\begin{aligned}
(1 - \frac{z_{1}}{z_{2}} )( \frac{d^{2}c_{1}}{d\xi^{2}} + 3\xi^{2} \frac{D_{R}}{D_{e}} \frac{dc_{1}}{d\xi} ) &= \frac{z_{3}}{z_{2}} (1 - \frac{D_{R}}{D_{2}} ) \frac{d^{2}c_{3}}{d\xi^{2}} \\
&\quad + \frac{z_{4}}{z_{2}} (1 - \frac{D_{4}}{D_{2}} ) \frac{d^{2}c_{4}}{d\xi^{2}} ,
\end{aligned} \tag{19.24}
$$

where

$$
D_{e} = \frac{D_{1}D_{2}(z_{1} - z_{2})}{z_{1}D_{1} - z_{2}D_{2}} . \tag{19.25}
$$

This is a generalization of equation 11.34 for the case where there are two minor species. Substitution of equations 19.15 and 19.18 gives $z_{1} d^{2}c_{1} D_{R} dc_{1} z_{R} D_{R} c_{R}^{\infty}$ (1 $-$ ) ( $+ 3\xi^{2}$ ) $= 3\xi^{2}$ ( $- 1) e^{-\xi^{3}}$ $z_{2} d\xi^{2} D_{e} d\xi z_{2} D_{2} \Gamma(4/3)$

$$
- 3\xi^{2} \frac{z_{4}}{z_{2}} \frac{s_{4}}{s_{R}} \frac{D_{R}}{D_{4}} ( \frac{D_{R}}{D_{4}} - \frac{D_{R}}{D_{2}} ) \frac{c_{R}^{\infty}}{\Gamma(4/3)} e^{-\xi^{3}D_{R}/D} \tag{19.26}
$$

The solution of this equation satisfying the boundary condition at infinity is

$$
\begin{aligned}
c_{1} &=c_{1}^{\infty} + \frac{z_{R}}{z_{2} - z_{1}} \frac{(D_{R}/D_{2}) - 1}{(D_{R}/D_{e}) - 1} \frac{c_{R}^{\infty}}{\Gamma(4/3)} \int_{\infty}^{\xi}e^{-x^{3}} dx + B\int_{\infty}^{\xi}e^{-x^{3}D_{R}/D_{e}}dx \\
&\quad + \frac{z_{4}}{z_{2} - z_{1}} \frac{s_{4}}{s_{R}} \frac{D_{R}}{D_{4}} \frac{(D_{4}/D_{2}) - 1}{(D_{4}/D_{e}) - 1} \frac{c_{R}^{\infty}}{\Gamma(4/3)} \int_{\infty}^{\xi}e^{-x^{3}D_{R}/D_{4}}dx.
\end{aligned} \tag{19.27}
$$

The boundary condition at the electrode is that the flux density of ions 1 and 2 is zero and takes the form

$$
\frac{dc_{1}}{d\xi} + z_{1}c_{1}^{0} \frac{d\phi}{d\xi} = 0 and \frac{dc_{2}}{d\xi} + z_{2}c_{2}^{0} \frac{d\phi}{d\xi} = 0. \tag{19.28}
$$

With equation 19.23 this becomes

$$
\frac{dc_{1}}{d\xi} + \frac{dc_{2}}{d\xi} = 0, \tag{19.29}
$$

and with equation 19.22 we have

$$
\begin{aligned}
\frac{dc_{1}}{d\xi} (1 - \frac{z_{1}}{z_{2}} ) &= \frac{z_{3}}{z_{2}} \frac{dc_{3}}{d\xi} + \frac{z_{4}}{z_{2}} \frac{dc_{4}}{d\xi} \\
&= \frac{z_{R}}{z_{2}} \frac{c_{R}^{\infty}}{\Gamma(4/3)} + \frac{z_{4}}{z_{2}} \frac{s_{4}}{s_{R}} \frac{D_{R}}{D_{4}} \frac{c_{R}^{\infty}}{\Gamma(4/3)}
\end{aligned} \tag{19.30}
$$

at $\xi = 0$. This allows the determination of the constant $B$ in equation 19.27:

$$
B = \frac{c_{R}^{\infty}}{\Gamma(4/3)} \frac{(D_{R}/D_{e}) - (D_{R}/D_{2})}{z_{2} - z_{1}} [ \frac{z_{R}}{(D_{R}/D_{e}) - 1} + \frac{s_{4}}{s_{R}} \frac{z_{4}}{(D_{4}/D_{e}) - 1} ]. \tag{19.31}
$$

Finally, we can calculate the concentration change of species 1 between the bulk and the electrode surface:

$c_{1}^{0} - c_{1}^{\infty} -z_{R} (D_{R}/D_{2}) - 1 D_{e}^{1/3} D_{e}^{1/3}$

$$
\begin{aligned}
_{c_{R}^{\infty}} &=_{z_{2}-z_{1}} {(_{D_{R}/D_{e}})_{-1} [1 - (_{D_{R}}) ] + (_{D_{R}}) } \\
&\quad - \frac{z_{4}}{z_{2} - z_{1}} \frac{s_{4}}{s_{R}} { \frac{(D_{4}/D_{2}) - 1}{(D_{4}/D_{e}) - 1} [1 - ( \frac{D_{e}}{D_{4}} )^{1/3}] + ( \frac{D_{e}}{D_{4}} )^{1/3}}( \frac{D_{R}}{D_{4}} )^{2/3}.
\end{aligned} \tag{19.32}
$$

The case where there is no product ion can be treated by setting $s_{4} = 0$ or $z_{4} = 0$. The corresponding equation for $c_{2}$ can be obtained from equation 19.32 by reversing the subscripts 1 and 2.

For a growing mercury drop, the expressions for the concentration differences should become $c_{1}^{0} - c_{1}^{\infty} -z_{R} (D_{R}/D_{2}) - 1 D_{e}^{1/2} D_{e}^{1/2}$

$$
\begin{aligned}
_{c_{R}^{\infty}} &=_{z_{2}-z_{1}} {(_{D_{R}/D_{e}})_{-1} [1 - (_{D_{R}}) ] + (_{D_{R}}) } \\
&\quad - \frac{z_{4}}{z_{2} - z_{1}} \frac{s_{4}}{s_{R}} { \frac{(D_{4}/D_{2}) - 1}{(D_{4}/D_{e}) - 1} [1 - ( \frac{D_{e}}{D_{4}} )^{1/2}] + ( \frac{D_{e}}{D_{4}} )^{1/2}}( \frac{D_{R}}{D_{4}} )^{1/2}
\end{aligned} \tag{19.33}
$$

and

$$
\frac{c_{4}^{0} - c_{4}^{\infty}}{c_{R}^{\infty}} = - \frac{s_{4}}{s_{R}} ( \frac{D_{R}}{D_{4}} )^{1/2}. \tag{19.34}
$$

Hauser and Newman[14] extended this analysis to include the case where one ion of the supporting electrolyte is involved in the electrode reaction.

Over the years we have discovered a number of cases in which the potential gradient has the opposite sign at the electrode from what we should expect on the basis of the direction of current. It is a lot of fun to sketch concentration profiles of reactants, products, and supporting electrolyte, as called for in Problem 11.4. The reversal of the potential gradient leads to unexpected minima or maxima in the concentration profiles and can be traced to the diffusion potential term (see, e.g., equation 11.11). Hauser and Newman[14] have investigated this phenomenon in more detail and find that a prediction of reversal of potential gradient can be made solely on the basis of the stoichiometry of the reaction as well as the charge numbers, diffusion coefficients, and mobilities of the species present (see Problem 19.7). Reversal occurs only when more than one ionic species is involved in the reaction. Reversal occurs for reduction of $Zn(OH)_{4}^{2-}$ and $CuCl_{2}^{-}$ to the metal, but not for reduction of $AuCl_{4}^{-}$.

## 19.4 ROLE OF BISULFATE IONS

Bisulfate ions do not completely dissociate in sulfuric acid solutions (see Section 4.7). A simple, dramatic example is found in the conductivity of solutions of copper sulfate and sulfuric acid, as shown in Figure 19.7. When copper sulfate is added to a solution of sulfuric acid, the conductivity is found to decrease. If the conductivity is predicted from limiting ionic mobilities (see Table 11.1), the result is in accord with this observation if bisulfate ions are assumed to be undissociated. Predictions based on sulfate and hydrogen ions are, on the other hand, in qualitative and quantitative discord with the experimental values.

The incomplete dissociation of bisulfate ions should also have dramatic consequences for the effect of ionic migration on limiting currents. When copper sulfate is added to sulfuric acid solutions, the electric field increases not only because the current increases but also because hydrogen ions combine to form bisulfate ions and the conductivity decreases. This is shown in Figure 19.8. The parameter $r$ in the abscissa is still based on the ratio of the stoichiometric concentrations of sulfuric acid and copper sulfate.

The partial dissociation of bisulfate ions can also be taken into account.[2] As in Section 19.1, material-balance equations are written for the hydrogen, sulfate, bisulfate, and copper ions, the equations including, where appropriate, the rate of production in the homogeneous reaction

$$
HSO_{4}^{-} \rightleftharpoons H^{+} + SO_{4}^{2-} \tag{19.35}
$$

![Figure 19.7: Conductivity of aqueous solutions of copper sulfate and sulfuric acid at 25 C. Source: Data from Kern and Chang 1923.[15]](images/Figure_19_7.png)

![Figure 19.8: EffectofmigrationintheCuSO4-H2SO4 systemwithnodissociationandwithcompletedissociation of bisulfate ions.](images/Figure_19_8.png)

(see equation 16.2). The reaction is assumed to be fast, so that the concentrations also satisfy the relation (see equation 4.64)

$$
K' = \frac{c_{H^{+}}^{*}c_{SO_{4}^{2-}}^{*}}{c_{HSO_{4}^{-}}^{*}} , \tag{19.36}
$$

where $K'$ is taken to be independent of position. Asterisks denote the fact that these quantities refer to a view of the solution as composed of water molecules and hydrogen, bisulfate, sulfate, and copper ions. The material-balance equations are then added to obtain three equations that do not include the reaction rate. These three equations, equation 19.36, and the electroneutrality relation are then used to determine the concentration distributions of the four ions and the potential distribution by the numerical method described in Appendix C.

Let $c_{A}^{\infty}$ and $c_{B}^{\infty}$ be the bulk stoichiometric concentrations of copper sulfate and sulfuric acid, and let $I$ be the bulk ionic strength based on a convention of complete dissociation:

$$
I = 4c_{A}^{\infty} + 3c_{B}^{\infty}. \tag{19.37}
$$

The two important parameters will then be the relative amounts of reactant and supporting electrolyte, expressed as

$$
r = \frac{c_{B}^{\infty}}{c_{A}^{\infty} + c_{B}^{\infty}} , \tag{19.38}
$$

and the ratio I/K' of the ionic strength to the dissociation constant.

The effect of migration on limiting current is shown in Figures 19.9 and 19.10 for the rotating-disk electrode and the growing mercury drop. The ordinate, $I_{L}/I_{D}$, is the ratio of the limiting current to the limiting diffusion current of a well-supported solution when the effect of viscosity variations is excluded. The abscissa is the ratio $r$ of equation 19.38, and values of I/K' are given as a parameter. The two solid lines indicate the two extreme cases of complete (I/K' $= 0$) and no dissociation (I/K' $= \infty$) of bisulfate ions.

![Figure 19.9: Effect of migration for a rotating-disk electrode. Source: Hsueh and Newman 1971.[2] Reproduced with permission of the American Chemical Society.](images/Figure_19_9.png)

![Figure 19.10: Effect of migration for a growing mercury drop or in a stagnant diffusion cell. Source: Hsueh and Newman 1971.[2] Reproduced with permission of the American Chemical Society.](images/Figure_19_10.png)

The concentration difference of sulfuric acid between the electrode surface and the bulk solution is shown in Figures 19.11 and 19.12 for the two electrochemical systems. One may notice that the concentration of sulfuric acid would even decrease near the electrode surface for some values of $r$ when bisulfate ions are not completely dissociated. Qualitatively speaking, the bisulfate ions, containing hydrogen, are driven away from the electrode because of their negative charge. For no dissociation, one should consider that $r = 0.5$ corresponds to a binary solution of copper bisulfate.

An analytic solution can be obtained for a stagnant Nernst diffusion layer, and the results shown in Figures 19.13 and 19.14 serve to complete the picture presented in Figures 19.9 to 19.12. The quasipotential extends the physical situation covered here to include microelectrodes and pitting corrosion under stagnant conditions.

In practical applications, the dissociation constant $K'$ can be related to the true ionic strength $I_{r}$ of the bulk solution

$$
I_{r} = \frac{1}{2} \sum_{i}z_{i}^{2}c_{i}^{*\infty}, \tag{19.39}
$$

the correlation having been given in Figure 4.4 and equation 4.66.

Figure 19.15 shows the wide range of concentration differences that are conceivable in the copper sulfate, sulfuric acid system. Results for free convection, from Section 19.6, are shown in addition to the rotating disk, the growing mercury drop, and the stagnant Nernst diffusion layer. For comparison, the values calculated by Wilke et al.[16] and by Fenech and Tobias[17] are also shown. For the quantity plotted on Figure 19.15, the value 0.71 can be deduced from the results of one of Brenner’s experiments.[18] Hsueh and Newman[2] obtained four values in the range from 0.50 to 0.57 and one value of 0.75.

![Figure 19.11: Surface concentration change for a rotating-disk electrode. Source: Hsueh and Newman 1971.[2] Reproduced with permission of the American Chemical Society.](images/Figure_19_11.png)

## 19.5 PARADOXES WITH SUPPORTING ELECTROLYTE

The use of a supporting electrolyte raises a number of questions, such as:

1. Which species is carrying the current?

2. If the reactant is carrying the current in the diffusion layer, how does the supporting electrolyte have an effect?

3. If the supporting electrolyte is motionless in the diffusion layer, is it also motionless in the bulk of the solution? Again, what species is carrying the current?

We shall endeavor to answer such questions in this section.

The nature of the problem can perhaps be seen more clearly from the fundamental transport relations. If there are no concentration gradients, then equation 18.1 applies:

$$
\mathbf{i} = -\kappa\nabla\Phi, \tag{19.40}
$$

![Figure 19.12: Surface concentration change for a growing mercury drop or in a stagnant diffusion cell. Source: Hsueh and Newman 1971.[2] Reproduced with permission of the American Chemical Society.](images/Figure_19_12.png)

where

$$
\kappa = F^{2}\sum_{i}z_{i}^{2}u_{i}c_{i}. \tag{19.41}
$$

This is the conductivity we measure with a conductivity cell, using alternating current, and is the usual basis for defining transference numbers (equation 11.9) and deciding how the various species contribute to the current. These concepts sometimes clash with what we find on more detailed analysis of the effect of supporting electrolyte.

Consider an electrolytic cell with two electrodes and a solution between. Near each electrode there is a stagnant diffusion layer in which mass-transfer effects are important, and the bulk of the solution is well mixed.

At the electrode, the flux of all species is zero except for a reactant. In a stagnant diffusion layer, this implies that the added ions and the counterions are motionless, having adopted concentration distributions so that the forces of migration and diffusion cancel. How then can the supporting electrolyte act to reduce the electric field strength when it carries no current? In this regard, the effect of adding supporting electrolyte is essentially no different from adding more reacting electrolyte. This excess electrolyte is not moving either. Problem 19.7 may give additional insight into how addition of supporting electrolyte can reduce the potential gradient even though concentration gradients are present and equations 19.40 and 19.41 are not applicable unless we replace the conductivity $\kappa$ with $\kappa'$:

![Figure 19.13: Effect of migration in a Nernst diffusion layer. Source: Hsueh and Newman 1971.[2] Reproduced with permission of the American Chemical Society.](images/Figure_19_13.png)

$\sum z_{i}^{2}u_{i}c_{i}/D_{i}$ $\kappa' = -F^{2}$ .

$\sum z_{i}s_{i}/nD_{i}$ There are several reasons why we might use a supporting electrolyte instead of adding more reacting electrolyte. Without the supporting electrolyte, the conductivity of the solution may be limited by the solubility of the reacting electrolyte. The current distribution is likely to be more uniform with a higher conductivity (see Section 18.3), and the ohmic potential drop will be smaller. We may want to keep the inventory of working material down and use a cheaper material that we can discard when it gets dirty. We may want to adjust the pH (see also Section 1.6).

![Figure 19.14: Surface concentration change in a Nernst diffusion layer. Source: Hsueh and Newman 1971.[2] Reproduced with permission of the American Chemical Society.](images/Figure_19_14.png)

Now suppose that the region outside the stagnant diffusion layer is well stirred so that there are no concentration gradients. (It may be useful to consider the rotating-cylinder system treated in Chapter 1. A concentration profile was shown in Figures 1.7 and 1.10.) In this region, equation 19.40 should apply, so that the supporting electrolyte is apparently moving and carrying a current. How can we have a flux that suddenly becomes zero at the edge of the diffusion layer? Actually, the net flux of supporting electrolyte must be zero throughout the solution. The velocity of stirring cannot be one dimensional. A sufficient concentration gradient exists across the bulk solution so that convection cancels the migration flux of the supporting electrolyte and augments that of the reactant; this is the purpose of stirring in the first place. (Compare with the description of the turbulent transport mechanism and the eddy diffusivity in Section 15.7.) The faster the stirring, the lower the gradients; but the fluid motion carries no current since the solution is electrically neutral. However, the potential drop in the bulk is still given by equation 19.40 and can be considerably reduced by the addition of supporting electrolyte.

![Figure 19.15: Concentration differences of sulfuric acid possible in the copper sulfate, sulfuric acid system with complete and with no dissociation of bisulfate ions and for several hydrodynamic situations.](images/Figure_19_15.png)

A statement of how much current each ionic species is carrying thus depends upon one’s reference frame. Some people base their answer on the net flux. Others prefer to ignore the convective flux, saying that it does not contribute to the current. Still others give an answer based only on migration fluxes and transference numbers.

Finally, one may be puzzled by the fact that the addition of a supporting electrolyte reduces the ohmic potential drop and yet can lead to a reduction of the limiting current by a factor of 2. The reason is that the potential drop in the bulk solution is not relevant at the limiting current. By lowering the electric field in the diffusion layer, so that migration makes no contribution to the flux of the reactant, the supporting electrolyte reduces the limiting current density. At this point one can contrast Figure 1.13 with Figure 1.12. To pass $5\,\text{A}$ with no supporting electrolyte requires about $0.6\,\text{V}$, whereas with supporting electrolyte only about $0.26\,\text{V}$ is required. At higher potentials, mass-transfer in the diffusion layer becomes a more severe restriction with the supporting electrolyte.

## 19.6 LIMITING CURRENTS FOR FREE CONVECTION

The addition of supporting electrolyte to a solution does not make the free-convection problem directly comparable to that of heat transfer and nonelectrolytic mass transfer in a binary fluid because, while it does reduce the effect of ionic migration, the concentration variation of the supporting electrolyte affects the density variation to roughly the same extent as the reactant and thus influences the velocity profile. Since the mass-transfer rate depends upon the velocity profile, the limiting current density is also affected.

The quantities of practical interest are the mass transfer to the wall and the shear stress at the wall. For laminar free convection from a solution to a vertical electrode with a constant density difference $\Delta\rho$ between the surface and the bulk solution, the results can be expressed in dimensionless form as

$$
Nu_{avg} = \frac{s_{R}i_{avg}L}{nFD_{R}c_{R\infty}} = C(ScGr)^{1/4} \tag{19.42}
$$

and

$$
\frac{\tau_{0}}{Lg\Delta\rho} = B(ScGr)^{-1/4}, \tag{19.43}
$$

where $\tau_{0}$ is the shear stress at the wall averaged over the length $L, g$ is the magnitude of the gravitational acceleration, Sc $= v/D_{R}$ is the Schmidt number, Gr is the Grashof number

$$
Gr = \frac{gL^{3}\Delta\rho}{\rho_{\infty}\nu^{2}} , \tag{19.44}
$$

and $\Delta\rho = |\rho_{\infty} - \rho_{0}|$ is the magnitude of the density difference between the bulk solution and the electrode surface. C and $B$ are dimensionless coefficients that depend on the Schmidt number and the composition of the bulk solution. Values of C for a binary fluid were given in Table 17.2. For free convection to a vertical surface with a constant density difference $\Delta\rho$, the local rate of mass transfer is inversely proportional to $x^{1/4}$, and the local shear stress is proportional to $x^{1/4}$, where $x$ is the vertical distance along the surface measured from the beginning of the boundary layer.

We treat[19] this problem in the limit of infinite Schmidt number and express the results in the form of $C/C_{b}$ and $B/B_{b}$, where $C_{b}$ and $B_{b}$ are the values appropriate to a binary fluid and have the values $C_{b} = 0.670327$ and $B_{b} = 0.932835$.

The copper sulfate/sulfuric acid system was treated first. In view of the low value of the dissociation constant of bisulfate ions, the calculations were carried out for no dissociation of bisulfate ions as well as for complete dissociation to sulfate and hydrogen ions (see also Section 19.4). Results are shown in Figure 19.16 for $B/B_{b}$ for complete dissociation of bisulfate ions and the ratio $C/C_{b}$ for both no dissociation and complete dissociation. Dashed lines show the corresponding values of $I_{L}/I_{D}$ for a rotating disk.

For metal deposition from a binary electrolytic solution, one can show that

$$
C = \frac{(D/D_{R})^{3/4}}{1 - t_{R}} C_{b}(Sc_{e}) \tag{19.45}
$$

and

$$
B = ( \frac{D}{D_{R}} )^{1/4}B_{b}(Sc_{e}) \tag{19.46}
$$

(see equation 17.99 and Problem 17.7), where $Sc_{e} = v/D$ is based on the diffusion coefficient $D$ of the salt and $t_{R}$ is the transference number of the reacting cation (see equations 11.22 and 11.28).

As $r$ approaches unity, one would expect $C/C_{b}$ and $B/B_{b}$ to approach unity if the appearance of $\Delta\rho$ in the Grashof number were sufficient to correlate the effect of the supporting electrolyte. The contrary behavior emphasizes the fact that these ratios express not only the effect of ionic migration but also the effect of the density profile not being similar to that for a binary fluid.

![Figure 19.16: Coefficients for shear stress (complete dissociation only) and mass transfer in the CuSO4-H2SO4 system. Dashed curves show for comparison values of IL/ID for the rotating disk. Source: [14]. Reproduced with permission of the American Chemical Society.](images/Figure_19_16.png)

To be specific, the diffusion layer thickness is greater for $H_{2}SO_{4}$ than for $CuSO_{4}$ because of the larger value of the diffusion coefficient of hydrogen ions. Thus, the density difference in the outer part of the diffusion layer is positive while it is negative near the electrode. Consequently, the value of $\Delta\rho$ does not, by itself, give sufficient information about the density profile. In fact, with added $H_{2}SO_{4}$, the velocity profile shows a maximum within the diffusion layer. This is shown for excess sulfuric acid in Figure 19.17. Since these phenomena occur in a more drastic fashion in some redox systems, we shall postpone their further discussion. In Figure 19.17, the abscissa is the similarity variable

$$
\eta = y( \frac{3g\Delta\rho}{4\nu D_{R}\rho_{\infty}x} )^{1/4}, \tag{19.47}
$$

and the velocity profile is related to $dF/d\eta$ by

$$
\frac{dF}{d\eta} = ( \frac{3\nu\rho_{\infty}}{4g\Delta\rho D_{R}x} )^{1/2}v_{x}. \tag{19.48}
$$

The redox reaction

$$
Fe(CN)_{6}^{3-} + e^{-} \rightleftharpoons Fe(CN)_{6}^{4-} \tag{19.49}
$$

is popular in mass-transfer studies and has been used in free convection, although it is not common. The densification in this system is much weaker than in copper sulfate solutions since the excess of product ion largely compensates for the deficit of the reactant.

![Figure 19.17: Velocity profiles for binary salt solution (CuSO4) and for CuSO4 with excess H2SO4 (r = 0.99998) completely dissociated and undissociated. Source: Hauser and Newman 1989.[14] Reproduced with permission of the American Chemical Society.](images/Figure_19_17.png)

![Figure 19.18: Coefficient for mass-transfer rate in the supported ferricyanide-ferrocyanide systems, for equal bulk concentrations of K3Fe(CN)6 and K4Fe(CN)6. Source: Hauser and Newman 1989.[14] Reproduced with permission of the American Chemical Society.](images/Figure_19_18.png)

The ratio $C/C_{b}$ is shown in Figure 19.18 as a function of

$$
r = \frac{c_{OH^{-}}^{\infty}}{c_{K^{+}}^{\infty} + c_{Na^{+}}^{\infty}} . \tag{19.50}
$$

The solutions have equal bulk concentrations of potassium ferrocyanide and potassium ferricyanide, with either sodium hydroxide or potassium hydroxide added as a supporting electrolyte. On Figure 19.18, values of $I_{L}/I_{D}$ for the rotating disk with KOH supporting electrolyte are plotted for comparison.

Figure 19.18 shows a conspicuous deviation of the values of $C/C_{b}$ from the values of $I_{L}/I_{D}$ for the rotating disk. In contrast, the concentration ratios shown in Figure 19.19 are essentially independent of the hydrodynamic situation, almost coinciding with the results for the rotating disk (which are not shown). Figure 19.18 reflects the strong dissimilarity of the density profile in the supported solutions compared to that in a binary solution. A dramatic consequence of this is shown in the velocity profiles in Figure 19.20. There is a velocity maximum that becomes more pronounced as KOH is added, and the magnitude of the velocities becomes smaller. The profile for $r = 0.95$ yields a converged but physically unreasonable solution since the velocity far from the electrode has reversed sign. Reasonable solutions were not obtained in the cathodic case for $r$ greater than 0.85 for KOH, and 0.75 for NaOH, supporting electrolyte.

![Figure 19.19: Surface concentrations in the supported ferricyanide-ferrocyanide systems, for equal bulk con- centrations of K3Fe(CN)6 and K4Fe(CN)6. Source: Hauser and Newman 1989.[14] Reproduced with permission of the American Chemical Society.](images/Figure_19_19.png)

The situation is different only in degree from the one encountered in the case of supported $CuSO_{4}$. Normalized density profiles for the two cases are compared in Figure 19.21. The ferricyanideferrocyanide system has a weaker densification than $CuSO_{4}$, and, consequently, the addition of supporting electrolyte can have relatively a much greater effect on the density profile, as we see in Figure 19.21.

![Figure 19.20: Velocity profiles for various values of r for cathodic reduction of ferricyanide ions with KOH supporting electrolyte. Source: Hauser and Newman 1989.[14] Reproduced with permission of the American Chemical Society.](images/Figure_19_20.png)

![Figure 19.21: Normalized density profiles for binary salt solution (CuSO4), for CuSO4 with excess H2SO4 (r = 0.99998), and for equimolar ferricyanide-ferrocyanide with excess KOH (cathodic reaction, cOH-/cK+ = 0.95). Source: Hauser and Newman 1989.[14] Reproduced with permission of the American Chemical Society.](images/Figure_19_21.png)

Many of the phenomena reported here can be attributed to the large diffusion coefficient of the supporting electrolyte used. For a system where the diffusion coefficients of the solutes are roughly the same, one could estimate the value of $I_{L}/I_{D}$ from calculations for other hydrodynamic situations and then assume that this is equal to the value of $C/C_{b}$, for free convection with little error.

The analysis applies to large Schmidt numbers. In this limit, the present results can be applied to other geometries by using the transformation of Acrivos (see Section 17.10). This means that the coefficient 0.6705 in equation 17.91 is replaced by C or that the coefficient 0.5029 in equations 17.90 and 17.92 is replaced by 3C/4.

## PROBLEMS

19.1 Use the results of Section 17.13 to show that the correction factor for migration for the discharge of cations from a binary salt solution is $I_{L} (D/D_{R})^{2/3}$ $=$ $I_{D} 1 - t_{R}$ for a disk electrode and $I_{L} (D/D_{R})^{1/2}$ $=$ $I_{D} 1 - t_{R}$ for a growing mercury drop. Show that the corresponding expression for a stagnant Nernst diffusion layer is $I_{L} D/D_{R}$ $=$ .

$I_{D} 1 - t_{R}$

19.2 Verify equations 19.33 and 19.34.

19.3 Show that, for a stagnant Nernst diffusion layer, equations 19.33 and 19.34 should be replaced by $c^{0} - c^{\infty} s D$ $^{4}^{4} = -^{4}^{R}$ $c_{R}^{\infty} s_{R} D_{4}$ and $c^{0} - c^{\infty}$ -z $z s D$ $^{1}^{1} =^{R} -^{4}^{4}^{R}$ .

$c_{R}^{\infty} z_{2} - z_{1} z_{2} - z_{1} s_{R} D_{4}$

19.4 The latter part of Section 19.3 deals with concentration profiles at the limiting current with a large excess of supporting electrolyte. Use these results to reexamine the questions raised in Problem 11.4.

19.5 It is desired to obtain a numerical value for $I_{L}/I_{D}$ for hydrogen ion discharge in turbulent flow.

For this purpose, we shall use the rotating-cylinder system with the limiting current on the inner, rotating cylinder. Assume that no gas bubbles are formed on either electrode.

(a) State the electrochemical reaction occurring at the cathode.

(b) For a very dilute aqueous solution of hydrochloric acid with a large excess of potassium chloride as a supporting electrolyte, state a formula for the total limiting current at a rotating electrode.

(c) For the same very dilute aqueous solution of hydrochloric acid, but in the absence of potassium chloride (i.e., for a binary electrolyte), obtain an expression for the total limiting current at the rotating electrode.

(d) Obtain an expression and a numerical value for $I_{L}/I_{D}$ for this particular turbulent-flow system. Use transport properties in Table 11.1.

19.6 Problem 2.18 dealt with a cell for producing chlorate ions. Sketch profiles of the ionic compositions as functions of distance from the anode (where chlorate is produced). Try to satisfy the electroneutrality condition and indicate how diffusion and migration contributions are to be reconciled with the net flux density of each ionic species.

19.7 Because of the diffusion potential, it is sometimes possible for the electric field in the solution to be reversed near an electrode, that is, for $\partial\Phi/\partial y$ at $y = 0$ to be positive for an anode or negative for a cathode. Here, $\Phi$ represents the electrostatic potential and $y$ is the position measured from the electrode surface into the solution. Assume that a steady state prevails.

(a) Show that this reversal of electric field can never occur in the solution outside the diffusion layer where $\nabla c_{i} = 0$.

(b) For a single electrode reaction $\sum s_{i}M_{i}^{z_{i}} \rightarrow ne^{-}$, write Faraday’s law so as to express the flux density $N_{iy}$ at the electrode in terms of the normal component $i_{n}$ of the current density.

(c) On the basis of part (b), express the normal component of the concentration gradient of species $i$ in terms of the current density and the potential gradient.

(d) Sum over $i$ the concentration gradients multiplied by charge number and, thus, relate the normal component of the potential gradient to the current density at an electrode in an expression not involving the concentration gradients.

(e) Test this expression for the reaction Cu $+ 2Cl^{-} \rightarrow CuCl_{2}^{-} + e^{-}$.

Use the Nernst-Einstein relation, and take the composition near the electrode to be $c_{KCl} = 1\,\text{M}$, $c_{KCuCl_{2}} = 0.001\,\text{M}$, and take the diffusion coefficient of $CuCl_{2}^{-}$ to be $0.54 \times 10^{-5} cm^{2}/s$.

## NOTATION

- a 0.51023

- $B$ coefficient for shear stress in free convection

- $B_{b}$ 0.932835

- $c_{i}$ concentration of species $i, mol/cm^{3}$

- C coefficient for mass transfer in free convection

- $C_{b}$ 0.670327

- $D$ diffusion coefficient for a binary electrolyte, $cm^{2}/s$

- $D_{e}$ diffusion coefficient of supporting electrolyte, $cm^{2}/s$

- $D_{i}$ diffusion coefficient of species $i, cm^{2}/s$

- $F$ Faraday’s constant, 96,$487\,\text{C}$/mol

- $F$ dimensionless stream function for free convection

- $g$ magnitude of the gravitational acceleration, $cm/s^{2}$

- Gr Grashof number

- $i$ current density, $A/cm^{2}$

- $I$ ionic strength, $\text{mol/liter}$

- $I_{D}$ limiting diffusion current

- $I_{L}$ limiting current

- $I_{r}$ true ionic strength, $\text{mol/liter}$

- $K'$ dissociation constant, $\text{mol/liter}$

- $L$ height of vertical electrode, $\text{cm}$

- $n$ number of electrons transferred in electrode reaction

- Nu Nusselt number

- $r$ ratio of supporting electrolyte to total electrolyte

- $R$ universal gas constant, $8.3143\,\text{J/mol}$\cdot $K$

- $s_{i}$ stoichiometric coefficient of species $i$ in electrode reaction

- Sc Schmidt number

- $t$ time, $s$

- $t_{i}$ transference number of species $i$

- $T$ absolute temperature, $K$

- $u_{i}$ mobility of species $i, cm^{2}\cdot mol/J\cdot s$

- $v_{x}$ velocity component parallel to the electrode, $\text{cm/s}$

- $v_{y}$ velocity component perpendicular to the electrode, $\text{cm/s}$

- $x$ distance along the electrode measured from the beginning of the boundary layer, $\text{cm}$

- $y$ normal distance from the electrode, $\text{cm}$

- $z_{i}$ charge number of species $i$

- $\Gamma(4/3)$ 0.89298, the gamma function of $4/3$

- $\delta$ thickness of Nernst stagnant diffusion layer, $\text{cm}$

- $\eta$ similarity variable for free convection

- $\kappa$ conductivity, $\text{S/cm}$

- $\nu$ kinematic viscosity, $cm^{2}/s$

- $\xi$ dimensionless distance from the electrode

- $\rho$ density, $g/cm^{3}$

- $\Delta\rho |\rho_{\infty} - \rho_{0}|$

- $\tau_{0}$ shear stress averaged over the electrode, $N/cm^{2}$

- $\phi F\Phi/RT$

- $\Phi$ electric potential, $V$

- $\Omega$ rotation speed, $\text{rad/s}$

- Subscripts and Superscripts

- avg average

- $R$ limiting reactant

- 0 at the electrode surface

- 0 zero-order concentration of supporting ions

- $\infty$ in the bulk solution

- * see equation 19.36

## REFERENCES

1. Arnold Eucken, “Über den stationären Zustand zwischen polarisierten Wasserstoffelektroden,” Zeitschrift für physikalische Chemie, 59 (1907), 72-117.

2. Limin Hsueh and John Newman, “The Role of Bisulfate Ions in Ionic Migration Effects,” Industrial and Engineering Chemistry Fundamentals, 10 (1971), 615-620.

3. $I$. Šlendyk, “Polarographic Studies with the Dropping Mercury Kathode. Part XXI. Limiting Currents of Electrodeposition of Metals and of Hydrogen,” Collection of Czechoslovak Chemical Communications, 3 (1931), 385-395.

4. $D$ Ilkovicˇ, “Polarographic Studies with the Dropping Mercury Kathode. Part XLIV. The Dependence of Limiting Currents on the Diffusion Constant, on the Rate of Dropping and on the Size of Drops,” Collection of Czechoslovak Chemical Communications, 6 (1934), 498-513.

5. Shinzo Okada, Shiro Yoshizawa, Fumio Hine, and Kameo Asada, “Effect of Migration on Polarographic Limiting Current,” Journal of the Electrochemical Society of Japan, (Overseas Edition) 27 (1959), E51-E52.

6. Stanley $L$. Gordon, John $S$. Newman, and Charles W. Tobias, “The Role of Ionic Migration in Electrolytic Mass Transport; Diffusivities of $[Fe(CN)_{6}]^{3-}$ and $[Fe(CN)_{6}]^{4-}$ in KOH and NaOH Solutions,” Berichte der Bunsengesellschaft für physikalische Chemie, 70 (1966), 414-420.

7. John Newman, “Effect of Ionic Migration on Limiting Currents,” Industrial and Engineering Chemistry Fundamentals, 5 (1966), 525-529.

8. John Newman, “The Effect of Migration in Laminar Diffusion Layers,” International Journal of Heat and Mass Transfer, 10 (1967), 983-997.

9. John Newman and Limin Hsueh, “Currents Limited by Gas Solubility,” Industrial and Engineering Chemistry Fundamentals, 9 (1970), 677-679.

10. Daniel $R$. Baker, Mark W. Verbrugge, and John Newman, “A transformation for the treatment of diffusion and migration. Application to stationary disk and hemisphere electrodes,” Journal of Electroanalytical Chemistry, 314 (1991), 23-44.

11. Bava Pillay and John Newman, “Modeling Diffusion and Migration in Dilute Electrochemical Systems Using the Quasi-Potential Transformation,” Journal of the Electrochemical Society, 140 (1993), 414-420.

12. Mark W. Verbrugge, Daniel $R$. Baker, and John Newman, “Dependent-Variable Transformation for the Treatment of Diffusion, Migration, and Homogeneous Reactions. Application to a Corroding Pit,” Journal of the Electrochemical Society, 140 (1993), 2530-2537.

13. Mark W. Verbrugge, Daniel $R$. Baker, and John Newman, “Reaction Distribution in a Corroding Pit,” Electrochimica Acta, 38 (1993), 1649-1659.

14. Alan $K$. Hauser and John Newman, “Potential and Concentration Variations of a Reacting, Supporting Electrolyte,” Journal of the Electrochemical Society, 136 (1989), 3319-3325.

15. Edward $F$. Kern and $M$. Y. Chang, “Conductivity of Copper Refining Electrolytes,” Transactions of the American Electrochemical Society, 41 (1922), 181-196.

16. C. $R$. Wilke, $M$. Eisenberg, and C. W. Tobias, “Correlation of Limiting Currents under Free Convection Conditions,” Journal of the Electrochemical Society, 100 (1953), 513-523.

17. $E$. J. Fenech and C. W. Tobias, “Mass Transfer by Free Convection at Horizontal Electrodes,” Electrochimica Acta, 2 (1960), 311-325.

18. A. Brenner, “A Method for Studying Cathode Films by Freezing,” Proceedings of the American Electroplaters’ Society, (1940), 95-98.

19. Jan Robert Selman and John Newman, “Free-Convection Mass Transfer with a Supporting Electrolyte,” Journal of the Electrochemical Society, 118 (1971), 1070-1078.
