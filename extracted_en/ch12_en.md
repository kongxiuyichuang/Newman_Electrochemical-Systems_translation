# Chapter 12: Concentrated Solutions

CONCENTRATED SOLUTIONS Although the use of the material of Chapter 11 has been quite successful in the analysis of electrochemical problems, in this chapter we want to develop a description of transport processes that is more generally valid.

## 12.1 TRANSPORT LAWS

Mass transfer in electrolytic solutions requires a description of the movement of mobile ionic species (equation 11.1 or 11.65), material balances (equation 11.3), current flow (equation 11.2), electroneutrality (equation 11.4), and fluid mechanics (see Chapter 15). The equations for material balances, current flow, and electroneutrality given in Section 11.1 remain valid for concentrated solutions, but the flux equation requires modification.

The flux equations treated earlier fail even in ternary solutions of nonelectrolytes since in such solutions there are two independent concentration gradients and the diffusion flux of each species can be affected by both concentration gradients.

To avoid the difficulties mentioned in Section 11.1, equation 11.1 can be replaced by the multicomponent diffusion equation

$$
c_{i}\nabla\mu_{i} = \sum_{j}K_{ij}(\mathbf{v}_{j} - \mathbf{v}_{i}) = RT \sum_{j} \frac{c_{i}c_{j}}{c_{T}\mathcal{D}_{ij}} (\mathbf{v}_{j} - \mathbf{v}_{i}), \tag{12.1}
$$

where $\mu_{i}$ is the electrochemical potential of species $i$ and $K_{ij}$ are friction coefficients or interaction coefficients, $v_{i}$ is the velocity of species $i$, an average velocity for the species but not the velocity of individual molecules. Thus, the flux density of species $i$ is $N_{i} = c_{i}v_{i}$. The total concentration is

$$
c_{T} = \sum_{i}c_{i}, \tag{12.2}
$$

where the sum includes the solvent. $\mathcal{D}_{ij}$ is a diffusion coefficient describing the interaction of species $i$ and $j$. These diffusion coefficients are, for the moment, simply parameters that can replace the drag coefficients $K_{ij}$.

$$
K_{ij} = \frac{RTc_{i}c_{j}}{c_{T}\mathcal{D}_{ij}} . \tag{12.3}
$$

The term $-c_{i} \nabla \mu_{i}$ in equation 12.1 can be regarded as a driving force per unit volume acting on species $i$ and causing it to move with respect to the surrounding fluid. The force per unit volume exerted by species $j$ on species $i$ as a result of their relative motion has been expressed as $K_{ij}(v_{j} - v_{i})$, that is, proportional to the difference in velocity of the two species. By Newton’s third law of motion (action equals reaction), we find that $K_{ij} = K_{ji}$ or

$$
\mathcal{D}_{ij} = \mathcal{D}_{ji}. \tag{12.4}
$$

Equation 12.1 thus expresses the balance between the driving force and the total drag exerted by the other species.

The number of independent equations with the form of equation 12.1 is one less than the number of species. Addition of equation 12.1 over $i$ gives

$$
\sum_{i}c_{i}\nabla\mu_{i} = \sum_{i}\sum_{j}K_{ij}(\mathbf{v}_{j} - \mathbf{v}_{i}). \tag{12.5}
$$

The left side is zero by the Gibbs-Duhem relation (at constant temperature and pressure), and the right side is zero since $K_{ij} = K_{ji}$.

Equation 12.1 avoids the difficulties with the flux equation 11.1 mentioned in Section 11.1. The gradient of the electrochemical potential has been used as the driving force for diffusion and migration, as in Section 11.9. This resolves the question of the electric potential and the activity coefficients of individual ions. The use of the velocity difference $v_{j} - v_{i}$ in equation 12.1 avoids or postpones the question of the reference or average velocity on which diffusion and migration fluxes are based. The multicomponent diffusion equation is more general than equation 11.1 because it relates the driving force to a linear combination of resistances instead of just to one resistance, that with the solvent. The number of transport properties $\mathcal{D}_{ij}$ defined by equation 12.1 $is_{2}^{1}$ n(n $- 1$), where $n$ is the number of species present, since $\mathcal{D}_{ij} = \mathcal{D}_{ji}$ and $\mathcal{D}_{ii}$ is not defined. This is different from the number of transport properties $u_{i}$ and $D_{i}$ defined by equation 11.1, whether or not the Nernst-Einstein relation 11.41 is used. Thus, for three species (e.g., two ions and a solvent), there are three transport properties defined by equation 12.1; and for four species (e.g., three ions and a solvent), there are six transport properties.

Equation 12.1 is similar to the Stefan-Maxwell equation (see Ref. [1], $p$. 570) and is equivalent to one developed by Onsager (equation 14, $p$. 245, in Ref. [2]). The Stefan-Maxwell equations apply to diffusion in dilute gas mixtures and express the driving force as a mole fraction gradient or a gradient of partial pressure instead of the gradient of the electrochemical potential. Equation 12.4 is equivalent to the Onsager reciprocal relation. The reciprocals of the $\mathcal{D}_{ij}’s$ can be regarded as friction coefficients similar to those used by Laity[3,4] and Klemm[5,6] to describe transport in ionic solutions and melts. Burgers[7] has also used this concept to treat the conductivity of ionized gases, and Lightfoot et al.[8] have applied equation 12.1 to liquid solutions. Truesdell[9] has discussed the validity of the arguments that $K_{ij} = K_{ji}$ (see also Lamm[10]). The modification of equation 12.1 for use in nonisothermal media is indicated in Section 13.1.

## 12.2 THE BINARY ELECTROLYTE

Equation 12.1 expresses the driving forces in terms of the species velocities $v_{i}$ or the species fluxes $c_{i}v_{i}$. For use in the material-balance equation 11.3, it is necessary to invert the set of equations 12.1 so as to express the species flux densities in terms of the driving forces. Since these are linear, algebraic equations, the inversion is straightforward but lengthy. The general procedure is indicated in Section 12.7.

For a binary electrolytic solution composed of anions, cations, and solvent, equation 12.1 yields two independent equations:

$$
c_{+}\nabla\mu_{+} = K_{0+}(\mathbf{v}_{0} - \mathbf{v}_{+}) + K_{+-}(\mathbf{v}_{-} - \mathbf{v}_{+}), \tag{12.6}
$$

$$
c_{-}\nabla\mu_{-} = K_{0-}(\mathbf{v}_{0} - \mathbf{v}_{-}) + K_{+-}(\mathbf{v}_{+} - \mathbf{v}_{-}). \tag{12.7}
$$

These equations can be rearranged, with introduction of the current density from equation 11.2, to read

$$
\mathbf{N}_{+} = c_{+}\mathbf{v}_{+} = - \frac{\nu_{+}\mathcal{D}}{\nu RT} \frac{c_{T}}{c_{0}} c\nabla\mu_{e} + \frac{\mathbf{i}t_{+}^{0}}{z_{+}F} + c_{+}\mathbf{v}_{0}, \tag{12.8}
$$

$$
\mathbf{N}_{-} = c_{-}\mathbf{v}_{-} = - \frac{\nu_{-}\mathcal{D}}{\nu RT} \frac{c_{T}}{c_{0}} c\nabla\mu_{e} + \frac{\mathbf{i}t_{-}^{0}}{z_{-}F} + c_{-}\mathbf{v}_{0}, \tag{12.9}
$$

where $v = v_{+} + v_{-}$ (see Section 11.4) and $\mu_{e} = \nu_{+}\mu_{+} + \nu_{-}\mu_{-} = \nu RT ln(cf_{+-}a_{+-}^{\theta})$. Here $f_{+-}$ is the mean molar activity coefficient of the electrolyte (see equation 2.32). The diffusion coefficient of the electrolyte, based on a thermodynamic driving force, is

$$
\mathcal{D} = \frac{\mathcal{D}_{0+}\mathcal{D}_{0-}(z_{+} - z_{-})}{z_{+}\mathcal{D}_{0+} - z_{-}\mathcal{D}_{0-}} . \tag{12.10}
$$

The transference numbers (with respect to the solvent velocity) are

$$
t_{+}^{0} = 1 - t_{-}^{0} = \frac{z_{+}\mathcal{D}_{0+}}{z_{+}\mathcal{D}_{0+} - z_{-}\mathcal{D}_{0-}} . \tag{12.11}
$$

The driving force for diffusion used in equations 12.8 and 12.9 is the gradient of the chemical potential $\mu_{e}$ of the electrolyte in the solution. This chemical potential is readily measurable, and no reference to individual ionic activity coefficients is necessary. The diffusion coefficient $D$ of the salt that is usually measured is based on a gradient of the concentration and is related to $\mathcal{D}$ by[11,12]

$$
D = \mathcal{D} \frac{c_{T}}{c_{0}} (1 + \frac{d\ln \gamma_{+-}}{d\ln m} ), \tag{12.12}
$$

where $\gamma_{+-}$ is the mean molal activity coefficient and $m$ is the molality (moles of electrolyte per kilogram of solvent). The gradient of chemical potential can be expressed in terms of the gradient of concentration:

$$
\frac{\mathcal{D}}{\nu RT} \frac{c_{T}}{c_{0}} c\nabla\mu_{e} = D(1 - \frac{d\ln c_{0}}{d\ln c} )\nabla c. \tag{12.13}
$$

Insertion of equations 12.8 and 12.13 into the material-balance equation 11.3 yields

$$
\frac{\partial c}{\partial t} + \nabla \cdot (c\mathbf{v}_{0}) = \nabla \cdot [D(1 - \frac{d\ln c_{0}}{d\ln c} )\nabla c] - \frac{\mathbf{i} \cdot \nabla t_{+}^{0}}{z_{+}\nu_{+}F} , \tag{12.14}
$$

which bears a strong resemblance to equation 11.29. The second term is different because we have not assumed that $\nabla\cdot v_{0} = 0$.

## 12.3 REFERENCE VELOCITIES

Diffusion might be defined as a motion of the various components relative to the bulk fluid motion as a result of nonuniform thermodynamic potentials. To avoid ambiguity, a velocity characteristic of the bulk motion must be clearly specified, and the diffusion velocities must be referred to this velocity.

In Section 12.2 and, in particular, in equations 12.8 and 12.9, the solvent velocity has been chosen as the reference velocity. Two other possible reference velocities are the mass-average velocity $v$ and the molar-average velocity v* defined by

$$
\mathbf{v} = \frac{1}{\rho} \sum_{i}\rho_{i}\mathbf{v}_{i} and \mathbf{v}^{*} = \frac{1}{c_{T}} \sum_{i}c_{i}\mathbf{v}_{i}, \tag{12.15}
$$

where $\rho_{i}$ is the mass of species $i$ per unit volume ($\rho_{i} = M_{i}c_{i}$). The choice of which reference velocity to use is arbitrary, and the distinction is less important in sufficiently dilute solutions since the three velocities become the same.

In particular situations, one reference velocity may be more advantageous than another. The solvent velocity becomes less significant in concentrated mixtures and becomes quite inconvenient in a pure fused salt. The mass-average velocity is useful because the fluid mechanical equations (see Chapter 15) are invariably written in terms of $v$. On the other hand, the average velocity is not always determined from momentum considerations, but perhaps from pure stoichiometry (e.g., in some porous electrodes). In such a case, the molar-average velocity might be more convenient. Furthermore, chemists more commonly work in molar units than in mass units.

For a binary electrolytic solution, the material-balance equation 12.14 can be written in the equivalent forms

$$
c_{T} ( \frac{\partial x_{e}}{\partial t} + \mathbf{v}^{*} \cdot \nabla x_{e}) = \nabla \cdot (c_{T}D\nabla x_{e}) - \frac{\mathbf{i} \cdot \nabla t_{+}^{*}}{z_{+}\nu_{+}F} , \tag{12.16}
$$

and

$$
\rho( \frac{\partial\omega_{e}}{\partial t} + \mathbf{v} \cdot \nabla\omega_{e}) = \nabla \cdot (\rho D\nabla\omega_{e}) - \frac{M_{e}\mathbf{i} \cdot \nabla t_{+}}{z_{+}\nu_{+}F} , \tag{12.17}
$$

where $M_{e} = v_{+}M_{+} + v_{-}M_{-}$ is the molar mass of the electrolyte, $x_{e} = c/c_{T}$ is the mole fraction of the salt (see the remarks below equation 2.17), $\omega_{e} = (\rho_{+} + \rho_{-})/\rho$ is the mass fraction of the salt, $t_{+}^{*} = (c_{-} + c_{0}t_{+}^{0})/c_{T}$ is the cation transference number with respect to the molar-average velocity, and $t_{+} = (\rho_{-} + \rho_{0}t_{+}^{0})/\rho$ is the cation transference number with respect to the mass-average velocity. Equation 12.16 involves the molar-average velocity, and equation 12.17 involves the mass-average velocity. These equations can be compared with the corresponding forms for binary solutions of nonelectrolytes (see Ref. [1], $p$. 584).

The cation flux density referred to the molar-average velocity is

$$
\mathbf{N}_{+} = -\nu_{+}c_{T}D\nabla x_{e} + \frac{\mathbf{i}t_{+}^{*}}{z_{+}F} + c_{+}\mathbf{v}^{*}, \tag{12.18}
$$

and the cation flux density referred to the mass-average velocity is

$$
\mathbf{N}_{+} = -\nu_{+} \frac{\rho D}{M_{e}} \nabla\omega_{e} + \frac{\mathbf{i}t_{+}}{z_{+}F} + c_{+}\mathbf{v}. \tag{12.19}
$$

Similar equations apply to the anion.

Equations 12.17 and 12.19 have been applied to mass transfer to a rotating-disk electrode from a binary electrolytic solution in Ref. [13].

The corresponding equations for use with the volume-average velocity were developed by Newman and Chapman.[12] The situation with three ionic species is almost as simple as that for two ions and a solvent. Pollard and Newman[14] treated such molten salt systems with a derivation paralleling that in Sections 12.1 through 12.5.

## 12.4 THE POTENTIAL

Now we want to introduce a potential in the solution for use as a driving force for the current. Various candidates for this role were discussed in Section 3.5. We restrict ourselves here to a binary electrolyte.

To assure that the potential introduced can be measured, let us first use the potential $\Phi$ of a suitable reference electrode at a point in the solution measured with respect to a similar reference electrode at a fixed point in the solution. By this we mean an actual electrode, not a reference half-cell connected to the point in question by a capillary tube filled with an electrolytic solution. The electrode equilibrium must, of course, involve the anions or the cations and possibly the solvent. This electrode reaction can be written, in general, as

$$
s_{-}M_{-}^{z-} + s_{+}M_{+}^{z+} + s_{0}M_{0} \rightleftharpoons ne^{-}, \tag{12.20}
$$

where $M_{i}$ is a symbol representing the chemical formula of species $i$ and $s_{i}$ is the stoichiometric coefficient of species $i$.

In a practical experimental situation, one may want to replace the reference electrode by a reference half-cell. The additional diffusion potential thus introduced can be calculated exactly for a reference half-cell such as Hg-HgO in a KOH solution if the external electrolyte is also KOH but not if it is KCl (see Chapters 2 and 6).

Application of thermodynamic principles to a reference electrode following equation 12.20 yields

$$
s_{-}\nabla\mu_{-} + s_{+}\nabla\mu_{+} + s_{0}\nabla\mu_{0} = -nF\nabla\Phi. \tag{12.21}
$$

This equation can be rearranged so as to replace the electrochemical potentials by the current density and the chemical potential of the electrolyte. Equations 12.8 and 12.9 can be substituted into equation 12.1 to yield

$$
\frac{1}{z_{-}} \nabla\mu_{-} = - \frac{F}{\kappa} \mathbf{i} - \frac{t_{+}^{0}}{z_{+}\nu_{+}} \nabla\mu_{e}, \tag{12.22}
$$

where $\kappa$ is the conductivity of the solution whose reciprocal is given by

$$
\frac{1}{\kappa} = \frac{-RT}{c_{T}z_{+}z_{-}F^{2}} ( \frac{1}{\mathcal{D}_{+-}} + \frac{c_{0}t_{-}^{0}}{c_{+}\mathcal{D}_{0-}} ). \tag{12.23}
$$

Equation 12.22 can be compared with equation 2.68.

From equation 12.21, $\nabla\mu_{0}$ can be eliminated by means of the Gibbs-Duhem equation, and the terms with the gradients of the electrochemical potentials of the ions can be combined to give

$$
s_{+}\nabla\mu_{+} + s_{-}\nabla\mu_{-} = \frac{s_{+}}{\nu_{+}} \nabla\mu_{e} - \frac{n}{z_{-}} \nabla\mu_{-}, \tag{12.24}
$$

since

$$
s_{+}z_{+} + s_{-}z_{-} = -n. \tag{12.25}
$$

Equation 12.21 becomes

$$
-F\nabla\Phi = ( \frac{s_{+}}{n\nu_{+}} - \frac{s_{0}c}{nc_{0}} )\nabla\mu_{e} - \frac{1}{z_{-}} \nabla\mu_{-}. \tag{12.26}
$$

Finally, $\nabla\mu_{-}$ is eliminated by means of equation 12.22 to yield the desired relation

$$
\mathbf{i} = -\kappa\nabla\Phi - \frac{\kappa}{F} ( \frac{s_{+}}{n\nu_{+}} + \frac{t_{+}^{0}}{z_{+}\nu_{+}} - \frac{s_{0}c}{nc_{0}} )\nabla\mu_{e}. \tag{12.27}
$$

This result is analogous to equation 11.23, but the potential used here is considerably different from the electrostatic potential used earlier. The new definition avoids the questionable concepts regarding potentials in the solution. When the composition is uniform, the two potentials are similar; but the reference electrode potential retains a clearly defined physical significance even in the presence of concentration gradients. Equation 12.27 can be compared directly with equation 2.84.

Another way to avoid the questionable concepts regarding potentials in the solution is to use the quasi-electrostatic potential. In a more general context, this leads eventually to equation 12.67 and will not be pursued further here.

Figure 12.1 shows potentials of three electrodes as a function of the molality of aqueous sulfuric acid solutions at $25^\circ\text{C}$, in the absence of a flow of current. Vertical distances at a given composition represent open-circuit potential differences among these electrodes calculated according to the methods of Section 2.4, that is, for cells having essentially uniform composition of the solution. Potential differences on a given curve between two points of different composition represent open-circuit potential differences calculated according to the methods of Section 2.6, that is, for cells having identical electrodes but different compositions of a single electrolyte. Recall that such junctions have potential differences independent of the method of forming the junction but do depend on transport properties as well as the composition dependence of the activity coefficient. Potential differences between points on different curves at different compositions still represent meaningful values independent of the composition profile in the junction. (Compare Problems 6.12 through 6.16.)

In probing the solution in different parts of a lead-acid cell one could imagine $\Phi$ to be measured with any one of the three reference electrodes. Notice the opposite composition dependence of the $PbO_{2}$ electrode. The quasi-electrostatic potential, if we calculated and plotted it, would be expected to have a much smaller composition dependence and to depend only slightly on the choice of the reference ion $n$ (see Section 6.7). In practical applications (see Chapter 22), it may be convenient to imagine use of the Pb reference electrode to probe the solution in the porous Pb negative electrode of the cell and to imagine use of the $PbO_{2}$ reference electrode to probe the solution in the porous $PbO_{2}$ positive electrode of the cell. The overall electrode potentials might be measured relative to a separate $Hg/Hg_{2}SO_{4}$ reference electrode located outside the cell in a vessel of fixed composition (like the $1\,\text{mol/kg}$ reference used for the figure).

![Figure 12.1: Potentials of Pb, PbO2, and Hg/Hg2SO4 electrodes versus the molality of sulfuric acid, plotted in such a way that vertical distances give the potenial differences between electrodes even if the composition is different.](images/Figure_12_1.png)

The analysis of a system with a binary electrolyte can proceed expeditiously with $\Phi$ as defined in this section (measured with a reference electrode immersed in the system) because the composition profile in a junction always has the same effect, as shown in Figure 12.1, and potentials measured between points of different composition have clear meaning. Use of a reference electrode with a different electrolyte would only introduce complications and uncertainties. However, it must be emphasized that this potential $\Phi$ and the quasi-electrostatic potential have different qualities and behavior.

The sodium/sulfur battery system permits a diagram similar to Figure 12.1 to be constructed. The electrolyte is a sodium polysulfide melt of variable composition. The “sulfur” electrode can involve reaction of different polysulfide species $S_{y}^{2-}$ on an inert electrode such as carbon or molybdenum. The “sodium” electrode can consist of molten sodium separated from the polysulfide melt by a sodium-ion-conducting membrane, such as $\beta^{''} -Al_{2}O_{3}$ or certain glasses. The open-circuit potential difference between points of different polysulfide compositions will be substantially less if measured with sodium electrodes rather than sulfur electrodes.

## 12.5 CONNECTION WITH DILUTE-SOLUTION THEORY

The dilute-solution theory presented in Chapter 11 has many useful facets that are only slightly modified by the more complete theory for concentrated solutions. Consequently, it is important to see how the two theories are related. Let us apply equation 12.1 to one of the minor species in a dilute solution. Then $c_{i} \ll c_{0}$, and only one of the terms on the right is important:

$$
c_{i}\nabla\mu_{i} = \frac{RTc_{0}}{c_{T}\mathcal{D}_{0i}} (c_{i}\mathbf{v}_{0} - c_{i}\mathbf{v}_{i}). \tag{12.28}
$$

Furthermore, the total concentration $c_{T}$ is approximately equal to the solvent concentration $c_{0}$, and equation 12.28 can be rewritten as

$$
\mathbf{N}_{i} = - \frac{\mathcal{D}_{0i}}{RT} c_{i}\nabla\mu_{i} + c_{i}\mathbf{v}_{0}. \tag{12.29}
$$

Equation 12.29 is only slightly different from equation 11.1. The driving forces for diffusion and migration are both included in the gradient of the electrochemical potential in equation 12.29, and we see that the applicability of the Nernst-Einstein equation 11.41 is thus implicit in this equation. The further development of equation 12.29 is carried out in Section 11.9.

The $\mathcal{D}_{0i}$ correspond to the $D_{i}$ of the dilute-solution theory, but the interactions of the minor components with each other are not explicitly accounted for in the dilute-solution theory. A different number of transport properties is defined in the two cases.

We have seen that the validity of the Nernst-Einstein relation rests primarily on the fact that the driving force for both migration and diffusion is the gradient of the electrochemical potential, and the decomposition of this into a concentration term and an electrostatic-potential term is without basic physical significance. The Nernst-Einstein relation does not really fail in concentrated solutions; rather, additional composition-dependent transport parameters besides the $\mathcal{D}_{0i}$ become necessary to describe the processes. It is not sufficient to allow the $D_{i}$ and $u_{i}$ to become concentration dependent, even though one might be willing to relax the Nernst-Einstein relation.

We gain additional insight into the validity of the Nernst-Einstein relation from the Debye-Hückel theory of interionic attraction (see Section 4.1) and the theory of the diffuse layer at an interface (see Section 7.4). These both describe equilibrium situations where the ionic fluxes and the convective velocity are zero. Under these conditions, and with the Nernst-Einstein relation, equation 11.1 becomes

$$
\mathbf{N}_{i} = - \frac{z_{i}D_{i}F}{RT} c_{i}\nabla\Phi - D_{i}\nabla c_{i} = 0. \tag{12.30}
$$

Integration gives the Boltzmann distribution for the ionic concentrations:

$$
c_{i} = c_{i\infty}\exp (- \frac{z_{i}F\Phi}{RT} ) \tag{12.31}
$$

(see equations 4.1 and 7.30). The use of the Nernst-Einstein relation was necessary for the transport properties to cancel in going from the transport equation 12.30 to the thermodynamic Boltzmann distribution.

Table 12.1 shows, for binary electrolytes, a comparison of the results of the theories for dilute solutions and concentrated solutions. To bring out the similarity, the Nernst-Einstein relation 11.41 has been used in the expression of the transport properties from Section 11.4. The three transport properties $\mathcal{D}_{0+}, \mathcal{D}_{0-}$, and $\mathcal{D}_{+-}$ of the theory for concentrated solutions can be calculated as functions of concentration from three independent measurements of $D, \kappa$, and $t_{+}^{0}$ (see Section 14.2).

Table 12.1 Comparison of results for binary electrolytes

| Dilute-solution theory | Concentrated solutions |  |  |  |  |  |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Equation 11.1 | Equation 12.1 |  |  |  |  |  |
| Equation 11.29 | Equation 12.14 |  |  |  |  |  |
| Equation 11.23 | Equation 12.27 |  |  |  |  |  |
| $D D (z$ -z ) | $\mathcal{D} \mathcal{D} (z$ -z ) |  |  |  |  |  |
| $D =^{+-+}$ | $-$ | $\mathcal{D} =^{0+0-+}$ | $-$ |  |  |  |
| $z_{+}D_{+} -z_{-}D_{-}$ | $z_{+}\mathcal{D}_{0+} -z_{-}\mathcal{D}_{0-}$ |  |  |  |  |  |
| $z D$ | $z \mathcal{D}$ |  |  |  |  |  |
| $t =$ | $+ +$ | $t^{0} =$ | $+$ 0+ |  |  |  |
| $+$ | $z_{+}D_{+} -z_{-}D_{-}$ | $+$ | $z_{+}\mathcal{D}_{0+} -z_{-}\mathcal{D}_{0-}$ |  |  |  |
| 1 | -RT | $c t$ | 1 | -RT | 1 | $c t^{0}$ |
| $=$ | ($^{0-}$ ) | $=$ | ( | $+$ | $^{0-}$ ) |  |
| $\kappa$ | $c_{0}z_{+}z_{-}F_{2} c_{+}D_{-}$ | $\kappa$ | $c_{T}z_{+}z_{-}F_{2} \mathcal{D}_{+-}$ | $c_{+}\mathcal{D}_{0-}$ |  |  |

## 12.6 EXAMPLE CALCULATION USING CONCENTRATED SOLUTION THEORY

We revisit a problem introduced in Section 11.8 where a binary electrolyte is placed in a cell where the cation dissolves into the electrolyte at the anode and is deposited at the cathode under an applied potential. There, dilute solution theory is used to derive the relationship between current and applied potential and the salt concentration in the cell as a function of position and transport parameters. We now examine these relationships using concentrated solution theory.

We take the potential at the cathode to be zero, the anode is located at $x = 0$, and surface overpotentials are taken to be zero at the two electrodes. The current is applied at $t = 0$ in the $x$ direction across a symmetric cell containing a salt $(M^{z_{+}} )_{v_{+}} (X^{z_{-}} )_{v_{-}}$ with electrodes of the pure metal $M$. The applied external potential creates gradients in the solution in both the potential $\Phi$ and salt concentration $c$. The reference electrode used to measure the potential at any location in the solution is a special case of equation 12.20:

$$
-M^{z+} + M_{(s)} \rightleftharpoons ne^{-}. \tag{12.32}
$$

Our model is one-dimensional, and thus current density and flux can be treated as scalars. The relationship between electric current density $i$ and potential $\Phi$ is given by equation 12.27, which simplifies in cases where the solvent and the anion do not participate in the reference-electrode reaction to

$$
i = -\kappa \frac{d\Phi}{dz} - \frac{\kappa}{F} (- \frac{1}{n\nu_{+}} + \frac{t_{+}^{0}}{z_{+}\nu_{+}} ) \frac{d\mu_{e}}{dx} . \tag{12.33}
$$

Since the electrolyte is electrically neutral, $\mu_{e}$ depends only on local concentration, independent of $\Phi$. Charge balance implies that $z_{+} = n$. Equation 12.33 applies to the steady state wherein both terms on the right contribute and to the initial state wherein the second term on the right is zero because the solution is initially uniform in concentration. Thus, the initial current at $t = 0$ is

$$
i_{0} = -\kappa \frac{d\Phi}{dx} , \tag{12.34}
$$

and the anode potential $\Phi_{A}$ is

$$
\Phi_{A} = \frac{i_{0}L}{\kappa} , \tag{12.35}
$$

where $L$ is the distance between the electrodes.

The anion flux through the solution, $N_{-}$, is related to the current density as given below (equation 12.9)

$$
N_{-} = - \frac{\mathcal{D}c_{T}cv_{-}}{RTc_{0}\nu} \frac{d\mu_{e}}{dx} + \frac{it_{-}^{0}}{z_{-}F} , \tag{12.36}
$$

where $\mathcal{D}$ is the diffusion coefficient of the electrolyte based on a thermodynamic driving force, $\nu$ is the total number of moles of ions produced by dissociation of the salt $(v = v_{+} + v_{-}), c_{0}$ is the solvent concentration, $c$ is salt concentration ($mol/cm^{3}$), and $c_{T}$ is the total solution concentration ($c_{T} = c_{0} +$ vc). At steady state, the anion flux is zero for all $x$. Equation 12.36 then yields an expression in terms of the steady-state current, $i_{ss}$:

$$
\frac{d\mu_{e}}{dx} = i_{ss} \frac{t_{-}^{0}}{Fz_{-}} \frac{RTc_{0}\nu}{\mathcal{D}c_{T}c\nu_{-}} . \tag{12.37}
$$

Combining equations 12.37 and 12.12, we get

$$
\frac{d\mu_{e}}{dx} = \frac{vRT}{m} (1 + \frac{d\ln \gamma_{\pm}}{d\ln m} ) \frac{dm}{dx} = i_{ss} \frac{t_{-}^{0}}{Fz_{-}} \frac{RTc_{0}\nu}{\mathcal{D}c_{T}c\nu_{-}} . \tag{12.38}
$$

Combining equations 12.38 and 12.12, we get

$$
\frac{dm}{dx} = \frac{i_{ss}}{FM_{0}z_{-}\nu_{-}} \frac{t_{-}^{0}}{Dc_{0}} . \tag{12.39}
$$

Collecting the molality-dependent terms and integration gives an implicit formula for the concentration profile, m(x),

$$
\int_{m(x=0)}^{m(x)} \frac{D(m)c_{0}(m)}{t_{-}^{0}(m)} dm = \frac{i_{ss}}{FM_{0}z_{-}\nu_{-}} x \tag{12.40}
$$

for given m(x $= 0$) and $i_{ss}$. In an experiment one controls the average salt molality of the electrolyte, which is obtained by integrating m(x) from $x = 0$ to $x = L$. The spatial dependence of the molar salt concentration, c(x), can then be readily obtained from m(x) using equation 2.17. Let

$$
Ne = a \frac{\kappa RT(t_{-}^{0})^{2}}{F^{2}\mathcal{D}c} \frac{c_{0}}{c_{T}} = a \frac{\kappa RT(t_{-}^{0})^{2}}{F^{2}Dc} (1 + \frac{d\ln \gamma_{\pm}}{d\ln m} ), \tag{12.41}
$$

where the parameter a is related to the stoichiometry of the salt,

$$
a = \frac{\nu}{(\nu_{+}z_{+})^{2}} . \tag{12.42}
$$

Thus, at steady-state, equation 12.33 becomes,

$$
i_{ss} = -\kappa \frac{d\Phi}{dx} - i_{ss}Ne. \tag{12.43}
$$

Equation 12.43 can be integrated to obtain the spatial dependence of potential,[15]

$$
\Phi(x) - \Phi(x = L) = \Phi(x) = -i_{ss}\int_{m(x=L)}^{m(x)} \frac{1 + Ne(m)}{\kappa(m)} ( \frac{dm}{dx} )^{-1}dm \tag{12.44}
$$

where $dm/dx$ determined above is used.

If the concentration dependence of transport parameters is unimportant, then equations 12.40 and 12.17 can be used to obtain a linear relationship between $c$ and $x$,

$$
c(x) - c(x = 0) = \frac{i_{ss}t_{-}^{0}}{FDz_{-}\nu_{-}} x, \tag{12.45}
$$

which reduces to equation 11.56 for univalent salts. Equation 12.45 applies to dilute electrolytes or concentrated electrolytes with small applied potentials. In this limit,

$$
\frac{d\Phi}{dx} = - \frac{\Phi_{A}}{L} , \tag{12.46}
$$

which, when combined with equation 12.43, yields

$$
\frac{Li_{ss}}{\Phi_{A}} = \frac{\kappa}{1 + Ne} . \tag{12.47}
$$

Here, it is assumed that the concentration gradient in the cell is small and thus the concentration dependence of Ne can be ignored. Equations 12.35 and 12.47 then give

$$
\frac{i_{ss}}{i_{0}} = \frac{1}{1 + Ne} . \tag{12.48}
$$

Measurement of $i_{ss}/i_{0}$ or $i_{ss}$ versus $\Phi_{A}$ at small applied potentials enables determination of Ne, which, in turn, may be used to determine $t_{-}^{0}$, if $\kappa, D$, and $d ln \gamma_{\pm} /d ln m$ are known from independent experiments. In the dilute limit, expressions given in Table 12.1 can be used to simplify equations 12.41 and 12.48 to give

$$
\frac{i_{ss}}{i_{0}} = t_{+,id}, \tag{12.49}
$$

where we have used the fact that the activity coefficient is independent of concentration in this limit. This equation has been used as an approximate method for measuring the transference number of binary electrolytes.[16]

We return to steady ionic current in Chapter 14 to discuss measurement of transport properties, $\kappa, D$, and $t_{-}^{0}$, and their implication on concentration profiles under applied electric fields. Included in Chapter 14 is a discussion of how the concentration dependence of transport and thermodynamic properties affects ion transport.

## 12.7 MULTICOMPONENT TRANSPORT

Equation 12.1 expresses the driving forces in terms of the species velocities $v_{i}$ or the species flux densities $c_{i}v_{i}$. For use in the material-balance equation 11.3, it is necessary to invert the set of equations 12.1 so as to express the species fluxes in terms of the driving forces. This is carried out in the present section (see references [17 to 19]).

It should first be noted that there are only $n - 1$ independent velocity differences and $n - 1$ independent gradients of electrochemical potentials in a solution with $n$ species (see equation 12.5). Therefore, equation 12.1 can be expressed as

$$
c_{i}\nabla\mu_{i} = \sum_{j}M_{ij}(\mathbf{v}_{j} - \mathbf{v}_{0}), \tag{12.50}
$$

where $v_{0}$ is the velocity of any one of the species and where

$$
\begin{aligned}
M_{ij} &= K_{ij}, i \neq j \\
&= K_{ij} - \sum_{k}K_{ik}, i = j.
\end{aligned} \tag{12.51}
$$

It further follows that $M_{ij} = M_{ji}$. Bearing in mind that there are $n - 1$ independent equations of the form of equation 12.50, one can invert this equation to read

$$
\mathbf{v}_{j} - \mathbf{v}_{0} = -\sum_{k\neq0}L_{jk}^{0}c_{k}\nabla\mu_{k}, j \neq 0, \tag{12.52}
$$

where the matrix $L^{0}$ is the negative of the inverse of the submatrix $M^{0}$,

$$
\mathbf{L}^{0} = -(\mathbf{M}^{0})^{-1}, \tag{12.53}
$$

and where the submatrix $M^{0}$ is obtained from the matrix $M$ by deleting the row and the column corresponding to the species 0. The inverse matrix $L^{0}$ is also symmetric, that is,

$$
L_{ij}^{0} = L_{ji}^{0}. \tag{12.54}
$$

Certain combinations of the $L_{ij}^{0}’s$ are related to measurable transport properties and have particular significance in the treatment of cells with liquid junctions (see Section 12.8). The current density is related to the fluxes of ionic species by equation 11.2, which can be rewritten as

$$
\mathbf{i} = F\sum_{i}z_{i}c_{i}\mathbf{v}_{i} = F\sum_{i}z_{i}c_{i}(\mathbf{v}_{i} - \mathbf{v}_{0}), \tag{12.55}
$$

the equivalence of the last two expressions being assured by the electroneutrality of the solution. Substitution of equation 12.52 yields

$$
\mathbf{i} = -F\sum_{i\neq0}z_{i}c \sum_{ik\neq0}L_{ik}^{0}c_{k}\nabla\mu_{k}. \tag{12.56}
$$

In a solution of uniform composition,

$$
\nabla\mu_{k} = z_{k}F\nabla\Phi, \tag{12.57}
$$

where $\nabla\Phi$ is the gradient of the electric potential. Equation 12.56 becomes in this case

$$
\mathbf{i} = -F^{2}\nabla\Phi\sum_{i\neq0}z_{i}c \sum_{ik\neq0}L_{ik}^{0}z_{k}c_{k}. \tag{12.58}
$$

Comparison with Ohm’s law (see equation 11.6), also applicable to a solution of uniform composition,

$$
\mathbf{i} = -\kappa \nabla\Phi, \tag{12.59}
$$

allows us to identify the conductivity

$$
\kappa = F^{2}\sum_{i\neq0k}\sum_{\neq0}L_{ik}^{0}z_{i}c_{i}z_{k}c_{k}. \tag{12.60}
$$

Although the $L_{ik}^{0}$ ’s depend upon the reference velocity chosen, the conductivity $\kappa$ is invariant with respect to this choice.

Next we can identify the transference numbers. Again, for a solution of uniform composition, equation 12.57 is valid, and equation 12.52 becomes

$$
\mathbf{v}_{j} - \mathbf{v}_{0} = -F\nabla\Phi\sum_{k\neq0}L_{jk}^{0}z_{k}c_{k}. \tag{12.61}
$$

For this case of uniform composition, the species flux density is related to the current density and the transference number by the expression

$$
t_{j}^{0}\mathbf{i} = z_{j}Fc_{j}(\mathbf{v}_{j} - \mathbf{v}_{0}) = -t_{j}^{0}\kappa \nabla\Phi. \tag{12.62}
$$

Comparison of equations 12.61 and 12.62 shows that the transference number $t_{j}^{0}$ of species $j$ with respect to the velocity of species 0 is given by

$$
t_{j}^{0} = \frac{z_{j}c_{j}F^{2}}{\kappa} \sum_{k\neq0}L_{jk}^{0}z_{k}c_{k}. \tag{12.63}
$$

It is to be noted that the transference number has been defined as the fraction of the current carried by an ion in a solution of uniform composition. In a solution in which there are concentration gradients, the transference number is still a transport property related to the $L_{ij}^{0}’s$ by equation 12.63, but it no longer represents the fraction of current carried by an ion. (Compare with the remarks at the end of Section 11.2.) A different choice of the reference species will change the $L_{ij}’s$, and hence the transference numbers with respect to the velocities of different reference species will be different (see Problem 12.2).

Comparison of equation 12.63 with equation 12.60 or of equation 12.62 with equation 12.55 shows that the transference numbers sum to unity:

$$
\sum_{i}t_{i}^{0} = 1. \tag{12.64}
$$

One could go on to describe diffusion of electrolytes in terms of the inverted transport equations. However, this becomes cumbersome, and the symmetry of the coefficients becomes obscured if one tries to eliminate the special place occupied by the species 0 in the inversion process. One of the primary purposes of the present section is to lead to the development of equation 12.66 in the next section. This equation was used as the basis to treat irreversible diffusion effects in electrochemical cells in Chapters 2 and 6.

In general, $the_{2}^{1}$ n(n $- 1$) coefficients $\mathcal{D}_{ij}$ yield one conductivity and $n - 2$ transference numbers or ratios $t_{i}^{0}/z_{i}$ in the inverted formulation. The remainder of the coefficients generate diffusion coefficients for neutral combinations of species. For example, for a solution containing a solvent and $K^{+}, Na^{+}$, and $Cl^{-}$ ions, there is one conductivity, two independent transference numbers, and three diffusion coefficients required to describe diffusion of NaCl and KCl in the solvent. These six transport properties correspond to, and are derivable from, the six coefficients $\mathcal{D}_{ij}$ for the system.

The inversion of the multicomponent diffusion equation can be carried out on a digital computer, in the course of solving a problem of interest.[20,21] Such computer programs can deal with one-dimensional systems characterized by an arbitrary number of homogeneous and heterogeneous reactions, transients, fluid flow, and multicomponent diffusion with composition or temperature-dependent physical properties. Interesting applications include membranes and molten salts. In Refs. [13] and [20], the velocity profile is computed at the same time with proper account for the variation of viscosity and density with position. In reference [20], the temperature in this gaseous system varied from $1200^\circ\text{C}$ on the surface to $20^\circ\text{C}$ in the bulk. Section C.6 has an example of solving a problem in multicomponent diffusion with migration. Often data on physical properties are not available in the detail needed for multicomponent diffusion-in contrast to binary electrolytes or gas systems-and reasonable estimates must be made or certain key properties regarded as fitting parameters to be adjusted in the comparison of theory and experiment.

## 12.8 LIQUID-JUNCTION POTENTIALS

It is shown in Chapter 2 that many electrochemical cells involve junction regions where the composition is nonuniform and diffusion therefore occurs. The evaluation of the open-circuit potentials of these cells, and, in particular, the evaluation of the variation of the electrochemical potentials of ions in such junctions, requires consideration of these transport processes.

Equation 12.56 is applicable even in a nonuniform solution, and it can now be rewritten in terms of the conductivity and the transference numbers. Inversion of the order of summation in equation 12.56 gives

$$
\mathbf{i} = -F\sum_{i\neq0}c_{i}\nabla\mu \sum_{ik\neq0}L_{ki}^{0}z_{k}c_{k}, \tag{12.65}
$$

where we have also relabeled the subscripts. Since $L_{ik}^{0} = L_{ki}^{0}$, substitution of equation 12.63 into equation 12.65 yields

$$
\frac{F}{\kappa} \mathbf{i} = -\sum_{i} \frac{t_{i}^{0}}{z_{i}} \nabla\mu_{i}. \tag{12.66}
$$

As already noted in Section 12.7, a different choice of the reference species will change the transference numbers, but it is apparent from the derivation that equation 12.66 still applies. However, equation 12.63 shows that the ratio $t_{j}^{0}/z_{j}$ is not zero even for a neutral species. While the reference velocity can be chosen arbitrarily to be that of any one of the species, charged or uncharged, it is usually taken to be the velocity of the solvent. In this case there is no problem if there are no other neutral components, since the ratio $t_{i}^{0}/z_{i}$, is always zero for the reference species.

It is shown in Problem 12.7 that equation 12.66 also has the same form if other reference velocities, such as the mass-average velocity or the molar-average velocity, are used. Again, care should be exercised since the ratio $t_{i}/z_{i}$ is then not zero for neutral species.

Equation 12.66 is quite useful in the calculation of the potential of cells with liquid junctions. It was presented and discussed in Section 2.5, and it was applied to the problem of liquid junctions in Chapters 2 and 6. In the cases of interest, the current density is supposed to be zero, but equation 12.66 also allows one to estimate the effect of the passage of small amounts of current. Equation 12.66 is generally useful only if the concentration profiles in the liquid junction are known. These are determined not from equation 12.66 but from the laws of diffusion (equation 12.1 or 12.52) and the method of forming the junction.

Substitution of equation 3.19 into equation 12.66 gives

$$
\begin{aligned}
F\nabla\Phi &= - \frac{F}{\kappa} \mathbf{i} - RT \sum_{i} \frac{t_{i}^{0}}{z_{i}} \nabla \ln c_{i} \\
&\quad - RT \sum_{i} \frac{t_{i}^{0}}{z_{i}} \nabla(\ln f_{i} - \frac{z_{i}}{z_{n}} \ln f_{n}),
\end{aligned} \tag{12.67}
$$

where $\Phi$ is the quasi-electrostatic potential referred to species $n$. This equation, which was used in Chapter 6, can be compared with equation 11.44 or equation 11.11 and provides an additional connection with the dilute-solution theory. It also suggests the validity of the Nernst-Einstein relation (see Section 12.5), since this relation was necessary in the derivation of equation 11.44.

## PROBLEMS

12.1 Derive equations 12.8 and 12.9 from equations 12.1, 12.2, 11.2, and 12.3.

12.2 Let the transference number $t_{i}$, of a species with respect to the velocity $v$ be defined by the equation $t_{i}\mathbf{i} = z_{i}Fc_{i}(\mathbf{v}_{i} - \mathbf{v})$ for a solution of uniform composition. This equation says that the flux of species $i$ relative to the velocity $v$ accounts for the fraction $t_{i}$, of the current density.

(a) Let $t_{i}'$ be the transference number of species $i$ relative to the velocity $v'$. Show that the transference numbers of two species $i$ and $j$ relative to the velocities $v$ and $v'$ are related by $t' - t_{i} t_{j}' - t_{j}$ $^{i} =$ .

$z_{i}c_{i} z_{j}c_{j}$

(b) For a binary electrolyte, show that $t^{+} c_{0}t^{0}$ $^{0} = -^{+}$ , $z_{0} z_{+}c_{+}$ thus demonstrating that the ratio $t_{i}/z_{i}$ is not always zero for a neutral species. Here $t_{0}^{+}$ is the transference number of the solvent relative to the cation velocity.

(c) Show for a binary electrolytic solution that 1 $M_{e}\mathcal{D} c_{T} \mathbf{i} M_{+}t_{+}^{0} M_{-}t_{-}^{0}$ $\mathbf{v} - \mathbf{v} = [- c\nabla\mu +$ ( $+$ )] , $^{0} \rho \nu RT c_{0}^{e} F z_{+} z_{-}$ where $v$ is the mass-average velocity, and derive the relation between $t_{+}$ and $t_{+}^{0}$ given below equation 12.17.

(d) In a similar manner, derive the relation between $t_{+}^{*}$ and $t_{+}^{0}$ given below equation 12.17.

12.3 Derive equation 2.75 from equation 12.27.

12.4 Derive equation 12.27 from equation 12.49, bearing in mind that $\Phi$ represents different quantities in the two equations.

12.5 For a binary electrolytic solution,

(a) State the form of the matrices $M$ and $M^{0}$.

(b) Invert $M^{0}$ to obtain $L^{0}$.

(c) By substitution of the result from part (b) into equations 12.60 and 12.62, verify equation 12.11 for the transference number and equation 12.23 for the conductivity.

(d) By substitution of the result from part (b) into equation 12.52 and elimination of the electrochemical potential of individual ions by means of equation 2.58, derive the expressions 12.8 and 12.9 for the fluxes of the ions.

12.6 Apply the development of Section 12.7 to a four-component system, $0, +, -$, and 3. Take species 3 to be charged. In subsequent applications, one can set $z_{3} = 0$ in order to treat mixed solvents or membranes. One can set $c_{0}$ equal to zero to treat fused salts.

12.7 Use the result of Problem 12.2(a) to show that $t_{i}^{0}$ in equation 12.66 can be replaced by the transference numbers relative to any reference velocity; that is, show that $t t'$ $\sum^{i} \nabla\mu = \sum^{i} \nabla\mu$ .

$_{i} z_{i}^{i}_{i} z_{i}^{i}$

12.8 Calculate the magnitude of a diffusion velocity $D_{i} \nabla ln c_{i}$, and a migration velocity $z_{i}u_{i}F \nabla \Phi$ and compare with the magnitude of a typical convective velocity.

12.9 Derive equation 12.17 from equation 12.14 using also the continuity equation $\partial\rho$ $+ \nabla \cdot (\rho\mathbf{v}) = 0$ $\partial t$ (see equation 15.2) and the expression for $v - v_{0}$ in Problem 12.2(c).

12.10 Show that $1 - d ln c_{0}/d ln c$ appearing in equation 12.13 can also be written as $\rho d ln \rho$ 1 (1 $-$ ) $=$ .

$c_{0}M_{0} d ln c c_{0}V_{0}$ Appendix A may be helpful here. (See also Problem 2.1.)

12.11 Develop the generalized form of Ohm’s law for a concentrated binary electrolyte using the quasi-electrostatic potential rather than the potential of a reference electrode. You may use the shorthand notation of $f_{i,n}$, where $f_{i,n}$ is defined by $z_{i}$ $ln f = ln f - ln f$ , $^{i,n}^{i} z_{n}^{n}$ but bear in mind that some simplicity might accrue because there are only two types of ions.

Does anything special happen when $\mathcal{D}_{0+} = \mathcal{D}_{0-}$, for which dilute-solution theory suggests the absence of a diffusion potential?

12.12 On the basis of Figure 12.1, estimate the potential difference on interruption of the current in a lead-acid cell when the $PbO_{2}$ electrode finds itself at $m_{2} = 2\,\text{mol/kg}$ and the Pb electrode finds itself at $m_{1} = 4\,\text{mol/kg}$. Estimate the difference between the quasi-electrostatic potential in a $5\,\text{mol/kg}$ solution of $H_{2}SO_{4}$ and the value in a $1\,\text{mol/kg}$ solution.

## NOTATION

- a parameter related to the stoichiometry of the salt

- $a_{+-}^{\theta}$ property expressing secondary reference state, $\text{liter/mol}$

- $c$ molar concentration of a single electrolyte, $mol/cm^{3}$

- $c_{i}$ concentration of species $i, mol/cm^{3}$

- $c_{T}$ total solution concentration, $mol/cm^{3}$

- $D$ measured diffusion coefficient of electrolyte, $cm^{2}/s$

- $D_{i}$ diffusion coefficient of species $i, cm^{2}/s$

- $\mathcal{D}$ diffusion coefficient of electrolyte, based on a thermodynamic driving force, $cm^{2}/s$

- $\mathcal{D}_{ij}$ diffusion coefficient for interaction of species $i$ and $j, cm^{2}/s$

- $f_{+-}$ mean molar activity coefficient of an electrolyte

- $F$ Faraday’s constant, 96,$487\,\text{C}$/mol

- $i$ current density, $A/cm^{2}$

- $i_{ss}$ the steady-state current

- $i_{0}$ the initial current

- $K_{ij}$ friction coefficient for interaction of species $i$ and $j, J\cdot s/cm^{5}$

- $L$ distance between electrodes

- $L_{ij}^{0}$ inverted transport coefficient, $cm^{5}/J\cdot s$

- $m$ molality of a single electrolyte, $\text{mol/kg}$

- $M_{e}$ molar mass of electrolyte, $\text{g/mol}$

- $M_{i}$ symbol for the chemical formula of species $i$

- $M_{i}$ molar mass of species $i$, $\text{g/mol}$

- $M_{ij}$ modified friction coefficient, $J\cdot s/cm^{5}$

- $n$ number of electrons involved in electrode reaction

- $n$ number of species present in solution

- Ne Newman number

- $N_{i}$ flux of species $i, mol/cm^{2}s$

- $R$ universal gas constant, $8.3143\,\text{J/mol}$\cdot $K$

- $s_{i}$ stoichiometric coefficient of species $i$ in electrode reaction

- $t$ time, $s$

- $t_{+,id}$ ratio of $i_{ss}$ to $i_{0}$

- $t_{i}$ transference number of species $i$ with respect to the mass-average velocity

- $t_{i}^{0}$ transference number of species $i$ with respect to the velocity of species 0

- $t_{i}^{*}$ transference number of species $i$ with respect to the molar-average velocity

- $T$ absolute temperature, $K$

- $u_{i}$ mobility of species $i, cm^{2}\cdot mol/J\cdot s$

- $v$ mass-average velocity, $\text{cm/s}$

- $v_{i}$ velocity of species $i$, $\text{cm/s}$

- v* molar-average velocity, $\text{cm/s}$

- $x_{e}$ mole fraction of electrolyte $= c/c_{T}$

- $z_{i}$ charge number of species $i$

- $\gamma_{+-}$ mean molal activity coefficient of an electrolyte

- $\kappa$ conductivity, $\text{S/cm}$

- $\mu_{e}$ chemical potential of an electrolyte, $\text{J/mol}$

- $\mu_{i}$ electrochemical potential of species $i$, $\text{J/mol}$

- $v$ number of moles of ions into which a mole of electrolyte dissociates

- $v_{+}, v_{-}$ numbers of cations and anions into which a molecule of electrolyte dissociates

- $\rho$ density, $g/cm^{3}$

- $\rho_{i}$ mass of species $i$ per unit volume, $g/cm^{3}$

- $\Phi$ electric potential, $V$

- $\Phi_{A}$ anode potential

- $\omega_{e}$ mass fraction of electrolyte

- Subscript

- 0 species 0, $\text{generally the solvent}$

## REFERENCES

1. $R$. Byron Bird, Warren $E$ Stewart, and Edwin $N$. Lightfoot. Transport Phenomena, 2 (New York: Wiley, 2002).

2. Lars Onsager, “Theories and Problems of Liquid Diffusion,” Annals of the New York Academy of Sciences, 46 (1945), 241-265.

3. Richard W. Laity, “General Approach to the Study of Electrical Conductance and Its Relation to Mass Transport Phenomena,” Journal of Chemical Physics, 30 (1959), 682-691.

4. Richard W. Laity, “An Application of Irreversible Thermodynamics to the Study of Diffusion,” Journal of Physical Chemistry, 63 (1959), 80-83.

5. Alfred Klemm, “Thermodynamik der Transportvorgänge in Ionengemischen und ihre Anwendung auf isotopenhaltige Salze und Metalle,” Zeitschrift für Naturforschung, 8a (1953), 397-400.

6. A. Klemm, “Zur Phanomenologie der isothermen Diffusion in Elektrolyten,” Zeitschrift fur Naturforschung, 17a (1962), 805-807.

7. J. $M$. Burgers, “Some Problems of Magneto-Gasdynamics,” in Sydney Goldstein, ed., Lectures on Fluid Mechanics (London: Interscience, 1960), pp. 271-299.

8. $E. N$. Lightfoot, $E. L$. Cussler, Jr., and $R. L$. Rettig, “Applicability of the Stefan-Maxwell Equations to Multicomponent Diffusion in Liquids,” AIChE Journal, 8(1962), 708-710.

9. C. Truesdell, “Mechanical Basis of Diffusion,” Journal of Chemical Physics, 37 (1962), 2336-2344.

10. Ole Lamm, “Studies in the Kinematics of Isothermal Diffusion: A Macro-Dynamical Theory of Multicomponent Fluid Diffusion,” in $I$. Prigogine, ed., Advances in Chemical Physics, Vol. 6 (New York, Wiley, 1964), pp. 291-313.

11. John Newman, Douglas Bennion, and Charles W. Tobias, “Mass Transfer in Concentrated Binary Electrolytes,” Berichte der Bunsengesellschaft für physikalische Chemie, 69 (1965), 608-612. [For corrections see ibid., 70 (1966), 493.]

12. John Newman and Thomas W. Chapman, “Restricted Diffusion in Binary Solutions,” AIChE Journal, 19 (1973), 343-348.

13. J. Newman and $L$. Hsueh, “The Effect of Variable Transport Properties on Mass Transfer to a Rotating Disk,” Electrochimica Acta, 12 (1967), 417-427.

14. Richard Pollard and John Newman, “Transport Equations for a Mixture of Two Binary Molten Salts in a Porous Electrode,” Journal of the Electrochemical Society, 126 (1979), 1713-1717.

15. $N$. P. Balsara and J. Newman, “Relationship between Steady-State Current in Symmetric Cells and Transference Number of Electrolytes Comprising Univalent and Multivalent Ions,” Journal of The Electrochemical Society, 162 (2015), A2720-A2722.

16. P. $G$. Bruce and C. A. Vincent, “Steady-State Current Flow in Solid Binary Electrolyte Cells”, Journal of Electroanalytical Chemistry, 255 (1987), 1-17.

17. Richard J. Bearman, “The Onsager Thermodynamics of Galvanic Cells with Liquid-Liquid Junctions,” Journal of Chemical Physics, 22 (1954), 585-587.

18. Richard J. Bearman and John $G$. Kirkwood, “Statistical Mechanics of Transport Processes. XI. Equations of Transport in Multicomponent Systems,” Journal of Chemical Physics, 28 (1958), 136-145.

19. William $H$. Smyrl and John Newman, “Potentials of Cells with Liquid Junctions,” Journal of Physical Chemistry, 72 (1968), 4660-4671.

20. Richard Pollard and John Newman, “Silicon Deposition on a Rotating Disk,” Journal of the Electrochemical Society, 127 (1980), 744-752.

21. Bernard Tribollet and John Newman, “Impedance Model for a Concentrated Solution: Application to the Electrodissolution of Copper in Chloride Solutions,” Journal of the Electrochemical Society, 131 (1984), 2780-2785.
