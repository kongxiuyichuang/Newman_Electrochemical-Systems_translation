# Chapter 8: Electrode Kinetics

ELECTRODE KINETICS

## 8.1 HETEROGENEOUS ELECTRODE REACTIONS

Current concepts of double-layer structure are based on information obtained from the mercury electrode in the absence of the passage of a faradaic current, that is, from an ideally polarizable electrode. Now we want to turn to the consideration of charge-transfer or faradaic reactions. In electrochemical systems of practical importance, including corrosion, it is reactions at the electrodes that are of primary importance.

The first thing we want to know about an electrode reaction is its rate. For a single electrode reaction occurring in a steady state, the rate of the reaction is related in a simple manner by Faraday’s law to the current density $i_{n}$, which is easily measured experimentally. Simultaneous reactions are discussed in Section 8.7. Transient electrode processes involve the double-layer capacity, discussed in Chapter 7 and again in Section 8.4. They may also involve transient changes in the nature of the electrode surface.

The rate of the electrode reaction, characterized by the current density, depends first on the nature and previous treatment of the electrode surface. Second, the rate of reaction depends on the composition of the electrolytic solution adjacent to the electrode, just outside the double layer. This may be different from the composition of the bulk solution because of limited rates of mass transfer, treated in Parts C and $D$. However, the diffuse part of the double layer is regarded as part of the interface. It is too thin to probe adequately, and the theory of the diffuse layer is a microscopic model rather than a macroscopic theory. The effect of double-layer structure on electrode kinetics is discussed in Section 8.4.

Finally, the rate of the reaction depends on the electrode potential. This electrode potential is characterized by the surface overpotential $\eta_{s}$ defined in Section 1.3 as the potential of the working electrode relative to a reference electrode of the same kind placed in the solution adjacent to the surface of the working electrode (just outside the double layer). This is a macroscopically well-defined potential and can be expressed in terms of electrochemical potentials. For the general electrode reaction expressed by equation 2.6, the equilibrium condition 2.7 is

$$
\sum_{i}s_{i}\mu_{i} = n\mu_{e^{-}}. \tag{8.1}
$$

The surface overpotential $\eta_{s}$ expresses the departure from the equilibrium potential and is given by

$$
F\eta_{s} = F(\Phi_{electrode} - \Phi_{solution}) = -\mu_{e^{-}} + \sum_{i} \frac{s_{i}}{n} \mu_{i}. \tag{8.2}
$$

The sign can be understood by thinking of $\mu_{e^{-}}$ as related to the potential by $z_{i}F\Phi = \mu_{i}$, and remembering that $z_{i}$ is negative for the electrons. Superscripts for the appropriate phases in which the species exist should be added; in particular, $\mu_{e^{-}}$ is the electrochemical potential of the electrons in the metal of the electrode. This definition of $\eta_{s}$ is equivalent to that given in Section 1.3.

As an example, the surface overpotential for a copper electrode undergoing the reaction

$$
Cu \rightleftharpoons Cu^{2+} + 2e^{-} \tag{8.3}
$$

is

$$
\eta_{s} = - \frac{2\mu_{e^{-}} + \mu_{Cu^{2+}} - \mu_{Cu}}{2F} . \tag{8.4}
$$

Thus, we can state three definitions of the driving force $\eta_{s}$ for electrochemical reactions:

1. The potential of the electrode minus that of a reference electrode of the same kind and located adjacent to the surface. (Perhaps no such electrode exists in a corroding system where spontaneous side reactions occur. Also, it would be desirable if the reference electrode were protected from exposure to current flow, even if its net current is zero.)

2. The potential of the electrode (relative to the solution) minus the value at equilibrium or open-circuit. Conceptually this is what one is trying to achieve, as an idealization.

3. The electrochemical potential of electrons in the electrode compared to electrochemical potentials of other participants in the electrode reaction, according to equation 8.2. This is particularly helpful with modeling because it allows the surface overpotential to be defined in the same manner as other modeling quantities.

All three definitions are equivalent to the extent that they can be applied. In the presence of side reactions or corrosion reactions, the use of a reference electrode and the concept of an open-circuit potential are compromised.

By the above construction, the reaction rate goes to zero at $\eta_{s} = 0$, for any composition or reaction surface. For analyzing the behavior of electrochemical systems, we seek the macroscopic relationship between the current density and the surface overpotential and the composition adjacent to the electrode surface:

$$
i_{n} = f(\eta_{s},c_{i}). \tag{8.5}
$$

Microscopic models may be useful in correlating these results, although they are not essential. Transient electrode processes can also involve the double-layer capacity and possibly hysteresis related to changes in the surface of the electrode.

For sources treating electrode kinetics in general, one should consult Vetter,[1] Delahay,[2] and Bockris and Reddy.[3] Vetter has a wealth of experimental information on specific electrode reactions, and Tanaka and Tamamushi[4] give tables of parameters for a number of reactions.

## 8.2 DEPENDENCE OF CURRENT DENSITY ON SURFACE OVERPOTENTIAL

We have already indicated in Section 1.3, the simplest type of dependence of the current density on the surface overpotential and composition adjacent to the electrode surface, that given by the Butler-Volmer equation 1.9:

$$
i_{n} = i_{0}[\exp ( \frac{\alpha_{a}F\eta_{s}}{RT} ) - \exp ( \frac{-\alpha_{c}F\eta_{s}}{RT} )], \tag{8.6}
$$

and we have indicated that this can be regarded as a result of cathodic and anodic reactions proceeding independently, each with an exponential dependence on the surface overpotential $\eta_{s}$. The exchange current density $i_{0}$ then depends on the composition of the solution adjacent to the electrode, as well as the temperature and nature of the electrode surface.

We have also indicated in Section 1.3 the Tafel approximations, equations 1.10 and 1.11 valid for large surface overpotentials. At low surface overpotentials, equation 8.6 can be approximated by a linear expression:

$$
i_{n} = i_{0} \frac{(\alpha_{a} + \alpha_{c})F}{RT} \eta_{s}. \tag{8.7}
$$

Another method of plotting equation 8.6 is worth noting. Equation 8.6 can be written

$$
i_{n} = i_{0}{\exp [ \frac{(\alpha_{a} + \alpha_{c})F}{RT} \eta_{s}] - 1}\exp (- \frac{\alpha_{c}F}{RT} \eta_{s}) \tag{8.8}
$$

or

$$
\ln \frac{i_{n}}{\exp \frac{\alpha a+\alpha c}{RT} F\eta_{s} - 1} = \ln i_{0} - \frac{\alpha_{c}F}{RT} \eta_{s}. \tag{8.9}
$$

If the sum $\alpha_{a} + \alpha_{c}$ is known, experimental values of $i_{n}$ as a function of $\eta_{s}$ (at a given composition adjacent to the electrode) yield a straight line when the left side of equation 8.9 is plotted versus $\eta_{s}$. Then, the slope gives the value of $\alpha_{c}$, and the intercept gives the value of $i_{0}$. As indicated in the next section, there is some reason to expect the sum $\alpha_{a} + \alpha_{c}$ to have an integral value.

It should be emphasized again that, for a given composition adjacent to the electrode surface, there are three kinetic parameters in equation 8.6; these are $i_{0}, \alpha_{a}$, and $\alpha_{c}$. Experimental data are needed to determine these constants, in those cases where the experimental data can be adequately represented by equation 8.6.

The exchange current density $i_{0}$ depends on the composition of the solution adjacent to the electrode surface. Frequently, this dependence can be represented in terms of the concentrations of reactant and product species raised to some power:

$$
i_{0} = ( \frac{c_{1}}{c_{1}^{\infty}} )^{\gamma}( \frac{c_{2}}{c_{2}^{\infty}} )^{\delta}i_{0}(c_{i}^{\infty}), \tag{8.10}
$$

where species 1 and 2 are reactant and product species and $i_{0}(c_{i}^{\infty})$ is the exchange current density for some conveniently selected values of $c_{i}^{\infty}$. The concentrations adjacent to the electrode are denoted by $c_{i}$.

Many simple electrode reactions follow equation 8.6, possibly with some allowance for the effect of double-layer structure (see Section 8.4). However, many reactions of technical importance show considerably different behavior. Outstanding among these are anodic dissolution processes showing passivation. A typical curve for such a process is shown in Figure 8.1. Here, the reaction rate first increases for increasing overpotential as indicated by equation 8.6. However, for sufficiently large overpotentials, a protective anodic oxide film, which may be very thin, forms on the electrode; and the current density drops to a very low value. Eventually, it may increase again either for the anodic dissolution process or, for an electronically conducting film, for anodic evolution of oxygen on the film. This is called the transpassive region of the curve. Such passivation phenomena can be reproducible, with very little time required for the formation or removal of the oxide film. Many ferrous alloys show this passivation phenomenon, with the passive current density and the maximum active current density depending on the composition of the alloy as well as the composition of the solution. Such behavior is important in the analysis of corroding systems.

![Figure 8.1: Current-potential relation for an electrode exhibiting passivation.](images/Figure_8_1.png)

The oxygen reaction generally is sluggish and not reproducible. On noble metals, oxide films can form, and a considerable hysteresis can be present, so that the reaction rate depends strongly on the previous history of the electrode, as well as on the present values of the overpotentials and the concentrations adjacent to the electrode.

## 8.3 MODELS FOR ELECTRODE KINETICS

We should like to distinguish between surface reactions that are simple reactions and those that are elementary steps. A simple reaction is the simplest that can be observed by analytical methods; that is, the reactants and products can be determined by macroscopic analysis, but intermediates in the reaction cannot be detected or are quite unstable. A simple reaction may be composed of one or many elementary steps. An elementary step is the elementary, mechanistic process by which a reaction occurs. A stable reactant may thus produce, via one elementary step, an unstable intermediate that immediately enters into reaction in another elementary step.

For example, the copper dissolution and deposition reaction in equation 8.3 can be regarded as being composed of two elementary steps, each of which involves the transfer of an electron:

$$
Cu \rightleftharpoons Cu^{+} + e^{-} (fast), \tag{8.11}
$$

$$
Cu^{+} \rightleftharpoons Cu^{2+} + e^{-} (slow). \tag{8.12}
$$

According to Mattsson and Bockris,[5] the second step is inherently much slower than the first step. Only in exceptional cases does an elementary step involve the transfer of more than one electron.

The rates of the elementary steps comprising a simple reaction should always be proportional to one another. For example, reaction 8.11 should occur once every time reaction 8.12 occurs. A reaction is much simpler to analyze if it can be treated as a simple reaction because then the rates of the elementary steps are simply related to each other. Whether a reaction should be regarded as a simple reaction or two or more simple reactions depends on just how unstable the active intermediate is, on the limits of detection of our analytical methods, and on the accuracy with which we wish to describe the system.

For the copper reaction, the intermediate cuprous ions are not completely unstable, and they can diffuse away from the electrode where they decompose by the disproportionation reaction

$$
2Cu^{+} \rightleftharpoons Cu^{2+} + Cu. \tag{8.13}
$$

Furthermore, it makes a difference whether reaction 8.3 proceeds in the anodic or the cathodic direction. In the cathodic direction, the slow reaction 8.12 occurs first and is relatively slow. The cuprous ions thus produced react in reaction 8.11. Thus, the rate of reaction 8.11 is limited by the rate of supply of cuprous ions from reaction 8.12 and is the same as the rate of reaction 8.12. In the anodic direction, the cuprous ions are produced by the relatively fast reaction 8.11. These can either diffuse away from the electrode or react in reaction 8.12. Now the rate of reaction 8.12 is determined in large part by its own kinetic characteristics and may not occur as fast as reaction 8.11, the difference corresponding to the cuprous ions which diffuse away from the electrode.

The rigorous treatment of the anodic process requires the treatment of reactions 8.11 and 8.12 as simultaneous reactions (see Section 8.7) rather than as elementary steps of a simple reaction, and the analysis is complicated by the need to account for the diffusion and convection of cuprous ions, requiring the consideration of transport processes described in Part C. On the other hand, if the cuprous ions were a species adsorbed on the electrode, they could not diffuse away. The coverage of cuprous ions would increase so that reactions 8.11 and 8.12 again occur at the same rate, and reaction 8.3 can be regarded as a simple equation. An example of detailed mechanistic analysis of the hydrogen evolution reaction is covered in a later section.

In our further treatment of the copper reaction, we assume that the cuprous ions do not diffuse away from the electrode, that their concentration reaches a value such that reactions 8.11 and 8.12 occur at the same rate, and that reaction 8.3 can be regarded as a simple reaction.

The distribution of potential in the double layer (see Chapter 7) gives rise to a potential difference between the electrode and the solution, which we shall denote by

$$
V = \Phi_{met} - \Phi_{soln}, \tag{8.14}
$$

where $\Phi_{met}$ is the electrostatic potential of the electrode and $\Phi_{soln}$ is the electrostatic potential of the solution just outside the double layer. This is usually not a well-defined potential; we can take $V$ to be the potential relative to a given electrode (see Section 5.7).

Figure 7.7 illustrates the region near the interface and the greatly different length scales that can be associated with the diffuse layer, the diffusion layer, the bulk, and the reaction sites related to the metal surface and the inner and outer Helmholtz planes. For a reaction transferring an electron from the electrode to a $Fe(CN)_{6}^{3-}$ ion to form a $Fe(CN)_{6}^{4-}$ ion, depicted in Figure 8.2, the action occurs in the inner part of the interface, where the $Fe(CN)_{6}^{3-}$ ion in the outer Helmholtz plane is stripped of its waters of hydration to become adsorbed in the inner Helmholtz plane. With the ion and water molecules remaining relatively stationary, the electron transfer occurs with this configuration. The $Fe(CN)_{6}^{4-}$ ion can then desorb to the outer Helmholtz plane and become hydrated again. Other mass transfer of ions occurs through the diffuse layer and the diffusion layer. Figure 8.2 also illustrates what is meant by just outside the double layer, a concept that distinguishes between the diffuse layer (which has a nonzero distributed charge density) and the diffusion layer (which is largely electrically neutral).

![Figure 8.2: A 3-valent ion (ferricyanide) from the outer Helmholtz plane can be adsorbed at the inner Helmholtz plane, where it can react with an electron from the metal electrode. The resulting 4-valent ion (ferrocyanide) is then desorbed.](images/Figure_8_2.png)

A Simple Stoichiometry Let us write a redox reaction as

$$
O + ne^{-} \rightleftharpoons R, \tag{8.15}
$$

where O is the oxidized species and $R$ is the reduced species. If only one reaction is occurring at the electrode, then the current is proportional to the net rate of reaction. The reactions in the cathodic and anodic directions occur simultaneously, each with its own dependence on the surface overpotential and reactant concentrations.

The net rate of reaction $r$ is equal to the difference between the rate of the forward reaction and the rate of the backward reaction, and can be written as

$$
r = \frac{i_{n}}{nF} = k_{a}c_{R}\exp [ \frac{(1 - \beta)nF}{RT} V] - k_{c}c_{O}\exp ( \frac{-\beta nF}{RT} V), \tag{8.16}
$$

where $k_{a}$ and $k_{c}$ are rate constants for the anodic and cathodic reactions, respectively, and $c_{R}$ and $c_{O}$ are the concentrations of the anodic and cathodic reactants, respectively. This implies that the cathodic and anodic reactions are first order in the reactants.

Equation 8.16 for this electrochemical reaction is similar to what one sees in ordinary chemical kinetics, with the additional factor of the dependence of the rates on the potential. The rate constants $k_{a}$ and $k_{c}$ would be expected to show an Arrhenius dependence on temperature, and they also depend on the nature of the electrode surface. The k’s and the exponential factors together represent Arrhenius rate constants with potential-dependent activation energies.

The symmetry factor $\beta$ represents the fraction of the applied potential $V$ that promotes the cathodic reaction. Similarly, $1 - \beta$ is the fraction of the applied potential that promotes the anodic reaction. Frequently, it is assumed that $\beta$ should have the $value^{1}/_{2}$, although the theoretical justification for this is not completely rigorous.

The meaning of the symmetry factor $\beta$ is usually illustrated by means of a potential-energy diagram. Figure 8.3 shows two upward opening parabolas describing adiabatic electron transfer at an active intermediate. The reaction coordinate can be thought of as the position of the electron during the transfer process. In Figure 8.4, the potential-energy curve for an applied potential $V_{1}$ is shown by a solid line, the activation energies $E_{a}$ and $E_{c}$ in the anodic and cathodic directions, respectively, being indicated on the figure. A change of the applied potential from $V_{1}$ to $V_{2}$ results in a change of the energy of the reduced state relative to the oxidized state by an amount $nF(V_{2} - V_{1})$, and this tends to drive the reaction anodically if $V_{2}$ is greater than $V_{1}$.

![Figure 8.3: Active-intermediate diagram, showing the potential energy of an electrode-ion system as a function of distance of the electron from the ion.](images/Figure_8_3.png)

![Figure 8.4: Potential-energy diagram for an elementary charge-transfer step. The solid curve is for V = V1. The dashed curve is for V = V2, where V2 is greater than V1.](images/Figure_8_4.png)

If the applied potential is changed from $V_{1}$ to $V_{2}$, the potential-energy diagram is envisioned to change to the dashed curve. (The zero of potential is not material here; consequently, the reduced state has been sketched at the same energy level. The zero of potential is absorbed into the rate constants $k_{a}$ and $k_{c}$ in equation 8.16.) Then, according to Figure 8.4, the activation energy in the cathodic direction increases by $\beta nF(V_{2} - V_{1})$, and the activation energy in the anodic direction decreases by $(1 - \beta)nF(V_{2} - V_{1})$:

$$
E_{c2} = E_{c1} + \beta nF(V_{2} - V_{1}), \tag{8.17}
$$

$$
E_{a2} = E_{a1} - (1 - \beta)nF(V_{2} - V_{1}). \tag{8.18}
$$

This corresponds to the exponential terms in equation 8.16 and illustrates how $\beta$ is the fraction of the applied potential that favors the cathodic reaction.

At some value $U$ of the potential difference $V$ between the metal and the solution, the rate of the forward reaction equals the rate of the backward reaction, and the net rate of reaction is zero. Then equation 8.16 becomes

$$
k_{a}c_{R}\exp { \frac{(1 - \beta)nFU}{RT} } = k_{c}c_{O}\exp { \frac{-\beta nFU}{RT} }. \tag{8.19}
$$

Further rearrangement yields

$$
U = \frac{RT}{nF} \ln \frac{k_{c}c_{O}}{k_{a}c_{R}} , \tag{8.20}
$$

a form of the Nernst equation. As discussed in Section 8.1, the potential at which the net rate of reaction is zero is known as the equilibrium potential, and the surface overpotential $\eta_{s}$ is defined as the difference between the actual potential and the equilibrium potential:

$$
\eta_{s} = V - U. \tag{8.21}
$$

Substituting these two equations into equation 8.16 yields

$$
\begin{aligned}
\frac{i_{n}}{nF} &=k_{a}c_{R}\exp [ \frac{(1 - \beta)nF}{RT} \eta_{s} + (1 - \beta)\ln \frac{k_{c}c_{O}}{k_{a}c_{R}} ] \\
&\quad - k_{c}c_{O}\exp ( \frac{-\beta nF}{RT} \eta_{s} - \beta \ln \frac{k_{c}c_{O}}{k_{a}c_{R}} ).
\end{aligned} \tag{8.22}
$$

With this definition of $\eta_{s}$ and the exchange current density $i_{0}$ defined by

$$
i_{0} = nFk_{a}^{\beta}k_{c}^{1-\beta}c_{R}^{\beta}c_{O}^{1-\beta}, \tag{8.23}
$$

equation 8.22 can be written

$$
i_{n} = i_{0}{\exp [ \frac{(1 - \beta)nF}{RT} \eta_{s}] - \exp (- \frac{\beta nF}{RT} \eta_{s})}. \tag{8.24}
$$

This equation is known as the Butler-Volmer equation, often seen in the form given in equation 8.6. From equation 8.23, one sees that $i_{0}$ depends on the composition of the solution adjacent to the electrode, as well as the temperature and the nature of the electrode surface. Comparison with equation 8.6 shows that for this redox reaction we have $\alpha_{a} = (1 - \beta)n$ and $\alpha_{c} = \beta n$.

The next section repeats this development for a general stoichiometry. After that, the discussion of the hydrogen evolution reaction shows how $\alpha_{a}$ and $\alpha_{c}$ might be related to the $\beta’s$ of the component elementary steps of a simple reaction.

A General Stoichiometry Consider an elementary step that can be represented by the general equation

$$
\sum_{i}s_{i}M_{i} \rightleftharpoons ne^{-}. \tag{8.25}
$$

The number of electrons transferred $n$ is zero if the elementary step does not involve charge transfer; it is one if charge transfer is involved, multiple electron transfers being unlikely in an elementary step. The rate of the elementary step can then usually be expressed by the equation

$$
r = \frac{i_{n}}{nF} = k_{a}\exp [ \frac{(1 - \beta)nF}{RT} V]\prod_{i}c_{i}^{p_{i}} - k_{c}\exp (- \frac{\beta nF}{RT} V)\prod_{i}c_{i}^{q_{i}}. \tag{8.26}
$$

If more than one elementary step is involved in the simple reaction, an additional subscript should be added to $r, i_{n}, n, \beta, k_{a}, k_{c}, p_{i}, q_{i}$, and $s_{i}$ to distinguish the elementary steps from each other and from the overall reaction.

Just as in equation 8.16, $k_{a}$ and $k_{c}$ are rate constants for the anodic and cathodic directions, respectively. Only the reaction stoichiometry has been generalized. The reaction orders for species $i$ in the anodic and cathodic directions are $p_{i}$ and $q_{i}$, respectively.

For a simple reaction involving one elementary step, equation 8.26 yields for the equilibrium potential $U$

$$
\frac{nFU}{RT} = \ln \frac{k_{c}}{k_{a}} + \sum_{i}(q_{i} - p_{i})\ln c_{i}. \tag{8.27}
$$

Comparison with the Nernst equation for this reaction suggests that $q_{i}, p_{i}$, and $s_{i}$ should be related by

$$
q_{i} - p_{i} = -s_{i}. \tag{8.28}
$$

In fact, for an elementary step, we presume that the reaction orders are given by the elementary reaction 8.25 itself. If $s_{i} = 0$, the species is neither a reactant nor a product, and we set $p_{i}$ and $q_{i}$ equal to zero. If $s_{i} > 0$, the species is an anodic reactant, and we set $p_{i} = s_{i}$ and $q_{i} = 0$. If $s_{i} < 0$, the species is a cathodic reactant, and we set $q_{i} = - s_{i}$ and $p_{i} = 0$.

With definition 8.21 of the surface overpotential, equation 8.26 can be written as equation 8.24, where now the exchange current density $i_{0}$ is given by

$$
\frac{i_{0}}{nF} = k_{a}\exp [ \frac{(1 - \beta)nF}{RT} U\prod_{i}c_{i}^{p_{i}}] = k_{c}\exp (- \frac{\beta nF}{RT} U)\prod_{i}c_{i}^{q_{i}}. \tag{8.29}
$$

Elimination of $U$ by means of equation 8.27 gives

$$
i_{0} = nFk_{c}^{1-\beta}k_{a}^{\beta} \prod_{i}c_{i}^{(q_{i}+\beta s_{i})}. \tag{8.30}
$$

This gives an explicit dependence of the exchange current density $i_{0}$ on the reactant and product concentrations adjacent to the electrode. We see that $\gamma$ and $\delta$ in equation 8.10 correspond to $q_{i} + \beta s_{i}$. Because $\beta$ is a fraction, the power on $c_{i}$ in equation 8.30 is generally a fraction even though $p_{i}, q_{i}$, and $s_{i}$ are all integers. This power is positive if the rules following equation 8.28 apply. Thus, the exchange current density increases if either the reactant or product concentration is increased.

An increase in the concentration of an anodic reactant for which $p_{i} = 1$ leads to a proportionate increase in the anodic term in equation 8.26 at constant $V$. However, $i_{0}$ is related to this term, not at constant $V$, but at the equilibrium potential. An increase in the concentration of the anodic reactant shifts the equilibrium potential such that the two terms in equation 8.26 remain equal. Thus, both terms in equation 8.26 increase, and the exchange current density $i_{0}$ increases, proportional to a fractional power of the anodic concentration. Study of Figure 8.5 may be helpful in understanding how this works.

Simple Reactions with Elementary Steps For more complex electrode reactions, one needs to write down the reaction mechanism in terms of elementary steps and analyze the kinetics of each step, as has been done here for a single elementary step. For the elementary steps 8.11 and 8.12 of the copper reaction, we write equation 8.26 as

![Figure 8.5: Anodic and cathodic contributions to the current density (from equation 8.35 with \beta3 = 0.5) plotted against the potential relative to a copper electrode in 1 M CuSO4 (see Section 5.7).](images/Figure_8_5.png)

$$
\frac{i_{2}}{F} = k_{a2}\exp [ \frac{(1 - \beta_{2})F}{RT} V] - k_{c2}c_{Cu^{+}} \exp (- \frac{\beta_{2}F}{RT} V) \tag{8.31}
$$

and

$$
\frac{i_{3}}{F} = k_{a3}c_{Cu^{+}} \exp [ \frac{(1 - \beta_{3})F}{RT} V] - k_{c3}c_{Cu^{2+}} \exp (- \frac{\beta_{3}F}{RT} V). \tag{8.32}
$$

Subscripts 2 and 3 have been added corresponding to reactions 8.11 and 8.12. The concentration of the anodic reactant in reaction 8.11, copper, has not been included in equation 8.31 since it is constant. As stated earlier, we assume that reactions 8.11 and 8.12 occur at the same rate. Hence

$$
i_{n} = i_{2} + i_{3} = 2i_{2} = 2i_{3}. \tag{8.33}
$$

Next, we introduce the surface overpotential for the overall reaction (see equation 8.4), not those for reactions 8.11 and 8.12 individually. We also assume that reaction 8.11 is fast and essentially in equilibrium. (For the more general case, see Problem 8.1.) For large values of $k_{a2}$ and $k_{c2}$, equation 8.31 yields the potential-dependent equilibrium concentration of cuprous ions:

$$
c_{Cu^{+}} = \frac{k_{a2}}{k_{c2}} \exp ( \frac{FV}{RT} ). \tag{8.34}
$$

Substitution into equation 8.32 gives

$$
\frac{i_{3}}{F} = \frac{i}{2F} = \frac{k_{a3}k_{a2}}{k_{c2}} \exp ( \frac{(2 - \beta_{3})F}{RT} V) - k_{c3}c_{Cu^{2+}} \exp (- \frac{\beta_{3}F}{RT} V). \tag{8.35}
$$

From equation 8.35, the equilibrium potential is

$$
U = \frac{RT}{2F} \ln ( \frac{k_{c3}k_{c2}}{k_{a3}k_{a2}} c_{Cu^{2+}}), \tag{8.36}
$$

and the exchange-current density is

$$
i_{0} = 2Fk_{c3}( \frac{k_{a3}k_{a2}}{k_{c3}k_{c2}} )^{\beta_{3}/2}c_{Cu^{2+}}^{(2-\beta_{3})/2}. \tag{8.37}
$$

With the surface overpotential given by equation 8.21, equation 8.35 can now be written in the form of the Butler-Volmer equation 8.6, where

$$
\alpha_{a} = 2 - \beta_{3} \tag{8.38}
$$

and

$$
\alpha_{c} = \beta_{3}. \tag{8.39}
$$

The concentration dependence of the exchange-current density from equation 8.37 can now be expressed as

$$
i_{0} = ( \frac{c_{Cu^{2+}}}{c_{Cu^{2+}}^{\infty}} )^{\gamma}i_{0}(c_{Cu^{2+}}^{\infty}), \tag{8.40}
$$

where

$$
\gamma = \frac{2 - \beta_{3}}{2} . \tag{8.41}
$$

Mattsson and Bockris[5] studied the copper deposition reaction in $1\,\text{N}$ sulfuric acid with various concentrations of copper sulfate. The exchange-current density $i_{0}$ can depend on the concentration of sulfuric acid and the nature of the electrode surface as well as the cupric ion concentration. Mattsson and Bockris studied surfaces prepared by quenching molten copper in purified helium and surfaces prepared by electrodeposition of copper.

Mattsson and Bockris[5] conclude that reaction 8.11 is inherently fast compared to reaction 8.12. Within the limits of reproducibility, $\alpha_{a}$ was 1.6 and $\alpha_{c}$ was 0.5, indicating that the symmetry factor $\beta_{3}$ for reaction 8.12 is equal to 0.5. A value of $\gamma$ (in equation 8.40) of 0.6 was obtained for the deposited electrodes and a value of 0.3 for the helium-prepared electrode. On the other hand, equation 8.41 gives $\gamma = 0.75$ if $\beta_{3} = 0.5$. Our examination of their data suggests a value of 0.42 for $\gamma$ for the deposited electrodes. For later calculations, we shall use this value for $\gamma$ and take $i_{0}$ equal to $1\,\text{mA/cm}^{2}$ for a cupric ion concentration of $0.1\,\text{mol}$/l.

The results of Mattsson and Bockris[5] deviate from equation 8.6 at low overpotentials. They attribute this to slow diffusion of adsorbed ions and atoms to and from lattice sites, indicating that this is not a simple charge-transfer process. This, along with standard deviations of 10% or 20% in the exchange-current density values, indicates that electrode kinetics is, in general, neither predictable nor reproducible on solid electrodes.

The anodic and cathodic contributions to the current density according to equation 8.35 are plotted in Figure 8.5 to illustrate the fact that the anodic contribution is independent of cupric ion concentration when plotted against the potential relative to a given reference electrode (see the remarks at the end of Section 5.7). With some approximations, this situation and the appearance of the conventional reaction orders is restored when the total overpotential is used instead of the surface overpotential; see Problem 20.4.

The models discussed in this section provide a basis for the electrode kinetic equation 8.6. However, these models do not have the rigor of a thermodynamic derivation. The expressions in equation 8.26 are not rigorously valid, and in equations 8.27 and 8.20, it was seen that comparison was made to the approximate Nernst equation rather than to the exact thermodynamic expression of the equilibrium potential. Furthermore, the potential $V$ depends on the choice of the given reference electrode. A different reference electrode would involve, implicitly, different combinations of ionic activity coefficients.

Equation 8.6 involves an unambiguous potential, the surface overpotential, and is thus superior to equations 8.26, from which equation 8.6 can be “derived.” In equation 8.6, one can only say that the exchange-current density depends on the composition of the solution. Although not completely rigorous, the models do provide an explicit idea of the composition dependence of the exchange-current density.

The surface overpotential alone is discussed in this chapter. In Chapter 20, the concentration overpotential and the total overpotential are developed. Complex models of elementary steps and reaction sequences are developed further in Section 23.4 in the context of reaction at a semiconductor electrode. As a prelude, the student might explore surface coverages in Problem 8.6 and in the following sections. Models of electrode kinetics are also developed with the goal of making quantitative estimates of rate constants.[6]

Hydrogen Electrode Reaction Various mechanisms can be constructed from three reactions: the Volmer reaction

$$
H_{ad} \rightleftharpoons H^{+} + e^{-}, \tag{8.42}
$$

the Heyrovský reaction

$$
H_{2} \rightleftharpoons H^{+} + e^{-} + H_{ad}, \tag{8.43}
$$

and the Tafel reaction

$$
2H_{ad} \rightleftharpoons H_{2}, \tag{8.44}
$$

depending upon which reaction, if any, is rate determining, which reaction, if any, is equilibrated, and which reaction, if any, proceeds at a negligible rate. We shall number these reactions 1, 2, and 3 for consistency, and occasionally $V, H$, and $T$ will stand for Volmer, Heyrovský, and Tafel. It is believed that the oxidation of hydrogen on a platinum catalyst occurs by the Tafel and Volmer steps, with the Tafel reaction being the rate-limiting step. In this section, we use these three steps in hypothetical combinations to provide examples of the methodology for developing an overall rate expression for a reaction involving multiple elementary steps.

The general procedure is to write down rate expressions for the above steps in the reaction mechanism and then to eliminate the surface concentration $\Gamma_{ad}$ of the intermediate $H_{ad}$ and relate the reaction rates of the steps to the rate of the overall reaction. For an overall rate expression in terms of the surface overpotential, set the rate to zero and identify the open-circuit potential $U$. This should reduce to a Nernst expression in which only ratios of rate constants occur, in the form of equilibrium constants. Because there can be only one Nernst equation for the overall reaction, independent of the catalytic nature of the electrode surface (Pt or Hg or some other material), this implies relationships among the equilibrium constants for the three individual steps.

Example of the Volmer-Tafel (VT) Mechanism Here we develop an overall rate expression for the hydrogen electrode reaction proceeding according to the following mechanism. The Tafel reaction 8.44 is relatively rapid and can be treated as equilibrated, while the Volmer reaction 8.42 determines the overall rate. In particular, we show the exponential dependence on the surface overpotential $\eta_{s}$ and discuss how the exchange current density is defined.

Solution The rate expression for the Tafel reaction would be

$$
r_{3} = k_{f}\Gamma_{ad}^{2} - k_{b}p_{H_{2}}(\Gamma_{\max } - \Gamma_{ad})^{2}, \tag{8.45}
$$

where $\Gamma_{max} - \Gamma_{ad}$ is the surface concentration of unoccupied catalytic sites, which constitute a participant in the electrode reaction. Since this reaction can be treated as equilibrated, we have

$$
\frac{\Gamma_{ad}}{\Gamma_{\max } - \Gamma_{ad}} = ( \frac{k_{b}}{k_{f}} p_{H_{2}})^{1/2} = \sqrt{P}, \tag{8.46}
$$

or

$$
\Gamma_{ad} = \frac{\Gamma_{\max }\sqrt{P}}{1 + \sqrt{P}} and \Gamma_{\max } - \Gamma_{ad} = \frac{\Gamma_{\max }}{1 + \sqrt{P}} , \tag{8.47}
$$

where P, a dimensionless partial pressure of $H_{2}$, has been defined by equation 8.46.

The rate expression for the Volmer reaction would be

$$
r_{1} = k_{a1}\Gamma_{ad}\exp [ \frac{(1 - \beta_{1})FV}{RT} ] - k_{c1}(\Gamma_{\max } - \Gamma_{ad})c_{H^{+}} \exp [ \frac{-\beta_{1}FV}{RT} ]. \tag{8.48}
$$

Substitution of equation 8.47 and recognition of the relationship of $i$ to $r_{1}$ give

$$
\frac{i_{n}}{F} = r_{1} = \frac{\Gamma_{\max }}{1 + \sqrt{P}} [k_{a1}\sqrt{P}e^{(1-\beta_{1})FV/RT} - k_{c1}c_{H^{+}}e^{-\beta_{1}FV/RT}]. \tag{8.49}
$$

At open circuit, the Nernst equation results

$$
U = \frac{RT}{F} \ln [ \frac{k_{c1}c_{H^{+}}}{k_{a1}\sqrt{P}} ], \tag{8.50}
$$

showing the correct dependence on hydrogen partial pressure and on hydrogen ion concentration. This expression is independent of reaction mechanism, and therefore certain combinations of equilibrium constants are related to each other and to the standard cell potential. Thus, $U^{\theta}$ follows the approximate relationships:

$$
\frac{FU^{\theta}}{RT} \sim \ln [ \frac{k_{c1}}{k_{a1}} ( \frac{k_{f}}{k_{b}} )^{1/2}] = \ln [ \frac{k_{c2}}{k_{a2}} ( \frac{k_{b}}{k_{f}} )^{1/2}]. \tag{8.51}
$$

There are three elementary steps in the mechanism, but only two thermodynamically independent reactions and only one overall reaction (which does not mention the adsorbed hydrogen species). Introduction of the surface overpotential $\eta_{s} = V - U$ into equation 8.49 yields

$$
i_{n} = i_{0V}[e^{(1-\beta_{1})F\eta_{s}/RT} - e^{-\beta_{1}F\eta_{s}/RT}], \tag{8.52}
$$

where

$$
i_{0V} = \frac{F\Gamma_{\max }(k_{a1}\sqrt{P})^{\beta_{1}}(k_{c1}c_{H^{+}})^{1-\beta_{1}}}{1 + \sqrt{P}} . \tag{8.53}
$$

Equation 8.52 is of the Butler-Volmer form. Different catalytic metals have different values of the equilibrium constant for hydrogen adsorption as well as different rate constants for the components of the mechanism. Again, the overall thermodynamics is independent of the catalysis. Figure 8.6 shows the current-potential relationship for the hydrogen-evolution reaction on various electrode materials. It is noteworthy that the Tafel slopes are so similar and that the magnitude of the exchange current density varies by so many orders of magnitude.

Equation 8.52 would be nearly identical to the equation for the HT mechanism (see Problem 8.10), if the $\beta$ values were the same for the two charge-transfer reactions. However, the exchange-current density would have a different dependence on the hydrogen partial pressure in the two cases, but the dependence on the hydrogen ion concentration would then be the same.

The above reaction analysis should be contrasted to what we would get if we had analyzed the overall reaction

$$
H_{2} \rightleftharpoons 2H^{+} + 2e^{-}, \tag{8.54}
$$

as though it were an elementary step. Then we would write

$$
\frac{i_{n}}{2F} = r = k_{a}p_{H_{2}} \exp ( \frac{\alpha_{a}FV}{RT} ) - k_{c}c_{H^{+}}^{2} \exp ( \frac{-\alpha_{c}FV}{RT} ). \tag{8.55}
$$

This relation has different reaction orders at constant $V$ from what we derived in the analysis of the reaction mechanism. Furthermore, the sum of $\alpha_{a}$ and $\alpha_{c}$ is 2 here but only 1 for equation $8.52.^{*}$

Second Example-The HV Mechanism Now we develop an overall rate expression for the hydrogen reaction proceeding according to a mechanism where the Volmer reaction 8.42 is equilibrated, while the Heyrovský reaction 8.43 is rate determining. In this case, a true Butler-Volmer equation does not result.

Solution Again, we use 1 for the Volmer reaction and 2 for the Heyrovský reaction (the number 3 being reserved for the Tafel reaction). The rates of the relevant two reactions are given by equation 8.48 and

$$
r_{2} = k_{a2}p_{H_{2}}(\Gamma_{\max } - \Gamma_{ad})\exp ( \frac{(1 - \beta_{2})FV}{RT} ) - k_{c2}\Gamma_{ad}c_{H^{+}} \exp [ \frac{-\beta_{2}FV}{RT} ] \tag{8.56}
$$

Each of these reactions occurs once when the overall reaction of hydrogen oxidation occurs once; hence, $i_{n}/2F = r_{1} = r_{2}$. Take the first reaction to be virtually equilibrated:

$$
\frac{\Gamma_{ad}}{\Gamma_{\max } - \Gamma_{ad}} = \frac{k_{c1}}{k_{a1}} c_{H^{+}} \exp (- \frac{FV}{RT} ) = D, \tag{8.57}
$$

which also defines $D$, a potential-dependent equilibrium constant. We can also solve for both $\Gamma_{ad}$ and $\Gamma_{max} - \Gamma_{ad}$, which occur in the other kinetic equation 8.56:

$$
\Gamma_{ad} = \frac{\Gamma_{\max }D}{1 + D} and \Gamma_{\max } - \Gamma_{ad} = \frac{\Gamma_{\max }}{1 + D} . \tag{8.58}
$$

![Figure 8.6: Tafelplotofsurfaceoverpotentialforthehydrogen-evolutionreactiononvariouselectrodematerials. Source: From Vetter 1961.[1] Data from different sources can differ substantially.](images/Figure_8_6.png)

Thus, equation 8.56 becomes

$$
\frac{i_{n}}{2F} = \frac{\Gamma_{\max }}{1 + D} {k_{a2}p_{H_{2}} \exp [ \frac{(1 - \beta_{2})FV}{RT} ] - k_{c2}Dc_{H^{+}} \exp [ \frac{-\beta_{2}FV}{RT} ]}. \tag{8.59}
$$

At open circuit,

$$
k_{a2}p_{H_{2}} \exp ( \frac{2FU}{RT} ) = k_{c2}c_{H^{+}}^{2} \frac{k_{c1}}{k_{a1}} \tag{8.60}
$$

or

$$
U = \frac{RT}{2F} \ln ( \frac{k_{c2}k_{c1}c_{H^{+}}^{2}}{k_{a2}k_{a1}p_{H_{2}}} ), \tag{8.61}
$$

which has the correct concentration and partial-pressure dependence for the Nernst equation. With the surface overpotential $\eta_{s}$, defined by equation 8.21, the rate expression becomes

$$
i_{n} = i_{HV} \frac{\exp [ \frac{(1-\beta2)F\eta s}{RT} ] - \exp ( \frac{-(1+\beta2)F\eta s}{RT} )}{1 + \sqrt{P}e^{-F\eta_{s}/RT}} , \tag{8.62}
$$

where

$$
i_{HV} = 2F\Gamma_{\max }(k_{a2}p_{H_{2}})^{(1+\beta_{2})/2}( \frac{k_{c2}k_{c1}}{k_{a1}} c_{H^{+}}^{2})^{(1-\beta_{2})/2}. \tag{8.63}
$$

The dimensionless partial pressure of $H_{2}$, P, is again given by equation 8.46 when equation 8.51 is used to relate the equilibrium constants. Equation 8.62 is not completely in the form of the Butler-Volmer equation since the denominator depends on $\eta_{s}$. The asymptotic forms are given below:

$$
i_{n} = i_{HV} \exp [ \frac{(1 - \beta_{2})F\eta_{s}}{RT} ] for\eta_{s} \gg \frac{RT}{F} , \tag{8.64}
$$

and

$$
i_{n} = - \frac{i_{HV}}{\sqrt{P}} \exp ( \frac{-\beta_{2}F\eta_{s}}{RT} ) for\eta_{s} \ll - \frac{RT}{F} . \tag{8.65}
$$

Figure 8.7 shows the complicated current-potential behavior. The true exchange-current density for this case can be taken to be the forward or backward rate in equation 8.62 when $\eta_{s} = 0$:

$$
i_{0H} = \frac{i_{HV}}{1 + \sqrt{P}} . \tag{8.66}
$$

An alternative would be to use $i_{HV}$ as a term called the exchange-current density, making this look a little bit more like Problem 8.1.

Three Steps Together The above two examples show how to simplify the reaction mechanism by considering one step to be rate determining and another to be equilibrated, with the third step being of negligible importance. This leads to a total of six mechanisms that can be created from the three steps.

The above examples also illustrate general principles on the analysis of a reaction mechanism by means of simplifying assumptions:

1. One (or more) of the elementary steps can be taken to be equilibrated (see Problem 8.1).

2. Reaction rate constants come in three sizes:

(a) Large (which implies that the reaction is equilibrated),

(b) Small (which implies that the reaction can be ignored),

(c) Intermediate (which implies that the rate expression must be accounted for and also suggests that this reaction is a candidate for the rate-determining step).

3. The apparent rate-determining step can change with applied potential because some rate constants are effectively potential dependent (see Figure 8.7).

4. The ratio of forward and backward rate constants is always an equilibrium constant and, therefore, is determined by thermodynamics alone. It is better to take this into account explicitly. (The Butler-Volmer equation does this; equilibrium is built into $U$ while $i_{0}$ is a kinetic quantity.)

5. A computer can be used to analyze complex reaction sequences. A large number of rate parameters may appear, but points 2a and 2b can eliminate some from real consideration.

When the simplifying assumptions are not considered appropriate, one can treat (particularly with the aid of computers) all of the reaction steps simultaneously, according to their specific rate constants. Without going into great detail, we discuss some general aspects. With three steps, we can focus on two ratios of rate constants. Ratios establishing the relative rates of reactions 1 and 3 and of reactions 2 and 1 are $k k$ This permits us to make a parameter map as in Figure 8.8, using $log(\lambda_{1})$ and $log(\lambda_{2})$ as the coordinate axes.

![Figure 8.7: Tafel plot of overpotentials for the hydrogen electrode when the Heyrovský reaction (H+ +e- +Had \rightarrowH2) is the rate-determining step and the Volmer reaction is rapid.](images/Figure_8_7.png)

![Figure 8.8: Map of the relative rates for the three elementary steps involved in the hydrogen electrode reaction. The three intersecting lines give the directions for increasing rate constants for the Volmer (V), Heyrovský (H), and Tafel (T) reactions. The other arrows indicate where the six limiting cases can be found, the first letter standing for the rate-determining step and the second letter showing the equilibrated step.](images/Figure_8_8.png)

In Figure 8.8, the three intersecting lines give the directions for increasing rate constants for the Volmer (V), Heyrovský (H), and Tafel (T) reactions. Any particular electrode, such as Pt or Hg, can be represented by a point on this diagram. When all three steps are important, the point would lie relatively close to the origin, where the three lines intersect. When a particular step is equilibrated, its rate constants are relatively large, and the point would be found out along the direction of the arrow for that step. Correspondingly, when the reaction is slow, the point would be located in the opposite direction along this line.

The six simplified mechanisms can be represented by the arrows located between the three intersecting lines representing the steps themselves. For example, the HV mechanism has the Volmer step equilibrated and therefore lies along the arrow direction for the $V$ line. The Tafel step is unimportant, and therefore the HV arrow lies adjacent to the negative arrow direction for the $T$ line. The Heyrovský reaction becomes the rate-determining step; the $H$ line is more or less perpendicular to the arrow for the HV mechanism.

In addition to the rate-constant ratios $\lambda_{1}$ and $\lambda_{2}$, the algebra in treating the reactions simultaneously is simplified with a dimensionless partial pressure of hydrogen and a dimensionless concentration of hydrogen ions:

$$
P = \frac{k_{b}}{k_{f}} p_{H_{2}}, C = \frac{k_{c1}}{k_{a1}} c_{H^{+}}. \tag{8.68}
$$

Dimensionless potential and overpotential can also be introduced, and the coverage can be made dimensionless with $\Gamma_{max}$. To proceed, one needs to write expressions for the rates of the three elementary steps (already done in equations 8.45, 8.48, and 8.56 and identify the net current density $i_{n}$ in terms of these three rates. A balance on the adsorbed species can be regarded as the governing equation for the surface coverage. These steps have already been carried out for two specific mechanisms, VT and HV. The resulting current-potential curves can be even more complicated than Figure 8.7, because of the greater complexity of considering the three steps simultaneously.

Of the six reaction mechanisms represented by the small arrows in Figure 8.8, two give pure Butler-Volmer equations, namely the VT mechanism (treated in an earlier section) and the HT mechanism. Two show a more complicated behavior because of the potential dependence of rate constants; these are the HV mechanism (treated in the preceding section) and the VH mechanism. The remaining two mechanisms, the TH and the TV mechanisms, show a limiting-current behavior, possibly because the Tafel step is nonelectrochemical. (Note that this is a kinetic limiting current, not a transport limiting current.)

## 8.4 EFFECT OF DOUBLE-LAYER STRUCTURE

The double-layer structure can have an effect on the overall behavior of the interface, first, by superimposing a capacitive effect on top of the electrode kinetics of the electrode reaction itself. This means that when the potential of the electrode is varied, the current that flows is partly due to charging the double-layer capacity and partly due to a faradaic reaction. The capacity of the double layer in the absence of a faradaic reaction is discussed in Chapter 7.

We might now express the current density $i$ for an electrode of constant area as

$$
i = f(\eta_{s},c_{i}) + C \frac{d\eta_{s}}{dt} , \tag{8.69}
$$

where C is the double-layer capacity, $\eta_{s}$ is the surface overpotential, $c_{i}$ is the concentration of species $i$ just outside the double layer, and $f$ is a function describing the kinetics of the electrode reaction (see equation 8.5).

The double layer can behave like a capacitor that is in parallel with the electrode reactions, so that the current passing from the electrode to the solution either can take part in charge-transfer reactions or can contribute to the charge in the double-layer capacitor. It is this capacitive effect that reduces electrode polarization when alternating current is used for conductivity measurements. The double-layer capacity can also depend on the concentrations $c_{i}$ and the electrode potential $V$ (see Figures 7.15 and 7.16).

Many experiments described in the literature have involved a growing mercury drop, in which the electrode area changes with time. In this case, the last term in equation 8.69 should be replaced by 1 $dq$ A , A $dt$ where $q$ is the surface charge density on the electrode side of the interface and A is the instantaneous electrode area. (Recall that $i$ is the current density flowing from the electrode into the solution.)

Equation 8.69 is written for constant concentrations $c_{i}$ adjacent to the electrode surface. In this case, the equilibrium potential $U$ is constant, and

$$
\frac{dV}{dt} = \frac{d\eta_{s}}{dt} . \tag{8.70}
$$

When the concentrations vary, the last term in equation 8.69 should, strictly, be replaced by $dq/dt$ because $q$ depends on $c_{i}$ as well as $V$. This complex transient situation has been explored by Appel.[7]

When more than one reaction occurs, the first term in equation 8.69 should be replaced by f(V, $c_{i}$), where $f$ now describes the faradaic current due to all the reactions at the electrode potential $V$ (see Section 8.7). The last term can also be replaced by C $dV/dt$.

The distinction between the contributions of the charging current and the faradaic current to the overall current density $i$ in equation 8.69 may be subtle since one can measure only the overall current density directly. Ordinarily, one would try to measure $f$ by making observations under steady conditions where the second term in equation 8.69 is zero. With the assumption that $f$ has the same dependence on $\eta_{s}$ and $c_{i}$ for unsteady conditions in the interface, the double-layer capacity can then be measured by superimposing a small alternating potential. The situation with a growing electrode area is even more complex and has been the subject of some discussion in the literature.[8-11] The second way in which double-layer structure enters into electrode kinetics is in the method of application of the models of Section 8.3 to an elementary step. Long ago, Frumkin[12] proposed that the diffuse part of the double layer should be treated separately from the charge-transfer reaction. Specifically, it was suggested that the concentrations $c_{i}$ which enter into equation 8.69 should be the concentrations $c_{i}^{0}$ at the inner limit of the diffuse layer and that the potential $\eta_{s}$ in the first term in equation 8.69 should be replaced by $\eta_{s} - \Phi_{2}$, where $\Phi_{2}$ is the potential at the inner limit of the diffuse layer (see Figure 8.2).

The value of $\Phi_{2}$ is to be taken at zero current (to eliminate the ohmic potential drop) but at the same electrode potential $V$ as involved during the passage of current. It has been shown[13-15] that the equilibrium diffuse layer (see Section 7.4) is disturbed to only a minor extent by the passage of current. Thus, $\Phi_{2}$ is still related to the surface charge density $q_{2}$ in the diffuse layer by equation 7.38 ($c_{i}$ being represented as $c_{i\infty}$ there), and $c_{i}^{0}$ is related to $c_{i}$ by

$$
c_{i}^{0} = c_{i}\exp (- \frac{z_{i}F\Phi_{2}}{RT} ) \tag{8.71}
$$

(compare equation 7.30).

It is difficult to know a priori the magnitude of the surface charge density $q_{2}$ in the diffuse layer since this is determined in large part by interaction with the rest of the interface (metal surface and inner Helmholtz plane), the whole of which is electrically neutral. It is not the value of $q_{2}$ in the same system at equilibrium (zero current); it depends on the electrode potential in a way that is not readily determined during the passage of current. The discussion in Section 23.4 can help to resolve these issues by showing how kinetic rate constants for anodic and cathodic processes contain the information related to charge distributions in the system.

The structure of the diffuse layer is studied best with an ideally polarizable electrode in the absence of a faradaic current and, hence, in the absence of any reacting species. In practice, we investigate the double layer with the nonreactive supporting electrolyte alone. Then, we add a small amount of the reactant and assume that $q_{2}$ and $\Phi_{2}$ (at a given electrode potential) are not changed by the small addition or the small current now being passed.

One can also object that the correction is based on the microscopic theory of the diffuse layer and does not have a firm macroscopic basis. For these reasons, we do not expect that the correction can be applied with any certainty to solid electrodes, significant concentrations of reactants, or high ionic strengths. Nevertheless, the Frumkin correction does give an impressive qualitative account of complicated electrode behavior that can be attributed to double-layer structure, as reviewed by Parsons.[16] Reduction of anions or oxidation of cations can lead to particularly interesting double-layer effects because the reacting ion tends to be repelled by the intense electric field in the diffuse double layer, but this must be qualified by consideration of the potential of the point of zero charge relative to the open-circuit potential for the reaction.

## 8.5 THE OXYGEN ELECTRODE

The oxygen electrode is the most complicated electrode commonly encountered. One reason is that the reaction is so irreversible, that is, the exchange-current density is so low that even traces of impurities can successfully compete with it. Consequently, the reversible, equilibrium oxygen potential could not be successfully observed until impurities had been rigorously excluded.[17]

A second reason for the complicated behavior of the oxygen electrode is that the overall reaction

$$
O_{2} + 4H^{+} + 4e^{-} \rightleftharpoons 2H_{2}O \tag{8.72}
$$

can be regarded as the result of two simple reactions,

$$
O_{2} + 2H^{+} + 2e^{-} \rightleftharpoons H_{2}O_{2} \tag{8.73}
$$

$$
H_{2}O_{2} + 2H^{+} + 2e^{-} \rightleftharpoons 2H_{2}O, \tag{8.74}
$$

in which hydrogen peroxide is a relatively stable and detectable intermediate. This has the consequence that the heterogeneous decomposition of hydrogen peroxide

$$
2H_{2}O_{2} \rightleftharpoons 2H_{2}O + O_{2} \tag{8.75}
$$

can be regarded as a result of the electrochemical reactions 8.73 and 8.74, the first reaction proceeding anodically and the second reaction proceeding cathodically (the second proceeding as written but with the first proceeding in the opposite direction, so that the electrons cancel in equation 8.75).

Furthermore, the hydrogen peroxide can diffuse away from the electrode at either an anode or a cathode, and depending on the relative rates of reactions 8.73 and 8.74, four or fewer electrons are required to produce or consume a molecule of oxygen. Since reaction 8.73 is generally inherently faster than reaction 8.74, one expects to observe peroxide formation in the cathodic consumption of oxygen, but not in the anodic process. Also, an appreciable time may be needed to get a steady current at a given cathodic potential until a steady bulk concentration of peroxide can build up. Compare Problem 8.1 and the text below equation 8.13.

A third complicating factor for the oxygen electrode is that there is an alternative reaction path involving adsorbed species and not the production of hydrogen peroxide. This leads to a fourth complication. The adsorbed layers can become so thick and are so slow to respond to changes in electrode potential that measurements can easily be carried out at the same potential on surfaces of quite different character. Also, the current for the reaction of these layers can be appreciable compared to the current for the primary reaction.

There are still other complications. Some metals, notably platinum, palladium, and rhodium, can dissolve oxygen to an appreciable extent. This can contribute to a hysteresis and is noted particularly in charging curves. Many metals, even gold, tend to corrode near the oxygen potential. Surface oxides are also responsible for the passivation characteristics of ferrous alloys, so that the reaction rate depends strongly on the previous history of the electrode. This behavior of the oxygen electrode is reviewed by several authors.[18-21] The mechanism of Rossmeisl et al. [22] for the oxygen electrode involves only heterogeneous reactions, with no intermediate like peroxide leaving the electrode. It involves three adsorbed intermediates, four if you count empty catalyst sites. The reaction mechanism in acid media is

$$
^{*} + H_{2}O \rightleftharpoons^{*}OH + H^{+} + e^{-}, \tag{8.76}
$$

$$
^{*}OH \rightleftharpoons^{*}O + H^{+} + e^{-}, \tag{8.77}
$$

$$
^{*}O + H_{2}O \rightleftharpoons^{*}OOH + H^{+} + e^{-}, \tag{8.78}
$$

$$
^{*}OOH \rightleftharpoons^{*} + O_{2} + H^{+} + e^{-}, \tag{8.79}
$$

where * denotes a site on the catalyst surface, * by itself being an empty site. Water molecules are adsorbed with reactions that emit protons to the solution and electrons to the electrode. There is only one electron involved in each step, and only a few molecular species. With this reaction mechanism, the catalyst is returned to its original state after performing the overall reaction.

The analysis of the mechanism and the derivation of current/potential curves are somewhat similar to those given in Section 8.3 for the hydrogen electrode reaction involving three elementary steps and only one adsorbed species. The Butler-Volmer rate equation is written for each elementary step.

$$
r_{1} = k_{a1}\Gamma_{*} \exp ( \frac{(1 - \beta_{1})F}{RT} V) - k_{c1}\Gamma_{^{*}OH}c_{H^{+}} \exp ( \frac{-\beta_{1}F}{RT} V), \tag{8.80}
$$

$$
r_{2} = k_{a2}\Gamma_{^{*}OH}\exp ( \frac{(1 - \beta_{2})F}{RT} V) - k_{c2}\Gamma_{^{*}O}c_{H^{+}} \exp ( \frac{-\beta_{2}F}{RT} V), \tag{8.81}
$$

$$
r_{3} = k_{a3}\Gamma_{^{*}O}\exp ( \frac{(1 - \beta_{3})F}{RT} V) - k_{c3}\Gamma_{^{*}OOH}c_{H^{+}} \exp ( \frac{-\beta_{3}F}{RT} V), \tag{8.82}
$$

$$
r_{4} = k_{a4}\Gamma_{^{*}OOH}\exp ( \frac{(1 - \beta_{4})F}{RT} V) - k_{c4}\Gamma_{*}p_{O_{2}}c_{H^{+}} \exp ( \frac{-\beta_{4}F}{RT} V). \tag{8.83}
$$

It is common in reaction analysis in aqueous media to take the activity of water to be unity, and not show it explicitly in the rate equation. It is also common in heterogeneous reaction analysis to divide surface concentrations by the total number of sites per unit area and hence to use fractional coverage.

$$
\theta_{i} = \Gamma_{i}/\Gamma_{\max }. \tag{8.84}
$$

The value of $\Gamma_{max}$ eventually gets absorbed into rate constants, but one should expect the surface area of a dispersed catalyst to need to be accounted for also.

The unknowns now amount to four reaction rates $r_{l}$ and four surface concentrations $\Gamma_{i}$. The parameters include four symmetry factors $\beta_{l}$, which are generally taken to be 0.5 for elementary steps, unless a lot of experimental data is available to give better values. There are eight rate constants $k_{l}$, but we generally prefer to count four rate constants $k_{al}$ and four thermodynamic equilibrium constants $K_{l} = k_{al}/k_{cl}$. The thermodynamic constants come from a different (equilibrium) source of information and need to be consistent with each other and with known values for the thermodynamics of the overall reaction (the oxygen electrode reaction in the present case). This is accomplished straightforwardly by assigning a secondary reference thermodynamic quantity to each species, as done in Chapter 2 and carried further in Chapter 23. The adsorption equilibrium constants can be expected to be different on different electrode materials. The situation can be compared with that for the hydrogen electrode (see the latter part of Section 8.3 and particularly Figure 8.6). For this section, and for the chapter generally, the bulk concentrations are taken to be known constants, like $c_{H^{+}}$ and $p_{O_{2}}$ . When transport limitations are involved, transport phenomena from Part C need to be treated, although a diffusion-layer thickness is used in Section 8.7. See also Chapters 11 and 17.

Four more equations are needed. These can be expressed as material balances on the adsorbed species and can be written, for a steady process, as

$$
\frac{d\Gamma_{*}}{dt} = 0 = r_{4} - r_{1}, \tag{8.85}
$$

$$
\frac{d\Gamma_{^{*}OH}}{dt} = 0 = r_{1} - r_{2}, \tag{8.86}
$$

$$
\frac{d\Gamma_{^{*}O}}{dt} = 0 = r_{2} - r_{3}, \tag{8.87}
$$

and

$$
\frac{d\Gamma_{^{*}OOH}}{dt} = 0 = r_{3} - r_{4}. \tag{8.88}
$$

These equations are redundant, and any one of them should be replaced by the overall site balance

$$
\Gamma_{*} + \Gamma_{^{*}OH} + \Gamma_{^{*}O} + \Gamma_{^{*}OOH} = \Gamma_{\max }. \tag{8.89}
$$

A computer is generally helpful in solving the resulting eight simultaneous nonlinear algebraic coupled equations. One wants to use linearization over the nonlinearities to produce an iteration method that converges quadratically, as discussed in Appendix C. Here it is easier because the unknowns do not extend over a spatial domain, as they do in Appendix C, but the method is similar.

After the rates and surface concentrations are obtained, with a series of values of the electrode potential $V$, the current density is calculated by adding the rates for the four reactions. The number of electrons is the same in all four reactions, and the formula is

$$
i_{n}/F = r_{1} + r_{2} + r_{3} + r_{4} = 4r_{1}. \tag{8.90}
$$

The procedure is the same in principle as that used in the latter part of Section 8.3 for the hydrogen electrode reaction.

With experimental data on a catalyst of choice, the parameters listed above would be adjusted to give the best fit of the data. Rossmeisl et al. [22] help by calculating the (potential-dependent) free energy of adsorption of the various surface species by simulating equilibrated species of interest on the surface of several different catalysts. This gives us the equilibrium constants and eliminates the need for them to remain as fitting parameters. These free energies are given in Table 8.1 for three oxides,[22] $RuO_{2}, IrO_{2}$, and $TiO_{2}$, and for two metals,[23] Pt and Au. The values for the oxides interest us more because oxides are more likely to be stable at the potential of the oxygen electrode. These values correspond to the open-circuit potential of the $O_{2}$ electrode relative to the $H_{2}$ electrode ($1.229\,\text{V}$).

A valuable lesson is provided by the consideration of the catalysis of a series of reactions that comprise the mechanism of an electrode reaction. It applies both to the present oxygen electrode reaction and to the hydrogen reaction treated in the latter part of Section 8.3. A high-energy (or a low-energy) intermediate leads to very poor kinetics, without even invoking the Butler-Volmer equation. The free energy levels for the intermediates for $RuO_{2}$ are plotted in Figure 8.9 as a function of potential. The data at potentials different from the open-circuit potential were also obtained directly from simulations.[22] The reaction path can be considered to be from left to right, since for the mechanism considered here each of the four reactions must occur in sequence, evolving oxygen from left to right and reducing oxygen from right to left. When there is a high-energy intermediate, it constitutes a state which stands in the way of the progression of the reaction, much like the active intermediate shown at the top of the plot of energy versus reaction coordinate in Figure 8.3 or 8.4. With a high-energy intermediate, the left (uphill) reaction becomes the rate-limiting step, and the right reaction becomes the rate-limiting step in the opposite direction. With a low-energy intermediate, the reverse is true; uphill is always more difficult, and energy is not recovered going downhill. The energy landscapes at three different electrode potentials $V$ are plotted in Figure 8.9 to illustrate how the ease or facility of the reaction changes with potential. This can be compared with the dashed line in Figure 8.4.

Table 8.1 Free energy of surface species at the open-circuit potential of the oxygen electrode ($p\mathbf{O}2 = 1\,\text{bar}$, $c\mathbf{H}+ = 1\,\text{mol/L}$), 1.229V, with respect to the standard H2 electrode

| State | $RuO_{2}$ | $IrO_{2}$ | $TiO_{2}$ | Pt | Au |
| :---: | :---: | :---: | :---: | :---: | :---: |
| * | 0 | 0 | 0 | 0 | 0 |
| $^{*}OH$ | 0.08 | -0.77 | 0.965 | 0.67 | 0.27 |
| $^{*}O$ | 0.23 | -0.75 | 2.09 | 0.84 | 0.44 |
| $^{*}OOH$ | 0.59 | -0.20 | 1.62 | 108 | 105 |
| $^{*}With O_{2}$ | 0 | 0 | 0 | 0 | 0 |

![Figure 8.9: The potential-dependent surface free energies of surface species in the oxygen electrode on RuO2. Adopted from Rossmeisl et al. 2007.[22] Adapted with permission of Elsevier. Potentials are relative to the normal hydrogen electrode. See also Problem 8.13.](images/Figure_8_9.png)

Figure 8.10 shows current-potential curves for $RuO_{2}$. Ruthenium oxide is the best catalyst for oxygen evolution, because the adsorbed intermediates in the sequence lie more on the same energy level with the reactants and the products. Iridium oxide is somewhat worse. Iridium oxide is likely to be preferred in practice because it has a higher degree of stability than ruthenium oxide. Titanium oxide is worse yet. Marshall et al. [24] synthesize and test alloys of $RuO_{2}$ and $IrO_{2}$ and conclude that the best is that with 40% $RuO_{2}$.

Rossmeisl et al. [22] report that for electrode potentials greater than $1.6\,\text{V}$, the adsorption free energies are all going downhill for oxygen evolution and that therefore high rates can be expected. Figure 8.9 shows this decreasing free energy for the curve labeled $1.6\,\text{V}$. Figure 8.10 gives a more complete picture; it shows current densities as functions of electrode potential for both anodic and cathodic reactions. It also shows that the anodic rate reaches the ideal curve at a potential of about $1.8\,\text{V}$ and follows the ideal curve at higher potentials. These curves might be said to be in “arbitrary units;” increase of all the rate constants ($k_{a1}, k_{a2}, k_{a3}$, and $k_{a4}$) by an order of magnitude increases all the current densities by the same factor, including those on the ideal curve. For these simulations, the rate constants $k_{al}$ are all given the same value. (The graph changes substantially if the cathodic rate constants $k_{cl}$ are made the same instead of the anodic rate constants. The ideal rate is no longer reached at $1.8\,\text{V}$.) Changing the ratios would change the shape of the curves, and the curve with all the equilibrium constants equal to 1 would no longer be ideal because the four reactions would no longer be equally difficult and the surface coverages would no longer all equal 0.25 away from the open-circuit potential.

![Figure 8.10: Calculated current-potential curves for oxygen reduction and evolution on a Tafel plot. The values for RuO2 use equilibrium constants slightly modified from those in Ref. [22] (to make the open-circuit potential agree with that in Table 2.2). The ideal system uses unity values for K1, K2, K3, and K4, thereby giving a fractional coverage of 0.25 for each of the four surface species. This figure is very similar to Figure 8.7, but with the axes rotated by 90^\circ.](images/Figure_8_10.png)

This example encapsulates a lesson in catalysis. The better catalysts are those that have free energies of adsorption of intermediates that lie on the path from desired reactant to desired product. Where these energies lie depends on the characteristics of the material. (This is embodied somewhat in Figure 8.8 for the hydrogen electrode, where each catalytic metal shown in Figure 8.6 can be imagined to yield parameters for the three reactions, the Tafel, the Volmer, and the Heyrovský reactions and therefore define a point or dot in Figure 8.8. Reactions which are equilibrated, those which are absent, and those which are rate limiting are defined by the positions of these points in Figure 8.8 and are labeled by the mechanism types.)

The oxygen electrode is discussed extensively in Section 18.5 in connection with an important application, cathodic protection of pipelines and other steel structures.

## 8.6 METHODS OF MEASUREMENT

One wants to determine the composition and overpotential dependence of the current density in electrode kinetics, that is, to find how $f$ in equation 8.5 depends on $c_{i}$ and $\eta_{s}$. The electrochemist is interested in elucidating the mechanism of the electrode reaction. The electrochemical engineer is interested in predicting the behavior of practical electrochemical systems. This means that the electrochemist can work with high concentrations of supporting electrolyte on the reproducible surface of liquid mercury in highly purified solutions, whereas the electrochemical engineer needs values of the current density for electrode surfaces and solution compositions (including impurities) that are likely to be encountered.

The electrochemist also wants to study increasingly fast reactions (larger exchange current densities), which becomes increasingly more difficult due to the ohmic potential drop and the concentration variations near the electrode surface. On the other hand, from the point of view of analyzing the overall system behavior, we can assume that the kinetics become unimportant as the electrode reaction becomes too fast to measure conveniently.

For relatively slow reactions, the function $f$ in equation 8.5 can be measured directly under steady conditions by varying the electrode potential and the composition adjacent to the electrode. For faster reactions, there is a preference to use stirred solutions with known hydrodynamic characteristics or to use transient methods. The known hydrodynamic conditions allow us to calculate the composition at the electrode surface, where it may be significantly different from the bulk solution composition (see Sections 17.2, 17.8, and 17.9).

Perhaps the simplest transient procedure is to interrupt the current after a steady condition at the interface has been developed. This may occur before the concentrations have changed appreciably from their initial values, in which case the convection is unimportant. Interrupter methods are useful for deposition and dissolution reactions because they allow the character of the surface to be more carefully controlled, since a smaller charge need be passed.

Interruption of the current is also supposed to eliminate the ohmic potential drop from the measurement, while the surface overpotential is maintained for a while by the charge in the double-layer capacitor. Systems used for interruption (and other transient methods) should have a uniform primary current distribution over the electrode of interest (see Section 18.2), since otherwise the current density in the solution may not be zero everywhere after interruption of the current to the electrode.[25-27] An ideal geometry in this respect is the sphere, provided that the means of support is constructed so that it does not interfere with the current distribution. Mattsson and Bockris[5] used such a system to study the copper reaction. A growing mercury drop is another common example of this geometry and has the further advantages of a reproducible surface and known hydrodynamic conditions that further promote a uniform rate of mass transfer to the electrode (see Section 17.9).

Rotating cylinders (see Section 17.8) also provide a uniform primary current distribution and uniform, known conditions of mass transfer. With the sphere and cylinder geometries, the ohmic potential drop can be calculated easily, in case interrupter methods are not to be used or one wants a check on the potential change when the current is interrupted.

Microelectrodes in the shape of spheres or disks provide another means to reduce ohmic drop in the solution. Methods of studying electrode kinetics are reviewed in Refs. [1, 28, 29] and include a variety of possibilities among the transient procedures. Mention should be made of the use of a rotating ring-disk system to detect relatively unstable intermediates in the electrode reaction. For example, the presence of hydrogen peroxide produced in carrying out the oxygen reaction on a disk electrode (see Section 8.5) can be quantitatively determined by reacting the hydrogen peroxide back to oxygen on a concentric ring electrode mounted in the same rotating surface as the disk electrode[30,31] (see Figure 18.22).

## 8.7 SIMULTANEOUS REACTIONS

We discussed a single electrode reaction, but this idealization is not always achieved. If two or more reactions can occur simultaneously, it is simplest to regard each reaction to occur independently, and the net current density is the sum of the current densities due to the several reactions.[32-35] Under these conditions, the open-circuit potential is not an equilibrium potential corresponding to any of these reactions but is a mixed or corrosion potential. At open circuit, equilibrium does not prevail; one reaction proceeds anodically and another cathodically, so that the net current density is zero. A potential positive of the equilibrium potential for a reaction will drive the reaction in the anodic direction; a more negative potential will drive the reaction in the cathodic direction. The net rates of the cathodic and anodic reactions must balance by conservation of charge. The mixed potential on a surface will therefore be determined by the kinetics of the reactions. By such a mixed potential, even traces of impurities can obscure the measurement of the equilibrium potential for the oxygen electrode (see Section 8.5).

The same thing occurs in corrosion processes. The anodic process may be dissolution of iron

$$
Fe \rightarrow Fe^{2+} + 2e^{-}, \tag{8.91}
$$

and the cathodic process may be the reduction of oxygen

$$
O_{2} + 4H^{+} + 4e^{-} \rightarrow 2H_{2}O, \tag{8.92}
$$

the two processes being coupled so that the electrons produced in equation 8.91 are consumed in equation 8.92, leaving a zero net current for the piece of iron. Thus, the rate of corrosion may be determined by the rate of mass transfer of oxygen to the corroding surface. Corrosion in aqueous media is often an electrochemical process.

All corrosion processes do not proceed by simultaneous reactions on the same surface, however. When two dissimilar metals are in contact, an electrochemical cell can easily be established. The anodic dissolution process may occur predominantly on one metal, while the cathodic process of oxygen reduction or hydrogen evolution occurs predominantly on the other metal. In other cases-for example, pitting corrosion-the anodic and cathodic processes may occur on different parts of the same metal. Analysis of these systems requires consideration of the ohmic potential drop and concentration variations in the solution[35,36] and cannot be confined to the electrochemical reactions at the surface.

Simultaneous reactions are also encountered when, for example, the limiting current for copper deposition is exceeded and hydrogen evolution begins. This is shown in Figures 1.12 and 1.13.

The behavior of passivating metals[35,36] in corroding systems deserves special mention. For these metals, an increase in the severity of the corrosion environment can lead to passivation and a reduction in the corrosion rate. This can be achieved by making the metal more positive, which is the basis of anodic protection. For the iron-oxygen couple, an increase in stirring, which promotes the rate of oxygen transfer to the surface, can passivate the metal and decrease the corrosion rate.

Let us finally treat the oxygen reduction reaction, regarding equations 8.73 and 8.74 as simultaneous reactions. We shall imagine that a stagnant diffusion layer of thickness $\delta$ is adjacent to the metal, and we denote oxygen and hydrogen peroxide as species A and $B$, respectively. Since reaction 8.73 is inherently faster than reaction 8.74, the hydrogen peroxide produced in the first reaction can diffuse away from the surface instead of reacting in the second reaction. The material balances for oxygen and hydrogen peroxide take the form

$$
- \frac{i_{2}}{2F} = D_{A} \frac{c_{A}^{\infty} - c_{A}^{0}}{\delta} , \tag{8.93}
$$

$$
\frac{i_{3} - i_{2}}{2F} = -D_{B} \frac{c_{B}^{\infty} - c_{B}^{0}}{\delta} . \tag{8.94}
$$

Equation 8.93 represents the rate of diffusion of oxygen to the surface, this oxygen being consumed in reaction 8.73. (Subscripts 2 and 3 denote reactions 8.73 and 8.74, respectively.) Equation 8.94 represents the rate of diffusion of hydrogen peroxide away from the surface, this being equal to the difference between the rates at which it is being produced in reaction 8.73 and consumed in reaction 8.74.

At $25^\circ\text{C}$ in water, the saturation concentration of oxygen is $1.26 \times 10^{-3}$ mol/liter at a partial pressure of one atmosphere (corrected for the vapor pressure of water but not for the fugacity coefficients in the gas phase), and the diffusion coefficient is $1.9 \times 10^{-5} cm^{2}/s$. Davis et al.,[37] among others, report the saturation concentration and the diffusion coefficient as functions of the concentration of potassium hydroxide.

In acidic or neutral media, let us assume that reactions 8.73 and 8.74 are pseudo first order in oxygen and peroxide and write

$$
\frac{i_{2}}{2F} = k_{a2}c_{B}^{0}\exp ( \frac{\alpha_{a2}F}{RT} V) - k_{c2}c_{A}^{0}\exp (- \frac{\alpha_{c2}F}{RT} V), \tag{8.95}
$$

$$
\frac{i_{3}}{2F} = k_{a3}\exp ( \frac{\alpha_{a3}F}{RT} V) - k_{c3}c_{B}^{0}\exp (- \frac{\alpha_{c3}F}{RT} V), \tag{8.96}
$$

where the k’s may now be pH dependent and where the electrode potential $V$ is measured relative to a hydrogen electrode in the same solution (see Section 5.7).

For sufficiently negative potentials, the anodic terms in equations 8.95 and 8.96 are negligible, and this seems particularly appropriate for the relatively irreversible oxygen electrode. In addition, we take $\alpha_{c2} = \alpha_{c3} = 0.5$ and $c_{B}^{\infty} = 0$. With these approximations, equations 8.93 to 8.96 can be combined to express the overall current density as

$$
- \frac{i_{2} + i_{3}}{2F} \frac{\delta}{c_{A}^{\infty}D_{A}} = \frac{e^{-\phi}}{1 + e^{-\phi}} (1 + \frac{1}{1 + Ke^{\phi}} ), \tag{8.97}
$$

where

$$
\phi = \frac{\alpha_{c2}FV'}{RT} , \tag{8.98}
$$

$$
V' = V - \frac{RT}{\alpha_{c2}F} \ln \frac{k_{c2}\delta}{D_{A}} , \tag{8.99}
$$

and

$$
K = \frac{D_{B}k_{c2}}{D_{A}k_{c3}} . \tag{8.100}
$$

Equation 8.97 is plotted in Figure 8.11.

Figure 8.11 shows limiting currents for the reduction of oxygen and hydrogen peroxide (compare Figures 1.12 and 1.13). For small values of $K$, the processes occur simultaneously; for large values of $K$, the processes become clearly distinguishable. For either very small or very large values of $K$, the current reaches half of its plateau value when $V = (RT/\alpha_{c2}F) ln(k_{c2}\delta/D_{A})$, thus providing a method of determining $k_{c2}$. This value of $V$ is known as the half-wave potential.

The position of the second wave relative to the first depends on the value of $K$, that is, on the slowness of reaction 8.74 relative to reaction 8.73. Polarographic curves for the reduction of oxygen on mercury[38,39] suggest that $K$ has a value of about $3 \times 10^{7}$ for this system. A more exact analysis would include the possibility of $\alpha_{c2}$ and $\alpha_{c3}$ being different from each other and different from 0.5. Also, the anodic term in equation 8.95 should perhaps be included in the analysis.

![Figure 8.11: Theoretical polarographic curves for the reduction of oxygen, with neglect of the anodic reaction terms. In this, K = DBkc2/DAkc3.](images/Figure_8_11.png)

One can contrast the behavior of cupric ion reduction to oxygen reduction. Since reaction 8.11 is faster than reaction 8.12, cuprous ion reduction should occur simultaneously with reduction of cupric ions to cuprous ions, and only one polarographic wave would be distinguishable. On the other hand, reaction 8.73 is faster than reaction 8.74, and two waves are observed for oxygen reduction.

## PROBLEMS

8.1 (a) Ignoring the fact that cuprous ions can diffuse away from the electrode, derive the following expression for the dependence of the current density on the surface overpotential for the copper reaction: { [ ] ( )} $i_{0} exp^{(2-\beta_{3})F} \eta_{s} - exp -^{\beta_{3}F} \eta_{s}$ $i =^{RT}^{RT}$ , ( $)^{(1+\beta_{2}-\beta_{3})/2}$ 1 $+_{k_{c2}}^{k_{a3}} [_{k_{a3}k_{a2}}^{k_{c3}k_{c2}} c_{Cu^{2+}} exp_{RT}^{2F} \eta_{s}$ ] where $\eta_{s}$ is given by equation 8.21, $U$ by equation 8.36, and $i_{0}$ by equation 8.37. This equation has been written so as to be directly comparable to equation 8.6.

(b) Show that this expression reduces to equation 8.6 for large cathodic overpotentials. Show that the Tafel slope for large anodic overpotentials is 2.303RT/(1 $- \beta_{2})F$ (see equation 1.10).

Reaction 8.11 appears to be rate controlling for large anodic overpotentials, and reaction 8.12 for large cathodic overpotentials. Rationalize this in physical terms.

(c) Show that this expression reduces to equation 8.6 when $k_{c2}$ and $k_{a2}/c_{Cu^{2+}}$ are much larger than $k_{c3}$ and $k_{a3}$.

8.2 Develop the analog of equation 8.24 with consideration of the Frumkin correction, $F\Phi_{2} (1 - \beta)nF \beta nF$ $i = i exp$ [ ($\beta n - \sum z q$ )] {exp [ $\eta$ ] $- exp (- \eta$ )} , $^{0} RT_{i}^{i}^{i} RT^{s} RT^{s}$ where the composition dependence of $i_{0}$ is given by equation 8.30.

8.3 The standard electrode potential for reaction 8.73 is $0.682\,\text{V}$ and that for reaction 8.74 is $1.77\,\text{V}$.

Derive the second of these values from the first and entry 15 of Table 2.2. Show that the equilibrium concentration of hydrogen peroxide should be about $3.2 \times 10^{-19}$ mol/liter for an oxygen partial pressure of $1\,\text{bar}$.

8.4 An electrode exhibiting active-passive kinetics, or passivation, is in a circuit that can maintain its potential at a given value relative to a reference electrode placed near it but at such a distance that there remains a significant resistance between the passivating electrode and the reference electrode.

(a) Sketch on a linear scale the current density of the working electrode versus the potential relative to an imaginary reference electrode adjacent to its surface.

(b) For a fixed value of $V - V_{ref}$, develop a graphical method of determining the current density at the working electrode, with due allowance for the resistance between the two actual electrodes.

(c) Discuss the possibility of multiple solutions for the current density. What conditions of resistance, potential, and shape of the current-potential relation ensure a single solution, and what conditions permit multiple solutions? Which of these solutions are stable and which unstable? If one cyclically increases and decreases $V - V_{ref}$ over a large range, what hysteresis will result in the current density?

8.5 An aqueous solution contains $10^{-3} M CuSO_{4}$ and $1.5\,\text{M}$ $H_{2}SO_{4}$ and is saturated with $H_{2}$ at a partial pressure of $1\,\text{bar}$. A copper disk is rotated in this solution at about $400\,\text{rpm}$, so that the mass-transfer coefficient for copper deposition is $3 \times 10^{-3}$ cm/s. Copper deposition is interfered with, to some extent, by hydrogen evolution, which, however, does not significantly modify the $H^{+}$ concentration near the surface. Calculate and plot the total current density versus the electrode potential $V - \Phi_{0}$ (measured by means of an adjacent reference electrode of a given kind, copper in a $0.1\,\text{M}$ cupric ion solution). The exchange-current density for Cu is $1\,\text{mA/cm}^{2}$ at a concentration of $0.1\,\text{M}$; the transfer coefficients can be taken to be 0.5 and 1.5 in the cathodic and anodic directions, respectively; and the concentration dependence of $i_{0}$ is given by $\gamma = 0.75$ (so that the cathodic reaction is first order in cupric concentration at a fixed value of $V - \Phi_{0}$).

The exchange current density for hydrogen evolution is $10^{-7} A/cm^{2}$, with anodic and cathodic transfer coefficients of 0.5.

8.6 Alternating-current impedance techniques are promising as a tool to investigate electrode processes because, by varying the frequency, one can obtain a lot of information and if the amplitude of the applied signal is kept small, the analysis should be tractable because the system should show a linear response. We hope to develop a comprehensive treatment that includes migration, convection, and diffusion in the diffusion layer on a rotating disk and arbitrary numbers of homogeneous and heterogeneous reactions involving an arbitrary number of species. This problem here should focus on the surface coverage and the double-layer capacity, on the assumption that the diffusion layer has already been treated.

It is felt that adsorbed species should be treated in terms of surface excesses $\Gamma_{i}$, and that adsorbed species must compete for a limited number of surface sites that number $\Gamma_{max}$ (in units of $mol/cm^{2}$). The coverage of a species then is taken to be $\Gamma_{i}/\Gamma_{max}$. It is felt that the double-layer capacity is merely a manifestation of adsorption of these charged species. Develop a model for surface adsorption and electrochemical reaction. Ignore the diffuse layer or regard the boundary of your model to be the outer Helmholtz plane-with the adsorbed species occupying the inner Helmholtz plane. Three electric potentials are involved, $\Phi_{m}, \Phi_{1}$, and $\Phi_{2}$, corresponding to the metal, the adsorbed layer, and the outer Helmholtz plane, respectively.

(a) Develop a material balance for the species in the adsorbed layer. The equation in Problem 8.5 might be a helpful starting point.

(b) Put down plausible kinetic equations for adsorption and/or electrochemical reaction. For concreteness, you should deal with the following mechanism for zinc deposition or dissolution:

$Zn^{2+}(2) \rightarrow Zn^{2+}(1)$, $Zn^{2+}(1) + e^{-}(m) \rightarrow Zn^{+}(1)$, $Zn^{+}(1) + e^{-}(m) \rightarrow$ Zn(1), Zn(1) $\rightarrow$ Zn(m), where 1, 2, or $m$ in parentheses indicates the position of the entity (in the inner Helmholtz plane, the outer Helmholtz plane, or the metal).

8.7 Assume that the kinetics of the electrochemical reduction of ferricyanide ion to ferrocyanide ion is rapid. Develop an equation for the current density as a function of potential (or vice versa).

The potential is that of the working electrode relative to a ferricyanide-ferrocyanide reference electrode placed just outside the diffusion layer (not the diffuse part of the double layer). You can neglect the ohmic potential drop, assume an excess of supporting electrolyte, and assume that there is a stagnant diffusion layer of thickness $\delta$ adjacent to the working electrode.

8.8 Analyze the kinetics of the reaction sequence in chloride medium:

Cu $\rightarrow Cu^{+} + e^{-}$ (slow), $Cu^{+} + 2Cl^{-} \rightarrow CuCl_{2}^{-}$ (fast).

Compare with the apparent reaction orders obtained when the overall reaction Cu $+ 2Cl^{-} \rightarrow CuCl_{2}^{-} + e^{-}$ is analyzed as though it were an elementary step. Obtain expressions for the composition dependence of the exchange current density in the two cases.

8.9 Consider the evolution of bromine gas or liquid at a metal anode, occurring via the elementary steps:

$Br^{-} + M \rightleftharpoons$ MBr $+ e^{-}$.

2MBr $\rightarrow$ 2M $+ Br_{2}$.

Assuming that the first reaction is rapid and pseudo-equilibrated and the second is irreversible and rate determining, derive an expression for the current density as a function of electrode potential. Provide expressions for the exchange-current density and the standard electrode potential.

8.10 Develop an overall rate expression for the hydrogen reaction proceeding according to the following mechanism. The Tafel reaction is equilibrated:

$H_{2} \rightleftharpoons 2H_{ad}$, and the Heyrovský reaction is rate determining:

$H_{2} \rightarrow H^{+} + e^{-} + H_{ad}$ (rate-determining step).

In particular, show the exponential dependence on the surface overpotential $\eta_{s}$ and discuss how the exchange-current density might be defined.

8.11 Investigate the behavior of the adsorption equilibrium constants in the latter part of Section 8.5.

(a) Show that, at equilibrium (and at $p_{O_{2}} = 1\,\text{bar}$, $c_{H^{+}} = 1\,\text{mol/L}$) $k_{al}/k_{cl}$ exp(FU/RT) $= \Gamma_{l+1}/\Gamma_{l}$ $= K_{l}$ exp(FU/RT), where subscripts 1, 2, 3, and 4 on $\Gamma$ correspond to *, *OH, *O, and *OOH, respectively. This implies that the equilibrium constants depend on the choice of the reference electrode, as do the rate constants. If the reference electrode is chosen to be of the same kind as the working electrode, the exponential factor will be unity. (For the oxygen electrode, a reference electrode of the same kind is a poor choice in practice because the oxygen electrode has such a low exchange current density.)

(b) Show that $K_{1}K_{2}K_{3}K_{4} = 1$ at the equilibrium potential for the oxygen reaction. (The equilibrium constants, defined as $K_{l} = k_{al}/k_{cl}$, are independent of electrode potential. Do they depend on the choice of the reference electrode?)

(c) Show that at the equilibrium potential the surface coverages are $\theta_{1} =$ 1/(1 $+ K_{1} + K_{1}K_{2} +$ $K_{1}K_{2}K_{3}$) and $\theta_{2} = \theta_{1}K_{1}, \theta_{3} = \theta_{2}K_{2}, \theta_{4} = \theta_{3}K_{3}$.

(d) Calculate and report numerical values for the coverage of each surface species in Table 8.1 for $RuO_{2}, IrO_{2}$, and $TiO_{2}$. Comment briefly on the results.

(e) Identify candidates for a rate-determining step for both oxidation and reduction for the three oxides. Explain your reasoning.

8.12 For the $RuO_{2}$ material, $K_{1} =$ exp[(0.08 $-$ 0)F/RT]. Similarly, $K_{4} =$ exp[(0 $-$ 0.59)F/RT], where the numerical values come from Table 8.1. What are the units of $K_{1}$ and $K_{4}?$ Take into account the defining equations 8.80 and 8.83 and the fact that the concentration of protons and the partial pressure of oxygen have units. Similar problems were encountered in Chapter 2, where units could be hidden in secondary reference quantities and something that looks like the exponential of a dimensionless quantity can end up having units. How does this affect the kinetic expressions when applied to a system not at pH $= 0$ and not at a partial pressure of oxygen of 1? (Answer to the last part: Use the numerical value calculated and let the kinetic equations take care of the dependence on concentration and pressure.)

8.13 For Table 8.1 or Figure 8.9, the numbers of atoms must be the same for products and reactants.

In this particular case, one starts with two water molecules and one empty catalytic site. Write down the species and their number for each entry in one column of the table. The same specifics apply to each abscissa species shown in Figure 8.9; these are not free energies of just one adsorbed species.

8.14 Look at the data in Table 8.1 for $IrO_{2}$. Are there high- or low-energy intermediates? Calculate $\theta_{i}$ values for the four species at the open-circuit potential. Do you expect $IrO_{2}$ or $RuO_{2}$ to be the better catalyst for the oxygen electrode?

8.15 Outline a program for treating basic and intermediate solutions by adding to equations 8.76 to 8.79 four more equations with $OH^{-}$ ions as a reactant instead of $H^{+}$ ions as a product. The advantage would be that four more rate constants can be added, thereby permitting treatment of data at various pH, even though the surface coverage (perhaps an oxide) might change.

(a) Write down the four additional kinetic equations. What assumption are you likely to make for the symmetry factors $\beta_{l}?$

(b) What modifications should be made for the site balances?

(c) The surface species are presumed to remain the same. How many additional equilibrium constants are introduced? Discuss in detail how you would obtain these equilibrium constants from those given (as in Table 8.1) for the acid system.

(d) An elaborate experimental program is funded to treat the catalysis of the oxygen electrode at various values of the pH. Suggest a procedure for obtaining the necessary data and treating it so as to be able to predict kinetic behavior in the intermediate pH range. Confine yourself to only one catalyst. (Answer: Determine rate constants $k_{al}$ for acid media from data in acid at pH $= 0$. Determine rate constants $k_{al}$ for the additional rate equations in a medium at pH $= 14$. Argue that these extreme pH values can be treated with minimal interaction because the concentration of $OH^{-}$ ions is very small in the acid solutions and that of $H^{+}$ ions is very small in the basic solution (pH $= 14).$)

8.16 Suppose that we have been treating the $RuO_{2}$ system, but that there is reason to believe that the rate constant $k_{a3}$ of the third reaction in the sequence is several orders of magnitude lower than those of the other rate constants. How would this affect the surface concentrations of the several surface species for both anodic and cathodic reactions. You can speak of this as a potential bottleneck. Would any of the four reactions become a candidate for a rate-limiting step? Again, consider both directions, anodic and cathodic.

## NOTATION

- A electrode area, $cm^{2}$

- $c_{i}$ concentration of species $i, mol/cm^{3}$

- C double-layer capacity, $F/cm^{2}$

- $D_{i}$ diffusion coefficient of species $i, cm^{2}/s$

- $e^{-}$ symbol for the electron

- $E_{a}, E_{c}$ activation energies in anodic and cathodic directions, $\text{J/mol}$

- $f$ function in expression of electrode kinetics

- $F$ Faraday’s constant, 96,$487\,\text{C}$/mol

- $i_{n}$ current density, $A/cm^{2}$

- $i_{0}$ exchange current density, $A/cm^{2}$

- $k_{a}, k_{c}$ rate constants in anodic and cathodic directions

- $M_{i}$ symbol for the chemical formula of species $i$

- $n$ number of electrons transferred in electrode reaction

- $p_{i}$ reaction order for anodic reactants

- $q$ surface charge density on the metal side of the double layer, $C/cm^{2}$

- $q_{i}$ reaction order for cathodic reactants

- $q_{2}$ surface charge density in the diffuse layer, $C/cm^{2}$

- $r$ reaction rate, $mol/cm^{2}\cdot s$

- $R$ universal gas constant, $8.3143\,\text{J/mol}$\cdot $K$

- $s_{i}$ stoichiometric coefficient of species $i$ in electrode reaction

- $t$ time, $s$

- $T$ absolute temperature, $K$

- $U$ open-circuit potential, $V$

- $V$ electrode potential, $V$

- $z_{i}$ charge number of species $i$

- $\alpha_{a}, \alpha_{c}$ transfer coefficients

- $\beta$ symmetry factor

- $\gamma, \delta$ exponents in composition dependence of the exchange current density

- $\delta$ thickness of stagnant diffusion layer, $\text{cm}$

- $\eta_{s}$ surface overpotential, $V$

- $\mu_{i}$ electrochemical potential of species $i$, $\text{J/mol}$

- $\Phi$ electric potential, $V$

- $\Phi_{2}$ potential at inner limit of diffuse layer, $V$

## REFERENCES

1. Klaus J. Vetter, Elektrochemische Kinetik (Berlin: Springer, 1961) [English edition: Electrochemical Kinetics (New York: Academic, 1967)].

2. Paul Delahay, Double Layer and Electrode Kinetics (New York: Interscience, 1965).

3. John O’M. Bockris and Amulya $K. N$. Reddy, Modern Electrochemistry, Vol. 2 (New York: Plenum, 1970).

4. $N$. Tanaku and $R$. Tamamushi, “Kinetic Parameters of Electrode Reactions,” Electrochimica Acta, 9 (1964), 963-989.

5. $E$. Mattsson and J. O’M. Bockris, “Galvanostatic Studies of the Kinetics of Deposition and Dissolution in the Copper $+$ Copper Sulphate System,” Transactions of the Faraday Society, 55 (1959), 1586-1601.

6. Michael J. Weaver, “Redox Reactions at Metal-Solution Interfaces,” in $R. G$. Compton, ed., Comprehensive Chemical Kinetics, Vol. 27, Electrode Kinetics: Reactions (Amsterdam: Elsevier, 1987), pp. 1-60.

7. Peter Willem Appel, Electrochemical Systems: Impedance of a Rotating Disk and Mass Transfer in Packed Beds, Dissertation, University of California, Berkeley, 1976.

8. Paul Delahay, “Double Layer Studies,” Journal of the Electrochemical Society, 113 (1966), 967-971.

9. Karel Holub, Gino Tessari, and Paul Delahay, “Electrode Impedance without a Priori Separation of Double-Layer Charging and Faradaic Process,” Journal of Physical Chemistry, 71 (1967), 2612-2618.

10. W. $D$. Weir, “A Posteriori Separation of Faradaic and Double-Layer Charging Processes: Analysis of the Transient Equivalent Network for Electrode Reactions,” Journal of Physical Chemistry, 71 (1967), 3357-3359.

11. Fred C. Anson. “Electrochemistry,” Annual Review of Physical Chemistry, 19 (1968), 83-110.

12. A. Frumkin, “Wasserstoffüberspannung und Struktur der Doppelschicht,” Zeitschrift für physikalische Chemie 164 (1933), 121-133.

13. $V$. Levich, “Teoriya neravnovesnogo dvoinogo sloya,” Doklady Akademii Nauk SSSR, 67 (1949), 309-312.

14. $V. G$. Levich, “K teorii neravnovesnogo dvoinogo sloya,” Doklady Akademii Nauk SSSR, 124 (1959), 869-872.

15. John Newman, “The Polarized Diffuse Double Layer,” Transactions of the Faraday Society, 61 (1965), 2229-2237.

16. Roger Parsons, “The Structure of the Electrical Double Layer and its Influence on the Rates of Electrode Reactions,” Advances in Electrochemistry and Electrochemical Engineering, 1 (1961), 1-64.

17. J. O’M. Bockris and A. $K. M$. Shamshul Huq. “The mechanism of the electrolytic evolution of oxygen on platinum,” Proceedings of the Royal Society, A237 (1956), 277-296.

18. Klaus J Vetter. Electrochemical Kinetics (New York: Academic, 1967), pp. 615-644.

19. J. P. Hoare, “The Oxygen Electrode on Noble Metals,” Advances in Electrochemistry and Electrochemical Engineering, 6 (1967), 201-288.

20. James P Hoare, The Electrochemistry of Oxygen (New York: Interscience, 1968).

21. A Damjanovic, “Mechanistic Analysis of Oxygen Electrode Reactions,” in J. O’M. Bockris and $B. E$. Conway, eds., Modem Aspects of Electrochemistry, No. 5 (New York: Plenum, 1969), pp. 369-483.

22. J. Rossmeisl, Z.-W. Qu, $H$. Zhu, G.-J. Kroes, and J. $K$. Nørskov, “Electrolysis of water on oxide surfaces,” Journal of Electroanalytical Chemistry, 607 (2007), 83-89.

23. J. Rossmeisl, A. Logadottir, and J. $K$. Nørskov,“Electrolysis of water on (oxidized) metal surfaces,” Chemical Physics, 319 (2005), 178-184.

24. A. $T$. Marshall, $S$. Sunde, $M$. Tsypkin, and $R$. Tunold, “Performance of a PEM water electrolysis cell using $Ir_{x} Ru_{y} Ta_{z} O_{2}$ electrocatalysts for the oxygen evolution electrode,” International Journal of Hydrogen Energy, 32 (2007), 2320-2324.

25. John Newman, “Ohmic Potential Measured by Interrupter Techniques,” Journal of the Electrochemical Society, 117 (1970), 507-508.

26. Kemal Nis¸anciog˘lu and John Newman, “The Transient Response of a Disk Electrode,” Journal of the Electrochemical Society, 120 (1973), 1339-1346.

27. Kemal Nis¸anciog˘lu and J. Newman, “The Short-Time Response of a Disk Electrode,” Journal of the Electrochemical Society, 121 (1974), 523-527.

28. John $E. B$. Randles, “Concentration Polarization and the Study of Electrode Reaction Kinetics,” in P. Zuman, ed., Progress in Polarography, Vol. $I$ (New York: Interscience, 1962), pp. 123-144.

29. Ernest Yeager and Jaroslav Kuta, “Techniques for the Study of Electrode Processes,” in Henry Eyring, ed., Physical Chemistry; An Advanced Treatise, Vol. IXA, Electrochemistry (New York: Academic, 1970), pp.

345-461.

30. A. $N$. Frumkin and $L. I$. Nekrasov, “O kol’tsevom diskovom elektrode,” Doklady Akademii Nauk SSSR, 126 (1959), 115-118.

31. Yu. $B$. Ivanov and $V. G$. Levich, “Izuchenie nestoˇıkikh promezhutochnykh produktov elektrodnykh reaktsiˇı $s$ pomoshch’yu vrashchayushchegosya diskovogo elektroda,” Doklady Akademii Nauk SSSR, 126 (1959), 1029-1032.

32. Carl Wagner and Wilhelm Traud, “Über die Deutung von Korrosionvorgängen durch Überlagerung von elektrochemischen Teilvorgängen und über die Potentialbildung an Mischelektroden,” Zeitschrift für Electrochemie, 44 (1938), 391-402.

33. $M$. Stern and A. $L$. Geary, “Electrochemical Polarization $I$. A Theoretical Analysis of the Shape of Polarization Curves,” Journal of the Electrochemical Society, 104 (1957), 56-63.

34. Klaus J Vetter. Electrochemical Kinetics (New York: Academic, 1967), pp. 732-747.

35. Mars $G$. Fontana and Norbert $D$. Greene, Corrosion Engineering (New York: McGraw-Hill, 1967).

36. John Newman, “Mass Transport and Potential Distribution in the Geometries of Localized Corrosion,” in Hugh $S$. Isaacs, ed., Advances in Localized Corrosion (Houston: National Association of Corrosion Engineers, 1990), pp. 227-234.

37. $R. E$. Davis, $G. L$. Horvath, and C. W. Tobias, “The Solubility and Diffusion Coefficient of Oxygen in Potassium Hydroxide Solutions,” Electrochimica Acta, 12 (1967), 287-297.

38. $I. M$. Kolthoff and C. $S$. Miller, “The Reduction of Oxygen at the Dropping Mercury Electrode,” Journal of the American Chemical Society, 63 (1941), 1013-1017.

39. $R$. Brdicˇka and $K$. Wiesner, “Polarographie Determination of the Rate of the Reaction Between Ferrohem and Hydrogen Peroxide,” Collection of Czechoslovak Chemical Communications, 12 (1947), 39-63.
