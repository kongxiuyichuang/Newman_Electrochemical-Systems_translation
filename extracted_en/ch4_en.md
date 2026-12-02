# Chapter 4: Activity Coefficients

ACTIVITY COEFFICIENTS Due to long-range coulombic interactions between ions, the activity coefficients of electrolytes in dilute solutions behave differently from those of nonelectrolytes, as explained by the electrostatic theory of Debye and Hückel. This theory forms the basis for the empirical correlation of activity coefficients over a range of concentration, including the activity coefficients of solutions of several electrolytes.

## 4.1 IONIC DISTRIBUTIONS IN DILUTE SOLUTIONS

When an electrolyte dissolves in a solvent, it dissociates into cations and anions; this is the source of the electrical conductivity of the solution. This dissociation also manifests itself in the thermodynamic properties of the solution, as discussed in Section 2.3. For example, it leads to the presence of the factor $v$ in equation 2.28, and it is responsible for the large freezing-point depression and vapor-pressure lowering of solutions of electrolytes.

The distribution of ions is not completely random even in dilute solutions because of the attractive and repulsive electrical forces between ions. Consequently, the thermodynamic properties show further departures from those of nonelectrolytic solutions. Debye and Hückel[1] used an electrostatic model to describe these ionic distributions quantitatively.

Suppose that an ion of valence $z_{c}$ is at the origin of coordinates. Ions of opposite charge to this central ion will be attracted toward the origin, and ions of like sign will be repelled. Random thermal motion of the ions and the solvent molecules tends to counteract this electric effect and promote a random distribution of ions. The balance of these competing effects can be expressed by a Boltzmann distribution of ionic concentrations:

$$
c_{i} = c_{i\infty}\exp (- \frac{z_{i}F\Phi}{RT} ), \tag{4.1}
$$

where $c_{i\infty}$ is the average concentration of species $i$ and $\Phi$ is the electrostatic potential established around the central ion. The electrical interaction energy per mole is expressed as $z_{i}F\Phi$, and other contributions to the interaction energy are ignored. Far from the central ion, the potential $\Phi$ approaches zero, and, consequently, $c_{i}$ approaches $c_{i\infty}$.

The potential $\Phi$ results not only from the central ion but also from other ions that are attracted toward or repelled from the origin. Its distribution is governed by Poisson’s equation 3.8

$$
\nabla^{2}\Phi = - \frac{\rho_{e}}{\epsilon} = - \frac{F}{\epsilon} \sum_{i}z_{i}c_{i}. \tag{4.2}
$$

In a solution at equilibrium, radial symmetry prevails. In spherical coordinates, with the central ion at the origin, equation 4.2 becomes

$$
\frac{1}{r^{2}} \frac{d}{dr} (r^{2} \frac{d\Phi}{dr} ) = - \frac{\rho_{e}}{\epsilon} = - \frac{F}{\epsilon} \sum_{i}z_{i}c_{i\infty}\exp (- \frac{z_{i}F\Phi}{RT} ). \tag{4.3}
$$

The centers of other ions are supposed to be precluded from approaching within a distance a of the central ion because of the short-range repulsive forces. Thus equation 4.1 and hence equation 4.3 applies only for $r >$ a. The boundary condition at $r =$ a can be found by applying Gauss’s law 3.10 to the region within $r =$ a:

$$
\frac{d\Phi}{dr} = - \frac{z_{c}e}{4\pi\epsilon a^{2}} at r = a. \tag{4.4}
$$

This is equivalent to the statement that the charge distribution around the central ion exactly counterbalances the charge on that ion. Thus, integration of equation 4.3 from a to $\infty$ gives

$$
r^{2} \frac{d\Phi}{dr} |_{a}^{\infty} = -\int_{a}^{\infty} \frac{\rho_{e}r^{2}}{\epsilon} dr \tag{4.5}
$$

$$
\int_{a}^{\infty}\rho_{e}4\pi r^{2} dr = 4\pi\epsilon a^{2} \frac{d\Phi}{dr} |_{r=a} = -z_{c}e. \tag{4.6}
$$

On the left is the integral of the charge density $\rho_{e}$ over the volume outside $r =$ a, and this is equated to the negative of the charge $z_{c}e$ on the central ion.

Equation 4.3 now describes the potential distribution near the central ion in terms of the known average concentrations $c_{i\infty}$ and other known parameters. To effect a solution, Debye and Hückel approximated the exponential terms in equation 4.3 as though the exponents were small:

$$
\exp (- \frac{z_{i}F\Phi}{RT} ) \approx 1 - \frac{z_{i}F\Phi}{RT} . \tag{4.7}
$$

Equation 4.3 becomes

$$
\frac{1}{r^{2}} \frac{d}{dr} (r^{2} \frac{d\Phi}{dr} ) = \frac{\Phi}{\lambda^{2}} , \tag{4.8}
$$

where $\lambda$ is the Debye length given by

$$
\lambda = ( \frac{\epsilon RT}{F^{2}\sum_{i} z_{i}^{2}c_{i\infty}} )^{1/2}. \tag{4.9}
$$

The term involving $\sum_{i} z_{i} c_{i\infty}$ is zero because the solution is electrically neutral on the average.

The solution of equation 4.8 satisfying the boundary condition 4.4 and the condition that $\Phi$ approaches zero as $r$ approaches infinity is

$$
\Phi = \frac{z_{c}e}{4\pi\epsilon r} \frac{e^{(a-r)/\lambda}}{1 + a/\lambda} . \tag{4.10}
$$

The potential due to the central ion alone would be $z_{c}e/4\pi\epsilon r$. Therefore, equation 4.10 reveals that the other ions attracted toward the origin, being of opposite sign to the central ion, lower the magnitude of the potential and cause it to vanish rapidly at large distances from the central ion. Thus, ions at some distance are shielded from the charge of the central ion by these other ions.

The Debye length $\lambda$ is an important parameter describing the potential distribution. It has the value $\lambda = 9.6 \times 10^{-8}$ cm $= 0.96\,\text{nm}$ in a $0.1\,\text{M}$ aqueous solution of a uni-univalent electrolyte at $25^\circ\text{C}$. It is inversely proportional to ionic charges and the square root of concentration and directly proportional to the square roots of the permittivity and the absolute temperature. Figure 4.1 shows the distribution of anions and cations near a central cation as calculated from equations 4.1 and 4.10 for a $0.1\,\text{M}$ aqueous solution of a uni-univalent electrolyte at $25^\circ\text{C}$. The shielding ions form an ion cloud around the central ion, with a thickness on the order of the Debye length $\lambda$.

The parameter a is generally regarded as an average value of the sum of the radii of pairs of hydrated ions. For a solution containing only one kind of anion and one kind of cation, the sum of the radii of a cation and an anion dominates this average since the long-range repulsive forces tend to prevent ions of like sign from interacting at short distances.

![Figure 4.1: Ionic distributions near a central cation, according to the theory of Debye and Hückel, for a 0.1 M aqueous solution of a uni-univalent electrolyte at 25^\circC.](images/Figure_4_1.png)

## 4.2 ELECTRICAL CONTRIBUTION TO THE FREE ENERGY

For an ideal solution of dissociated ions, the activity coefficient of neutral combinations of ions would be equal to unity. Important departures from ideality result from the coulombic electrical forces between ions. This effect can be assessed by means of the following thought experiment. Start with a given volume of solvent and also a reservoir, which is a large volume of solution containing ions at high dilution. Now imagine that the charge can be removed from the ions, and let this involve an amount of work $w_{1}$. The discharged ions are now to be transferred reversibly at constant volume from the reservoir to the given volume of solvent. The work involved in this process is the ideal or nonelectrical contribution to the change in the Helmholtz free energy A. The average concentration of a solute species in the new solution is now $c_{i}$.

Finally, the ions are to be recharged simultaneously to their appropriate charge levels, an amount of work $w_{2}$ being expended in this process. This work $w_{2}$ is different from $w_{1}$ because the ions are now at a high enough concentration that they shield each other, and the potential distribution around a central ion is given by equation 4.10. The electrical contribution to the Helmholtz free energy is taken to be the difference between these two work terms:

$$
A_{el} = w_{2} - w_{1}. \tag{4.11}
$$

It now remains to express this quantitatively.

The work required to bring an element of charge $dq$ from infinity to a distance $r =$ a from a central ion is $\Phi(r =$ a) $dq$. Since all the ions are to be charged simultaneously, it is expeditious to let $\xi$ denote the fraction of the final charge carried by any ion at any time during the charging process. Then, the charge on an ion is $z_{i}e\xi$, and $dq = z_{i}e d\xi$, and $\xi$ varies from 0 to 1 during the charging process. The quantity $a/\lambda$ in equation 4.10 should be expressed as $\xi a/\lambda$ since $\lambda$ is inversely proportional to the charge level.

The contribution to $w_{2} - w_{1}$ from charging a central ion of valence $z_{j}$ is, therefore,

$$
\int_{0}^{1}[ \frac{z_{j}e\xi}{4\pi\epsilon a} \frac{1}{1 + \xi a/\lambda} - \frac{z_{j}e\xi}{4\pi\epsilon a} ]z_{j}ed\xi = - \frac{z_{j}^{2}e^{2}}{4\pi\epsilon\lambda} \int_{0}^{1} \frac{\xi^{2}d\xi}{1 + \xi a/\lambda} . \tag{4.12}
$$

The term in brackets is the difference between the potential at $r =$ a for the charging processes corresponding to $w_{2}$ and $w_{1}$. The electrical contribution to the Helmholtz free energy is now the sum of the contributions from charging the individual ions:

$$
A_{el} = w_{2} - w_{1} = -\sum_{j}Ln_{j} \frac{z_{j}^{2}e^{2}}{4\pi\epsilon\lambda} \int_{0}^{1} \frac{\xi^{2} d\xi}{1 + \xi a/\lambda} , \tag{4.13}
$$

where $n_{j}$ is the number of moles of species $j$ and $L$ is Avogadro’s number. Integration gives

$$
A_{el} = - \frac{Fe}{12\pi\epsilon\lambda} \tau( \frac{a}{\lambda} )\sum_{j}z_{j}^{2}n_{j}, \tag{4.14}
$$

where

$$
\tau(x) = \frac{3}{x^{3}} [\ln (1 + x) - x + \frac{1}{2} x^{2}]. \tag{4.15}
$$

The chemical potential of a species can be obtained by suitable differentiation of the Helmholtz free energy (see equation 2.8):

$$
\mu_{i} = ( \frac{\partial A}{\partial n_{i}} )_{T_{j},V_{\neq},_{i}n_{j}} = ( \frac{\partial A}{\partial c_{i}} )_{T_{j},V_{\neq},_{i}c_{j}}( \frac{\partial c_{i}}{\partial n_{i}} )_{T_{j},V_{\neq},_{i}n_{j}} = \frac{1}{V} ( \frac{\partial A}{\partial c_{i}} )_{T_{j},V_{\neq},_{i}c_{j}}. \tag{4.16}
$$

From equation 4.14,

$$
\frac{A_{el}}{V} = - \frac{Fe}{12\pi\epsilon\lambda} \tau( \frac{a}{\lambda} )\sum_{j}z_{j}^{2}c_{j}. \tag{4.17}
$$

The electrical contribution to the chemical potential, therefore, is

$$
\mu_{i,el} = - \frac{Fe}{12\pi\epsilon} \frac{\tau(a/\lambda)}{\lambda} z_{i}^{2} - \frac{Fe}{12\pi\epsilon} \sum_{j}z_{j}^{2}c_{j} \frac{dx\tau(x)}{dx} |_{x=a/\lambda}( \frac{\partial1/\lambda}{\partial c_{i}} )_{T_{j},V,_{i}c_{j}}. \tag{4.18}
$$

The second term arises from the fact that $\lambda$ depends on $c_{i}$. It should also be borne in mind that only neutral combinations of these chemical potentials are independent of the electrical state of the phase. Carrying out the differentiation in equation 4.18, we obtain

$$
\mu_{i,el} = - \frac{z_{i}^{2}Fe}{8\pi\epsilon\lambda} \frac{1}{1 + a/\lambda} . \tag{4.19}
$$

The above method of obtaining the electrical effect on the thermodynamic properties is known as the Debye charging process. The electrical contribution to the chemical potential can be arrived at more directly by means of the so-called Güntelberg charging process. Equation 4.16 shows that the chemical potential of a species is equal to the reversible work of transferring, at constant temperature and volume, one mole of the species to a large volume of the solution. The electrical contribution to $\mu_{i}$ then comes from charging one ion or a mole of ions in a solution in which all the other ions are already charged. The Debye length $\lambda$ is consequently treated as a constant in this process, and we have

$$
\mu_{i,el} = L\int_{0}^{1}[ \frac{z_{i}e\xi}{4\pi\epsilon a} \frac{1}{1 + a/\lambda} - \frac{z_{i}e\xi}{4\pi\epsilon a} ]z_{i}ed\xi = - \frac{z_{i}^{2}Fe}{8\pi\epsilon\lambda} \frac{1}{1 + a/\lambda} . \tag{4.20}
$$

This result agrees with equation 4.19.

For dilute solutions, the activity coefficient can now be expressed as

$$
\ln f_{i} = \ln \gamma_{i} = - \frac{z_{i}^{2}Fe}{8\pi\epsilon RT\lambda} \frac{1}{1 + a/\lambda} . \tag{4.21}
$$

The activity coefficient depends on the composition of the solution through the Debye length $\lambda$. Consequently, it is convenient to introduce the molar ionic strength $I'$ of the solution:

$$
I' = \frac{1}{2} \sum_{i}z_{i}^{2}c_{i}. \tag{4.22}
$$

Then, equation 4.21 becomes

$$
\ln f_{i} = \ln \gamma_{i} = - \frac{z_{i}^{2}\alpha'\sqrt{I'}}{1 + B'a\sqrt{I'}} , \tag{4.23}
$$

where

$$
B' = \frac{F}{\sqrt{\epsilon RT/2}} , \tag{4.24}
$$

$$
\alpha' = \frac{Fe}{8\pi\epsilon RT} B' = \frac{F^{2}e\sqrt{2}}{8\pi(\epsilon RT)^{3/2}} . \tag{4.25}
$$

In applications, molal concentrations are frequently employed, and the molal ionic strength is defined as

$$
I = \frac{1}{2} \sum_{i}z_{i}^{2}m_{i} = \frac{I'}{c_{0}M_{0}} . \tag{4.26}
$$

In dilute solutions, $c_{0}M_{0}$ is approximately equal to $\rho_{0}$, the density of the pure solvent, and one writes $I' = \rho_{0}I$. Consequently, in terms of the molal ionic strength, the activity coefficients are given by

$$
\ln f_{i} = \ln \gamma_{i} = - \frac{z_{i}^{2}\alpha\sqrt{I}}{1 + Ba\sqrt{I}} , \tag{4.27}
$$

where

$$
\alpha = \alpha'\sqrt{\rho_{0}} and B = B'\sqrt{\rho_{0}}. \tag{4.28}
$$

Values of these parameters for aqueous solutions are given in Table 4.1.

The Debye-Hückel limiting law is the limiting form of equation 4.23 or 4.27 as the ionic strength goes to zero.

$$
\ln f_{i} = \ln \gamma_{i} \rightarrow -z_{i}^{2}\alpha'\sqrt{I'} = -z_{i}^{2}\alpha\sqrt{I}. \tag{4.29}
$$

This form, which has been verified experimentally, shows that the logarithm of the activity coefficient is proportional to the square root of the ionic strength. This is a stronger concentration dependence than one encounters in solutions of nonelectrolytes. The limiting law is independent of the parameter a. All the quantities entering into $\alpha$ and $\alpha'$ can be measured independently. The nonelectrical contributions to the logarithm of the activity coefficient should be proportional to the concentration or the ionic strength to the first power in dilute solutions. Thus, the limiting law of Debye and Hückel is valid because the effect of long-range electrical forces is so much larger than the effects usually encountered. Other effects are not, however, included in the theory of Debye and Hückel, and its validity is therefore restricted to dilute solutions.

Equation 4.16 gives no direct information on the electrical contribution to the chemical potential of the solvent. However, the Gibbs-Duhem equation can be used for this purpose. For variations at constant temperature and pressure, it reads

$$
\sum_{i}c_{i}d\mu_{i} = 0 \tag{4.30}
$$

Table 4.1 Debye-Hückel parameters for aqueous solutions

| $T (^\circ$ C) | 0 | 25 | 50 | 75 |
| :---: | :---: | :---: | :---: | :---: |
| $\alpha', (liter/mol)^{1/2}$ | 1.1325 | 1.1779 | 1.2374 | 1.3115 |
| $\alpha, (kg/mol)^{1/2}$ | 1.1324 | 1.1762 | 1.2300 | 1.2949 |
| $B', (liter/mol)^{1/2}/nm$ | 3.249 | 3.291 | 3.346 | 3.411 |
| $B, (kg/mol)^{1/2}/nm$ | 3.248 | 3.287 | 3.326 | 3.368 |

or

$$
-d\mu_{0} = M_{0} \sum_{i\neq0} m_{i}d\mu_{i} = RTM_{0} \sum_{i\neq0} m_{i} d(\ln m_{i} \gamma_{i}). \tag{4.31}
$$

Substitution of equation 4.27 gives

$$
\begin{aligned}
-d\mu_{0} &= RTM_{0}[\sum_{i\neq0} dm_{i} - 2\alpha I d( \frac{\sqrt{I}}{1 + Ba\sqrt{I}} )] \\
&= RTM_{0}[\sum_{i\neq0} dm_{i} - \frac{2\alpha I}{(1 + Ba\sqrt{I})^{2}} d\sqrt{I}].
\end{aligned} \tag{4.32}
$$

Integration gives

$$
\frac{\mu_{0}^{0} - \mu_{0}}{RT} = -\ln ( \frac{\lambda_{0}}{\lambda_{0}^{0}} ) = M_{0} \sum_{i\neq0} m_{i} - \frac{2}{3} \alpha M_{0}I^{3/2}\sigma(Ba\sqrt{I}), \tag{4.33}
$$

where

$$
\sigma(x) = \frac{3}{x^{3}} [x - 2\ln (1 + x) - \frac{1}{1 + x} + 1]. \tag{4.34}
$$

Comparison with equation 2.34 shows that the osmotic coefficient $\phi$ is

$$
\phi = 1 - \frac{\frac{2}{3} \alpha I^{3/2}\sigma(Ba\sqrt{I})}{\sum_{i\neq0}m_{i}} . \tag{4.35}
$$

Since $\sigma$ approaches one as the ionic strength approaches zero, $1 - \phi$ is proportional to the square root of the ionic strength in dilute solutions of electrolytes.

## 4.3 SHORTCOMINGS OF THE DEBYE-HÜCKEL MODEL

The expression of Debye and Hückel for the activity coefficients of ionic solutions is valid only in dilute solutions. This restricted range of validity can be discussed in terms of neglected factors that would be important even in solutions of nonelectrolytes, in terms of the mathematical approximation 4.7, and from the point of view of sound application of the principles of statistical mechanics.

The theory of Debye and Hückel gives specific consideration of only the long-range electrical interactions between ions. Even here, physical properties, such as the dielectric constant, are given values appropriate to the pure solvent. At higher concentrations, ion-solvent interactions and short-range interactions between ions become important. Solvation and association should not be ignored. These effects give contributions to the logarithm of the activity coefficient which are proportional to the solute concentration even in solutions of nonelectrolytes. Consequently, at concentrations where such terms are comparable to the square-root term, the Debye-Hückel theory can no longer adequately describe the thermodynamic properties. Refinement of the electrical contributions is not very useful unless these noncoulombic interactions are also accounted for.

The only significant mathematical approximation introduced by Debye and Hückel is that of equation 4.7. Its validity depends on the magnitude of $z_{i}F\Phi/RT$ being small compared to unity, and this means that $z_{i}z_{c}eF/4\pi\epsilon$ RTa should be small. However, this ratio is larger than unity for uni-univalent electrolytes in water, and the situation becomes worse for higher valence types and for solvents other than water. Furthermore, this ratio is independent of concentration, and it is not immediately clear that even the Debye-Hückel limiting law is free from error introduced by this approximation.

Fortunately, the Debye-Hückel limiting law can be substantiated by a singular-perturbation treatment of the problem. What enters into equation 4.12 or 4.20 is the potential at $r =$ a due to the ion cloud. For extremely dilute solutions, the Debye length becomes very large. This means that most of the ions comprising the ion cloud are at a considerable distance from the central ion, where the potential due to the central ion is greatly reduced and the approximation 4.7 is valid. Consequently, a valid approximation to the concentration distributions is obtained in the region where most of the counterbalancing charge is found; and this, in turn, yields a correct value for the potential at $r =$ a due to the ion cloud. This result is obtained even though there is always a region near the central ion where the approximation 4.7 is not valid.

It is of interest to note that even though the parameter a does not appear in the Debye-Hückel limiting law, no solution of the nonlinearized problem will be found, except with the ion cloud concentrated at the origin, unless a nonzero value for a is assumed.

Equation 4.3 is known as the Poisson-Boltzmann equation, and considerable effort has been devoted to its solution without approximation 4.7 of Debye and Hückel. Gronwall et al.[2] and La Mer et al.[3] obtained series expansions for small values of parameter $z_{i}z_{c}eF/4\pi\epsilon$ RTa. This is, of course, not the same as a series expansion for small values of the concentration. More recently, Guggenheim[4-7] has reported the results of computer solutions of the Poisson-Boltzmann equation. He concludes that Gronwall’s expansions do not give a significant improvement over Debye and Hückel’s solution for aqueous solutions of uni-univalent electrolytes and that the terms reported by Gronwall are not sufficient for higher valence types. Guggenheim gives some hope that accurate solutions of the Poisson-Boltzmann equation would give substantial improvement, for higher valence types, over the result of Debye and Hückel at low concentrations where noncoulombic effects are not yet considerable.

Finally, one should note that the theory of Debye and Hückel is not a straightforward application of the principles of statistical mechanics. One may even marvel that the charging process gives a correct electrical contribution to the Helmholtz free energy. The inconsistencies in the model of Debye and Hückel first showed up when refined calculations gave different results for $\mu_{i,el}$ according to the Debye and Güntelberg charging processes. These problems have been discussed clearly by Onsager.[8] The interaction energy which should enter into the Boltzmann factor in equation 4.1 is the potential of mean force, the integral of the average force associated with virtual displacements of an ion when all interactions with the solvent and other ions are considered. This is not necessarily equal to $z_{i}F\Phi$.

An example due to Onsager illustrates this contradiction. Let the potential around a central ion of type $j$ be denoted by $\Phi_{j}$. The probability of finding an ion of type $j$ within a volume element at the origin is proportional to $c_{j\infty}$. The conditional probability of finding an ion of type $i$ within a volume element at a distance $r$, when it is known that an ion of type $j$ is at the origin, is, according to the model of Debye and Hückel, proportional to $c_{i\infty} exp(-z_{i}F\Phi_{j}/RT)$. Hence, the probability of finding an ion of type $j$ at a point and an ion of type $i$ at a point at a distance $r$ is proportional to $c_{j\infty}c_{i\infty} exp(-z_{i}F\Phi_{j}/RT)$. However, this probability must be the same, independent of which ion is regarded as the central ion. Thus, we must have

$$
c_{j\infty}c_{i\infty}\exp (- \frac{z_{i}F\Phi_{j}}{RT} ) = c_{i\infty}c_{j\infty}\exp (- \frac{z_{j}F\Phi_{i}}{RT} ), \tag{4.36}
$$

where the term on the right is Debye and Hückel’s expression for this probability when the ion of type $i$ is regarded as the central ion. Equality of these expressions requires that

$$
z_{i}\Phi_{j}(r) = z_{j}\Phi_{i}(r). \tag{4.37}
$$

To complete the demonstration, one needs to show that equation 4.37 is violated for some case where the potentials $\Phi_{j}(r)$ and $\Phi_{i}(r)$ are determined by the solution of the Poisson-Boltzmann equation. The simplest case is that of an unsymmetric electrolyte (see Problem 4.1). Equation 4.37 does not happen to be violated for symmetric electrolytes. However, this does not mean that the basic model is free from objection in this case. The Debye and Güntelberg charging processes still give different results for $\mu_{i,el}$.

It is frequently stated erroneously that the model of Debye and Hückel is inconsistent because it violates the principle of superposition of electrostatics. This principle is embodied in Poisson’s equation 4.2; the potential due to a given charge distribution will be everywhere doubled if all the charges are doubled but remain in the same positions. Instead, the inconsistency arises from an improper statistical treatment of the problem.

The difficulty pinpointed by Onsager has been overcome by Mayer.[9] He has applied the principles of statistical mechanics to the physical model of Debye and Hückel, namely, hard-sphere ions of diameter a moving in a continuous dielectric fluid. The basic statistical methods, involving cluster integrals, found in Chapter 13 of Mayer and Mayer’s book[10] and in the article by McMillan and Mayer,[11] form the starting point for Mayer’s work on ionic solutions. Because of the long-range nature of coulombic forces, this extension is not easy, and the cluster method itself is far from simple.

Mayer is able to obtain the Debye-Hückel limiting law without invoking anything comparable to approximation 4.7. He also collects the expressions for the evaluation of the logarithm of the activity coefficient, accurate through terms of order $c^{3/2}$. He recommends evaluation of these terms without expansion for small values of $c$, although there is no rigorous justification for expecting better accuracy.

For the reasons stated at the beginning of this section, higher order corrections to the activity coefficient cannot be obtained without consideration of noncoulombic effects, and the statistical methods will not be pursued further here. Résibois,[12] states “Disappointingly enough, it must be admitted that the rigorous justification of the D-H theory is the most important progress that has been made by the recent developments in the field of electrolyte theory.”

## 4.4 BINARY SOLUTIONS

In this section, we consider solutions of a single electrolyte that dissociates into $v_{+}$ cations of charge number $z_{+}$ and $v_{-}$ anions of charge number $z_{-}$. The thermodynamic properties of such solutions have been studied extensively; activity and osmotic coefficients are summarized by Lewis and Randall[13] and by Robinson and Stokes.[14]

Since individual ionic activity coefficients can depend on the electrical state of the phase, activity coefficients from equation 4.27 should be combined into the mean molal activity coefficient $\gamma_{+-}$:

$$
\ln \gamma_{+-} = \frac{z_{+}z_{-}\alpha\sqrt{I}}{1 + Ba\sqrt{I}} . \tag{4.38}
$$

From equation 4.35, the corresponding form of the osmotic coefficient is

$$
\phi = 1 + \frac{1}{3} z_{+}z_{-}\alpha\sqrt{I}\sigma(Ba\sqrt{I}). \tag{4.39}
$$

To account for effects neglected in the theory of Debye and Hückel, additional terms can be added to these expressions:

$$
\begin{aligned}
\ln \gamma_{+-} &= \frac{z_{+}z_{-}\alpha\sqrt{I}}{1 + Ba\sqrt{I}} + A_{2}m + A_{3}m^{3/2} \\
&\quad + A_{4}m^{2} + · · · + A_{n}m^{n/2} + · · ·,
\end{aligned} \tag{4.40}
$$

$$
\begin{aligned}
\phi &= 1 + \frac{1}{3} z_{+}z_{-}\alpha\sqrt{I}\sigma(Ba\sqrt{I}) + \frac{1}{2} A_{2}m + \frac{3}{5} A_{3}m^{3/2} \\
&\quad + \frac{2}{3} A_{4}m^{2} + · · · + \frac{n}{n + 2} A_{n}m^{n/2} + · · ·,
\end{aligned} \tag{4.41}
$$

where equation 4.41 has been derived from equation 4.40 by means of the Gibbs-Duhem equation 2.38. The values of the As can be determined empirically by fitting equation 4.40 to activity-coefficient data or equation 4.41 to osmotic-coefficient data. Enough terms are carried to ensure a good fit, but no special significance should be attached to the values of the As so obtained.

For many purposes, it is sufficient to drop the terms beyond that in $A_{2}m$. Guggenheim[15] then writes $A_{2}$ in the form

$$
A_{2} = \frac{4\nu_{+}\nu_{-}}{\nu_{+} + \nu_{-}} \beta. \tag{4.42}
$$

It is further recommended that Ba be given the same value for all electrolytes (say, Ba $= 1 (kg/mol)^{1/2}$, which corresponds to a $= 0.304\,\text{nm}$ for aqueous solutions at $25^\circ\text{C}$). One advantage of this procedure is that for each electrolyte there is now only one adjustable parameter, which can be fit by linear regression.

Equation 4.38 shows that, with the Debye-Hückel expression, the activity coefficient would have the same value for all electrolytes of the same charge type. Departures from this rule must be associated with specific interactions of the ions with the solvent and with each other. The parameter $\beta$ can, thus, be considered to account for these specific interactions. According to Brønsted’s principle of specific interaction of ions,[16] ions of like charge will repel each other to such an extent that their interaction will be nonspecific. This is the basis of the treatment of multicomponent solutions in the next section, and $A_{2}$ is expressed by equation 4.42 with a view toward this goal. That treatment also requires that Ba be given the same value for all electrolytes.

Table 4.2 gives values of $\beta$ for uni-univalent electrolytes at $25^\circ\text{C}$. Table 4.3 gives values for 2-1 and 1-2 electrolytes.

Pitzer and Brewer[13] use one electrolyte as a reference and treat $ln (\gamma_{+-}/\gamma_{KCl})$ or $ln(\gamma_{+-}/\gamma_{CaCl_{2}}$ ). In these ratios, the electrical or coulombic effects should largely cancel; and the logarithm of the ratio should be proportional to $m$ in dilute solutions, if the reference electrolyte is of the same valence type as the electrolyte in question. Thus, Pitzer and Brewer use KCl as a reference for 1-1 electrolytes and $CaCl_{2}$ as a reference for 2-1 and 1-2 electrolytes. Earlier, Lewis and Randall[17] had used a similar comparison to aid in extrapolations to infinite dilution for electrolytes for which data at low concentrations were absent or unreliable. Pitzer and Brewer did not find suitable reference electrolytes of higher valence types for which concordant data were available.

To illustrate the behavior of activity coefficients of electrolytes, Figure 4.2 shows $\gamma_{+-}$ for HCl and $HNO_{3}$. The logarithm of $\gamma_{+-}$ shows a linear dependence on √m at low concentrations, as predicted by equation 4.38 or 4.40, and the values of $\gamma_{+-}$ for HCl and $HNO_{3}$ approach each other at low concentrations. Hence, the electrical effects tend to cancel in the ratio $\gamma_{HCl}/\gamma_{HNO_{3}}$ , and this ratio shows a linear dependence on $m$ at low concentrations, as indicated by Figure 4.3. The slope of this curve should be proportional to $\beta_{HCl} - \beta_{HNO_{3}}$ .

Table 4.2 Values of $\beta$ (kg/mol) for 1-1 electrolytes at $25^\circ\text{C}$ and for Ba $= 1$ (kg/mol)1/2

| HCl | 0.27 | NaOH | 0.06 | KOH | 0.13 | RbCl | 0.06 |
| HBr | 0.33 | NaF | 0.07 | KF | 0.13 | RbBr | 0.05 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| HI | 0.36 | NaCl | 0.15 | KC1 | 0.10 | Rbl | 0.04 |
| $HClO_{4}$ | 0.30 | NaBr | 0.17 | KBr | 0.11 | $RbNO_{3}$ | -0.14 |
| $HNO_{3}$ | $0.20^{a}$ | NaI | 0.21 | KI | 0.15 | $RbC_{2}H_{3}O_{2}$ | 0.26 |
| LiOH | $-0.21^{b}$ | $NaClO_{3}$ | 0.10 | $KClO_{3}$ | -0.04 | CsOH | 0.35 |
| LiCl | 0.22 | $NaClO_{4}$ | 0.13 | $KBrO_{3}$ | -0.07 | CsCl | 0.00 |
| LiBr | 0.26 | $NaBrO_{3}$ | 0.01 | $KIO_{3}$ | -0.07 | CsBr | 0.00 |
| Lil | 0.35 | $NaNO_{3}$ | 0.04 | $KNO_{3}$ | -0.11 | CsI | -0.01 |
| $LiClO_{4}$ | 0.34 | $NaC_{2}H_{3}O_{2}$ | 0.23 | $KC_{2}H_{3}O_{2}$ | 0.26 | $CsNO_{3}$ | -0.15 |
| $LiNO_{3}$ | 0.21 | NaCNS | 0.20 | KCNS | 0.09 | $CsC_{2}H_{3}O_{2}$ | 0.28 |
| $LiC_{2}H_{3}O_{2}$ | 0.18 | $NaH_{2}PO_{4}$ | -0.06 | $KH_{2}PO_{4}$ | -0.16 | $TlClO_{4}$ | -0.17 |
| $NH_{4}Cl$ | $0.10^{b}$ | $NH_{4}NO_{3}$ | $-0.10^{b}$ | $AgNO_{3}$ | -0.14 | $TlNO_{3}$ | -0.36 |
| $TlC_{2}H_{2}O_{2}$ | -0.04 |  |  |  |  |  |  |

^aSource:GuggenheimandTurgeon.[18] ReproducedwithpermissionofTheRoyalSocietyofChemistry. aDerivedfromRef.[7]. bDerivedfromRef.[13].

Table 4.3 Values of $\beta$ and Ba for 2-1 and 1-2 electrolytes at $25^\circ\text{C}$ √ √

| 3Ba $(kg/mol)^{1/2} 8\beta/3ln10$ (kg/mol) | 3Ba $(kg/mol)^{1/2} 8\beta/3ln10$ (kg/mol) |  |  |  |  |
| :---: | :---: | :---: | :---: | :---: | :---: |
| $MgCl_{2}$ | 2.75 | 0.206 | $Mg(NO_{3})_{2}$ | 2.65 | 0.208 |
| $CaCl_{2}$ | 2.66 | 0.169 | $Ca(NO_{3})_{2}$ | 2.40 | 0.052 |
| $SrCl_{2}$ | 2.70 | 0.125 | $Sr(NO_{3})_{2}$ | 2.40 | -0.043 |
| $BaCl_{2}$ | 2.70 | 0.066 | $Co(NO_{3})_{2}$ | 2.75 | 0.148 |
| $MnCl_{2}$ | 2.70 | 0.148 | $Cu(NO_{3})_{2}$ | 2.65 | 0.122 |
| $FeCl_{2}$ | 2.70 | 0.162 | $Zn(NO_{3})_{2}$ | 2.85 | 0.172 |
| $CoCl_{2}$ | 2.70 | 0.188 | $Cd(NO_{3})_{2}$ | 2.75 | 0.104 |
| $NiCl_{2}$ | 2.70 | 0.188 | $Mg(ClO_{4})_{2}$ | 3.25 | 0.356 |
| $CuCl_{2}$ | 2.70 | 0.084 | $Li_{2}SO_{4}$ | 2.45 | -0.065 |
| $MgBr_{2}$ | 2.80 | 0.291 | $Na_{2}SO_{4}$ | 2.20 | -0.165 |
| $CaBr_{2}$ | 2.80 | 0.212 | $K_{2}SO_{4}$ | 1.85 | -0.087 |
| $SrBr_{2}$ | 2.80 | 0.176 | $Rb_{2}SO_{4}$ | 2.30 | -0.148 |
| $BaBr_{2}$ | 2.70 | 0.140 | $Cs_{2}SO_{4}$ | 2.30 | -0.113 |

^aSource:GuggenheimandStokes.[19] ReproducedwithpermissionofTheRoyalSocietyofChemistry. 20

![Figure 4.2: Mean molal activity coefficients of HCl (from Ref. [13]) and HNO3 (from Ref. [23]) and the ratio of the activity coefficients of the two acids.](images/Figure_4_2.png)

![Figure 4.3: Ratio of the activity coefficients of HCl and HNO3 plotted against the molality.](images/Figure_4_3.png)

Robinson and Stokes[14] give a chemical model for hydration and arrive at a two-parameter equation that can be fit to activity-coefficient data.

## 4.5 MULTICOMPONENT SOLUTIONS

Equations 4.40 and 4.41 express the composition dependence of the activity and osmotic coefficients of a binary solution. The parameters $\alpha$, Ba, and the As are taken to be constant at a given temperature and pressure; that is, they are independent of the solute concentration. The activity and osmotic coefficients are not independent; equation 4.41 could be derived from equation 4.40 by applying the Gibbs-Duhem relation at constant temperature and pressure. Since the chemical potentials of the components of a mixture are not independent, inconsistencies are most easily avoided by deriving the chemical potentials from an expression for the total free energy. The Gibbs free energy is used instead of the Helmholtz free energy so that chemical potentials can be obtained by differentiation at constant pressure instead of constant volume (see equation 2.8), and the Gibbs-Duhem equation can be more easily applied if the parameters are constant at a given pressure.

For moderately dilute solutions containing several electrolytes, let us express the Gibbs free energy as[21,22]

$$
\begin{aligned}
\frac{G}{RT} &= \frac{n_{0}\mu_{0}^{0}}{RT} + \sum_{j\neq0} n_{j}[\ln (m_{j}\lambda_{j}^{\theta}) - 1] \\
&\quad - \frac{2}{3} \alpha\sqrt{I}\tau(Ba\sqrt{I})\sum_{j}z_{j}^{2}n_{j} + \sum_{i\neq0} \sum_{j\neq0} \beta_{i.j}n_{i}m_{j},
\end{aligned} \tag{4.43}
$$

where $\mu_{0}^{0}$ is the chemical potential of the pure solvent at the same temperature and pressure.

The first two terms on the right in equation 4.43 can be regarded as an ideal contribution to the free energy, but it should be realized that this is only a manner of speaking. An ideal contribution should be expressed in terms of mole fractions, particle fractions, volume fractions, or concentrations since the molality approaches infinity as the concentration of the solvent approaches zero. Notice that the combination of $\lambda_{j}^{\theta}$ ’s in the second term is uniquely defined according to the principles of Section 2.3 since the solution as a whole is electrically neutral.

The third term on the right in equation 4.43 represents the electrical contribution expressed by equation 4.14, Ba√I approaching $a/\lambda$ as the ionic strength approaches zero. Recall that a represents an average value of the sum of the radii of pairs of hydrated ions and that only a single value of a can apply to a given solution.

The last term in equation 4.43 is a first approximation to the effect of specific interactions between pairs of ions, and we take $\beta_{i,j} = \beta_{j,i}$. (This is no loss in generality since $n_{i}m_{j} = n_{j}m_{i}.$) In accordance with Brønsted’s principle of specific interaction of ions, $\beta_{i,j}$ is set equal to zero if $z_{i}z_{j} > 0$; that is, for a pair of ions $i$ and $j$ with charges of the same sign.

Molalities and the molal ionic strength $I$ are employed in equation 4.43 because this simplifies the differentiation and facilitates the use of the Gibbs-Duhem equation. Furthermore, Scatchard[22] argues on a theoretical basis that the molal ionic strength is more appropriate for the electrical contribution to the free energy.

Differentiation of equation 4.43 according to equation 2.8 gives, for the chemical potential of the solute species,

$$
\frac{\mu_{k}}{RT} = \ln (m_{k}\lambda_{k}^{\theta}) - \frac{z_{k}^{2}\alpha\sqrt{I}}{1 + Ba\sqrt{I}} + 2 \sum_{j\neq0} \beta_{k,j}m_{j} \tag{4.44}
$$

and, for the chemical potential of the solvent,

$$
\frac{\mu_{0}}{RT} = \frac{\mu_{0}^{0}}{RT} - M_{0} \sum_{j\neq0} m_{j} + \frac{2}{3} \alpha M_{0}I^{3/2}\sigma(Ba\sqrt{I}) - M_{0} \sum_{i\neq0} \sum_{j\neq0} \beta_{i,j}m_{i}m_{j}. \tag{4.45}
$$

Hence, the solute activity coefficients are

$$
\ln \gamma_{k} = - \frac{z_{k}^{2}\alpha\sqrt{I}}{1 + Ba\sqrt{I}} + 2 \sum_{j\neq0} \beta_{k,j}m_{j}, \tag{4.46}
$$

and the osmotic coefficient is

$$
\phi = 1 - \frac{\frac{2}{3} \alpha I^{3/2}\sigma(Ba\sqrt{I}) - \sum_{i\neq} \sum_{0j\neq0}\beta_{i,j}m_{i}m_{j}}{\sum_{i\neq0}m_{i}} . \tag{4.47}
$$

Although equations 4.44 and 4.46 apply to individual ions, the dependence on the electrical state of the phase has not been included. Consequently, these expressions should be used only for electrically neutral combinations of ions, as discussed in Section 2.3.

As a consequence of Brønsted’s principle of specific interaction of ions, $\beta_{i,j} = 0$ for a pair of ions of like charge. This means that each $\beta$ that appears in these equations for multicomponent solutions corresponds to one cation and one anion and can be determined from activity-coefficient or osmotic-coefficient measurements in a binary solution of this electrolyte. Such values are given in Tables 4.2 and 4.3. However, the same value of Ba must be used in fitting the data for the binary solutions. For the systems in Table 4.3, an average value of Ba should be selected, and values of $\beta$ recomputed from the original data. The same value of Ba should then be used to compute $\beta$ values for the systems of Table 4.2. The tables of Pitzer and Brewer[13] would be helpful in these calculations, since they give activity coefficients relative to a reference electrolyte, KCl or $CaCl_{2}$.

The theory presented above is valuable because it allows the thermodynamic properties of multicomponent solutions to be predicted from measurements on binary solutions. For a solution of two electrolytes, the logarithms of the activity coefficients of the electrolytes are predicted to vary linearly with the molality of one of the electrolytes when the ionic strength $I$ is maintained constant. Such behavior is commonly observed.

Table 4.4 Values of $\beta$ for ions of like charge

| Ions | $\beta$ (kg/mol) |
| :---: | :---: |
| $H^{+}-Li^{+}$ | 0.021 |
| $H^{+}-Na^{+}$ | 0.015 |
| $H^{+}-K^{+}$ | -0.010 |
| $Li^{+}-Na^{+}$ | 0.006 |
| $Li^{+}-K^{+}$ | -0.022 |
| $Cl^{-} -NO_{3}^{-}$ | 0.01 |

When the above treatment proves to be inadequate, more terms can be added to expression 4.43 for the free energy. For uni-univalent electrolytes, Guggenheim[7,23] relaxes Brønsted’s principle and allows $\beta_{i,j}$ to be different from zero for pairs of ions of like charge. ($\beta_{i,j}$ is still zero for $i = j.$) The new values of $\beta’s$ (see Table 4.4) are not applicable to binary solutions and are somewhat smaller than those for pairs of ions of unlike charge, in partial accord with Brønsted’s principle. The modification does not greatly affect the activity coefficients in mixed electrolytes and is perhaps more important in the correlation of enthalpies of mixing.

In addition to the terms in equation 4.43, Scatchard[22,24] generally carries terms of cubic and higher order in the molalities. Harned and Robinson[25] have reviewed the equilibrium properties of solutions of several electrolytes. They discuss the behavior of activity coefficients corresponding to several representations of the free energy, and they present literature references for those systems where measurements have been made.

## 4.6 MEASUREMENT OF ACTIVITY COEFFICIENTS

The activity coefficients of electrolytic solutions can be determined by methods applicable to solutions of nonelectrolytes. We mention, in particular, freezing-point measurements, vapor-pressure measurements, and isopiestic methods. Other methods involve the measurement of the potentials of galvanic cells and are peculiar to electrolytic solutions. Robinson and Stokes[14] and Lewis and Randall[13] review these and other methods.

Measurement of freezing-point depressions is useful if the solution can exist in equilibrium with the pure solid solvent. Then, at the freezing point of the solution,

$$
\mu_{0}(T) = \mu_{0,s}(T), \tag{4.48}
$$

where $\mu_{0,s}$ denotes the chemical potential of the solid solvent. Next, it is necessary to correct the chemical potentials to a constant temperature (since the data are at the freezing points of the solutions), usually to the temperature $T_{f}$ of the freezing point of the pure solvent. This is done on the basis of the relation

$$
\frac{\partial\mu_{i}/T}{\partial T} = - \frac{H_{i}}{T^{2}} , \tag{4.49}
$$

where $H_{i}$ is the partial molar enthalpy of component $i$ in the phase in question. Then

$$
\frac{\mu_{0}(T_{f})}{T_{f}} = \frac{\mu_{0}(T)}{T} - \int_{T}^{T_{f}} \frac{H_{0}}{T^{2}} dT, \tag{4.50}
$$

and

$$
\frac{\mu_{0,s}(T_{f})}{T_{f}} = \frac{\mu_{0}^{0}(T_{f})}{T_{f}} = \frac{\mu_{0,s}(T)}{T} - \int_{T}^{T_{f}} \frac{H_{0,s}}{T^{2}} dT, \tag{4.51}
$$

where we have noted that at $T_{f}$ the pure liquid solvent is in equilibrium with the solid solvent. Hence, we have

$$
\frac{\mu_{0}(T_{f}) - \mu_{0}^{0}(T_{f})}{T_{f}} = R \ln \frac{\lambda_{0}}{\lambda_{0}^{0}} = -\phi RM_{0}\nu m = -\int_{T}^{T_{f}} \frac{H_{0} - H_{0,s}}{T^{2}} dT. \tag{4.52}
$$

The measurements give the freezing points of solutions of molality $m$. The above calculation then yields the osmotic coefficient for the solution of molality $m$ at the freezing point $T_{f}$ of the pure solvent. Finally, osmotic coefficients can be converted to activity coefficients by means of the Gibbs-Duhem equation 2.36. Measurements of the freezing-point depressions are an important source of accurate values of activity coefficients of electrolytic solutions, particularly dilute solutions. The calculation procedure was developed by Lewis and Randall[17] and is described in detail by Pitzer and Brewer,[13] including the treatment of the thermal properties of the solution.

Many electrolytes are nonvolatile, and measurement of the vapor pressure yields the chemical potential of the solvent in the solution. This gives directly the osmotic coefficient. Measurement of the absolute vapor pressure is necessary for only one system. Subsequently, only isopiestic measurements for other systems are needed. This amounts to the determination of the solution concentration which has the same vapor pressure as a given solution of the standard system for which the solvent activity is already known. The osmotic coefficients of solutions of many electrolytes have been determined by the isopiestic method, although the accuracy is not adequate below about $0.1\,\text{m}$.

The open-circuit potentials of electrochemical cells are treated extensively in Chapter 2. These provide a means for determining the chemical potential of the solute. Consider cell 2.106:

$$
\overset{\alpha}{Pt(s), H_{2}(g)} \;\middle|\; \underset{H_{2}O region H_{2}O}{\overset{\beta \delta}{HCl in transition HCl in}} \;\middle|\; \overset{\epsilon}{AgCl(s)} \;\middle|\; \overset{\lambda}{Ag(s)} \;\middle|\; \overset{\alpha'}{Pt(s).} \tag{4.53}
$$

If the difference in electrochemical potential of chloride ions between solutions $\beta$ and $\delta$ is ignored, the cell potential can be expressed as (see equation 2.107)

$$
FU = -F(\Phi^{\alpha} - \Phi^{\alpha'}) = FU^{\theta} + \frac{1}{2} RT \ln p_{H_{2}}^{\alpha} - 2RT \ln (m_{HCl}^{\beta} \gamma_{HCl}^{\beta}), \tag{4.54}
$$

where

$$
FU^{\theta} = \frac{1}{2} \mu_{H_{2}}^{*} - \mu_{Ag}^{0} + \mu_{AgCl}^{0} - 2RT \ln \lambda_{HCl}^{\theta}. \tag{4.55}
$$

A system should be chosen such that the neglected term $\mu_{Cl^{-}}^{\beta} - \mu_{Cl^{-}}^{\delta}$ is as small as possible. For the present system, where the solubility of silver chloride is low, Table 2.1 shows that the error amounts to less than $0.23\,\text{mV}$ for HCl concentrations greater than $10^{-4} m$.

Equation 4.54 can be used to calculate $\gamma_{HCl}$ directly from the measured cell potentials. However, this requires that the standard cell potential $U^{\theta}$ be known, and this is determined by definition 2.18 of the secondary reference state. To extrapolate most accurately to infinite dilution, one makes use of the fact that in dilute solutions the activity coefficient behaves like (see equations 4.40 and 4.42)

$$
\ln \gamma_{HCl} = - \frac{\alpha\sqrt{m}}{1 + \sqrt{m}} + 2\beta_{HCl}m, \tag{4.56}
$$

where $\alpha$ is the Debye-Hückel constant and is known (see equation 4.28). Consequently, one defines a secondary quantity $U'$ by

$$
FU' = FU - \frac{1}{2} RT \ln p_{H_{2}}^{\alpha} + 2RT \ln m - \frac{2RT\alpha\sqrt{m}}{1 + \sqrt{m}} , \tag{4.57}
$$

where $m$ signifies $m_{HCl}^{\beta}$. Then, to the extent that equation 4.56 is applicable, $U'$ behaves in dilute solutions like

$$
U' = U^{\theta} - \frac{4RT\beta_{HCl}m}{F} . \tag{4.58}
$$

A plot of $U'$ versus $m$ should be linear near $m = 0$. The intercept of this straight line is then $U^{\theta}$ , and the slope is $-4RT\beta_{HCl}/F$. This procedure, which allows the most accurate extrapolation of cell data to infinite dilution, was apparently first used by Schumb et al.[26] Equation 4.54 can now be used to calculate values of $\gamma_{HCl}$, which correspond to the secondary reference state 2.18.

For some electrolytes, electrodes reversible to both ions may be impossible to find or difficult to work with. A cell with liquid junction, such as cell 2.91:

$\alpha \beta \delta \epsilon \lambda \delta' \beta' \alpha'$

$$
Pt(s) \;\middle|\; Hg(l) \;\middle|\; HgO(s) \;\middle|\; \overset{KOH in^{transition} KOH in}{_{HO} region_{HO}} \;\middle|\; HgO(s) \;\middle|\; Hg(l) \;\middle|\; Pt \tag{4.59}
$$

may then be set up with only one type of electrode. The potential of this cell is given by

$$
FU = -F(\Phi^{\alpha} - \Phi^{\alpha'}) = \int_{\lambda}^{\epsilon} (t_{K^{+}}^{0} + \frac{1}{2} M_{0}m)d\mu_{KOH}. \tag{4.60}
$$

If the transference number $t_{K^{+}}^{0}$ is known, measurements of the potential of this cell can be used to study the activity and osmotic coefficients of this electrolytic solution.

For thermodynamic measurements, cells with liquid junction are generally to be avoided. However, when the junction involves solutions of only one electrolyte, the cell potential is independent of the method of forming the junction and can be expressed unambiguously in terms of the thermodynamic and transport properties according to equation 4.60.

## 4.7 WEAK ELECTROLYTES

Aqueous solutions of sulfuric acid involve the equilibrium between sulfate and bisulfate ions:

$$
H^{+} + SO_{4}^{2-} \rightleftharpoons HSO_{4}^{-}. \tag{4.61}
$$

Because the equilibrium is rapid, there are only two independent components, which can be taken to be $H_{2}SO_{4}$ and $H_{2}O$. In treating the activity coefficient of the solute, one can consider the solution to be composed of one of the following sets of species:

(a) $H_{2}SO_{4}$ and $H_{2}O$

(b) $H^{+}, HSO_{4}^{-}$, and $H_{2}O$

(c) $H^{+}, SO_{4}^{2-}$, and $H_{2}O$ In the last two cases, one deals with the mean activity coefficient of hydrogen and bisulfate ions or the mean activity coefficient of hydrogen and sulfate ions.

In Section 2.3, we dealt with the difference between the treatments of the electrolyte as dissociated or without regard for its dissociation. Any one of the above three formulations provides a consistent basis for describing all the relevant thermodynamic properties of the system, although formulations (a) and (b) have the disadvantage that they do not take into account the state of aggregation of the solute at infinite dilution and thus preclude the application of equations 2.18 and 2.19 to define the secondary reference state.

One can attempt to take into explicit account the equilibrium 4.61 by writing

$$
\mu_{H^{+}} + \mu_{SO_{4}^{2-}} = \mu_{HSO_{4}^{-}} \tag{4.62}
$$

and defining an equilibrium constant, for example,

$$
K = \frac{c_{H^{+}}^{*}c_{SO_{4}^{2-}}^{*}f_{H^{+}}^{*}f_{SO_{4}^{2-}}^{*}}{c_{HSO_{4}^{-}}^{*} f_{HSO_{4}^{-}}^{*}} = \frac{a_{HSO_{4}^{-}}^{*}}{a_{H^{+}}^{*}a_{SO_{4}^{2-}}^{*}} . \tag{4.63}
$$

We have put asterisks on these quantities to denote the fact that they refer to a view of the solution as composed of water molecules and hydrogen, bisulfate, and sulfate ions. For example, the concentrations $c_{i}^{*}$ are not the stoichiometric concentrations of independent components that can be assessed by ordinary analytical means.

The thermodynamic constant $K$ is independent of concentration. In addition to this constant, we have introduced one extra concentration and one extra activity coefficient. In Problem 4.6, we show how to calculate $K, f_{H^{+}}^{*} f_{HSO_{4}^{-}}^{*}$ , and $(f_{H^{+}}^{*} )^{2}f_{SO_{4}^{2-}}^{*}$ , if a microscopic concentration, say $c_{HSO_{4}^{-}}^{*}$ , is known as a function of stoichiometric concentration. It should be emphasized, however, that such a procedure is outside the strict bounds of thermodynamics.

In going beyond thermodynamic means to investigate the equilibrium of a weak electrolyte, one could adopt the microscopic model, assume that the activity coefficients of the microscopic species are given by some suitably simple theory (see Section 4.5), and fit the macroscopic thermodynamic quantities to determine the best values of $K$ and any other parameters of the microscopic model. Transport properties also can be used to help determine the values of these parameters.

This approach can be valuable to predict the behavior of macroscopic quantities in the absence of complete data, for example, for the activities of phenolic compounds in water. For sulfuric acid, the data are quite complete, but this approach can give a guide to the correlation of the concentration dependence of the activity coefficient (compare Ref. [14], $p$. 213).

A second approach is to use, for example, Raman spectra to give independent evidence of the microscopic species concentrations. Then one can obtain a reliable value for $K$, determine values for the microscopic activity coefficients, and compare these with simple theoretical models, as outlined in Problem 4.6.

The results of Raman spectra measurements are given for sulfuric acid solutions by Young et al.[27] From these results, we can calculate directly the value of

$$
K' = \frac{c_{H^{+}}^{*}c_{SO_{4}^{2-}}^{*}}{c_{HSO_{4}^{-}}^{*}} = \frac{Kf_{HSO_{4}^{-}}^{*}}{f_{H^{+}}^{*}f_{SO_{4}^{2-}}^{*}} . \tag{4.64}
$$

This quantity is useful for retrieving the values of the microscopic concentrations from the stoichiometric concentration. We see that $K'$ depends on concentration through the activity coefficients. From the development in the preceding sections, we might expect to be able to correlate $K'$ in terms of the microscopic or “true” ionic strength $I_{r}$:

$$
I_{r} = \frac{1}{2} \sum_{i}z_{i}^{2}c_{i}^{*}. \tag{4.65}
$$

Such a correlation of Young’s data is shown in Figure 4.4, where the experimental points are correlated by the equation

$$
\ln \frac{K'}{K} = \frac{5.29\sqrt{I_{r}}}{1 + 0.56\sqrt{I_{r}}} , \tag{4.66}
$$

where, $I_{r}$ is expressed in mol/liter. The value of $K = 0.0104\,\text{mol}$/liter, from Ref. [14], $p$. 387, is also shown in Figure 4.4. The points on the figure extend to a stoichiometric concentration of sulfuric acid of $2.95\,\text{M}$.

Such a correlation can be of value in estimating the microscopic species concentrations in, for example, solutions of copper sulfate and sulfuric acid, where the data are far from complete. The interactions of weak acids and bases involve chemical reactions that can reduce considerably the volatility of the materials. This well known fact is elaborated upon by Edwards et al.[28]

![Figure 4.4: Correlation of the second dissociation constant of sulfuric acid with the true ionic strength.](images/Figure_4_4.png)

## PROBLEMS

4.1 Set up the Poisson-Boltzmann equations for a solution containing cations of charge number $z_{+}$ and anions of charge number $z_{-}$. Let $x = r/\lambda$; for the cation as the central ion, let $\phi_{+} = z_{-}F\Phi/RT$, and for the anion as the central ion, let $\phi_{-} = z_{+}F\Phi/RT$. Show that $\phi_{+} - \phi_{-}$ satisfies the differential equation 1 $d d\phi_{+} - \phi_{-} z_{+}$ ($x^{2}$ ) $= (e^{-\phi_{-}} - e^{-z_{-}\phi_{-}/z_{+}}$ ) $x^{2} dx dx z_{+} - z_{-}$ $z_{-}$ $- (e^{-z_{+}\phi_{+}/z_{-}} - e^{-\phi_{+}}$ ) $z_{+} - z_{-}$ and the boundary conditions $d\phi_{+} - \phi_{-}$ $= 0$ at $x = a/\lambda$, $dx$ $\phi_{+} - \phi_{-} \rightarrow 0$ as $x \rightarrow \infty$.

The Onsager criterion requires that $\phi_{+}(x) = \phi_{-}(x)$ (see equation 4.37). Can this criterion be satisfied exactly when $z_{+}$ is not equal to $-z_{-}$, that is, for a nonsymmetric electrolyte?

4.2 Set up the Poisson-Boltzmann equations as in Problem 4.1. Let $\delta = a/\lambda$ and $S = - z_{+}z_{-}Fe/4\pi\epsilon$ RTa so that the boundary condition at $r =$ a becomes $d\phi_{+}$ $\delta = S$ at $x = \delta$.

$dx$ To justify the Debye-Hückel limiting law, we wish to solve the problem for small values of $\delta$, that is, for small values of the concentration.

(a) Seek a solution by singular-perturbation expansions, letting the inner variable be $x = x/\delta$ and the outer variable bẽ $x = x$. (See Ref. [29], for the application of singular-perturbation techniques to a problem of electrochemical interest.) In the inner region, the potential due to the ion cloud is negligible in the first approximation. In the outer region, the potential is small, and the exponential Boltzmann terms can be linearized.

(b) Use the result of part (a) and the Güntelberg charging process to substantiate the limiting law of Debye and Hückel. If possible, obtain the next term in an expansion for small $\delta$.

(c) Repeat part (b) with the Debye charging process.

4.3 In Section 4.2, the Helmholtz free energy was used; in Section 4.5, the Gibbs free energy. For a $0.1\,\text{mol/kg}$ solution, calculate the difference between A and $G$ and compare with the electrical contribution to the free energy. Obtain an expression for the difference between the derivative of A with respect to $n_{i}$, when the differentiation is carried out at constant volume or constant pressure. Is the determination of the chemical potential of the solvent according to equation 4.31 completely legitimate? Is the derivation of equation 4.41 from equation 4.40 completely rigorous?

4.4 (This is a very difficult problem.) Smyrl and Newman[30] express molar activity coefficients of solute species in essentially the following form (compare equation 4.46):

$z_{i} \alpha'z_{i}(z_{i} - z_{n})√I' z_{i}$ $ln f - ln f = - + 2 \sum (\beta' - \beta'$ ) $c$ , $^{i} z^{n}^{i.j} z^{n,j}^{j}$ $^{n} 1 + B'a√I'_{j\neq0}^{n}$ where the sum is over solute species, $\beta_{i,j}' = 0$ for a pair of ions of like charge, and $\beta_{i,j}' = \beta_{j,i}'$.

(a) Is this expression consistent with the thermodynamic requirement that $\partial\mu_{i}/\partial m_{j} = \partial\mu_{j}/\partial m_{i}?$.

(Hint: $f_{i} = 1$ is thermodynamically inconsistent if it is applied to all the species in a multicomponent system.)

(b) Show that $z z c_{j}$ 2 $\sum (\beta' -^{i} \beta'$ ) $c = 2 \sum (\beta' -^{i} \beta$ ) $_{j\neq0}^{i,j} z_{n}^{n,j}^{j}_{j\neq0}^{i,j} z_{n}^{n,j} \rho_{0}$ $z_{i} c_{0}M_{0}$ $- (1 -$ ) ( $- 1) + O(c^{3/2}$) $z_{n} \rho_{0}$ if the expression of Smyrl and Newman is to be equivalent to the corresponding one for molal activity coefficients through terms of order $c$ in the solute concentrations. Here, $\rho_{0}$ is the density of the pure solvent.

(c) Show for a solution of a single electrolyte that $\beta_{+-} \nu V_{e}$ $\beta' = +$ , $^{+-} \rho_{0} 4\nu_{+}\nu_{-}$ where $V_{e}$ is the partial molar volume of the electrolyte in an infinitely dilute solution. For $V_{e} = 27\,\text{cm}^{3}$/mol, compare the value of the correction term with typical values of $\beta_{+-}/\rho_{0}$ for uni-univalent electrolytes from Table 4.2.

4.5 Assume that the Gibbs free energy for a solution of several electrolytes can be expressed as:

$G n_{0}\mu^{0}$ $=^{0} + \sum n$ [ln(m $\lambda^{\theta}$ ) $- 1]$ $RT RT_{j\neq0}^{j}^{j}^{j}$ 2 1 $- \alpha√I\tau(Ba√I) \sum z^{2}n - \sum \sum \epsilon z z n m +$ · · · .

$3_{j}^{j}^{j} 2_{i\neq0j\neq0}^{i,jij}^{i}^{j}$ Here the last terms, involving $\epsilon_{i,j}$ are supposed to account for short-range specific interactions between pairs of solute ions. The factor $z_{i}z_{j}$ is included solely for convenience.

(a) Discuss why this expression is sufficiently general without including terms like $\epsilon_{i,0}$ for interaction of species $i$ with the solvent.

(b) Show that, with no loss of generality, we can require that $\epsilon_{i,j} = \epsilon_{j,i}$.

(c) The molalities of the ions are not independent since they satisfy the electroneutrality relation $\sum z_{i}m_{i} = 0$.

Therefore, since the $\epsilon_{i,j}’s$ cannot be determined separately, define $\beta = - z z (2\epsilon - \epsilon - \epsilon$ ), $^{i,j} 4^{ij}^{i,j}^{i,i}^{j,j}$ so that $\beta_{i,j} = \beta_{j,i}$ and $\beta_{i,i} = 0$. Show that $- \sum \sum \epsilon z z n m = \sum \sum \beta n m$ .

$2_{i\neq0j\neq0}^{i,jij}^{i}^{j}_{i\neq0j\neq0}^{i,j}^{i}^{j}$ Do you think that the $\beta_{i,j}$ values are subject to experimental determination?

(d) Show that, for a solution of a single electrolyte, the expression for $G$ now reduces to $G n_{0}\mu^{0}$ $=^{0} + \sum n$ [ln(m $\lambda^{\theta}$ ) $- 1]$ $RT RT_{j\neq0}^{j}^{j}^{j}$ $- \alpha√I\tau(Ba√I) \sum z^{2}n + 2\beta M n m m$ .

$3_{j}^{j}^{j}^{+-}^{0}^{0}^{+}^{-}$ Part (c) reveals why there is no $\beta_{++}$ or $\beta_{--}$ for solutions of a single electrolyte.

(e) For mixtures containing cations of the same charge number $z_{+}$ and anions of the same charge number $z_{-}$, Guggenheim[7] expresses the free energy relative to a reference electrolyte for which $\beta_{+-} = \beta_{+-}^{0}$. Assume that $G^{0}$, a reference free energy, denotes the expression in part (d) with $\beta_{+-}$ replaced by $\beta_{+-}^{0}$ and with $m_{+}$ and $m_{-}$ having the meaning $m_{+} = \sum m_{i} = \nu_{+}m$ and $m_{-} = \sum m_{i} = \nu_{-}m$, where, $m$ is the total molality of the solution. Show that the excess free energy is given by $G - G^{0}$ $= M n$ [ $\sum \sum \beta m m - 2\beta^{0} m m$ ] $= (\phi - \phi^{0})M n \nu m$ $RT^{0}^{0}_{i\neq0j\neq0}^{i,j}^{i}^{j}^{+-}^{+}^{-}^{0}^{0}$ and that the mean activity coefficient of a cation $k$ and an anion $l$ is $\gamma_{k,l}$ $\nu ln = 2\nu_{+}$ ( $\sum \beta_{k,i}m_{i} - \sum \beta_{+-}^{0}m_{i}$) $\gamma_{+-}^{0}_{i\neq0}_{i-}$ $+ 2\nu_{-}$ ( $\sum \beta_{l,i}m_{i} - \sum \beta_{+-}^{0}m_{i}$) , where $\phi^{0}$ is the osmotic coefficient and $\gamma_{+-}^{0}$ is the mean molal activity coefficient of the reference electrolyte, both at the molality $m$.

(f) Let $\Delta_{i,j} = \beta_{i,j} - \beta_{+-}^{0}$ if $z_{i}z_{j} < 0$ $= \beta_{i,j}$ if $z_{i}z_{j} > 0$.

Show that $G - G^{0}$ $= (\phi - \phi^{0})M n \nu m = M n \sum \sum \Delta m m$ $RT^{0}^{0}^{0}_{i\neq0j\neq0}^{0}^{i,j}^{i}^{j}$ and $\gamma_{k,l}$ $\nu ln = 2\nu_{+} \sum \Delta_{k,i}m_{i} + 2\nu_{-} \sum \Delta_{l,i}m_{i}$.

$\gamma_{+-}^{0}_{i\neq0}_{i\neq0}$ Note that $\beta_{+-}^{0}$ provides a reference value for $\beta_{i,j}$ for ions with charges of opposite sign, whereas none is available for ions with the same charge.

These exercises indicate that the theory presented in Section 4.5, with $\beta_{i,j}$ not assumed to be zero for ions of opposite charge, is sufficient to account rigorously for the activity coefficients of mixtures of electrolytes through order $m$.

4.6 For the sulfuric acid solutions considered in Section 4.7,

(a) Express the stoichiometric concentrations of hydrogen and sulfate ions in terms of the microscopic concentrations of hydrogen, bisulfate, and sulfate ions.

(b) Show that the Gibbs-Duhem equation applies to the model system:

$\sum c_{i}^{*}d\mu_{i} = 0$ at constant temperature and pressure.

(c) Show from equation 4.63 that as the ionic strength approaches zero $c_{H^{+}} c_{SO_{4}^{2-}}$ $c^{*} \rightarrow c$ , $c^{*} \rightarrow c$ , $c^{*} \rightarrow$ , $^{H^{+}}^{H^{+}}_{SO_{4}^{2-}}^{SO_{4}^{2-}}^{HSO_{4}^{-}} K$ where $K$ is as yet undetermined. Assume that equation 2.19 applies to the model system.

(d) Apply equation 2.19 and the result of part (c) to show that $(a_{H^{+}}^{\theta} )^{2}a_{SO_{4}^{2-}}^{\theta} = (a_{H^{+}}^{*} )^{2}a_{SO_{4}^{2-}}^{*}$ .

(e) Show from parts (d) and (a) that $c_{H^{+}}^{2} c_{SO_{4}^{2-}}$ $(f^{*} )^{2}f^{*} = f^{3}$ $^{H^{+}}^{SO_{4}^{2-}} (c_{H^{+}}^{*} )^{2}c_{SO_{4}^{2-}}^{*}^{H^{+},SO_{4}^{2-}}$ $c_{H^{+}}^{2} c_{SO_{4}^{2-}} f_{H^{+},SO_{4}^{2-}}^{3}$ $=$ , ($c_{H^{+}} - c_{HSO_{4}^{-}}^{*} )^{2}(c_{SO_{4}^{2-}} - c_{HSO_{4}^{-}}^{*}$ ) where, $f_{H^{+},SO_{4}^{2-}}$ is the mean molar activity coefficient of hydrogen and sulfate ions and is measurable by thermodynamic means.

(f) If $c_{HSO_{4}^{-}}^{*}$ can measured at one stoichiometric concentration, then we know, from the above result, the value of $(f_{H^{+}}^{*} )^{2}f_{SO_{4}^{2-}}^{*}$ at the same concentration. Show that $c_{H^{2+}}^{2} c_{SO_{4}^{2-}} f_{H^{+},SO_{4}^{2-}}^{3}$ $Kf^{*} f^{*} =$ $^{H^{+}HSO_{4}^{-}} (c_{H^{+}} - c_{HSO_{4}^{-}}^{*} )c_{HSO_{4}^{-}}^{*}$ and discuss how to get $K$ and $f_{H^{+}}^{*} f_{HSO_{4}^{-}}^{*}$ separately if $c_{HSO_{4}^{-}}^{*}$ is known as a function of stoichiometric concentration.

Note that in this problem we have used only the activity coefficients of neutral combinations of ions, even for the model system.

## NOTATION

- a mean diameter of ions, $\text{cm}$

- $a_{i}^{*}$ property expressing secondary reference state, for microscopic point of view, $\text{liter/mol}$

- A Helmholtz free energy, $\text{J}$

- $A_{n}$ coefficients in expression of thermodynamic properties of a solution of a single electrolyte

- $B$ Debye-Hückel parameter, $(kg/mol)^{1/2}/nm$

- $B'$ Debye-Hückel parameter, $(liter/mol)^{1/2}/nm$

- $c_{i}$ molar concentration of species $i$, $\text{mol/liter}$

- $e$ electronic charge, $1.60210 \times 10^{-19}$ C

- $f_{i}$ molar activity coefficient of species $i$

- $F$ Faraday’s constant, 96,$487\,\text{C}$/mol

- $G$ Gibbs function, $\text{J}$

- $H_{i}$ partial molar enthalpy of species $i$, $\text{J/mol}$

- $I$ molal ionic strength, $\text{mol/kg}$

- $I'$ molar ionic strength, $\text{mol/liter}$

- $I_{r}$ “true” ionic strength, $\text{mol/liter}$

- $K$ dissociation constant, $\text{mol/liter}$

- $K'$ dissociation constant, $\text{mol/liter}$

- $L$ Avogadro’s number, $6.0225 \times 10^{23}/mol$

- $m$ molality of a single electrolyte, $\text{mol/kg}$

- $m_{i}$ molality of species $i$, $\text{mol/kg}$

- $M_{i}$ molar mass of species $i$, $\text{g/mol}$

- $n_{i}$ number of moles of species $i$, $\text{mol}$

- $p_{i}$ partial pressure or fugacity of species $i$, $\text{bar}$

- $q$ charge, $\text{C}$

- $r$ radial position coordinate, $\text{cm}$

- $R$ universal gas constant, $8.3143\,\text{J/mol}$\cdot $K$

- $t_{i}^{0}$ transference number of species $i$ with respect to the velocity of species 0

- $T$ absolute temperature, $K$

- $U$ open-circuit cell potential, $V$

- $U^{\theta}$ standard cell potential, $V$

- $U'$ modified open-circuit potential, $V$

- $V$ volume, $cm^{3}$

- $w_{1}, w_{2}$ reversible work of electrical charging, $\text{J}$

- $z_{i}$ charge number of species $i$

- $\alpha$ Debye-Hückel constant, $(kg/mol)^{1/2}$

- $\alpha'$ Debye-Hückel constant, $(liter/mol)^{1/2}$

- $\beta_{i,j}$ coefficient for ion-ion specific interactions, $\text{kg/mol}$

- $\gamma_{i}$ molal activity coefficient of species $i$

- $\gamma_{+-}$ mean molal activity coefficient of an electrolyte

- $\epsilon$ permittivity, $\text{F/cm}$

- $\lambda$ Debye length, $\text{cm}$

- $\lambda_{i}$ absolute activity of species $i$

- $\lambda_{i}^{\theta}$ property expressing secondary reference state, $\text{kg/mol}$

- $\mu_{i}$ chemical or electrochemical potential of species $i$, $\text{J/mol}$

- $v$ number of ions into which a molecule of electrolyte dissociates

- $v_{+}, v_{-}$ numbers of cations and anions into which a molecule of electrolyte dissociates

- $\xi$ fraction of charge

- $\rho_{e}$ electric charge density, $C/cm^{3}$

- $\rho_{0}$ density of pure solvent, $g/cm^{3}$

- $\sigma$ see equation 4.34

- $\tau$ see equation 4.15

- $\phi$ osmotic coefficient

- $\Phi$ electric potential, $V$

- Subscripts

- el electrical

- 0 solvent

- * from a microscopic point of view

- $\infty$ in the bulk solution

## REFERENCES

1. P. Debye and $E$. Hückel, “Zur Theorie der Elektrolyte,” Physikalische Zeitschrift, 24 (1923), 185-206.

2. $T. H$. Gronwall, Victor $K$. La Mer, and Karl Sandved, “Über den Einfluss der sogenannten höheren Glieder in der Debye-Hückelschen Theorie der Lösungen starker Elektrolyte,” Physikalische Zeitschrift, 29 (1928), 358-393.

3. Victor $K$. La Mer, $T. H$. Gronwall, and Lotti J. Greiff. “The Influence of Higher Terms of the Debye-Hückel Theory in the Case of Unsymmetric Valence Type Electrolytes,” Journal of Physical Chemistry, 35 (1931), 2245-2288.

4. $E$. A. Guggenheim, “The Accurate Numerical Solution of the Poisson-Boltzmann Equation,” Transactions of the Faraday Society, 55 (1959), 1714-1724.

5. $E$. A. Guggenheim, “Activity Coefficients and Osmotic Coefficients of 2:2 Electrolytes,” Transactions of the Faraday Society, 56 (1960), 1152-1158.

6. $E$. A. Guggenheim, “Activity Coefficients of 2:1 Electrolytes,” Transactions of the Faraday Society, 58 (1962), 86-87.

7. $E$. A. Guggenheim, Applications of Statistical Mechanics (Oxford: Clarendon, 1966).

8. Lars Onsager, “Theories of Concentrated Electrolytes,” Chemical Reviews, 13 (1933), 73-89.

9. Joseph $E$. Mayer, “The Theory of Ionic Solutions,” Journal of Chemical Physics, 18 (1950), 1426-1436.

10. Joseph Edward Mayer and Maria Goeppert Mayer, Statistical Mechanics (New York: Wiley, 1940).

11. William $G$, McMillan, Jr., and Joseph $E$. Mayer, “The Statistical Thermodynamics of Multicomponent Systems,” Journal of Chemical Physics, 13 (1945), 276-305.

12. Pierre $M. V$. Résibois, Electrolyte Theory (New York: Harper & Row, 1968), $p$. 29.

13. Gilbert Newton Lewis and Merle Randall, revised by Kenneth $S$. Pitzer and Leo Brewer, Thermodynamics (New York: McGraw-Hill, 1961).

14. $R$. A. Robinson and $R. H$. Stokes, Electrolyte Solutions (New York: Academic, 1959).

15. $E$. A. Guggenheim, Thermodynamics (Amsterdam: North-Holland, 1959).

16. J. $N$. Brønsted, “Studies on Solubility. $IV$. The Principle of the Specific Interaction of Ions,” Journal of the American Chemical Society, 44 (1922), 877-898.

17. Gilbert $N$. Lewis and Merle Randall, “The Activity Coefficient of Strong Electrolytes,” Journal of the American Chemical Society, 43 (1921), 1112-1154.

18. $E$. A. Guggenheim and J. C. Turgeon, “Specific Interaction of Ions,” Transactions of the Faraday Society, 51 (1955), 747-761.

19. $E$. A. Guggenheim and $R. H$. Stokes, “Activity Coefficients of 2:1 and 1:2 Electrolytes in Aqueous Solution from Isopiestic Data,” Transactions of the Faraday Society, 54 (1958), 1646-1649.

20. W. A. Roth and $K$. Scheel, eds., Landolt-Börnstein Physikalisch-chemische Tabellen, 5, supplement 3, part 3 (Berlin: Springer, 1936), $p$. 2145.

21. $E$. A. Guggenheim, “The Specific Thermodynamic Properties of Aqueous Solutions of Strong Electrolytes,” Philosophical Magazine, Ser. 7, 19 (1935), 588-643.

22. George Scatchard, “Concentrated Solutions of Strong Electrolytes,” Chemical Reviews, 79 (1936), 309-327.

23. $E$. A. Guggenheim, “Mixtures of 1:1 Electrolytes,” Transactions of the Faraday Society, 62 (1966), 3446-3450.

24. George Scatchard, “Osmotic Coefficients and Activity Coefficients in Mixed Electrolyte Solutions,” Journal of the American Chemical Society, 83 (1961), 2636-2642.

25. $H. S$. Harned and $R$. A. Robinson, Multicomponent Electrolyte Solutions (Oxford: Pergamon, 1968).

26. Walter C. Schumb, Miles $S$. Sherrill, and Sumner $B$. Sweetser, “The Measurement of the Molal Ferric-Ferrous Electrode Potential,” Journal of the American Chemical Society, 59 (1937), 2360-2365.

27. $T. F$. Young, $L. F$. Maranville, and $H. M$. Smith, “Raman Spectral Investigations of Ionic Equilibria in Solutions of Strong Electrolytes,” in Walter J. Hamer, ed., The Structure of Electrolytic Solutions (New York:

Wiley, 1959), pp 35-63.

28. Thomas J. Edwards, John Newman, and John Prausnitz, “Thermodynamics of Aqueous Solutions Containing Volatile Weak Electrolytes,” AlChE Journal, 21 (1975), 248-259.

29. John Newman, “The Polarized Diffuse Double Layer.” Transactions of the Faraday Society, 61 (1965) 2229-2237.

30. William $H$. Smyrl and John Newman, “Potentials of Cells with Liquid Junctions.” Journal of Physical Chemistry, 72 (1968), 4660-4671.
