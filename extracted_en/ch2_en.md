# Chapter 2: Thermodynamics of Electrochemical Cells

## 2.1 PHASE EQUILIBRIUM

An electrochemical cell necessarily consists of several phases. These phases must include two electrode metals and an electrolytic solution (three phases); but additional phases, such as a solid salt or a gas, are included in most cells of practical interest. Equilibria between these individual phases (e.g., electrode metal $\beta$ in equilibrium with the solution $\delta$) characterize an electrochemical cell used for thermodynamic measurements.

The system shown in cell 2.1 is illustrative of the type of cell commonly called a cell without transference, which is a cell in which there are no concentration gradients:

$$
\overset{\alpha}{\text{metal}} \;\middle|\; \overset{\beta}{\text{metal}} \;\middle|\; \overset{\delta}{\text{electrolytic solution}} \;\middle|\; \overset{\epsilon}{\text{solid salt}} \;\middle|\; \overset{\phi}{\text{metal}} \;\middle|\; \overset{\alpha'}{\text{metal.}} \tag{2.1}
$$

The vertical lines denote phase separation. The several phase equilibria that may be attained are:

Phase $\alpha$ in equilibrium with phase $\beta$

Phase $\beta$ in equilibrium with phase $\delta$

Phase $\delta$ in equilibrium with phase $\epsilon$

Phase $\epsilon$ in equilibrium with phase $\phi$

Phase $\phi$ in equilibrium with phase $\alpha^{'}$.

Phases $\alpha$ and $\alpha^{'}$ are composed of the same metal but are not necessarily in equilibrium since they may not be at the same electrical potential.

If two phases are in equilibrium and if a neutral species A is present in each phase, then the chemical potential of A is the same in the two phases, that is,

$$
\mu_{A}^{\delta} = \mu_{A}^{\epsilon}. \tag{2.2}
$$

Here the subscript A refers to the species, and the superscript refers to the phase. Similar equations hold for other equilibrated species. Indeed, this equation must be obeyed for each species that exists in both neighboring phases before the phases may be said to be in equilibrium.

When two phases are at the same temperature but are not in equilibrium, upon contact there will be transport of material across the phase boundary until the condition described by equation 2.2 is attained. Thus, each of the phases in equilibrium may be considered to be open with respect to those species that can be transported between the phases. It should be pointed out that phase equilibrium as used here does not require that all species be present in each phase or that each species be at the same chemical potential in each phase. For example, if phase $\alpha$ is platinum and phase $\beta$ is a potassium amalgam, platinum is not present in phase $\beta$, and neither potassium nor mercury is present in phase $\alpha$. It is electrons that are equilibrated between these phases. Similarly, the electrons are presumed to be absent in the solution phase $\delta$. If all species were present in all phases and were equilibrated, then phases $\alpha$ and $\alpha^{'}$ would be in equilibrium, and there would be no electrical potential difference between them.

To repeat, phase equilibrium is taken to be the thermodynamic state in which equation 2.2 applies to those species that are present in both neighboring phases.

In electrochemical systems, there are also equilibria that involve ionic or charged species. Let 1 mol of the neutral species A dissociate into $\nu_{+}^{A}$ moles of a positively charged species and $\nu_{-}^{A}$ moles of a negatively charged species. The chemical potential of A can then be expressed as

$$
\mu_{A}^{\alpha} = \nu_{+}^{A}\mu_{+}^{\alpha} + \nu_{-}^{A}\mu_{-}^{\alpha}, \tag{2.3}
$$

where $\mu_{+}$ and $\mu_{-}$ are the electrochemical potentials of the charged species and depend on the temperature, pressure, chemical composition, and electrical state of the phase. We return to these terms in the next section. Since species A is electrically neutral, the coefficients $\nu_{i}^{A}$ are subject to the

$$
\sum_{i} z_{i} \nu_{i}^{A} = 0, \tag{2.4}
$$

where $z_{i}$ is the charge number of species $i$ and the superscript A refers to the particular neutral species. For example, phosphoric acid $(H_{3}PO_{4})$ is made up of $H^{+}$ ions and $PO_{4}^{3-}$ ions, for which $v_{+} =$ 3, $v_{-} =$ 1, $z_{+} =$ 1, and $z_{-} =$ -3. Copper metal can be regarded as composed of cupric ions and electrons, for which $v_{+} =$ 1, $v_{-} =$ 2, $z_{+} =$ 2, and $z_{-} =$ -1.

Equation 2.2 expresses the condition of phase equilibrium involving neutral species. For the charged species $i$, the corresponding condition of phase equilibrium between the two phases $\alpha$ and $\beta$ is

$$
\mu_{i}^{\alpha} = \mu_{i}^{\beta} . \tag{2.5}
$$

If there are several ionic species present in each phase, equation 2.5 must be obeyed for each ionic species present in both phases before phase equilibrium is attained.

Each phase individually will be electrically neutral even though all the ionic species are not present in each phase. Thus, the composition of any phase is determined by specifying the concentrations of all but one of the charged species, the concentration of the remaining species then being given by this condition of electrical neutrality.

Occasionally, it is desirable and convenient to express the condition of equilibrium for an electrode reaction all at once. For the general electrode reaction

$$
\sum_{i} s_{i} M_{i}^{z_{i}} \rightarrow n e^{-}, \tag{2.6}
$$

$$
\sum_{i} s_{i} \mu_{i} = n \mu_{e^{-}}. \tag{2.7}
$$

Here $s_{i}$ is the stoichiometric coefficient of species $i$ in the electrode reaction and $M_{i}$ is a symbol for the chemical formula of species $i$. Superscripts for the appropriate phases in which the species exist should be added.

## 2.2 CHEMICAL POTENTIAL AND ELECTROCHEMICAL POTENTIAL

The potential of a cell is the difference in electrochemical potential of electrons between the leads connected to the positive and negative electrodes, divided by Faraday’s constant. What, then, is electrochemical potential? One can think of it analogously to other types of potentials with which the reader may be familiar, such as gravitational potential. Like a ball rolling down a hill, a species will tend to move from a region where it has a high electrochemical potential to a region where it has a low electrochemical potential. This example raises the question, what factors cause the electrochemical potential of a species to be higher in one region than in another? Electrochemical potential depends on temperature, pressure, composition, and electrical state. We see many examples in our daily lives of the dependence on composition. If one pours sugar into a cup of hot tea and then waits a few minutes, eventually the sugar will diffuse throughout the tea until it has a uniform concentration. This is because the chemical potential of the more concentrated sugar solution is higher than the chemical potential of the less concentrated solution. We speak of the chemical potential of neutral species, $\mu_{A}$, and of the electrochemical potential of charged species such as ions and electrons, $\mu_{i}$. The difference between the two is that the energy, or potential, of an electrically charged species is affected by the presence of an electric field, whereas the potential of a neutral species is unaffected by an electric field.

Electrochemical potential is a measure of the energy of the species. Thermodynamics describes macroscopically how the free energy of a species depends on temperature, pressure, composition, and electrical state. Quantum mechanics provides another framework for describing the energy of a species in terms of electron orbitals and energy levels. In quantum mechanical terms, electrochemical potential is defined as the energy level of the electron orbitals in the species that have a 50% probability of occupancy. “Applying a potential” shifts the energy levels, that is, the electrochemical potential, up or down. The quantum mechanical viewpoint will be revisited in Chapter 23 in the context of semiconductors. In contrast to thermodynamics and quantum mechanics, the field of electrostatics ignores chemical interactions and describes an idealized “electric potential” that is the result of moving idealized electric charges from one place to another, ignoring the chemical environment that the electrons experience. This idealization breaks down when one tries to consider electric potential differences between media of different chemical compositions. For example, consider the electrochemical potential difference between electrons in a piece of copper and electrons in a piece of aluminum. Even if both metals are uncharged, there will be an electrochemical potential difference because the chemical environment of copper is different from that of aluminum. What, then, is the electric potential difference? It cannot be measured separately from the chemical potential difference. Therefore, the legitimate measurement to make is the difference in electrochemical potential between two identical electrodes at the same temperature, pressure, and composition, one electrode connected to the piece of copper metal and the other connected to the piece of aluminum.

However, the electrostatic idealization is not a bad one when considering the electrochemical potential within a given metal. Consider the process of applying a potential difference between two copper spheres, each of mass 38 g (this example is revisited in Section 3.1). Depending on the dielectric medium separating the spheres, transferring about 1 $\times 10^{-9}$ mol of charge from one sphere to the other results in coulombic forces that cause a potential difference of about 2 $\times 10^{8} V$. However, the $10^{-9}$ mol has a negligible impact on the chemical composition of the copper. Moreover, all of the charge will reside at the surface of an electronic conductor. Thus, the bulk of the metal is unchanged chemically, but the electrochemical potential of electrons in the metal has been substantially changed by the electric field caused by the charge added to the surface of the metal. Therefore, the idealization of electric potential can be fruitfully used to describe how one can apply a potential to a metal by adding or removing electrons, with little loss of precision from neglecting the chemical effects of the minute change in the concentration of electrons.

However, one should keep in mind that the concept of “electric potential” as used in the field of electrostatics is only an idealized limit of the electrochemical potential in which chemical interactions are ignored. For this reason, the electric potential difference between two phases of different chemical composition is undefined, and one must speak of the cell potential as the difference in the thermodynamic electrochemical potential of electrons between two leads of identical composition, temperature, and pressure. In addition, division of the electrochemical potential into chemical and electrical components is arbitrary. What is meaningful is the electrochemical potential.

Before introducing the definition of $\mu_{i}$, we should recall the thermodynamic definition of $\mu_{A}$:

$$
\mu_{A} = \left( \frac{\partial G}{\partial n_{A}} \right)_{T,p,n_{B\neq A}} = \left( \frac{\partial A}{\partial n_{A}} \right)_{T,V,n_{B\neq A}} = \left( \frac{\partial U}{\partial n_{A}} \right)_{S,V,n_{B\neq A}} = \left( \frac{\partial H}{\partial n_{A}} \right)_{S,p,n_{B\neq A}}, \tag{2.8}
$$

where $G$ is the Gibbs free energy, A is the Helmholtz free energy, $U$ is the internal energy, $H$ is the enthalpy, $S$ is the entropy, $V$ is the volume, $T$ is the temperature, $n_{B, B\neq A}$ is number of moles of all species besides A, and $p$ is the pressure. In making measurements, one always determines a difference in the chemical potential between different thermodynamic states and never the absolute value in a particular state. However, in tabulating data, it is convenient to assign a value to each thermodynamic state. One can do this by arbitrarily assigning the value of the chemical potential in some state and determining the value in other states by comparison to this reference state. For example, the chemical potentials of pure elements at $25^\circ\text{C}$ and 1 bar can be taken to be zero. Once the reference state is clearly specified and the values of the chemical potential in other states are tabulated, one can easily reproduce the experimental results. This will be mentioned again in the treatment of data from electrochemical cells.

One of the characteristics of the chemical potential, developed in thermodynamics, is that the reversible work of transferring a species from one point to another is proportional to the difference in chemical potential between the two points. Guggenheim[1] used this concept to define the electrochemical potential of an ion so that the difference between its values in two phases is defined as the work of transferring reversibly, at constant temperature and constant volume, 1 mol from one phase to the other.$^{*}$ It is a function of temperature, pressure, chemical composition, and electrical state of the phase. It is still necessary to determine how well defined these independent variables are. Consider the following cases where transfer of ions may be involved:

1. For constant temperature and pressure and identical chemical composition of phases $\alpha$ and $\beta$, the only difference between the two phases will be electrical in nature.

a. For the transfer of 1 mol of species $i$ from phase $\beta$ to phase $\alpha$, the work of transfer is

$$
𝑤 = \mu_{i}^{\alpha} - \mu_{i}^{\beta} = z_{i}F(\Phi^{\alpha} - \Phi^{\beta}), \tag{2.9}
$$

where, in the second equation, the difference in electrical state of the two phases can be characterized by the difference in electrical potential of the two phases, as defined by equation 2.9.

b. For the transfer of $v_{1}$ moles of species 1 and $v_{2}$ moles of species 2 such that

$$
\sum_{i}z_{i}\nu_{i} = 0, \tag{2.10}
$$

the work of transfer is zero. Such electrically neutral combinations of ions do not depend on the electrical state of the phase, and we can utilize this fact to examine the potential difference defined above. Since the total work of transfer will be zero for neutral combinations such that equation 2.10 holds, we have

$$
𝑤 = 0 = \nu_{1}(\mu_{1}^{\alpha} - \mu_{1}^{\beta}) + \nu_{2}(\mu_{2}^{\alpha} - \mu_{2}^{\beta}). \tag{2.11}
$$

If we take equation 2.9 to apply to the ionic species 1, we can combine equations 2.9 through 2.11 to express the electrochemical potential difference of the ionic species 2 as

$$
\begin{aligned} \mu_{2}^{\alpha} - \mu_{2}^{\beta} &= -\frac{\nu_{1}}{\nu_{2}}(\mu_{1}^{\alpha} - \mu_{1}^{\beta}) = -\frac{z_{1}\nu_{1}}{\nu_{2}}F(\Phi^{\alpha} - \Phi^{\beta}) \\ &= z_{2}F(\Phi^{\alpha} - \Phi^{\beta}). \end{aligned} \tag{2.12}
$$

Therefore, the electric potential difference $\Phi^{\alpha} -\Phi^{\beta}$ defined by equation 2.9 does not depend on which charged species, 1 or 2, is used in equation 2.9. In this sense, the electric potential difference is well defined.

2. If the two phases have different chemical composition, but still the same pressure and temperature, the work of transfer of a species from phase $\beta$ to phase $\alpha$ is still

$$
𝑤 = \mu_{i}^{\alpha} - \mu_{i}^{\beta} , \tag{2.13}
$$

but this can no longer be expressed simply in terms of differences of electric potential because the chemical environment of the transferred species will be different in the two phases. The work to transfer neutral species or neutral combinations of species is 𝑤 $= \mu_{A}^{\alpha} - \mu_{A}^{\beta}$, which is nonzero if the chemical potential of A is different in the different compositions.

It should be noted that no quantitative characterization or measure of the difference of electrical state of two phases has yet been given when the phases are of different chemical composition. It is possible (and even expedient for some purposes of computation) to define such an electrical variable, but this involves an unavoidable element of arbitrariness and is not essential to a treatment of the thermodynamic phenomena involved. Several possible methods of doing this are discussed in Chapter 3. We prefer to avoid an arbitrary decomposition of $\mu_{i}$ into electrical and chemical components and instead choose to speak in terms of electrochemical potentials.

## 2.3 DEFINITION OF SOME THERMODYNAMIC FUNCTIONS

We have seen in the previous section that the cell potential is determined by the electrochemical potential of electrons in equilibrium with the components of the electrode and the electrolyte. In Section 2.4, we relate $\mu_{e-}$ to the electrochemical potentials of the cell components. These electrochemical potentials are functions of temperature, pressure, concentration, and electrical state. In this section, we discuss formalisms for describing the dependence of the electrochemical potential on concentration and electrical state.

Before delving into the study of the electrochemical potential of electrolytes in solution, the reader should already be familiar with the concepts of the chemical potentials of pure elements and compounds and their dependence on temperature and pressure, as covered in texts on thermodynamics. Thermodynamics teaches us that there is no absolute value of chemical potential. Rather, any numerical value is only relative to some arbitrary datum. For pure elements and compounds, this arbitrary datum is called the primary reference state. The usual convention for the primary reference state is that the chemical potential of pure elements at 298.15 $K$ and 1 bar is zero, although other primary reference states, such as setting the chemical potential to zero at the critical point or the triple point, are sometimes used.

The chemical potential of a species in a mixture depends on the composition of the mixture. To describe this dependence, it is convention to define an “ideal” dependence of $\mu_{i}$ on composition, and then to define a parameter called the activity coefficient to describe the deviation of the actual $\mu_{i}$ from the ideal. The choice of the ideal dependence of $\mu_{i}$ on concentration creates a second arbitrary datum, which is the state at which the activity coefficient is defined to be 1. This state is termed the secondary reference state. As is described in this section, the historical convention has been to use different secondary reference states for liquid, gaseous, and solid mixtures.

In this section, the absolute activity, activity coefficient, mean activity coefficient, and osmotic coefficient are introduced. The last two are useful for the tabulation of the composition dependence of the thermodynamic properties of electrolytic solutions but may appear cumbersome in the theoretical treatment of cell potentials.

The absolute activity $\lambda_{i}$ of an ionic or a neutral species, used extensively by Guggenheim,[2] is

$$
\mu_{i} = RT \ln \lambda_{i}. \tag{2.14}
$$

It has the advantage of being zero when the species is absent, whereas the chemical potential is equal to minus infinity in such a case. Furthermore, $\lambda_{i}$ is dimensionless. It also has the advantage that it can be manipulated like conventional activities but is independent of any secondary reference states that might be adopted for a particular solution or solvent at a particular temperature and pressure.

For solute species in a solution, $\lambda_{i}$ is further broken down as follows:

$$
\lambda_{i} = m_{i}\gamma_{i}\lambda_{i}^{\theta} , \tag{2.15}
$$

where $m_{i}$ is the molality, or moles of solute per unit mass of solvent (usually expressed in moles per kilogram of solvent), $\gamma_{i}$ is the molal activity coefficient of species $i$, and $\lambda_{i}^{\theta}$ is a proportionality constant, independent of composition and electrical state, but characteristic of the solute species and the solvent and dependent on temperature and pressure. For condensed phases, the pressure dependence is frequently ignored.

Other concentration scales can be used, but the activity coefficient and the constant are changed so that $\lambda_{i}$ is independent of the concentration scale used. Another concentration scale in common use is molarity, or moles per unit volume of solution (usually expressed in moles per liter, denoted $M$), and

$$
\lambda_{i} = c_{i} f_{i}a_{i}^{\theta} , \tag{2.16}
$$

where $c_{i}$ is the molarity of species $i, f_{i}$ is the molar activity coefficient, and $a_{i}^{\theta}$ is a proportionality constant (analogous to $\lambda_{i}^{\theta}$ ). The molality is related to the molarity according to

$$
m_{i} = \frac{c_{i}}{\rho - \sum_{j\neq 0} c_{j}M_{j}} = \frac{c_{i}}{c_{0}M_{0}}, \tag{2.17}
$$

where $\rho$ is the density of the solution ($\text{g/cm}^{3}$), $M_{j}$ is the molar mass of species j (g/mol), and where the sum does not include the solvent, denoted by the subscript $0.^{†}$ The molality is perhaps popular among experimentalists in the physical chemistry of solutions because it can be calculated directly from the masses of the components in the solution, without a separate determination of the density. The concentration on a molar scale is more directly useful in the analysis of transport processes in solutions. Furthermore, the molality is particularly inconvenient if the range of concentrations includes the pure molten salt with no solvent, since the molality is then infinite. However, molar concentrations do not work well in the Gibbs-Duhem equation for multicomponent systems. A mole fraction scale can be used, but then a decision has to be made on how to treat a dissociated electrolyte. The mass fraction has the advantage of depending only on the masses of the components and is also independent of the scale of atomic weights, which has been known to change. However, a mass fraction scale does not allow a simple account of the colligative properties of solutions (freezing-point depression, boiling-point elevation, and vapor-pressure lowering) nor of the properties of dilute solutions of electrolytes. Of these several scales, the molar concentration is the only one that changes with temperature when a particular solution is heated.

The secondary reference states necessary to specify $\lambda_{i}^{\theta}$ or $a_{i}^{\theta}$ for species in solution are defined by the statement that certain combinations of activity coefficients should approach unity in infinitely

$$
\prod_{i} (\gamma_{i})^{\nu_{i}} \rightarrow 1 \quad \text{as} \quad \sum_{i\neq 0} m_{i} \rightarrow 0 \tag{2.18}
$$

$$
\prod_{i} (f_{i})^{\nu_{i}} \rightarrow 1 \quad \text{as} \quad \sum_{i\neq 0} c_{i} \rightarrow 0 \tag{2.19}
$$

for all such combinations of $\gamma_{i}$ and $f_{i}$ where the $v_{i}’s$ satisfy equation 2.10. In particular, the activity coefficient of any neutral, undissociated species approaches unity as the concentrations of all solutes approach zero. If we take the activity coefficients to be dimensionless, then $\lambda_{i}^{\theta}$ and $a_{i}^{\theta}$ have the reciprocals of the dimensions of $m_{i}$ and $c_{i}$. In view of the definitions 2.18 and 2.19 of the secondary reference states, $\lambda_{i}^{\theta}$ and $a_{i}^{\theta}$ are then related by

$$
\lambda_{i}^{\theta} = \rho_{0}a_{i}^{\theta} , \tag{2.20}
$$

where $\rho_{0}$ is the density of the pure solvent ($\text{g/cm}^{3}$).

For an ionic species, $\lambda_{i}$ depends on the electrical state of the phase. Since $\lambda_{i}^{\theta}$ and $m_{i}$ are taken to be independent of the electrical state, we conclude that $\gamma_{i}$ is dependent upon this state. A similar statement applies to the activity coefficient $f_{i}$. In contrast, Guggenheim takes $\gamma_{i}$ to be independent of electrical state and $\lambda_{i}^{\theta}$ to be dependent upon it. This leaves us with the unsatisfactory situation that $\gamma_{i}$ should depend on composition at constant electrical state. However, a constant electrical state has not yet been defined for solutions of different composition.

To illustrate further the nature of these activity coefficients, consider a solution of a single electrolyte A that dissociates into $v_{+}$ cations of charge number $z_{+}$ and $v_{-}$ anions of charge number $z_{-}$. (Since only a single electrolyte is involved, the superscript A on $v_{+}$ and $v_{-}$ is omitted.) Then the stoichiometric concentration of the electrolyte can be represented as

$$
m = \frac{m_{+}}{\nu_{+}} = \frac{m_{-}}{\nu_{-}} or c = \frac{c_{+}}{\nu_{+}} = \frac{c_{-}}{\nu_{-}} . \tag{2.21}
$$

The chemical potential of A can then be expressed by equation 2.3 as

$$
\mu_{A} = \nu_{+}\mu_{+} + \nu_{-}\mu_{-} = \nu_{+}RT \ln (m_{+}\gamma_{+}\lambda_{+}^{\theta}) + \nu_{-}RT \ln (m_{-}\gamma_{-}\lambda_{-}^{\theta}) \tag{2.22}
$$

$$
\mu_{A} = RT \ln [(m_{+}\gamma_{+}\lambda_{+}^{\theta})^{\nu_{+}}(m_{-}\gamma_{-}\lambda_{-}^{\theta})^{\nu_{-}}]. \tag{2.23}
$$

Since A is neutral, equation 2.18 requires that $\gamma_{+}^{\nu_{+}} \gamma_{-}^{\nu_{-}} \rightarrow$ 1 as $m \rightarrow0$. Hence, this specification of the secondary reference state allows a certain combination of the $\lambda_{i}^{\theta}$ ’s to be determined:

$$
(\lambda_{+}^{\theta})^{\nu_{+}}(\lambda_{-}^{\theta})^{\nu_{-}} = \lim_{m \rightarrow 0} \frac{e^{\mu_{A}/RT}}{m_{+}^{\nu_{+}}m_{-}^{\nu_{-}}}. \tag{2.24}
$$

This limiting process then allows the subsequent determination of the combination $\gamma_{+}^{\nu_{+}} \gamma_{-}^{\nu_{-}}$ at any nonzero value of $m$ by means of equation 2.23. Methods for measuring $\mu_{A}$ are discussed later in this chapter.

By a generalization of these thoughts we come to the following conclusions: Combinations of the form $\prod(\lambda_{i}^{\theta})^{\nu_{i}}\gamma_{i}^{\nu_{i}}$ can be determined unambiguously for products whose exponents satisfy the Guggenheim condition $\sum z_{i}\nu_{i} = 0$.

A choice of the secondary reference state, equation 2.18, thus allows the separate determination of the corresponding products of the forms $\prod(\lambda_{i}^{\theta})^{\nu_{i}}$ and $\prod\gamma_{i}^{\nu_{i}}$.

These conclusions follow from the fact that the corresponding combinations of electrochemical potentials and absolute activities $\sum\nu_{i}\mu_{i}$ and $\prod\lambda_{i}^{\nu_{i}}$ are independent of the electrical state for neutral combinations of ions.

On the other hand, differences in $\mu_{i}$ and ratios of $\lambda_{i}$ between phases are well defined but depend upon the electrical states of the phases. The absolute values, in a single phase, are not defined because the primary reference state (say, the elements at $25^\circ\text{C}$ and 1 bar) involves no electrical reference state.

Correspondingly, the secondary reference state also involves only neutral combinations of species. Consequently, the $\lambda_{i}^{\theta}$ ’s for ionic species are not uniquely determined, a situation that could be rectified by the arbitrary assignment of the value of $\lambda_{i}^{\theta}$ for one ionic species in each solvent at each temperature. However, in any application, the equations can be arranged so that only those products of $\lambda_{i}^{\theta}$ ’s (and also $\gamma_{i}’s$) corresponding to neutral combinations of ions are ever needed.

Let us return to the solution of a single electrolyte. By convention, the mean activity coefficient $\gamma_{+-}$ (or $\gamma_{\pm}$) on the molal scale is defined by

$$
\gamma_{+-}^{\nu} = \gamma_{+}^{\nu_{+}} \gamma_{-}^{\nu_{-}}, \tag{2.25}
$$

$$
\nu = \nu_{+} + \nu_{-}. \tag{2.26}
$$

The discussion above shows that this mean activity coefficient is unambiguously defined and independent of the electrical state of the solution. It is this activity coefficient $\gamma_{+-}$ that is measured and tabulated for solutions of single electrolytes. Tabulations of chemical thermodynamic properties also usually include $\mu^{\theta} =$ RT ln $\lambda^{\theta}$ for the ions and

$$
\mu_{A}^{\theta} = RT \ln \lambda_{A}^{\theta} = \nu_{+}RT \ln \lambda_{+}^{\theta} + \nu_{-}RT \ln \lambda_{-}^{\theta} \tag{2.27}
$$

for an electrolyte. Combining equations 2.27, 2.25, and 2.22 yields

$$
\mu_{A} = \mu_{A}^{\theta} + \nu RT \ln m\gamma_{+-} + RT \ln (\nu_{+}^{\nu_{+}} \nu_{-}^{\nu_{-}}). \tag{2.28}
$$

The thermodynamic properties of solutions of a single electrolyte can, of course, be studied by nonelectrochemical means and without detailed consideration of its state of dissociation into ions. For example, a study of the vapor pressure or the freezing point will yield the variation in the chemical potential $\mu_{A}$ with concentration. It is, in fact, one of the beauties of thermodynamics that it provides a framework to record the macroscopic properties of a system without knowledge of its state of molecular aggregation, as long as the possible molecular species equilibrate rapidly with each other.

If we apply equation 2.15 to the electrolyte A, without regard for its dissociation, we have

$$
\mu_{A} = RT \ln (m\gamma_{A}\lambda_{A}^{\theta}). \tag{2.29}
$$

This differs from equation 2.28 principally in the absence of the factor v. Consequently, $\gamma_{A}$ must be different from $\gamma_{+-}$, and $\gamma_{A}$ must have a concentration dependence considerably different from that of

$$
\gamma_{A} = m^{\nu - 1}\gamma_{+-}^{\nu}(\nu_{+}^{\nu_{+}} \nu_{-}^{\nu_{-}}). \tag{2.30}
$$

Consequently, $\gamma_{A} \rightarrow0$ as $m \rightarrow0$ for v $>$ 1, and equation 2.18 cannot be applied to define a secondary reference state for $\lambda_{A}^{\theta}$ in equation 2.29. The state of aggregation of the solution at infinite dilution should be used as the secondary reference state for solutes that partially dissociate. This is explored in more detail in Section 4.7. Except for this necessity to choose a different secondary reference state, it is legitimate from a strictly thermodynamic point of view to treat the electrolyte as undissociated, although this is seldom done. By the activity coefficient, we shall thus mean the mean ionic activity coefficient of an electrolyte.

A parallel development can be carried through for the molar scale of concentration. On this scale, the mean activity coefficient of the electrolyte is defined by

$$
f_{+-}^{\nu} = f_{+}^{\nu_{+}} f_{-}^{\nu_{-}}. \tag{2.31}
$$

We then can express the chemical potential of the electrolyte as

$$
\mu_{A} = RT \ln cf_{A}a_{A}^{\theta} = RT \ln \lambda_{A}^{\theta} + \nu RT \ln (cf_{+-}/\rho_{0}) + RT \ln (\nu_{+}^{\nu_{+}} \nu_{-}^{\nu_{-}}). \tag{2.32}
$$

The mean activity coefficients on the two scales are related by

$$
f_{+-} = \frac{\rho_{0}\gamma_{+-}}{c_{0}M_{0}} . \tag{2.33}
$$

Various examples can be cited to illustrate the consequences of ionic dissociation. Lewis et al.[3] show the effect of considering hydrochloric acid to be dissociated or undissociated by plotting the partial pressure of HCl in equilibrium with the solution against both $m$ and $m^{2}$. The partial pressure would be proportional to $m$ for a nonelectrolyte. Because HCl dissociates, the partial pressure is observed to be proportional to $m^{\nu}$. They also plot the freezing-point depressions of acetic acid, a weak acid with a small dissociation constant, indicating that acetic acid behaves as a nonelectrolyte except at very low concentrations. This behavior is also reflected in Figure 2.1, which shows how $1 + d ln f_{A}/d ln c$ varies with the concentration of acetic acid in water. The activity coefficient $f_{A}$ is defined on a molar scale, analogously with how $\gamma_{A}$ is defined on a molal scale. At moderate concentrations, the acetic acid behaves as a nonelectrolyte in that $1 + d ln f_{A}/d ln c$ varies linearly with $c$ at moderate concentrations (up to about 4 $M$) and in that $1 + d ln f_{A}/d ln c$ appears to approach 1 as $c$ approaches 0. For a dissociated electrolyte, $1 + d ln f_{A}/d ln c$ would be proportional to $\sqrt{c}$ at low concentrations and $1 + d ln f_{A}/d ln c$ would approach $\nu$ as $c$ approaches 0. The reason for these differences between electrolytes and nonelectrolytes is explained by the definition of $\gamma_{A}$ as given in equation 2.30 (see Section 4.3 for the theory of how $\gamma_{+-}$ varies with concentration). Although data at very low concentrations are not shown in Figure 2.1, one would expect that acetic acid would behave as an electrolyte when the concentration of acetate ions exceeds that of undissociated acetic acid (which occurs for bulk concentrations below $10^{-5}$ mol/kg for acetic acid). Thus, $1 + d ln f_{A}/d ln c$ would be expected to shoot up to approach 2 as $c \rightarrow 0$.

The activity of the solvent could be expressed by equation 2.15. However, it is more common to relate deviations from ideal behavior to an osmotic coefficient $\phi$, defined by

$$
\ln \frac{\lambda_{0}}{\lambda_{0}^{0}} = -\phi M_{0}\sum_{i\neq0}m_{i}, \tag{2.34}
$$

![Figure 2.1: Variation of the molar activity coefficient of aqueous acetic acid with concentration. For 1 + d ln f+−/d ln c, divide the ordinate scale by 2. Source: Values taken from Vitagliano and Lyons.[4]](images/Figure_2_1.png)

where $\lambda_{0}^{0}$ is the absolute activity of the pure solvent at the same temperature and pressure. For a solution of a single electrolyte, this becomes

$$
\ln \frac{\lambda_{0}}{\lambda_{0}^{0}} = -\nu m\phi M_{0}. \tag{2.35}
$$

For a solution of a single electrolyte, the mean molal activity coefficient can be related to the osmotic coefficient by means of the Gibbs-Duhem equation, which, for constant temperature and pressure,

$$
c_{0}d\mu_{0} + cd\mu_{A} = 0. \tag{2.36}
$$

Substitution of the relevant equations gives

$$
d(m\phi) = md \ln (m\gamma_{+-}) \tag{2.37}
$$

$$
d[m(\phi - 1)] = md \ln \gamma_{+-}. \tag{2.38}
$$

Integration from $m =$ 0 to $m = m$ gives

$$
\ln \gamma_{+-} = \int_{0}^{m} \frac{\partial[m(\phi - 1)]}{\partial m} \frac{dm}{m} . \tag{2.39}
$$

The chemical potential of a gaseous species is expressed as

$$
\mu_{A} = \mu_{A}^{*} + RT \ln p_{A}, \tag{2.40}
$$

where $p_{A}$ is called the fugacity of gas A. The secondary reference state is an ideal gas at 1 bar. This

$$
p_{A} \rightarrow x_{A}p as p \rightarrow 0, \tag{2.41}
$$

where $p$ is the total gas pressure, $x_{A}$ is the mole fraction of A, and $x_{A}p$ is the partial pressure of gas A.

For solid solutions, such as alloys, we can represent the chemical potential of component A as

$$
\mu_{A} = \mu_{A}^{0} + RT \ln a_{A}, \tag{2.42}
$$

where the superscript 0 denotes pure A at the same temperature and pressure and where $a_{A}$ is the relative activity, given by

$$
a_{A} = \frac{\lambda_{A}}{\lambda_{A}^{0}} , \tag{2.43}
$$

where $\lambda_{A}$ is the absolute activity as in equation 2.14. The secondary reference state is pure A, yielding

$$
a_{A} \rightarrow 1 as x_{A} \rightarrow 1. \tag{2.44}
$$

## 2.4 CELL WITH SOLUTION OF UNIFORM CONCENTRATION

The cells discussed in this section are taken to contain a single electrolyte in a solution of uniform concentration throughout the cell. In most textbooks of physical chemistry, electrochemistry, or thermodynamics, a distinction is made between cells without transference (no concentration gradients) and cells with transference (concentration gradients are present in the electrolytic solution). As we shall see, this division is somewhat subjective, except for the simplest cells. The division rather depends upon whether we are willing to ignore the concentration gradients that do exist.

An example of a cell with the same solution throughout is a cell with two electrodes of the same metal dipping into the same solution of a salt of the metal. To be specific, consider the cell:

$$
\overset{\alpha}{\text{Pt}(s)} \;\middle|\; \overset{\beta}{\text{Li}(s)} \;\middle|\; \overset{\delta}{\text{LiCl in DMSO}} \;\middle|\; \overset{\epsilon}{\text{TlCl}(s)} \;\middle|\; \overset{\phi}{\text{Tl(Hg)}} \;\middle|\; \overset{\alpha'}{\text{Pt}(s)} \tag{2.45}
$$

Phase equilibrium among the several phases is described by equation 2.5, for example,

$$
\mu_{e-}^{\alpha} = \mu_{e-}^{\beta}, \tag{2.46}
$$

$$
\mu_{Cu2+}^{\beta} = \mu_{Cu2+}^{\delta}. \tag{2.47}
$$

Similarly, cupric ions are equilibrated between the solution $\delta$ and the electrode $\beta^{'}$, and electrons are equilibrated between the electrode $\beta^{'}$ and the platinum lead $\alpha^{'}$.

The procedure for relating the cell potential to the electrochemical potentials of the components is as follows. First, one draws a schematic of the cell, as shown in equation 2.45. We define the cell potential $U$ to be the potential of the right electrode minus the potential of the left electrode. This is equivalent to saying that the right electrode in our schematic is the working electrode and the left electrode is the reference electrode and is also equivalent to saying that one would measure $U$ in a laboratory by connecting the positive lead of a voltmeter to the right electrode and the negative lead to the left electrode (keeping in mind that depending on how one draws the schematic, i.e., connects the leads of the voltmeter, the voltmeter may read a positive or a negative value).

The cell potential is related to the electrochemical potentials of electrons in the leads by

$$
FU = z_{e-}F(\Phi^{\alpha} - \Phi^{\alpha'}) = \mu_{e-}^{\alpha} - \mu_{e-}^{\alpha'}. \tag{2.48}
$$

We then write out the reactions at each electrode. In this case, the reaction at both electrodes is

$$
Cu \rightleftharpoons Cu^{2+} + 2e^{-}. \tag{2.49}
$$

At equilibrium, these reactions result in a relationship among the electrochemical potentials:

$$
\mu_{Cu} = \mu_{Cu2+} + 2\mu_{e-}. \tag{2.50}
$$

Rearranging this equation allows one to obtain $\mu_{e-}$ in terms of the electrochemical potentials of the other components of the cell. One can then substitute these expressions into equation 2.48 to obtain the expression for the cell potential

$$
FU = \frac{1}{2} \mu_{Cu}^{\beta} - \frac{1}{2} \mu_{Cu}^{\beta'} - \frac{1}{2} \mu_{Cu2+}^{\delta} + \frac{1}{2} \mu_{Cu2+}^{\delta'}. \tag{2.51}
$$

If the electrolyte is uniform across the cell, then $\mu_{Cu2+}^{\delta} = \mu_{Cu2+}^{\delta'}$, and the expression for the cell potential

$$
FU = \frac{1}{2} \mu_{Cu}^{\beta} - \frac{1}{2} \mu_{Cu}^{\beta'}. \tag{2.52}
$$

For this simple cell, the electrodes are identical, and therefore the cell potential is zero. However, there are numerous examples of cells in which the electrodes, while both reacting with the same ion, are of different composition. For example, one could alloy the copper with another metal, resulting in a change in the cell potential. For the present analysis, we require that the alloying metal be inert in the cell, so that it serves only to alter the electrochemical potential of the copper. A cell of this type is

$$
\overset{\alpha}{\text{Pt}(s)} \;\middle|\; \overset{\beta}{\text{Pb}(s)} \;\middle|\; \overset{\delta}{\text{PbCl}_{2}\text{ in H}_{2}\text{O}} \;\middle|\; \overset{\epsilon}{\text{Pb(Hg)}} \;\middle|\; \overset{\alpha'}{\text{Pt}(s)} \tag{2.53}
$$

in which Pb(Hg) is a lead amalgam (alloy with mercury). Following the procedure given above, the cell potential is found to be

$$
FU = -F(\Phi^{\alpha} - \Phi^{\alpha'}) = \frac{1}{2} \mu_{Pb}^{\beta} - \frac{1}{2} \mu_{Pb}^{\epsilon}. \tag{2.54}
$$

This cell provides the means for determining the thermodynamic properties of lead amalgam as a function of the amalgam composition, the most common application for this type of cell.

Another type of cell with a uniform concentration has the form of equation 2.1, if one assumes that the solid salt is insoluble. For example, consider the system

$$
\overset{\alpha}{\text{Pt}(s)} \;\middle|\; \overset{\beta}{\text{Li}(s)} \;\middle|\; \overset{\delta}{\text{LiCl in DMSO}} \;\middle|\; \overset{\epsilon}{\text{TlCl}(s)} \;\middle|\; \overset{\phi}{\text{Tl(Hg)}} \;\middle|\; \overset{\alpha'}{\text{Pt}(s)} \tag{2.55}
$$

where the electrolytic solution is a solution of lithium chloride in the solvent dimethyl sulfoxide (DMSO), TlCl is a salt that is sparingly soluble in DMSO, and Tl(Hg) is a thallium amalgam. By sparingly soluble, we mean that the salt has a very small saturation concentration in the electrolyte. For the present, let us ignore even this small concentration and assume that the electrolyte consists only of LiCl in DMSO. Again, the procedure for obtaining the cell potential is as follows. The cell reactions

$$
Li \rightleftharpoons Li^{+} + e^{-} \tag{2.56}
$$

$$
Tl + Cl^{-} \rightleftharpoons TlCl + e^{-}. \tag{2.57}
$$

Then the electrochemical potentials of the electrons are given by

$$
\mu_{Li}^{\beta} = \mu_{Li+}^{\delta} + \mu_{e-}^{\alpha} \tag{2.58}
$$

$$
\mu_{Tl}^{\phi} + \mu_{Cl-}^{\delta} = \mu_{TlCl}^{\epsilon} + \mu_{e-}^{\alpha'}. \tag{2.59}
$$

The second statement is true because of the conditions of equilibrium among the phases:

$$
\mu_{Cl-}^{\delta} = \mu_{Cl-}^{\epsilon} and \mu_{Tl+}^{\epsilon} = \mu_{Tl+}^{\phi}. \tag{2.60}
$$

Substituting equations 2.58 and 2.59 into equation 2.48, we find

$$
FU = -F(\Phi^{\alpha} - \Phi^{\alpha'}) = \mu_{Li}^{\beta} - \mu_{Tl}^{\phi} + \mu_{TlCl}^{\epsilon} - \mu_{LiCl}^{\delta}, \tag{2.61}
$$

where we have used the identity $\mu_{Li+} + \mu_{Cl-} = \mu_{LiCl}$. Thus, the cell potential is related to the thermodynamic properties of neutral species, even though the phase equilibria were expressed in terms of charged species. This will always be true for cells that can be treated by thermodynamics alone. This type of cell, in which the overall cell reaction includes the electrolyte, can be used to study the thermodynamic properties of the electrolyte.

The above treatment assumes the electrolyte is of uniform composition. However, it is known that there will be thallous chloride in the solution, although the quantity will be small, and the presence of this added electrolyte will change the chemical potential of LiCl in the immediate vicinity of the thallium amalgam-thallous chloride electrode. One cannot allow the thallous chloride to saturate the entire solution because it will react spontaneously with the lithium metal. Thus, there must be a gradient of the concentration of TlCl and of the electrochemical potential of the chloride ion, and one can no longer assume that both electrodes are in contact with the same electrolytic solution. This picture can be represented as

$$
\overset{\alpha}{\text{Pt}(s), \text{H}_2(g)} \;\middle|\; \overset{\beta}{\text{HCl in H}_2\text{O}} \;\middle|\; \overset{\delta}{\text{Hg}_2\text{Cl}_2(s)} \;\middle|\; \overset{\epsilon}{\text{Hg}(l)} \;\middle|\; \overset{\alpha'}{\text{Pt}(s)} \tag{2.62}
$$

Here phase $\delta^{'}$ differs from phase $\delta$ due to the dissolved TlCl, and these are connected by a junction, or transition region, in which the concentration of thallous chloride varies with position.

The equilibria among phases $\delta^{'}, \epsilon$, and $\phi$ can now be written:

$$
\mu_{Cl-}^{\delta'} = \mu_{Cl-}^{\epsilon} and \mu_{Tl+}^{\delta'} = \mu_{Tl+}^{\epsilon} = \mu_{Tl+}^{\phi}. \tag{2.63}
$$

The solution $\delta^{'}$ will actually facilitate the equilibrium between the amalgam $\phi$ and the solid salt $\epsilon$. Instead of equation 2.61, we now obtain

$$
FU = \mu_{Li}^{\beta} - \mu_{Tl}^{\phi} + \mu_{TlCl}^{\epsilon} - \mu_{LiCl}^{\delta} + (\mu_{Cl-}^{\delta} - \mu_{Cl-}^{\delta'}). \tag{2.64}
$$

We see that this equation will be identical with equation 2.61 if we are willing to ignore the difference in electrochemical potential of the chloride ion between the solutions adjacent to the two electrodes. Thermodynamics alone does not provide the means for evaluating this difference since the junction region basically involves the irreversible process of diffusion and must be treated by the laws of transport in electrolytic solutions. For this system, in the absence of current, the gradient of the electrochemical potential of the chloride ion can be expressed in terms of the neutral salts, as discussed

$$
\nabla\mu_{Cl-} = t_{Li+}^{0}\nabla\mu_{LiCl} + t_{Tl+}^{0}\nabla\mu_{TlCl}, \tag{2.65}
$$

where $t_{i}^{0}$ is the transference number of species $i$ with respect to the solvent velocity. From this equation, we can perceive that the more insoluble the salt (here, TlCl), the smaller the value of $t_{Tl+}^{0}$ will be and the more nearly the same the solution will be throughout. Then equation 2.64 can be adequately approximated by equation 2.61.

The purpose of this section has been to illustrate how to apply the phase-equilibrium conditions of Section 2.1 to typical systems that involve an electrolytic solution of uniform composition throughout the cell. For the first two cases examined above (cells 2.45 and 2.53), the thermodynamic properties of the solution do not influence the cell potential. The third example (cell 2.55) can be used to study the thermodynamic properties of the electrolytic solution, although, if the TlCl is soluble, this cell does not belong in this section. The assessment of the errors involved in ignoring the concentration gradients in cells such as cell 2.62 is treated in Section 2.7.

The results of the previous examples can be applied to cells with additional solvent or salt species in solution at a uniform concentration under the following conditions:

1. The additional species changes the thermodynamic properties of the first electrolyte in solution, but it does not react with it to form a precipitate or evolve a gas, and it does not react spontaneously with the electrodes.

2. The additional species does not participate in the phase equilibria except to alter thermodynamic properties in the solution phase.

Such cells would provide information about how the chemical potential of the first salt is affected by the additive.

## 2.5 TRANSPORT PROCESSES IN JUNCTION REGIONS

The treatment of the open-circuit potentials of electrochemical cells involves first the description of phase equilibria between the electrodes and the solutions or solids adjacent to them (discussed briefly in Section 2.1) followed by a consideration of the junction regions that are likely to exist between the solutions adjacent to the electrodes. We have found, in the previous section, a need to treat such regions.

Equation 2.65 shows that evaluation of the cell potential requires evaluation of the gradient in chemical potential of a species across the electrolyte. To do this, we call upon an equation developed in Part C, transport processes in electrolytic solutions (see Section 12.7):

$$
\frac{F}{\kappa} 𝐢 = -\sum_{i} \frac{t_{i}^{0}}{z_{i}} \nabla\mu_{i}, \tag{2.66}
$$

where $i$ is the current density, $\kappa$ is the conductivity, $t_{i}^{0}$ is the transference number of species $i$ relative to the velocity of species 0, and $\nabla\mu_{i}$ is the gradient of the electrochemical potential of species $i$. This equation is derived from the laws of multicomponent diffusion and can be regarded as an extended form of Ohm’s law.

The species 0 whose velocity is used as a reference can be any species in the solution, but it is usually taken to be the solvent, if a solvent is evident. The sum in equation 2.66 includes any neutral species that might be present, and the ratio $t_{i}^{0} /z_{i}$ is not generally zero for a neutral species. However, $t_{i}^{0}$ and $t_{i}^{0} /z_{i}$ are always zero for the reference species, and this is one reason why it is convenient to choose the solvent for this reference.

Equation 2.66 applies, regardless of the number of species, including a solution that contains two or more neutral species. Consider for example the case of a solution of copper sulfate dissolved in a mixture of sucrose and water, with water as a reference. The right side of equation 2.66 will have 3 nonzero terms corresponding the cupric ions, sulfate ions, and sucrose. The term for sucrose is nonzero in spite of the fact that $z_{i}$ is zero; this is a situation where both the numerator and denominator formally approach zero but the ratio is finite. For the term corresponding to sucrose, it is convenient to replace the term $t_{i}^{0} /z_{i}$ in equation 2.66 by a transport number, $\tau_{i}^{0}$ . Note that the transport number of a neutral species is also defined relative a reference species. Nothing is gained by defining transport numbers for charged species.

In the treatment of the open-circuit potentials of electrochemical cells, the current density $i$ is supposed to be zero. However, its presence in equation 2.66 would aid in the assessment of the effects of those small currents that are unavoidable in the actual measurement of cell potentials. In this connection, and to give further insight into equation 2.66, we might note that it reduces to Ohm’s law in a medium of uniform composition. Then the variations in the electrochemical potentials can be expressed by equation 2.9, and we have

$$
𝐢 = -\kappa\nabla\Phi\sum_{i}t_{i}^{0} = -\kappa\nabla\Phi, \tag{2.67}
$$

the second equality following from the fact that the sum of the transference numbers of all species is equal to one.

To treat junction regions, it is convenient to rewrite equation 2.66 in the form

$$
\frac{1}{z_{n}} \nabla\mu_{n} = - \frac{F}{\kappa} 𝐢 - \sum_{i} \frac{t_{i}^{0}}{z_{i}} (\nabla\mu_{i} - \frac{z_{i}}{z_{n}} \nabla\mu_{n}) , \tag{2.68}
$$

where species $n$ can be any charged species in the solution. The combinations of electrochemical potentials in parentheses correspond to neutral combinations of species and hence are independent of the electrical state of the solution; these terms depend only on the spatial variation of the chemical composition of the medium (at uniform temperature and pressure). Hence, equation 2.68 permits the assessment of the variation of the electrochemical potential of one charged species in a region of nonuniform composition. In other words, the electrical states of different parts of a phase are related to each other because they are physically connected to each other. In a medium of uniform composition, this amounts to a determination of the ohmic potential drop; in a nonuniform medium, the variation of composition can also be accounted for.

For the solution of lithium chloride and thallous chloride in DMSO, considered in Section 2.4, equation 2.68 becomes equation 2.65 if species $n$ is taken to be the chloride ion and if the current density is zero. In practice, this equation must now be integrated across the junction region for known concentration profiles of TlCl and LiCl.

In this section, only one equation has been presented, one which is roughly equivalent to Ohm’s law. It is useful for assessing variations in electrical state across a junction region where the concentration profiles are known. It is not sufficient for the determination of these concentration profiles nor of the current density. These concentration profiles, which may change with time, are determined from the laws of diffusion and the method of forming the junction, topics that are beyond the scope of this section.

## 2.6 CELL WITH A SINGLE ELECTROLYTE OF VARYING CONCENTRATION

A cell in which the concentration of a single electrolyte varies with location in the cell is the simplest example of a so-called cell with transference. An example is

$$
\overset{\alpha}{\text{Pt}(s)} \;\middle|\; \overset{\beta}{\text{Ag}(s)} \;\middle|\; \overset{\delta}{\text{AgCl}(s)} \;\middle|\; \overset{\epsilon}{\text{HCl in H}_2\text{O}} \;\middle|\; \overset{\phi}{\text{Cl}_2(g), \text{Pt}(s)} \tag{2.69}
$$

in which the chemical composition of both platinum leads is identical, as is that of both lithium electrodes. This cell is also sometimes called a concentration cell. The concentration of LiCl in the $\delta$ phase is different from that in the $\epsilon$ phase. The transition region is one in which concentration gradients exist, as the concentration varies from that in the $\delta$ phase to that in the $\epsilon$ phase. This region is sometimes called a liquid junction. Diffusion across the transition region will gradually mix the two solutions, but the rate of diffusion can be slowed by using a porous separator or by placing the two solutions in separate compartments joined by a capillary tube (see Figure 1.9).

By means of the conditions of phase equilibrium (equation 2.5) and the definition of the potential difference between phases of identical composition (equation 2.9), the cell potential reduces to

$$
FU = -F(\Phi^{\alpha} - \Phi^{\alpha'}) = \mu_{Li+}^{\epsilon} - \mu_{Li+}^{\delta}. \tag{2.70}
$$

One can go no further in treating the cell by reversible thermodynamics since diffusion is present. Equation 2.68 can be applied to evaluate the difference of electrochemical potentials appearing in equation 2.70. If we take the current density to be zero and lithium ions to be species $n$, equation 2.68

$$
\nabla\mu_{Li+} = t_{Cl-}^{0}\nabla\mu_{LiCl}. \tag{2.71}
$$

This can be integrated across the junction region and the results substituted into equation 2.70 to yield

$$
FU = \int_{\delta}^{\epsilon} t_{Cl-}^{0} \frac{\partial\mu_{LiCl}}{\partial x} dx. \tag{2.72}
$$

In this particular case of a binary electrolyte, both $t_{Cl-}^{0}$ and $\mu_{LiCl}$ depend only on the concentration of LiCl, and the integral in equation 2.72 becomes independent of the detailed form of the concentration profile in the junction region:

$$
FU = \int_{\delta}^{\epsilon} t_{Cl-}^{0}d\mu_{LiCl} = \int_{\delta}^{\epsilon} t_{Cl-}^{0} \frac{d\mu_{LiCl}}{dm} dm. \tag{2.73}
$$

This equation is equivalent to the expressions that appear in most treatments of cells of the type considered here. However, the virtual passage of current used in most derivations has been avoided here because such derivations give the impression that reversible thermodynamics is sufficient to yield the cell potential. The potential difference in equation 2.73 should not be called a liquid-junction potential; rather it is the potential of a cell with a liquid junction.

Equation 2.73 can be generalized to metals and electrolytes with different charge numbers, with the

$$
FU = \int_{\delta}^{\epsilon} \frac{t_{-}^{0}}{z_{+}\nu_{+}} \frac{d\mu_{A}}{dm} dm, \tag{2.74}
$$

where A denotes the single electrolyte in the solution. The equilibria between the electrodes and the solutions are assumed to involve only cations, and the electrodes are assumed to be identical. This would include the copper sulfate concentration cell in Figure 1.9.

Upon introduction of activity coefficients by means of equation 2.28, equation 2.74 becomes

$$
FU = \nu RT \int_{\delta}^{\epsilon} \frac{t_{-}^{0}}{z_{+}\nu_{+}} (1 + \frac{dln\gamma_{+-}}{dlnm} ) d \ln m. \tag{2.75}
$$

If the concentration dependence of the transference number is ignored, we have the approximation

$$
U = \frac{\nu}{z_{+}\nu_{+}} \frac{RT}{F} t_{-}^{0}\ln \frac{(m\gamma_{+-})_{\epsilon}}{(m\gamma_{+-})_{\delta}} = \frac{\nu}{z_{+}\nu_{+}} \frac{RT}{F} t_{-}^{0}\ln \frac{(cf_{+-})_{\epsilon}}{(cf_{+-})_{\delta}} . \tag{2.76}
$$

The latter expression was the basis for the approximation in equation 1.34 for the potential of the copper concentration cell used as an example in Chapter 1.

Finally, one might generalize these results for an arbitrary electrode reaction with a solution of a single electrolyte A. Let the cell be represented as

$$
\overset{\alpha}{\text{Cu}(s)} \;\middle|\; \overset{\beta}{\text{CuSO}_4 \text{ in H}_2\text{O}} \;\middle|\; \overset{\text{transition}}{\text{region}} \;\middle|\; \overset{\delta}{\text{CuSO}_4 \text{ in H}_2\text{O}} \;\middle|\; \overset{\alpha'}{\text{Cu}(s)} \tag{2.77}
$$

where electrode $\beta$ is identical to electrode $\beta^{'}$. If the “electrodes” involve an additional gas phase or sparingly soluble salt, the chemical potentials of these neutral species are taken to be the same on both sides of the cell, and the solubilities are taken to be small enough that the solution can still be regarded as that of the electrolyte alone in the solvent.

A general electrode reaction can be expressed by equation 2.6, which we repeat here:

$$
\sum_{i} s_{i} M_{i}^{z_{i}} \rightarrow n e^{-}, \tag{2.78}
$$

where $s_{i}$ is the stoichiometric coefficient of species $i$ and $M_{i}$ is a symbol for the chemical formula of species $i$. A generalization of the formulas for phase equilibrium for this reaction is

$$
\sum_{i}s_{i}\mu_{i} = n\mu_{e-}, \tag{2.79}
$$

where superscripts for the appropriate phases in which the species exist should be added. Since the electrode phases have only neutral species, a charge balance based on equation 2.78 yields

$$
s_{+}z_{+} + s_{-}z_{-} = -n, \tag{2.80}
$$

and we see that the cations and anions of the electrolyte must be responsible for the electrons produced or consumed at the electrodes.

In this case, we choose to treat the cell by means of a reference electrode, perhaps imaginary, of the same kind as the main electrodes and that can be moved, together with its extraneous neutral phases, through the solution in the region between the electrodes. The variation of the potential of this electrode with position is given by the gradient of equation 2.79:

$$
s_{+}\nabla\mu_{+} + s_{-}\nabla\mu_{-} + s_{0}\nabla\mu_{0} = n\nabla\mu_{e-} = -nF\nabla\Phi, \tag{2.81}
$$

it being presumed that only the properties of the solution vary with position and that the solution contains only solvent, cation, and anion. Equation 2.68 allows us to relate variations of electrochemical potentials of ions to variations of the chemical potential of the electrolyte:

$$
\frac{1}{z_{+}} \nabla\mu_{+} = \frac{t_{-}^{0}}{z_{+}\nu_{+}} \nabla\mu_{A}. \tag{2.82}
$$

The Gibbs-Duhem equation 2.36 allows us to relate the variation of the chemical potential of the

$$
\nabla\mu_{0} + M_{0}m\nabla\mu_{A} = 0. \tag{2.83}
$$

Combination of equations 2.81 through 2.83 yields

$$
F\nabla\Phi = ( \frac{t_{-}^{0}}{z_{+}\nu_{+}} - \frac{s_{-}}{n\nu_{-}} + \frac{s_{0}M_{0}}{n} m) \nabla\mu_{A}. \tag{2.84}
$$

Integration across the junction region gives

$$
\begin{aligned} FU = -F(\Phi^{\alpha} - \Phi^{\alpha'}) &= \int_{\delta}^{\epsilon} \left( \frac{t_{-}^{0}}{z_{+}\nu_{+}} - \frac{s_{-}}{n\nu_{-}} + \frac{s_{0}M_{0}}{n} m \right) \frac{d\mu_{A}}{dm} dm \\ &= \nu RT \int_{\delta}^{\epsilon} \left( \frac{t_{-}^{0}}{z_{+}\nu_{+}} - \frac{s_{-}}{n\nu_{-}} + \frac{s_{0}M_{0}}{n} m \right) \left( 1 + \frac{d\ln\gamma_{+-}}{d\ln m} \right) d\ln m. \end{aligned} \tag{2.85}
$$

If $t_{-}^{0}$ is independent of concentration, this becomes

$$
\begin{aligned} FU &= \nu RT \left( \frac{t_{-}^{0}}{z_{+}\nu_{+}} - \frac{s_{-}}{n\nu_{-}} \right) \ln \frac{(m\gamma_{+-})_{\epsilon}}{(m\gamma_{+-})_{\delta}} \\ &\quad + \nu RT \frac{s_{0}M_{0}}{n} \int_{\delta}^{\epsilon} \left( 1 + \frac{d\ln\gamma_{+-}}{d\ln m} \right) dm. \end{aligned} \tag{2.86}
$$

In the case where the anion and the solvent do not participate in the electrode reaction, equation 2.85 is seen to coincide with equation 2.75.

We have given here, in various degrees of generality, a treatment of concentration cells, where the electrodes are identical but are placed in different solutions of a single electrolyte that are joined by a junction region where the concentration varies. The measured cell potential is found to depend not only on the thermodynamic properties but also on the transport properties of the solutions in the cell. Such cells are useful for determining the activity coefficient if the transference number is known and the transference number if the activity coefficient is known. Both types of determination are common practice.

Let us consider some additional examples. For the cell

$$
\overset{\alpha}{\text{Pt}(s), \text{H}_{2}(g)} \;\middle|\; \overset{\epsilon}{\text{HCl in H}_{2}\text{O}} \;\middle|\; \overset{\text{transition}}{\text{region}} \;\middle|\; \overset{\lambda}{\text{HCl in H}_{2}\text{O}} \;\middle|\; \overset{\alpha'}{\text{Pt}(s), \text{H}_{2}(g)}, \tag{2.87}
$$

the cell potential is

$$
\begin{aligned} FU = -F(\Phi^{\alpha} - \Phi^{\alpha'}) &= \frac{1}{2} RT \ln \frac{p_{\text{H}_{2}}^{\alpha}}{p_{\text{H}_{2}}^{\alpha'}} - \mu_{\text{H}^{+}}^{\epsilon} + \mu_{\text{H}^{+}}^{\lambda} \\ &= \frac{1}{2} RT \ln \frac{p_{\text{H}_{2}}^{\alpha}}{p_{\text{H}_{2}}^{\alpha'}} + \int_{\epsilon}^{\lambda} t_{\text{Cl}^{-}}^{0} d\mu_{\text{HCl}}. \end{aligned} \tag{2.88}
$$

This agrees with equation 2.73 if the partial pressure of hydrogen is the same near the two platinum electrodes.

If the hydrogen electrodes are replaced by silver-silver chloride electrodes, we have the cell

$$
\overset{\alpha}{\text{Pt}(s)} \;\middle|\; \overset{\beta}{\text{Ag}(s)} \;\middle|\; \overset{\delta}{\text{AgCl}(s)} \;\middle|\; \overset{\epsilon}{\text{HCl in H}_{2}\text{O}} \;\middle|\; \overset{\text{transition}}{\text{region}} \;\middle|\; \overset{\lambda}{\text{HCl in H}_{2}\text{O}} \;\middle|\; \overset{\delta'}{\text{AgCl}(s)} \;\middle|\; \overset{\beta'}{\text{Ag}(s)} \;\middle|\; \overset{\alpha'}{\text{Pt}(s)}, \tag{2.89}
$$

for which the cell potential is

$$
FU = -F(\Phi^{\alpha} - \Phi^{\alpha'}) = \mu_{Cl-}^{\epsilon} - \mu_{Cl-}^{\lambda} = \int_{\lambda}^{\epsilon} t_{H+}^{0}d\mu_{HCl} \tag{2.90}
$$

if the silver electrodes are identical and the solid silver chloride is the same on both sides of the cell. The potential of this cell is opposite in sign to that of the preceding cell and the magnitudes are quite different since $t_{H+}^{0} \approx$ 0.82, whereas $t_{Cl-}^{0} \approx$ 0.18. Equation 2.90 agrees with equation 2.85 if we use the values $s_{-} =$ 1, $s_{0} =$ 0, and $n =$ 1.

Finally, for the cell

$$
\overset{\alpha}{\text{Pt}(s)} \;\middle|\; \overset{\beta}{\text{Li}(s)} \;\middle|\; \overset{\delta}{\text{LiTFSI in PEO}} \;\middle|\; \overset{\text{transition}}{\text{region}} \;\middle|\; \overset{\epsilon}{\text{LiTFSI in PEO}} \;\middle|\; \overset{\beta'}{\text{Li}(s)} \;\middle|\; \overset{\alpha'}{\text{Pt}(s)} \tag{2.91}
$$

the reaction at the mercury-mercuric oxide electrodes is

$$
Hg + 2OH^{-} \rightarrow HgO + H_{2}O + 2e^{-}, \tag{2.92}
$$

$$
n = 2, s_{-} = 2, s_{0} = -1. \tag{2.93}
$$

Consequently, the cell potential is given by

$$
FU = -F(\Phi^{\alpha} - \Phi^{\alpha'}) = \int_{\lambda}^{\epsilon} (t_{K+}^{0} + \frac{1}{2} M_{0}m) d\mu_{KOH}. \tag{2.94}
$$

## 2.7 CELL WITH TWO ELECTROLYTES, ONE OF NEARLY UNIFORM

CONCENTRATION The purpose of this section is to show an approximate method for calculating the effect of a sparingly soluble salt on the cell potential. By making approximations for the dependence of transference numbers and activity coefficients on concentration, we can relate the potential of the cell to the solubility product for the sparingly soluble salt. An alternative, more straightforward treatment is given in Chapter 6.

The cells of this section have two electrolytes in solution: One of the electrolytes is of nearly uniform concentration throughout, while the concentration of the other varies with position in the cell. An example of this type of cell has been discussed in Section 2.4:

$$
\overset{\alpha}{\text{Pt}(s)} \;\middle|\; \overset{\beta}{\text{Li}(s)} \;\middle|\; \overset{\delta}{\text{LiCl in DMSO}} \;\middle|\; \overset{\text{transition}}{\text{region}} \;\middle|\; \overset{\delta'}{\text{LiCl, TlCl in DMSO}} \;\middle|\; \overset{\epsilon}{\text{TlCl}(s)} \;\middle|\; \overset{\phi}{\text{Tl(Hg)}} \;\middle|\; \overset{\alpha'}{\text{Pt}(s)} \tag{2.95}
$$

in which the transition region denotes the region of variable concentration of TlCl. The lithium chloride is of nearly uniform concentration, although its value may be changed slightly near the thallous chloride salt.

The potential of this cell was expressed as

$$
FU = \mu_{Li}^{\beta} - \mu_{Tl}^{\phi} + \mu_{TlCl}^{\epsilon} - \mu_{LiCl}^{\delta} + (\mu_{Cl-}^{\delta} - \mu_{Cl-}^{\delta'}). \tag{2.96}
$$

Just as for the cells of Section 2.6, this expression contains a difference in the electrochemical potential of an ionic species between two points in the solution. In this section, we consider cells for which this term can be regarded as a small error term in an expression that otherwise relates the cell potential to thermodynamic quantities, in contrast to Section 2.6, which described concentration cells for which the cell potential depended entirely on such a term. The estimation of these errors has been treated by Smyrl and Tobias,[5] whose development we follow here.

Equation 2.65, as repeated below,

$$
\nabla\mu_{Cl-} = t_{Li+}^{0}\nabla\mu_{LiCl} + t_{Tl+}^{0}\nabla\mu_{TlCl}, \tag{2.97}
$$

provides the means for assessing the magnitude of this difference. Thus,

$$
\mu_{Cl-}^{\delta} - \mu_{Cl-}^{\delta'} = \int_{\delta'}^{\delta} (t_{Li+}^{0} \frac{d\mu_{LiCl}}{dx} + t_{Tl+}^{0} \frac{d\mu_{TlCl}}{dx} ) dx. \tag{2.98}
$$

In contrast to the situation in Section 2.6, this integral cannot be evaluated exactly without knowledge of the detailed concentration profiles in the junction region since the transference numbers and chemical potentials depend on the concentrations of both LiCl and TlCl. Here we only want to assess the magnitude of a term that is usually neglected, and for this purpose we make approximations appropriate to dilute solutions and also take the mobilities of the ions to be equal.

For the transference numbers, these approximations become (see equation 11.9)

$$
t_{Li+}^{0} = \frac{m_{Li+}}{2m_{Cl-}} and t_{Tl+}^{0} = \frac{m_{Tl+}}{2m_{Cl-}} . \tag{2.99}
$$

From equation 2.23, the variations of the chemical potential of thallous chloride can be expressed as

$$
\nabla\mu_{TlCl} = RT\nabla \ln (m_{Tl+}m_{Cl-}\gamma_{TlCl}^{2}), \tag{2.100}
$$

and a similar expression applies to the lithium chloride. Substitution of these equations into equation 2.97

$$
\nabla\mu_{Cl-} = RT\nabla \ln m_{Cl-} + RT ( \frac{m_{Li+}}{m_{Cl-}} \nabla \ln \gamma_{LiCl} + \frac{m_{Tl+}}{m_{Cl-}} \nabla \ln \gamma_{TlCl}) . \tag{2.101}
$$

For dilute solutions, the Debye-Hückel limiting law can be used for the activity coefficients (see

$$
\ln \gamma_{LiCl} = \ln \gamma_{TlCl} = -\alpha I^{1/2} = -\alpha m_{Cl-}^{1/2}, \tag{2.102}
$$

where $\alpha$ is the Debye-Hückel constant, equal to 1.176 and 2.57 $kg^{1/2}/mol^{1/2}$ for water and DMSO,[5] respectively, at $25^\circ\text{C}$. In the Debye-Hückel approximation, the activity coefficients are the same for electrolytes of the same charge type and depend only on the ionic strength $I$, which here is equal to $m_{Cl-}$.

Equation 2.101 now becomes

$$
\nabla\mu_{Cl-} = RT\nabla \ln m_{Cl-} - \alpha RT\nabla m_{Cl-}^{1/2}, \tag{2.103}
$$

and integration allows us to write equation 2.98 as

$$
\mu_{Cl-}^{\delta} - \mu_{Cl-}^{\delta'} = -RT \ln \frac{m_{Cl-}^{\delta'}}{m_{LiCl}^{\delta}} + \alpha RT [(m_{Cl-}^{\delta'})^{1/2} - (m_{LiCl}^{\delta})^{1/2}]. \tag{2.104}
$$

In order to measure activity coefficients and standard cell potentials by using cells of this type, one makes measurements at low concentrations of LiCl and extrapolates to infinite dilution of this electrolyte, thereby establishing the reference state given by equation 2.18. These measurements at low concentrations of LiCl are, therefore, the most important thermodynamically and are also the measurements that are most subject to errors from liquid-junctions such as treated here. We can approximate the concentration change from solution $\delta$ to $\delta^{'}$ as

$$
m_{Cl-}^{\delta'} - m_{LiCl}^{\delta} \approx m_{Tl+}^{\delta'} = \frac{K_{sp}}{m_{Cl-}^{\delta'}} \tag{2.105}
$$

where $K_{sp}$ is the solubility product of thallous chloride. For the corresponding uncertainty in the measured cell potential to be less than 10 $\mu V$ for $m = 10^{-3}$ mol/kg, the solubility product of the sparingly soluble salt must be less than about 4 $\times 10^{-10} (mol/kg)^{2}$.

Another cell of this type, in aqueous solution, is

$$
\overset{\alpha}{\text{Pt}(s), \text{H}_2(g)} \;\middle|\; \overset{\beta}{\text{HCl in H}_2\text{O}} \;\middle|\; \overset{\text{transition}}{\text{region}} \;\middle|\; \overset{\delta}{\text{HCl and AgCl in H}_2\text{O}} \;\middle|\; \overset{\epsilon}{\text{AgCl}(s)} \;\middle|\; \overset{\lambda}{\text{Ag}(s)} \;\middle|\; \overset{\alpha'}{\text{Pt}(s)} \tag{2.106}
$$

where solutions $\beta$ and $\delta$ are different primarily because solution $\delta$ is saturated with silver chloride. The expression for the cell potential is

$$
FU = -F(\Phi^{\alpha} - \Phi^{\alpha'}) = \frac{1}{2} \mu_{H2}^{\alpha} - \mu_{HCl}^{\beta} - \mu_{Ag}^{\lambda} + \mu_{AgCl}^{\epsilon} + (\mu_{Cl-}^{\beta} - \mu_{Cl-}^{\delta}). \tag{2.107}
$$

Table 2.1 gives values of $(\mu_{Cl-}^{\beta} - \mu_{Cl-}^{\delta})/F$ for $K_{sp} = 10^{-10}(mol/kg)^{2}$, calculated by a method[6] to be outlined in Section 6.5. Values obtained from equations 2.104 and 2.105 are given for comparison. From Table 2.1, one can see that the effect of the sparingly soluble salt on the cell potential becomes significant when the bulk concentration of the electrolyte is of the same order of magnitude as the square root of the solubility product.

The effect of the sparingly soluble salt on the cell potential, treated above, was ignored for some of the cells in Section 2.6, specifically cells 2.89 and 2.91.

Under the classification of this section, cells with two electrolytes, one of nearly uniform concentration, we could logically include cells with an inert electrolyte of nearly uniform concentration, where $^a$From equations 2.104 and 2.105 for $K_{\text{sp}} = 10^{-10}\text{ (mol/kg)}^2$.

Table 2.1 Effect of solubility of silver chloride for decreasing values of bulk HCl concentration

| $m$ ($\text{mol/kg}$) | $m_{\text{Cl}^-}^\delta / m_{\text{Cl}^-}^\beta$ | $(\mu_{\text{Cl}^-}^\beta - \mu_{\text{Cl}^-}^\delta)/F$ ($\text{mV}$) Calculated | $(\mu_{\text{Cl}^-}^\beta - \mu_{\text{Cl}^-}^\delta)/F$ ($\text{mV}$) Formula$^a$ |
| :--- | :---: | :---: | :---: |
| $10^{-4}$ | $1.00961$ | $-0.226$ | $-0.252$ |
| $5 \times 10^{-5}$ | $1.0392$ | $-0.914$ | $-0.967$ |
| $2 \times 10^{-5}$ | $1.200$ | $-4.32$ | $-4.82$ |
| $10^{-5}$ | $1.604$ | $-11.22$ | $-12.34$ |
| $5 \times 10^{-6}$ | $2.539$ | $-22.16$ | $-24.13$ |
| $2 \times 10^{-6}$ | $5.499$ | $-40.58$ | $-43.86$ |

the species that react at the electrodes are present at much smaller concentrations. An example is

$$
\overset{\alpha}{\text{Pt}(s)} \;\middle|\; \overset{\beta}{\text{Na(Hg)}} \;\middle|\; \overset{\delta}{\text{NaNO}_3, \text{KNO}_3 \text{ in H}_2\text{O}} \;\middle|\; \overset{\text{transition}}{\text{region}} \;\middle|\; \overset{\epsilon}{\text{AgNO}_3, \text{KNO}_3 \text{ in H}_2\text{O}} \;\middle|\; \overset{\chi}{\text{Ag}(s)} \;\middle|\; \overset{\alpha'}{\text{Pt}(s)} \tag{2.108}
$$

in which $KNO_{3}$ is present throughout the cell at the same, or nearly the same, concentration. The transition region contains concentration gradients of both $NaNO_{3}$ and $AgNO_{3}$. The cell potential can be expressed as

$$
\begin{aligned} FU &= -F(\Phi^{\alpha} - \Phi^{\alpha'}) \\ &= \mu_{\text{Na}}^{\beta} - \mu_{\text{NaNO}_{3}}^{\delta} - \mu_{\text{Ag}}^{\chi} + \mu_{\text{AgNO}_{3}}^{\epsilon} + (\mu_{\text{NO}_{3}^{-}}^{\delta} - \mu_{\text{NO}_{3}^{-}}^{\epsilon}), \end{aligned} \tag{2.109}
$$

on the assumption that $KNO_{3}$ is not involved in the phase equilibria at the electrodes, except to alter the chemical potentials of the other electrolytes in the solution.

With the same approximations used above, we can write

$$
\begin{aligned} FU &= \mu_{\text{Na}}^{\beta} - \mu_{\text{Ag}}^{\chi} + RT \ln \frac{\lambda_{\text{Ag}^{+}}^{\theta}}{\lambda_{\text{Na}^{+}}^{\theta}} + RT \ln \frac{m_{\text{Ag}^{+}}^{\epsilon}}{m_{\text{Na}^{+}}^{\delta}} \\ &\quad - \alpha RT \left[ (m_{\text{NO}_{3}^{-}}^{\epsilon})^{1/2} - (m_{\text{NO}_{3}^{-}}^{\delta})^{1/2} \right]. \end{aligned} \tag{2.110}
$$

Variations in the cell potential are thus due primarily to changes in the concentrations of silver and sodium ions. If the ionic strength is reasonably uniform, the last term, related to activity-coefficient corrections, can be ignored. We notice that the ratio $\lambda_{Ag+}^{\theta}/\lambda_{Na+}^{\theta}$ is uniquely determined according to the considerations of Section 2.3.

When activity coefficients are ignored, equation 2.110 is a form of the so-called Nernst equation, relating cell potentials to the logarithms of ionic concentrations (see equation 1.8). It is frequently written in terms of molar concentrations. The Nernst equation can be used when there is an excess of inert electrolyte of nearly uniform concentration and the reactant species are present at much smaller concentrations. The assessment of the errors involved is considered again in Chapter 6.

We have seen that cell potentials frequently depend upon the transport properties of the electrolytic solutions as well as the thermodynamic properties, and they also depend upon the detailed form of the concentration profiles in the junction region. Under certain conditions, such as those considered in this section, approximations can be introduced so that the cell potential is expressed in terms of thermodynamic properties alone. Whether these approximations are sufficiently accurate depends on the intended application.

## 2.8 CELL WITH TWO ELECTROLYTES, BOTH OF VARYING CONCENTRATION

Cells of this type may still be divided into two groups according to whether the two electrolytes have an ion in common. A cell with a junction between solutions of $CuSO_{4}$ and $ZnSO_{4}$ is an example where there is a common ion; a junction between NaCl and $HClO_{4}$ is an example where there is not. The former class is discussed first.

Consider the cell

$$
\overset{\alpha}{\text{Pt}(s)} \;\middle|\; \overset{\beta}{\text{Hg}(l)} \;\middle|\; \overset{\delta}{\text{Hg}_2\text{Cl}_2(s)} \;\middle|\; \overset{\epsilon}{\text{HCl in H}_2\text{O}} \;\middle|\; \overset{\text{transition}}{\text{region}} \;\middle|\; \overset{\phi}{\text{KCl in H}_2\text{O}} \;\middle|\; \overset{\delta'}{\text{Hg}_2\text{Cl}_2(s)} \;\middle|\; \overset{\beta'}{\text{Hg}(l)} \;\middle|\; \overset{\alpha'}{\text{Pt}(s)} \tag{2.111}
$$

for which the cell potential is

$$
FU = -F(\Phi^{\alpha} - \Phi^{\alpha'}) = \mu_{Cl-}^{\epsilon} - \mu_{Cl-}^{\lambda}. \tag{2.112}
$$

For the present analysis, we ignore the small solubility of AgCl, which was treated in Section 2.7. Integration of equation 2.68 for this case gives

$$
\mu_{Cl-}^{\epsilon} - \mu_{Cl-}^{\lambda} = \int_{\lambda}^{\epsilon} (t_{H+}^{0} \frac{\partial\mu_{HCl}}{\partial x} + t_{K+}^{0} \frac{\partial\mu_{KCl}}{\partial x} ) dx. \tag{2.113}
$$

Here, as with equation 2.98, and in contrast to equation 2.72, the integral depends on the detailed form of the concentration profiles in the junction region. The evaluation of this integral is considered in Chapter 6 in a manner that is more accurate than that used in Section 2.7.

We should also like to know how to treat the potentials of cells containing two electrolytes of varying concentration but with no common ion. Such a cell is

$$
\overset{\alpha}{\text{Pt}(s), \text{H}_{2}(g)} \;\middle|\; \overset{\beta}{\text{HClO}_{4}\text{ in H}_{2}\text{O}} \;\middle|\; \overset{\text{transition}}{\text{region}} \;\middle|\; \overset{\delta}{\text{NaCl in H}_{2}\text{O}} \;\middle|\; \overset{\epsilon}{\text{AgCl}(s)} \;\middle|\; \overset{\lambda}{\text{Ag}(s)} \;\middle|\; \overset{\alpha'}{\text{Pt}(s)}. \tag{2.114}
$$

The transition region contains the solutions that vary in composition from $\beta$ to $\delta$. From the conditions of phase equilibria at the electrodes and the definitions of the chemical potentials of neutral species, the cell potential can be written

$$
FU = -F(\Phi^{\alpha} - \Phi^{\alpha'}) = \frac{1}{2} \mu_{H2}^{\alpha} - \mu_{Ag}^{\lambda} + \mu_{AgCl}^{\epsilon} - (\mu_{H+}^{\beta} + \mu_{Cl-}^{\delta}). \tag{2.115}
$$

The cell potential is again related to the thermodynamic properties of electrically neutral components, but a new term has appeared. Instead of the difference of electrochemical potential of a single ion between the two solutions, there is now a combination of electrochemical potentials of two ions. One way to analyze this more complicated situation is to select an intermediate point $I$ in the junction where both ions are present. If the concentration profiles are known, equation 2.68 can be used to evaluate the differences $\mu_{H+}^{\beta} - \mu_{H+}^{I}$ and $\mu_{Cl-}^{\delta} - \mu_{Cl-}^{I}$. The cell potential can then be written

$$
FU = \frac{1}{2} \mu_{H2}^{\alpha} - \mu_{Ag}^{\lambda} + \mu_{AgCl}^{\epsilon} - (\mu_{H+}^{\beta} - \mu_{H+}^{I}) - (\mu_{Cl-}^{\delta} - \mu_{Cl-}^{I}) - \mu_{HCl}^{I}. \tag{2.116}
$$

The last term, $\mu_{HCl}^{I}$, can be evaluated if the activity coefficient of HCl is known for the solution of $HClO_{4}$ and NaCl at the point $I$. The cell potential is, of course, independent of the choice of the location of $I$ within the transition region.

Although none of the examples is carried through here, it should be apparent that the potential of such cells can, in principle, be treated. The concentration profiles are determined from the laws of diffusion and the method of forming the junction. The expression for the cell potential will involve the difference in electrochemical potential of an ion or of two different ions in different solutions, and this difference can be evaluated from equation 2.68, perhaps with the selection of an intermediate point, because the solutions are connected to each other through the junction. The development is brought to fruition in Chapter 6.

## 2.9 LITHIUM-LITHIUM CELL WITH TWO POLYMER ELECTROLYTES

While we have focused on platinum electrodes and aqueous electrolytes, the concepts described above apply to different kinds of electrolytes such as lithium salts mixed with either cyclic carbonates or polymers. The carbonate-based electrolytes are used in rechargeable lithium-ion batteries while polymer-based electrolytes are being developed for future generations of rechargeable batteries. A popular polymer electrolyte system is a mixture of lithium bis(trifluoromethanesulfonyl)imide (LiTFSI) and poly(ethylene oxide) (PEO).[7,8] Mixtures of LiTFSI and linear PEO chains in the rubbery state are liquids with long relaxation times; they can thus appear solid-like on short time scales. If the PEO chains are crosslinked, then diffusion of the chains on length scales larger than the distance between crosslinks (typically on the 10-nm length scale) is forbidden, and one obtains a soft solid. Shown below is a cell wherein two LiTFSI/PEO mixtures with different molalities, $m_{r}$ and $m$, are brought in contact with each other at constant $T$ and $p$.

$$
FU = \frac{1}{2}\mu_{\text{H}_2}^\alpha - \mu_{\text{Ag}}^\lambda + \mu_{\text{AgCl}}^\epsilon - \mu_{\text{H}^+}^\beta - \mu_{\text{Cl}^-}^\delta + \int_{\beta}^{\delta} \sum_i \frac{t_i^0}{z_i} \nabla \mu_i \cdot d\mathbf{x} \tag{2.117}
$$

Such a cell is shown schematically in Figure 2.2a. As soon as the phases $\epsilon$ and $\lambda$ are brought into contact, diffusion of salt across the boundary leads to the development of a transition region. At long times, the concentrations of the electrolytes $\epsilon$ and $\lambda$ will approach each other, and $U$ will be zero. The time scale on which this equilibrium configuration is obtained will depend on the size of the phases $\epsilon$ and $\lambda$ (diffusion length), the nature of the PEO chains (length and whether or not they are crosslinked), and salt concentration. At early times, the transition region will be confined to the middle of the cell and will not reach either electrode. Under these conditions, the cell potential is given by equation 2.75 applied to univalent salts

![Figure 2.2: (a) Schematic of a concentration cell with two lithium electrodes and a junction between two polymer electrolytes with different salt concentrations (molalities) in contact with each other. (b) Open-circuit potential U, as a function of molality m, of PEO/LiTFSI, with a reference molality of 1.36 mol/kg, measured before diffusion substantially changes the electrolyte concentration at the electrodes.](images/Figure_2_2.png)

$$
FU = -F(\Phi^{\alpha} - \Phi^{\alpha'}) = 2RT \int_{mr}^{m} t_{-}^{0}(1 + \frac{dln\gamma_{+-}}{dlnm} ) d \ln m. \tag{2.118}
$$

In the simple case where $t_{-}^{0}$ is a known constant, measurements of $U$ as a function of $m$, keeping $m_{r}$ fixed, may be used to determine the dependence of $\gamma_{+-}$ on the salt concentration. This is often not the case, and the differential form of equation 2.118 must be used to interpret $U$ versus $m$ data:

$$
\frac{dU}{dlnm} = \frac{2RTt_{-}^{0}}{F} (1 + \frac{dln\gamma_{+-}}{dlnm} ) , \tag{2.119}
$$

where the $U$ data must be augmented by other measurements to enable the determination of the dependences of both $\gamma_{+-}$ and $t_{-}^{0}$ on salt concentration.[9]

Data obtained from a concentration cell containing PEO (molar mass $=$ 5 kg/mol)/LiTFSI mixtures, with $m_{r} =$ 1.36 mol/kg, are shown in a plot of $U$ versus $m$ in Figure 2.2b.[10,11] We revisit this data set and additional characterization of this electrolyte in Section 14.3.

## 2.10 STANDARD CELL POTENTIAL AND ACTIVITY COEFFICIENTS

Uses for Different Types of Cells We have described four types of cells. The first is of the form of cell 2.45, in which the electrolyte is uniform and the net cell reaction does not involve the electrolyte. The potential of this cell depends on the electrochemical potentials of the components of the electrodes but is independent of the nature or concentration of the electrolyte. Such a cell can be used to obtain thermodynamic data on the electrode materials.

The second is of the form of cell 2.55, in which there is still a uniform electrolyte (assuming the TlCl to be insoluble) but in which the overall cell reaction does involve the electrolyte. For example, for the case of cell 2.55, $Li^{+}$ reacts at the left electrode, whereas $Cl^{-}$ reacts at the right electrode. The potential of this cell depends on the electrochemical potentials both of the electrode materials and of the components of the electrolytic solution. If the thermodynamic properties of the electrode materials are already known, then a cell of this type can be used to measure the chemical potential of the salt in the electrolyte. If nonreactive salts or solvents are mixed into the electrolyte, then this cell can be used to see how the activity coefficient of the reacting salt depends on the presence of other additives in solution.

The third cell is called a concentration cell, and an example is cell 2.69. In a concentration cell, the electrodes are identical, the electrolyte consists of a single salt in a single solvent, and the concentration of the electrolyte is different next to each electrode. The potential of a concentration cell is independent of the nature of the electrodes and depends on the electrochemical potential of the salt in solution and on the transference number. For a binary electrolyte, the cell potential is independent of the shape of the concentration profile across the cell. If the activity coefficient is already known, for example, from cells of type 2.55 or vapor-pressure measurements, then cells of type 2.69 can be used to obtain the transference number. Alternatively, if the transference number is known from moving-boundary or Hittorf measurements, then the concentration cell can be used to obtain the activity coefficient. The latter procedure is particularly useful in dilute solutions where the transference numbers may be well known and are relatively independent of concentration.

The fourth cell contains two salts nonuniformly distributed across the electrolyte. These cells are less useful for determining thermodynamic properties. The cells discussed in Section 2.7, in which one salt is present in very small concentrations next to one of the electrodes, still will be useful for the determination of thermodynamic properties if the error in the estimation of the transport-related effects can be made sufficiently small. The potential of cells with multicomponent electrolytes with concentration gradients can be computed given knowledge of the composition profile and the dependence of the activity coefficients and transference numbers on composition.

Standard Cell Potential In general, cell potentials depend on the components of the electrodes and electrolyte, the concentration of those components present in mixtures, and the transference number of the electrolyte (for cells with concentration gradients). Rather than tabulating the cell potential of every pair of electrodes in electrolytes of every possible concentration, it is convention to report the data in two parts, a standard cell potential, which is independent of concentration, and an activity coefficient, which describes how $\mu_{i}$ depends on concentration, relative to some idealized dependence.

For example, for the cell 2.55 the potential is expressed as

$$
FU = \mu_{Li}^{\beta} - \mu_{Tl}^{\phi} + \mu_{TlCl}^{\epsilon} - \mu_{LiCl}^{\delta}. \tag{2.120}
$$

By means of equation 2.28, this can be written as

$$
FU = FU^{\theta} - 2RT \ln (m_{LiCl}^{\delta} \gamma_{LiCl}^{\delta}) - RT \ln a_{Tl}^{\phi}, \tag{2.121}
$$

where the relative activity of thallium in the thallium amalgam is given by equation 2.43 and where the standard cell potential is given by

$$
FU^{\theta} = \mu_{Li}^{0} - \mu_{Tl}^{0} + \mu_{TlCl}^{0} - RT \ln \lambda_{LiCl}^{\theta}. \tag{2.122}
$$

To measure $U^{\theta}$, one could measure $U$ at some concentration of the electrolyte and of the amalgam. Then $U^{\theta}$ can be found from

$$
FU^{\theta} = FU + 2RT \ln (m_{LiCl}^{\delta} \gamma_{LiCl}^{\delta}) + RT \ln a_{Tl}^{\phi}, \tag{2.123}
$$

if $\gamma_{+-}(m)$ and $a_{Tl}$ are already known. $U^{\theta}$ depends only on the temperature, pressure, and the components of the cell. If one has defined the activity coefficients consistently, then $U^{\theta}$ will be independent of the concentration of the solution in which $U$ was measured. However, the values of $\gamma_{LiCl}$ and $\lambda_{LiCl}^{\theta}$ depend on the choice of secondary reference state, although the product $\gamma_{+-}\lambda_{A}^{\theta}$ is independent of this choice. Since $U^{\theta}$ includes $\lambda_{A}^{\theta}$, then $U^{\theta}$ will depend on the choice of secondary reference state, and this choice must be specified when tabulating values of $U^{\theta}$. In addition, since $\lambda_{A}^{\theta}$ has units of inverse molality, $U^{\theta}$ will depend on the choice of concentration units. The usual convention is to express $\lambda_{A}^{\theta}$ in kg/mol, and thus $m$ should have units of mol/kg.

Values of the activity coefficient can be obtained experimentally by specifying its value to be 1 at the secondary reference state and then measuring how the chemical potential changes as the concentration is varied from the secondary reference concentration. The reference state used for liquid solutions is expressed by equation 2.18, even though this reference state is difficult to apply experimentally. These difficulties are associated with the larger relative effect of impurities in dilute solutions, inaccuracies in the determination of the salt concentration at low concentrations, the rapid variation of the activity coefficient with concentration in dilute solutions, and the effect of the solubility of the thallous chloride, which can become significant in dilute solutions. Nevertheless, this reference state is used because no other logical possibility presents itself. It has the advantage that the reference state is essentially the same for all the solute species, and activity-coefficient expressions for multicomponent solutions are thereby simplified.

The method of applying the secondary reference state 2.18 to the cells above is considered again in Chapter 4 after discussion of the behavior of activity coefficients in dilute solutions. One wants to extrapolate to infinite dilution in a way that provides the greatest accuracy.

$U^{\theta}$ and $\gamma_{+-}$ can also be determined by specifying $U^{\theta}$ and $\gamma_{+-}$ for a particular thermodynamic state of the system and then determining the value of $\gamma$ in other states by potential measurements and the use of equation 2.121. Data for $\mu_{A}^{0}$ can also be obtained by thermochemical methods, such as by measuring the enthalpy and entropy change upon reaction of elements to form a compound (see Section 2.11).

For the cell 2.114, the cell potential can be written

$$
\begin{aligned} FU &= FU^{\theta} + \frac{1}{2} RT \ln p_{\text{H}_{2}}^{\alpha} - (\mu_{\text{H}^{+}}^{\beta} - \mu_{\text{H}^{+}}^{I}) - (\mu_{\text{Cl}^{-}}^{\delta} - \mu_{\text{Cl}^{-}}^{I}) \\ &\quad - RT \ln \left[ m_{\text{H}^{+}}^{I} m_{\text{Cl}^{-}}^{I} (\gamma_{\text{HCl}}^{I})^{2} \right], \end{aligned} \tag{2.124}
$$

where the standard cell potential is

$$
FU^{\theta} = \frac{1}{2} \mu_{H2}^{*} - \mu_{Ag}^{0} + \mu_{AgCl}^{0} - 2RT \ln \lambda_{HCl}^{\theta} \tag{2.125}
$$

and where $p_{H2}$ is the fugacity of hydrogen (see equation 2.40). The standard cell potential is a collection of thermodynamic quantities, independent of the concentrations in the cell, and also equal to the standard cell potential of cell 2.106. However, in this case, the nonthermodynamic terms in equation 2.124 are not negligible; they are difficult to evaluate accurately because they require a knowledge of transference numbers and activity coefficients in multicomponent solutions of moderate concentration, as well as a knowledge of how the junction was formed.

As the above example demonstrates, the cells of Section 2.8 are not particularly useful for the precise determination of thermodynamic or transport properties of solutions, or of standard cell potentials. Cell 2.106 will yield the same standard cell potential as cell 2.114 but with less uncertainty. Cells such as those treated in Section 2.8 are encountered in practice, and prediction of their potentials is more a test of our ability to treat junction regions. Tabulated values of standard cell potentials, as well as activity coefficients and transference numbers, do find application in this endeavor.

In compiling the standard cell potentials of many cells, it is desirable to tabulate as few details as possible without being ambiguous. Of $n$ possible electrodes, one can make measurements $on_{2}^{1}n(n -$ 1) different combinations of these electrodes taken two at a time. Only $n$ -1 of these combinations are independent, and the others can be obtained by appropriate addition and subtraction of the $n$ -1 independent combinations. Hence, one can report the standard cell potentials of $n$ -1 possible electrodes against the other possible electrode, and the standard cell potential of other combinations can be obtained from these.

By convention, the hydrogen electrode is used for this reference point. Table 2.2 gives values for selected standard electrode potentials in aqueous electrolytes relative to the hydrogen electrode. To emphasize the thermodynamic nature of these quantities, the explicit expressions in terms of chemical potentials in the secondary reference states are also given. A number of remarks can be made about the entries in Table 2.2.

The sign convention gives the standard potential of the electrode of interest relative to the hydrogen electrode; that is, one reports $\Phi_{electrode} - \Phi_{H2|H+}$. The expression for the standard electrode potential involves only those species that are involved in the overall cell reaction. For entry 15, the overall cell reaction is the electrolysis of water and involves no ions at all. The chemical potentials with a superscript 0 denote elements or compounds in the pure state. The values of $\lambda_{i}^{\theta}$ depend on the extrapolation to $^a\lambda_i^\theta$ must be expressed in $\text{kg/mol}$. The superscript $0$ denotes the pure element or compound at $25^\circ\text{C}$ and $1\text{ atm}$. The superscript $*$ denotes the chemical potential of gases in an ideal standard state (see Problem 2.14).

Table 2.2 Selected standard electrode potentials referred to the hydrogen electrode in aqueous solutions at $25^\circ\text{C}$

| No. | Reaction | $FU^{\theta\,a}$ | $U^\theta$ ($\text{V}$) |
| :---: | :--- | :--- | :---: |
| 1 | $\text{K} \rightarrow \text{K}^+ + \text{e}^-$ | $\frac{1}{2}\mu_{\text{H}_2}^* - \mu_{\text{K}}^0 + RT\ln(\lambda_{\text{K}^+}^\theta / \lambda_{\text{H}^+}^\theta)$ | $-2.925$ |
| 2 | $\text{Pb} + \text{SO}_4^{2-} \rightarrow \text{PbSO}_4 + 2\text{e}^-$ | $\frac{1}{2}(\mu_{\text{H}_2}^* + \mu_{\text{PbSO}_4}^0 - \mu_{\text{Pb}}^0) - \frac{1}{2}RT\ln[(\lambda_{\text{H}^+}^\theta)^2 \lambda_{\text{SO}_4^{2-}}^\theta]$ | $-0.356$ |
| 3 | $\text{Pb} \rightarrow \text{Pb}^{2+} + 2\text{e}^-$ | $\frac{1}{2}\mu_{\text{H}_2}^* - \frac{1}{2}\mu_{\text{Pb}}^0 + \frac{1}{2}RT\ln[\lambda_{\text{Pb}^{2+}}^\theta / (\lambda_{\text{H}^+}^\theta)^2]$ | $-0.126$ |
| 4 | $\text{H}_2 \rightarrow 2\text{H}^+ + 2\text{e}^-$ | — | $0$ |
| 5 | $\text{Hg} + 2\text{OH}^- \rightarrow \text{HgO} + \text{H}_2\text{O} + 2\text{e}^-$ | $\frac{1}{2}(\mu_{\text{H}_2}^* + \mu_{\text{HgO}}^0 + \mu_{\text{H}_2\text{O}}^0 - \mu_{\text{Hg}}^0) - RT\ln(\lambda_{\text{H}^+}^\theta \lambda_{\text{OH}^-}^\theta)$ | $0.098$ |
| 6 | $\text{Cu}^+ \rightarrow \text{Cu}^{2+} + \text{e}^-$ | $\frac{1}{2}\mu_{\text{H}_2}^* + RT\ln[\lambda_{\text{Cu}^{2+}}^\theta / (\lambda_{\text{H}^+}^\theta \lambda_{\text{Cu}^+}^\theta)]$ | $0.153$ |
| 7 | $\text{Ag} + \text{Cl}^- \rightarrow \text{AgCl} + \text{e}^-$ | $\frac{1}{2}\mu_{\text{H}_2}^* + \mu_{\text{AgCl}}^0 - \mu_{\text{Ag}}^0 - RT\ln(\lambda_{\text{H}^+}^\theta \lambda_{\text{Cl}^-}^\theta)$ | $0.222$ |
| 8 | $\text{Cu} \rightarrow \text{Cu}^{2+} + 2\text{e}^-$ | $\frac{1}{2}\mu_{\text{H}_2}^* - \frac{1}{2}\mu_{\text{Cu}}^0 + \frac{1}{2}RT\ln[\lambda_{\text{Cu}^{2+}}^\theta / (\lambda_{\text{H}^+}^\theta)^2]$ | $0.337$ |
| 9 | $4\text{OH}^- \rightarrow \text{O}_2 + 2\text{H}_2\text{O} + 4\text{e}^-$ | $\frac{1}{2}\mu_{\text{H}_2}^* + \frac{1}{4}\mu_{\text{O}_2}^* + \frac{1}{2}\mu_{\text{H}_2\text{O}}^0 - RT\ln(\lambda_{\text{H}^+}^\theta \lambda_{\text{OH}^-}^\theta)$ | $0.401$ |
| 10 | $\text{Cu} \rightarrow \text{Cu}^+ + \text{e}^-$ | $\frac{1}{2}\mu_{\text{H}_2}^* - \mu_{\text{Cu}}^0 + RT\ln(\lambda_{\text{Cu}^+}^\theta / \lambda_{\text{H}^+}^\theta)$ | $0.521$ |
| 11 | $2\text{I}^- \rightarrow \text{I}_2(s) + 2\text{e}^-$ | $\frac{1}{2}\mu_{\text{H}_2}^* + \frac{1}{2}\mu_{\text{I}_2}^0 - RT\ln(\lambda_{\text{H}^+}^\theta \lambda_{\text{I}^-}^\theta)$ | $0.5355$ |
| 12 | $3\text{I}^- \rightarrow \text{I}_3^- + 2\text{e}^-$ | $\frac{1}{2}\mu_{\text{H}_2}^* + \frac{1}{2}RT\ln\lambda_{\text{I}_3^-}^\theta - \frac{3}{2}RT\ln\lambda_{\text{I}^-}^\theta - RT\ln\lambda_{\text{H}^+}^\theta$ | $0.536$ |
| 13 | $\text{Fe}^{2+} \rightarrow \text{Fe}^{3+} + \text{e}^-$ | $\frac{1}{2}\mu_{\text{H}_2}^* + RT\ln[\lambda_{\text{Fe}^{3+}}^\theta / (\lambda_{\text{Fe}^{2+}}^\theta \lambda_{\text{H}^+}^\theta)]$ | $0.771$ |
| 14 | $\text{Au} + 4\text{Cl}^- \rightarrow \text{AuCl}_4^- + 3\text{e}^-$ | $\frac{1}{2}\mu_{\text{H}_2}^* - \frac{1}{3}\mu_{\text{Au}}^0 + \frac{1}{3}RT\ln\lambda_{\text{AuCl}_4^-}^\theta - \frac{4}{3}RT\ln\lambda_{\text{Cl}^-}^\theta - RT\ln\lambda_{\text{H}^+}^\theta$ | $1.00$ |
| 15 | $2\text{H}_2\text{O} \rightarrow \text{O}_2 + 4\text{H}^+ + 4\text{e}^-$ | $\frac{1}{2}\mu_{\text{H}_2}^* + \frac{1}{4}\mu_{\text{O}_2}^* - \frac{1}{2}\mu_{\text{H}_2\text{O}}^0$ | $1.229$ |
| 16 | $2\text{Cl}^- \rightarrow \text{Cl}_2(g) + 2\text{e}^-$ | $\frac{1}{2}\mu_{\text{H}_2}^* + \frac{1}{2}\mu_{\text{Cl}_2}^* - RT\ln(\lambda_{\text{H}^+}^\theta \lambda_{\text{Cl}^-}^\theta)$ | $1.3595$ |
| 17 | $\text{PbSO}_4 + 2\text{H}_2\text{O} \rightarrow \text{PbO}_2 + \text{SO}_4^{2-} + 4\text{H}^+ + 2\text{e}^-$ | $\frac{1}{2}(\mu_{\text{H}_2}^* + \mu_{\text{PbO}_2}^0 - \mu_{\text{PbSO}_4}^0) - \mu_{\text{H}_2\text{O}}^0 + \frac{1}{2}RT\ln[(\lambda_{\text{H}^+}^\theta)^2 \lambda_{\text{SO}_4^{2-}}^\theta]$ | $1.685$ |

Table 2.3 Additional standard electrode potentials in aqueous solutions at $25^\circ\text{C}$

| No. | Reaction | $U^\theta$ ($\text{V}$) |
| :---: | :--- | :---: |
| 1 | $\text{Li} \rightarrow \text{Li}^+ + \text{e}^-$ | $-3.045$ |
| 2 | $\text{Na} \rightarrow \text{Na}^+ + \text{e}^-$ | $-2.714$ |
| 3 | $\text{Al} \rightarrow \text{Al}^{3+} + 3\text{e}^-$ | $-1.66$ |
| 4 | $\text{Mn} \rightarrow \text{Mn}^{2+} + 2\text{e}^-$ | $-1.18$ |
| 5 | $\text{Cr} \rightarrow \text{Cr}^{2+} + 2\text{e}^-$ | $-0.91$ |
| $6^a$ | $\frac{1}{2}\text{H}_2 + \text{OH}^- \rightarrow \text{H}_2\text{O} + \text{e}^-$ | $-0.828$ |
| 7 | $\text{Zn} \rightarrow \text{Zn}^{2+} + 2\text{e}^-$ | $-0.763$ |
| 8 | $\text{Cr} \rightarrow \text{Cr}^{3+} + 3\text{e}^-$ | $-0.74$ |
| 9 | $\text{Fe} \rightarrow \text{Fe}^{2+} + 2\text{e}^-$ | $-0.440$ |
| 10 | $\text{Cr}^{2+} \rightarrow \text{Cr}^{3+} + \text{e}^-$ | $-0.41$ |
| 11 | $\text{H}_2 \rightarrow 2\text{H}^+ + 2\text{e}^-$ | $0$ |
| 12 | $2\text{Hg} + 2\text{Cl}^- \rightarrow \text{Hg}_2\text{Cl}_2 + 2\text{e}^-$ | $0.2676$ |
| 13 | $\text{Fe(CN)}_6^{4-} \rightarrow \text{Fe(CN)}_6^{3-} + \text{e}^-$ | $0.36$ |
| 14 | $2\text{Hg} \rightarrow \text{Hg}_2^{2+} + 2\text{e}^-$ | $0.789$ |
| 15 | $\text{Ag} \rightarrow \text{Ag}^+ + \text{e}^-$ | $0.7991$ |
| 16 | $\text{Hg}_2^{2+} \rightarrow 2\text{Hg}^{2+} + 2\text{e}^-$ | $0.920$ |
| 17 | $2\text{Br}^- \rightarrow \text{Br}_2(l) + 2\text{e}^-$ | $1.0652$ |
| 18 | $\text{Ag}^+ \rightarrow \text{Ag}^{2+} + \text{e}^-$ | $1.98$ |
| 19 | $2\text{F}^- \rightarrow \text{F}_2(g) + 2\text{e}^-$ | $2.87$ |

$^a$Represents a hydrogen electrode in a basic medium relative to a hydrogen electrode in an acidic medium. Here $FU^\theta = \mu_{\text{H}_2\text{O}}^0 - RT\ln(\lambda_{\text{H}^+}^\theta \lambda_{\text{OH}^-}^\theta)$.

infinite dilution and therefore depend on the particular solvent involved. Consequently, the table of electrode potentials would be different in a different solvent. Values of $\lambda_{i}^{\theta}$ for ions appear only in those combinations that can be unambiguously determined according to the considerations of Section 2.3.

Table 2.3 gives additional values of standard electrode potentials in aqueous solutions at $25^\circ\text{C}$. Detailed expressions for $FU^{\theta}$, as given in Table 2.2, are not given here. The reader can reproduce them by reference to the examples in Table 2.2. Latimer[12] prepared the classic tabulation of standard electrode potentials in aqueous solutions. He also discusses how to obtain these by thermochemical calculations as well as by direct measurements on galvanic cells. Tables of chemical thermodynamic data[13] permit rapid evaluation of standard cell potentials.

Standard cell potentials and activity coefficients are tabulated separately. Activity coefficients are characteristic of the solutions and can be measured by nonelectrochemical methods, such as vapor-pressure measurements, or by the cells of Section 2.6, which do not involve standard cell potentials. On the other hand, standard cell potentials are associated with the overall cell reaction, for which all the ionic species in the solution need not be specified. Because of the diverse sources and applications of standard cell potentials and activity coefficients, their separate tabulation is dictated and amounts to the briefest way to collect the results of many experiments on many different systems. Consequently, in an attempt to reproduce the potentials of a particular cell with the use of these separate tabulations, the errors associated with the extrapolation to infinite dilution may not cancel exactly.

Calculation of Cell Potentials One can use the following procedure to calculate the cell potential based on tables of standard oxidation potentials. First, one chooses one electrode to be the “right” electrode and the other to be the “left” electrode. For example, let our right electrode be reaction 17 of Table 2.2 and our left electrode be reaction 2. Subtract the potential of the left electrode from that of the right electrode to obtain the cell potential. For our example, this yields (1.685) -(-0.356) $=$ 2.041.

If the cell potential as calculated is positive, then we have made the more positive electrode the “right” electrode and the more negative electrode the “left” electrode, and vice versa if the calculated cell potential is negative. Write the positive electrode in the cathodic direction and the negative electrode in the anodic direction. For our example, this is

$$
PbO_{2} + SO_{4}^{2-} + 4H^{+} + 2e^{-} \rightarrow PbSO_{4} + 2H_{2}O \tag{2.126}
$$

$$
Pb + SO_{4}^{2-} \rightarrow PbSO_{4} + 2e^{-}. \tag{2.127}
$$

When the positive electrode is connected through an external circuit to the negative electrode, the reactions will occur spontaneously in the directions as written. To get the overall cell reaction, multiply one half-cell reaction so that it involves the same number of electrons as the other, and add the two half-cell reactions. For our example, this yields

$$
Pb + PbO_{2} + 2H_{2}SO_{4} \rightarrow 2PbSO_{4} + 2H_{2}O. \tag{2.128}
$$

The method of Section 2.4 then can be used to write the cell potential in terms of the standard cell potential and concentration-dependent terms. For our example, this is

$$
FU = FU^{\theta} + 3RTm_{H2SO4}\phi M_{H2O} + 3RT \ln (m_{H2SO4}\gamma_{H2SO4}) + RT \ln 4. \tag{2.129}
$$

One can then use tabulated values of $\gamma_{+-}$ and $\phi$ to calculate $U$ at different molalities of sulfuric acid. For example, the plot of $U$ as a function of electrolyte concentration given in Figure 12.1 was constructed from the data tabulated in reference [13]. The RT In 4 term comes in because of the use of $\gamma_{+-}$ as opposed to $\gamma_{A}$ (see equation 2.28).

Another example of how to treat such terms is found in the cell

$$
\overset{\alpha}{\text{Pt}(s), \text{H}_2(g)} \;\middle|\; \overset{\beta}{\text{H}_2\text{SO}_4 \text{ in H}_2\text{O}} \;\middle|\; \overset{\delta}{\text{PbSO}_4(s)} \;\middle|\; \overset{\epsilon}{\text{PbO}_2(s)} \;\middle|\; \overset{\alpha'}{\text{Pt}(s)} \tag{2.130}
$$

for which the expression for the cell potential is

$$
FU = FU^{\theta} + \frac{1}{2} RT \ln p_{H2}^{\alpha} + \frac{3}{2} RT \ln (m_{H2SO4}^{\beta}\gamma_{H2SO4}^{\beta}) - RT \ln a_{H2O}^{\beta} + RT \ln 2. \tag{2.131}
$$

Use of Cell Potentials to Calculate Equilibrium Constants The standard cell potential provides data for the sum of the chemical potentials, and thus the products of the absolute activities, of the species involved in the reaction. These data can be used to calculate equilibrium constants. Here, we present three examples of different types of equilibrium constants, such as dissociation constants and solubility products, that can be calculated from the information provided by standard cell potentials.

Entries 9 and 15 of Table 2.2 give

$$
\frac{\lambda_{H+}^{\theta}\lambda_{OH-}^{\theta}}{\lambda_{H2O}^{0}} = \exp ( \frac{1.229 - 0.401}{RT/F} ) = 10^{14} \frac{kg^{2}}{mol^{2}} . \tag{2.132}
$$

Since the absolute activities are related at equilibrium by

$$
\lambda_{H+}\lambda_{OH-} = \lambda_{H2O}, \tag{2.133}
$$

this corresponds to a dissociation constant for water of

$$
K_{w} = \frac{m_{H+}m_{OH-}\gamma_{H+}\gamma_{OH-}}{a_{H2O}} = 10^{-14} \frac{mol^{2}}{kg^{2}} . \tag{2.134}
$$

Entries 2 and 3 of Table 2.2 yield

$$
\frac{\lambda_{\text{Pb}^{2+}}^{\theta}\lambda_{\text{SO}_{4}^{2-}}^{\theta}}{\lambda_{\text{PbSO}_{4}}^{0}} = \exp \left( \frac{0.356 - 0.126}{RT/2F} \right) = 6 \times 10^{7} \frac{\text{kg}^{2}}{\text{mol}^{2}}. \tag{2.135}
$$

Hence, the solubility product of $PbSO_{4}$ is

$$
K_{\text{sp}} = m_{\text{Pb}^{2+}} m_{\text{SO}_{4}^{2-}} \gamma_{\text{PbSO}_{4}}^{2} = 1.7 \times 10^{-8} \frac{\text{mol}^{2}}{\text{kg}^{2}}. \tag{2.136}
$$

Entries 6, 8, and 10 of Table 2.2 are not independent. Specifically, two times entry 8 is equal to the sum of entries 6 and 10, both for the numerical values of $U^{\theta}$ and for the expressions for $FU^{\theta}$. These entries also describe the equilibrium concentrations of cuprous ions present in the solution of a cupric salt. The cuprous ions can disproportionate according to the reaction

$$
2Cu^{+} \rightarrow Cu + Cu^{2+}, \tag{2.137}
$$

for which the equilibrium condition is

$$
\lambda_{Cu+}^{2} = \lambda_{Cu}\lambda_{Cu2+}. \tag{2.138}
$$

From entries 6 and 10 of Table 2.2,

$$
\frac{(\lambda_{Cu+}^{\theta})^{2}}{\lambda_{Cu}^{0}\lambda_{Cu2+}^{\theta}} = \exp ( \frac{0.521 - 0.153}{RT/F} ) = 1.67 \times 10^{6} \frac{kg}{mol} . \tag{2.139}
$$

Hence the equilibrium constant can be expressed as

$$
\frac{m_{Cu+}^{2}\gamma_{Cu+}^{2}}{m_{Cu2+}\gamma_{Cu2+}} = 0.6 \times 10^{-6} \frac{mol}{kg} . \tag{2.140}
$$

By ignoring the activity coefficients, we estimate the equilibrium concentration of cuprous ions to be 2.4 $\times 10^{-4}$ mol/kg in a 0.1 $M CuSO_{4}$ solution. We see from this example that two or more electrode processes can be simultaneously in equilibrium at the same electrode at the same potential.

![Figure 2.3: Simplified Pourbaix diagram of potential versus pH for zinc at 1 mol/kg concentration of Zn2+ and Zn(OH)24− , showing regions of stability of ZnO and Zn(OH)24− . For reference, the dashed lines for the evolution of oxygen and hydrogen indicate the limits of stability of water.](images/Figure_2_3.png)

Multiple Simultaneous Reactions and Pourbaix Diagrams The occurrence of different reactions at different potentials on the same electrode is often depicted in a plot called a Pourbaix diagram. A detailed example of a Pourbaix diagram is given in Section 18.5. Pourbaix diagrams have been constructed for a large number of systems, mostly with aqueous electrolytes.[14] It is customary to include the hydrogen and oxygen reactions on a Pourbaix diagram and to plot the potential of the reactions as a function of the pH of the electrolyte. A Pourbaix diagram shows which species are thermodynamically stable as a function of potential and pH.

Figure 2.3 shows a simplified Pourbaix diagram for the system of a zinc electrode in an aqueous electrolyte, with potentials given relative to the normal hydrogen electrode.[15] Three electrochemical reactions are shown: evolution of oxygen and of hydrogen (dashed lines) and dissolution of zinc (solid horizontal and diagonal segments). All three reactions may occur simultaneously on the same zinc surface. If the potential at the surface of the zinc metal is more positive than the equilibrium potential for a reaction, then that reaction will be driven in the anodic direction; a more negative potential will drive the reaction in the cathodic direction. Thus, $O_{2}$ will tend to steal electrons spontaneously from the zinc to form $H_{2}O$ and $Zn^{2+}$.

The vertical lines indicate the chemical reactions between $Zn^{2+}$ and $H_{2}O$ to form ZnO $+ 2H^{+}$ and between ZnO, $H_{2}O$, and $2OH^{-}$ to form $Zn(OH)_{4}^{2-}$ . Thus, from this diagram, one can see that at pH 2, zinc will tend to dissolve to form $Zn^{2+}$, whereas at pH 10, zinc will react to form a solid coating of ZnO.

## 2.11 PRESSURE DEPENDENCE OF ACTIVITY COEFFICIENTS

The definition of activity coefficients involves the use of a secondary reference state for the solute, for example, that given by equation 2.18. The value of $\lambda_{i}^{\theta}$ depends upon the choice of the secondary reference state in a complementary manner, so that the product $\gamma_{i}\lambda_{i}^{\theta}$ is independent of this choice. If equation 2.18 is to be applied at each temperature and pressure, then $\lambda_{i}^{\theta}$ will also depend on temperature and pressure. If, on the other hand, equation 2.18 is applied at each temperature but only at 1 bar, then $\lambda_{i}^{\theta}$ depends only on temperature. The mean ionic activity coefficient of neutral combinations of ions will then approach unity at infinite dilution only at this pressure of 1 bar.

The variation of activity coefficients with pressure is determined by the fact that the derivative of the chemical potential with respect to pressure is equal to the partial molar volume:

$$
\left( \frac{\partial\mu_{A}}{\partial p} \right)_{T,m_{i}} = \left( \frac{\partial V}{\partial n_{A}} \right)_{T,p,n_{B\neq A}} = \bar{V}_{A}. \tag{2.141}
$$

We apply this equation only to neutral electrolytes, for which the method of obtaining partial molar volumes from density determinations is given in Appendix A. For an electrolyte,

$$
\mu_{A} = RT \ln [(m_{+}\lambda_{+}^{\theta})^{\nu_{+}}(m_{-}\lambda_{-}^{\theta})^{\nu_{-}}\gamma_{+-}^{\nu}]. \tag{2.142}
$$

If $\lambda_{i}^{\theta}$ is taken to be independent of pressure, then equation 2.141 yields

$$
\left( \frac{\partial\ln\gamma_{+-}}{\partial p} \right)_{T,m_{i}} = \frac{\bar{V}_{A}}{\nu RT} \quad (\lambda_{i}^{\theta}\text{ independent of } p). \tag{2.143}
$$

For $V_{A} =$ 27 $cm^{3}/mol$ and a 1-1 electrolyte ($v_{+} = v_{-} =$ 1), the pressure variation of $\gamma_{+-}$ at $25^\circ\text{C}$ is

$$
\frac{\partial \ln \gamma_{+-}}{\partial p} = 5.4 \times 10^{-4} bar^{-1}. \tag{2.144}
$$

Thus, a pressure change of 18 bar is necessary to change $\gamma_{+-}$ by 1%. This will apply to the value of $\gamma_{+-}$ at infinite dilution as well.

If, on the other hand, equation 2.18 is applied at each pressure and $\lambda_{i}^{\theta}$ depends on pressure, then application of equation 2.141 to equation 2.142 gives

$$
\frac{\partial \ln \lambda_{+}^{\theta\nu_{+}}\lambda_{-}^{\theta\nu_{-}}}{\partial p} + \nu \frac{\partial \ln \gamma_{+-}}{\partial p} = \frac{V_{A}}{RT} . \tag{2.145}
$$

Under these conditions, $\gamma_{+-}$ is independent of pressure at infinite dilution, and consequently

$$
\frac{\partial \ln \lambda_{+}^{\theta\nu_{+}}\lambda_{-}^{\theta\nu_{-}}}{\partial p} = \frac{V_{A}^{\theta}}{RT} , \tag{2.146}
$$

where the superscript $\theta$ denotes the value at infinite dilution. At other concentrations, equation 2.145 then becomes

$$
\left( \frac{\partial\ln\gamma_{+-}}{\partial p} \right)_{T,m_{i}} = \frac{\bar{V}_{A} - \bar{V}_{A}^{\theta}}{\nu RT} \quad (\gamma_{+-} \rightarrow 1\text{ at infinite dilution}). \tag{2.147}
$$

Since the partial molar volume does not change very much with concentration, the activity coefficient so defined changes even less with pressure than the variation indicated by equation 2.143. For example, if $V_{A} =$ 32 at 3 $M$ and 27 $cm^{3}/mol$ at infinite dilution, then for a 1-1 electrolyte at $25^\circ\text{C}$,

$$
\frac{\partial \ln \gamma_{+-}}{\partial p} = 10^{-4} bar^{-1}, \tag{2.148}
$$

and a pressure change of 99 bar is required for a 1% change in $\gamma_{+-}$.

From these examples, one can perceive why the pressure dependence of activity coefficients is of little concern.

## 2.12 TEMPERATURE DEPENDENCE OF CELL POTENTIALS

Many data have been tabulated in the literature that allow calculation of $U$ as a function of temperature. As an example, let us consider the potential of a hydrogen/oxygen fuel cell. The reaction at the positive electrode is reaction 15, and the reaction at the negative electrode is reaction 4 of Table 2.2. Thus, for gaseous reactants and products,

$$
U = U^{\theta} + \frac{RT}{4F} \ln \frac{p_{O2}p_{H2}^{2}}{p_{H2O}^{2}} , \tag{2.149}
$$

$$
FU^{\theta} = \frac{1}{2} \mu_{H2}^{*} + \frac{1}{4} \mu_{O2}^{*} - \frac{1}{2} \mu_{H2O}^{*} . \tag{2.150}
$$

$$
U = - \frac{\Delta G}{nF} = - \frac{1}{4F} \sum_{i}s_{i}\mu_{i}. \tag{2.151}
$$

$\mu_{i}^{0}$ and $\mu_{i}^{*}$ are often tabulated as $\Delta G_{f}^{o}$ , the Gibbs energy of formation evaluated at the reference state of 1 bar and 298.15 $K$ or an ideal gas at 298.15 $K$, respectively. From the data in Table 2.4, we can compute $U^{\theta}$ to be 1.184 $V$ at 298.15 $K$.

To calculate how $U$ varies with temperature at constant pressure and composition, we first relate the Gibbs free energy to the enthalpy by the Gibbs-Helmholtz equation,

$$
\Delta H = \Delta G - T\Delta S = -T^{2} \frac{\partial(\Delta G/T)}{\partial T} . \tag{2.152}
$$

Just as the cell potential $U$ is related to $\Delta G$, we can define the enthalpy potential $U_{H}$ by

$$
U_{H} = - \frac{\Delta H}{nF} = U - T \frac{\partial U}{\partial T} , \tag{2.153}
$$

where $\partial U/\partial T$ is related to the entropy of the reaction $\Delta S$ by

$$
\frac{\partial U}{\partial T} = \frac{\Delta S}{nF} . \tag{2.154}
$$

$$
\frac{\partial(\Delta H)}{\partial T} = \Delta C_{p}, \tag{2.155}
$$

Table 2.4 Thermodynamic data for the hydrogen/oxygen fuel cell evaluated at standard reference conditions of $298.15\text{ K}$ and $1\text{ bar}$ for liquid water and the ideal-gas state for gaseous species$^a$

| Species | $\mu_i^*$ ($\text{kJ/mol}$) | $\tilde{H}_i^*$ ($\text{kJ/mol}$) | $\tilde{C}_{p,i}^*$ ($\text{J/mol}\cdot\text{K}$) | $a_i$ ($\text{J/mol}\cdot\text{K}$) | $b_i$ ($\text{J/mol}\cdot\text{K}^2$) | $c_i$ ($\text{J}\cdot\text{K/mol}$) | $\gamma_i$ ($\text{J/mol}\cdot\text{K}^3$) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $\text{O}_2$ | $0.0$ | $0.0$ | $29.355$ | $29.96$ | $4.2 \times 10^{-3}$ | $-1.67 \times 10^5$ | $0.0$ |
| $\text{H}_2$ | $0.0$ | $0.0$ | $28.824$ | $27.28$ | $3.3 \times 10^{-3}$ | $0.5 \times 10^5$ | $0.0$ |
| $\text{H}_2\text{O}(g)$ | $-228.572$ | $-241.818$ | $33.577$ | $30.54$ | $10.3 \times 10^{-3}$ | $0.0$ | $0.0$ |
| $\text{H}_2\text{O}(l)$ | $-237.129$ | $-285.830$ | $75.291$ | $75.291$ | $0.0$ | $0.0$ | $0.0$ |

$^a\mu_i$, $\tilde{H}_i$, and $\tilde{C}_{p,i}$ are the Gibbs free energy, enthalpy, and heat capacity per mole of species $i$ for the pure components, respectively.

where $\Delta C_{p}$ is the change in heat capacity between reactants and products, equal to $\sum_{i}s_{i}C\tilde_{p,i}$. The temperature dependence of the heat capacity can often be described by an empirical equation of the

$$
\tilde{C}_{p,i} = a_{i} + b_{i}T + \frac{c_{i}}{T^{2}} + \gamma_{i}T^{2}. \tag{2.156}
$$

Thus, we have a strategy for our calculations. Integrate $\Delta C_{p}/nF$ with respect to temperature to get $-U_{H}$. Divide by $T^{2}$ and integrate again to get $U$, using the values of $U^{\theta}$ and $U_{H}^{\theta}$ at some reference temperature $T_{0}$ (usually 298.15 $K$) to obtain the constants of integration. In general, we thus have

$$
\begin{aligned} \Delta H = -nFU_{H} &= \Delta H\big|_{T_{0}} + \Delta a(T - T_{0}) + \Delta b \frac{T^{2} - T_{0}^{2}}{2} \\ &\quad - \Delta c \left(\frac{1}{T} - \frac{1}{T_{0}}\right) + \Delta\gamma \frac{T^{3} - T_{0}^{3}}{3}, \end{aligned} \tag{2.157}
$$

and

$$
\begin{aligned} \Delta G = -nFU &= \Delta G\big|_{T_{0}}\left(\frac{T}{T_{0}}\right) + \Delta H\big|_{T_{0}}\left(1 - \frac{T}{T_{0}}\right) + \Delta a\left(T - T_{0} - T\ln\frac{T}{T_{0}}\right) \\ &\quad - (T - T_{0})^{2}\left(\frac{\Delta b}{2} + \frac{\Delta c}{2TT_{0}^{2}}\right) - \frac{\Delta\gamma}{6}(T^{3} - 3TT_{0}^{2} + 2T_{0}^{3}). \end{aligned} \tag{2.158}
$$

where $\Delta$ a $= \sum_{i}s_{i}a_{i}$, which for the present example yields $\Delta$ a $= 2a_{H2O} - 2a_{H2} - a_{O2}$, and similarly for $\Delta$ b, $\Delta c$, and $\Delta\gamma$.

The results for the fuel-cell example are shown in Figure 2.4. The data with a liquid water product are physically unrealistic at higher temperatures. The two lines for $U$ cross at $100^\circ\text{C}$, where the vapor pressure of water equals 1 bar, and the liquid systems would need to be pressurized at higher temperatures.

The rate of heat generation for an isothermal electrochemical system is given by

$$
Q = I (V - U + T \frac{\partial U}{\partial T} ) = I(V - U_{H}), \tag{2.159}
$$

where $I$ is the current and $V$ is the cell voltage. Thus, a cell operating at $V = U_{H}$ will have zero heat generation. For this reason, $U_{H}$ is often called the thermal neutral potential. We see that for the case of the hydrogen-oxygen reaction, this situation of $V = U_{H}$ corresponds to a water electrolyzer rather than a fuel cell—that is, the current would have to flow in the reverse direction. When $V$ is between $U$ and $U_{H}$, heat will be absorbed by the system. Whether $U_{H}$ is higher or lower than $U$ depends on the sign of $\partial U/\partial T$.

![Figure 2.4: Open-circuit potential and enthalpy potential for a hydrogen–oxygen fuel cell, using either liquid or gaseous water as the product, with all pressures at 1 bar.](images/Figure_2_4.png)

## PROBLEMS

**2.1** For theoretical treatments of diffusion, it is sometimes desirable to use a diffusion coefficient $\mathcal{D}$ for which the driving force is based on a gradient of chemical potential. For a solution of a single electrolyte, this is related to the measured value $D$ (based on a concentration driving force) by

$$
D = \mathcal{D}(1 + \nu M_{0}m) \left( 1 + \frac{d\ln\gamma_{+-}}{d\ln m} \right).
$$

(a) Show that the factor $1 + d\ln\gamma_{+-}/d\ln m$ is independent of the choice of the secondary reference state and is, therefore, characteristic of the solution at the concentration $m$. In other words, this factor can be used even for solutions below the freezing point of the pure solvent, where equation 2.18 can be used only by consideration of supercooled liquids.

(b) Show that osmotic coefficients can be used directly for this conversion by deriving the relationship

$$
1 + \frac{d\ln\gamma_{+-}}{d\ln m} = \phi + \frac{d\phi}{d\ln m}.
$$

(c) Obtain the following relation, where activity coefficients based on molar concentrations are used:

$$
D = \mathcal{D} \frac{1 + \nu M_{0}m}{1 + M_{A}m} \frac{1 + \frac{d\ln f_{+-}}{d\ln c}}{1 - \frac{d\ln\rho}{d\ln c}}.
$$

(d) Describe the behavior of $1 + d\ln\gamma_{+-}/d\ln m$ in a concentration range which includes the pure molten salt. What is the behavior of the expression in part (c)?

(e) Express the relationship between $\mathcal{D}$ and $D$ in terms of the activity coefficient $\gamma_{A}$, for which the dissociation of the electrolyte is ignored. On the other hand, for a nonelectrolyte one expects to use the relation

$$
D = \mathcal{D}(1 + M_{0}m) \left( 1 + \frac{d\ln\gamma_{A}}{d\ln m} \right).
$$

Since the two expressions are different and since the measured value $D$ is independent of the state of molecular aggregation, one concludes that $\mathcal{D}$, like $\gamma$, is an idealized quantity whose definition depends on whether the solute is to be regarded as dissociated or undissociated.

**2.2** Obtain an expression for the potential of the cell

$$
\overset{\alpha}{\text{Pt}(s)} \;\middle|\; \overset{\beta}{\text{Ni}(s), \text{O}_{2}(g)} \;\middle|\; \overset{\delta}{\text{KOH in H}_{2}\text{O}} \;\middle|\; \overset{\epsilon}{\text{HgO}(s)} \;\middle|\; \overset{\phi}{\text{Hg}(l)} \;\middle|\; \overset{\alpha'}{\text{Pt}(s)}.
$$

The nickel electrode can be regarded as inert, and the solubility of oxygen and mercuric oxide in the solution can be ignored. Thus, the solution can be regarded to be of uniform concentration. The electrode reactions are $\text{O}_{2} + 4e^{-} + 2\text{H}_{2}\text{O} \rightarrow 4\text{OH}^{-}$ and $\text{Hg} + 2\text{OH}^{-} \rightarrow \text{HgO} + \text{H}_{2}\text{O} + 2e^{-}$. Actually, it is difficult to achieve a reversible potential for the oxygen electrode. What is the expression for the standard cell potential, and what is its value?

**2.3** Obtain an expression for the potential of the cell

$$
\overset{\alpha}{\text{Pt}(s)} \;\middle|\; \overset{\beta}{\text{K(Hg)}} \;\middle|\; \overset{\delta}{\text{KOH in H}_{2}\text{O}} \;\middle|\; \overset{\epsilon}{\text{HgO}(s)} \;\middle|\; \overset{\phi}{\text{Hg}(l)} \;\middle|\; \overset{\alpha'}{\text{Pt}(s)}.
$$

The solution can be treated as one of uniform concentration. What is the expression for the standard cell potential, and what is its value? Here, the cell potential depends on the chemical potentials of both the potassium hydroxide and the water in the solution.

**2.4** Obtain an expression for the potential of the copper concentration cell in Figure 1.9. What is the standard cell potential? Introduce approximations sufficient to obtain equation 1.34.

**2.5** Treat the potential of a copper concentration cell with an excess of sulfuric acid of nearly uniform concentration. What is the standard cell potential? Introduce approximations sufficient to justify the following expression for the concentration overpotential for the rotating cylinder cell with an excess of sulfuric acid as a supporting electrolyte:

$$
\eta_{c} = \frac{RT}{2F} \ln \frac{c_{\text{Cu}^{2+}}^{\epsilon}}{c_{\text{Cu}^{2+}}^{\delta}}.
$$

**2.6** Obtain an expression for the potential of the cell

$$
\overset{\alpha}{\text{Pt}(s)} \;\middle|\; \overset{\beta}{\text{Pb}(s)} \;\middle|\; \overset{\delta}{\text{PbO}_{2}(s)} \;\middle|\; \overset{\epsilon}{\text{PbSO}_{4}(s)} \;\middle|\; \overset{\phi}{\text{H}_{2}\text{SO}_{4}\text{ in H}_{2}\text{O}} \;\middle|\; \overset{\epsilon'}{\text{PbSO}_{4}(s)} \;\middle|\; \overset{\beta'}{\text{Pb}(s)} \;\middle|\; \overset{\alpha'}{\text{Pt}(s)},
$$

for which the electrode reactions are $\text{PbO}_{2} + \text{SO}_{4}^{2-} + 4\text{H}^{+} + 2e^{-} \rightarrow \text{PbSO}_{4} + 2\text{H}_{2}\text{O}$ and $\text{Pb} + \text{SO}_{4}^{2-} \rightarrow \text{PbSO}_{4} + 2e^{-}$. This is the common lead–acid battery. For the electrode at the left, electrons are equilibrated among phases $\alpha$, $\beta$, and $\delta$, while the lead dioxide protects the lead from contact with the solution. What is the expression for the standard cell potential, and what is its value?

**2.7** Treat the potential of the cell

$$
\overset{\alpha}{\text{Pt}(s)} \;\middle|\; \overset{\beta}{\text{Cu}(s)} \;\middle|\; \overset{\delta}{\text{Cu(ClO}_{4})_{2}\text{ in H}_{2}\text{O}} \;\middle|\; \overset{\text{transition}}{\text{region}} \;\middle|\; \overset{\epsilon}{\text{AgNO}_{3}\text{ in H}_{2}\text{O}} \;\middle|\; \overset{\phi}{\text{Ag}(s)} \;\middle|\; \overset{\alpha'}{\text{Pt}(s)}.
$$

What is the expression for the standard cell potential, and what is its value?

**2.8** Treat the potential of the cell

$$
\overset{\alpha}{\text{Pt}(s), \text{H}_{2}(g)} \;\middle|\; \overset{\beta}{\text{HCl in H}_{2}\text{O}} \;\middle|\; \overset{\text{transition}}{\text{region}} \;\middle|\; \overset{\delta}{\text{KNO}_{3}\text{ in H}_{2}\text{O}} \;\middle|\; \overset{\epsilon}{\text{K(Hg)}} \;\middle|\; \overset{\alpha'}{\text{Pt}(s)}.
$$

What is the expression for the standard cell potential, and what is its value?

**2.9** Treat the potential of a cell in which the solution is saturated throughout with a component. Pick one of the cells 2.89 or 2.87 or that of Problem 2.6. What is the expression for the standard cell potential, and what is its value?

**2.10** Derive the appropriate form of the Nernst equation for the following cells: (a) 2.55, (b) 2.62, (c) 2.69, (d) 2.87, (e) 2.89, (f) 2.91, (g) 2.106, (h) 2.111, (i) 2.114, (j) Problem 2.2, (k) Problem 2.3, (l) Problem 2.6, (m) Problem 2.7, (n) Problem 2.8.

**2.11** Treat the potential of the cell

$$
\overset{\alpha}{\text{Pt}(s), \text{H}_{2}(g)} \;\middle|\; \overset{\beta}{\text{HCl in H}_{2}\text{O}} \;\middle|\; \overset{\text{transition}}{\text{region}} \;\middle|\; \overset{\delta}{\text{KOH in H}_{2}\text{O}} \;\middle|\; \overset{\epsilon}{\text{HgO}(s)} \;\middle|\; \overset{\phi}{\text{Hg}(l)} \;\middle|\; \overset{\alpha'}{\text{Pt}(s)}.
$$

Here, the electrolytes can react in the junction region to form $\text{KCl}$ and $\text{H}_{2}\text{O}$. Assume that the junction region is maintained at a uniform temperature. What is the expression for the standard cell potential, and what is its value?

**2.12** Treat the potential of the cell

$$
\overset{\alpha}{\text{Pt}(s), \text{H}_{2}(g)} \;\middle|\; \overset{\delta}{\text{KOH in H}_{2}\text{O}} \;\middle|\; \overset{\epsilon}{\text{HgO}(s)} \;\middle|\; \overset{\phi}{\text{Hg}(l)} \;\middle|\; \overset{\alpha'}{\text{Pt}(s)},
$$

where the reaction for the hydrogen electrode in alkaline media is regarded to be $2\text{H}_{2}\text{O} + 2e^{-} \rightarrow \text{H}_{2} + 2\text{OH}^{-}$. What is the expression for the standard cell potential, and what is its value?

**2.13** From the entries in Tables 2.2 and 2.3, determine the solubility product of silver chloride in water at $25^\circ\text{C}$.

**2.14** In setting up tables of standard electrode potentials, the chemical potentials of gases are referred to the ideal-gas state for the secondary reference state. Thus, for hydrogen gas, $\mu_{\text{H}_{2}} = \mu_{\text{H}_{2}}^{*} + RT\ln p_{\text{H}_{2}} = RT\ln(p_{\text{H}_{2}}\lambda_{\text{H}_{2}}^{*})$, where $p_{\text{H}_{2}}$ is the partial pressure or fugacity of hydrogen, expressed in $\text{bar}$. The secondary reference state is defined such that $p_{\text{H}_{2}} \rightarrow x_{\text{H}_{2}}p$ as $p \rightarrow 0$, where $x_{\text{H}_{2}}$ is the mole fraction of hydrogen in the gas. Consequently, $\lambda_{\text{H}_{2}}^{*}$ is expressed in $\text{bar}^{-1}$, and the value of $\mu_{\text{H}_{2}}^{*}$ depends upon this choice of units: $\mu_{\text{H}_{2}}^{*} = RT\ln\lambda_{\text{H}_{2}}^{*}$. Show that the fugacity of pure hydrogen gas can be expressed as

$$
p_{\text{H}_{2}} = p \exp\left( \frac{Bp}{RT} \right),
$$

where $B$ is the second virial coefficient appearing in the equation of state

$$
\frac{pV}{nRT} = 1 + \frac{Bp}{RT}.
$$

The second virial coefficient for hydrogen can be expressed as $B = 17.42 - 314.7T^{-1} - 211,100T^{-2}\text{ (cm}^{3}\text{/mol)}$, where $T$ is the temperature ($\text{K}$). Show that the difference between using $\mu_{\text{H}_{2}}^{0}$ and $\mu_{\text{H}_{2}}^{*}$ in the tables of standard electrode potentials amounts to $7.25\text{ }\mu\text{V}$ in the tabulated values (at $25^\circ\text{C}$).

**2.15** In thiosulfate solutions, silver ions are complexed: $\text{Ag}^{+} + 2\text{S}_{2}\text{O}_{3}^{2-} \rightarrow \text{Ag(S}_{2}\text{O}_{3})_{2}^{3-}$. The equilibrium constant for this reaction is estimated to be $1.7 \times 10^{13}\text{ (kg/mol)}^{2}$. If the standard electrode potential for the silver electrode ($\text{Ag–Ag}^{+}$) is $0.7991\text{ V}$, estimate the standard electrode potential for the deposition of silver from a thiosulfate solution: $\text{Ag(S}_{2}\text{O}_{3})_{2}^{3-} + e^{-} \rightarrow \text{Ag} + 2\text{S}_{2}\text{O}_{3}^{2-}$. Should interference from hydrogen evolution be expected to be more or less of a problem when plating silver from a thiosulfate solution instead of a nitrate solution?

**2.16** The following cell is being contemplated for use as an energy-storage system:

$$
\overset{\alpha}{\text{Pt}(s)} \;\middle|\; \overset{\beta}{\text{C}(s)} \;\middle|\; \overset{\delta}{\text{Ti}^{3+}, \text{Ti(OH)}_{2}^{2+}, \text{HCl in H}_{2}\text{O}} \;\middle|\; \overset{\text{transition}}{\text{region}} \;\middle|\; \overset{\epsilon}{\text{FeCl}_{2}, \text{FeCl}_{2}^{+}, \text{HCl in H}_{2}\text{O}} \;\middle|\; \overset{\beta'}{\text{C}(s)} \;\middle|\; \overset{\alpha'}{\text{Pt}(s)}.
$$

The electrode reaction and standard electrode potential on the right on charge are $\text{FeCl}_{2} \rightarrow \text{FeCl}_{2}^{+} + e^{-}$, $U^{\theta} = 0.6513\text{ V}$, and those on the left are $\text{Ti(OH)}_{2}^{2+} + 2\text{H}^{+} + e^{-} \rightarrow \text{Ti}^{3+} + 2\text{H}_{2}\text{O}$, $U^{\theta} = 0.1\text{ V}$. (a) Obtain a complete expression for the cell potential based on chemical and phase equilibria at the electrodes. (b) Obtain the expression of the Nernst equation for the potential of this cell.

**2.17** The battery-development group is evaluating the system:

$$
\overset{\alpha}{\text{Pb}(s)} \;\middle|\; \overset{\beta}{\text{PbO}(s)} \;\middle|\; \overset{\delta}{\text{KOH in H}_{2}\text{O}} \;\middle|\; \overset{\beta'}{\text{PbO}(s)} \;\middle|\; \overset{\epsilon}{\text{PbO}_{2}(s)} \;\middle|\; \overset{\alpha'}{\text{Pb}(s)}.
$$

What open-circuit potential should be expected for the cell? At $25^\circ\text{C}$, the values of $\mu_{i}^{0}$ or $\mu_{i}^{\theta}\text{ (kJ/mol)}$ are: $\text{Pb}(s) = 0.0$, $\text{PbO}(s) = -187.89$, $\text{KOH}(\theta) = -440.50$, $\text{H}_{2}\text{O}(l) = -237.129$, and $\text{PbO}_{2}(s) = -217.33$. The concentration of $\text{KOH}$ has been chosen as $5.7\text{ M}$, near the conductivity maximum. Information from Chapter 4 may be needed to estimate activity coefficients.

**2.18** One idea for a battery is to use a nonaqueous solution of $\text{LiCl}$ dissolved in $\text{LiClO}_{3}$ at $150^\circ\text{C}$. At the negative electrode, lithium goes into solution. At the inert, positive electrode, the chlorate is reduced, and insoluble $\text{Li}_{2}\text{O}$ precipitates. A protective, self-healing film is supposed to form on the lithium and prevent the chlorate from reacting there. The thermochemical data ($\mu_{i}^{0}$ or $\mu_{i}^{\theta}$ in $\text{kJ/mol}$, and $M_{i}$ in $\text{g/mol}$) are: $\text{Li}$ ($0.0$, $6.939$), $\text{Li}^{+}$ ($0.0$, $6.939$), $\text{LiClO}_{3}$ ($-188.2$, $72.67$), $\text{Cl}^{-}$ ($-383.7$, $17.73$), $\text{Li}_{2}\text{O}$ ($-560.2$, $29.88$). Obtain an expression for the open-circuit potential of this cell, a numerical value for the standard cell potential, and the theoretical specific energy in $\text{W}\cdot\text{h/kg}$.

**2.19** The electrolyte in a cell has a nearly uniform composition of $2.5\text{ mol/kg}$ of $\text{NaCl}$ and $0.2\text{ mol/kg}$ of $\text{NaOH}$. If hydrogen is to be evolved at a left electrode, what minimum cell potential would need to be applied to produce a solution $0.01\text{ mol/kg}$ in chlorate ion at a right electrode? Both electrodes are made of an inert metal. Thermodynamic data at $25^\circ\text{C}$ ($\text{kJ/mol}$): $\text{ClO}_{3}^{-}$ ($RT\ln\lambda_{i}^{\theta} = -7.95$), $\text{Cl}^{-}$ ($RT\ln\lambda_{i}^{\theta} = -131.228$), $\text{H}^{+}$ ($RT\ln\lambda_{i}^{\theta} = 0$), $\text{Na}^{+}$ ($RT\ln\lambda_{i}^{\theta} = -261.905$), $\text{OH}^{-}$ ($RT\ln\lambda_{i}^{\theta} = -157.244$), $\text{H}_{2}\text{O}$ ($\mu_{0}^{0} = -237.129$), and $\mu_{i}^{*} = 0$ for $\text{O}_{2}, \text{Cl}_{2}, \text{H}_{2}$.

**2.20** Chlorate ions may actually be produced as a by-product of chlorine production by homogeneous reaction of dissolved chlorine with hydroxyl ions. (a) Give a balanced chemical reaction by which chlorate ions might be produced under these conditions. (b) Sketch concentration profiles of the relevant species in a diffusion layer near the anode (bulk $\text{OH}^{-}$ concentration $\approx 0.001\text{ mol/kg}$, saturated $\text{Cl}_{2} \le 0.001\text{ mol/kg}$). (c) Estimate the solubility of chlorine in pure water at $25^\circ\text{C}$ ($RT\ln\lambda_{\text{Cl}_{2}}^{\theta} = 6.94\text{ kJ/mol}$). (d) Estimate the equilibrium concentration of chlorate ions if a solution initially $2.5\text{ mol/kg}$ in $\text{NaCl}$ and $0.001\text{ mol/kg}$ in $\text{NaOH}$ is contacted with $\text{Cl}_{2}$ maintained at a partial pressure of $1\text{ atm}$.

**2.21** A proposed battery has a negative electrode of lithium undergoing dissolution and a positive electrode of $\text{MnO}_{2}$, which is reduced to $\text{Mn}_{3}\text{O}_{4}$ according to $3\text{MnO}_{2} + 4\text{Li}^{+} + 4e^{-} \rightleftharpoons \text{Mn}_{3}\text{O}_{4} + 2\text{Li}_{2}\text{O}$. Estimate the open-circuit cell potential at $25^\circ\text{C}$ from ($\tilde{H}_{i}^{0}, \mu_{i}^{0}$ in $\text{kJ/mol}$): $\text{MnO}_{2}$ ($-520.03, -465.14$), $\text{Mn}_{2}\text{O}_{3}$ ($-959.0, -881.1$), $\text{Mn}_{3}\text{O}_{4}$ ($-1387.8, -1283.2$), $\text{Li}$ ($0, 0$), $\text{Li}_{2}\text{O}$ ($-597.94, -561.18$).

**2.22** Lead dioxide, $\text{PbO}_{2}$, is the active material for the positive electrode of the lead–acid battery. Consider the solid-state electrochemical cell

$$
\overset{\beta}{\text{Pb}} \;\middle|\; \overset{\lambda}{\text{PbO}} \;\middle|\; \overset{\delta}{\text{PbO}_{2}} \;\middle|\; \overset{\beta'}{\text{Pb}}.
$$

The reaction at the right electrode is $\text{PbO}_{2} + 2e^{-} \rightleftharpoons \text{PbO} + \text{O}^{2-}$. Develop an expression for the open-circuit potential $U$ and obtain a numerical value at $25^\circ\text{C}$ from ($\tilde{H}_{i}^{0}\text{ (kJ/mol)}$, $\mu_{i}^{0}\text{ (kJ/mol)}$, $\tilde{C}_{p}^{0}\text{ (J/mol}\cdot\text{K)}$): $\text{Pb(cr)}$ ($0, 0, 26.44$), $\text{PbO(Yellow)}$ ($-217.32, -187.89, 45.77$), $\text{PbO}_{2}\text{(cr)}$ ($-277.4, -217.33, 64.64$).

**2.23** A Pourbaix diagram is a plot of electrode potential versus $\text{pH}$. The oxygen line extends from $1.229\text{ V}$ at $\text{pH} = 0$ to $0.401\text{ V}$ at $\text{pH} = 14$, and the hydrogen line extends from $0\text{ V}$ at $\text{pH} = 0$ to $-0.828\text{ V}$ at $\text{pH} = 14$. Show where to place ranges of stability for $\text{Fe}^{3+}, \text{Fe}^{2+}, \text{Fe}$ and $\text{Cu}^{2+}, \text{Cu}^{+}, \text{Cu}$ in the low $\text{pH}$ range using standard potentials $U^{\theta}$: $\text{Cu}^{+} \rightarrow \text{Cu}^{2+} + e^{-}$ ($0.153\text{ V}$), $\text{Cu} \rightarrow \text{Cu}^{2+} + 2e^{-}$ ($0.337\text{ V}$), $\text{Cu} \rightarrow \text{Cu}^{+} + e^{-}$ ($0.521\text{ V}$), $\text{Fe}^{2+} \rightarrow \text{Fe}^{3+} + e^{-}$ ($0.771\text{ V}$), $\text{Fe} \rightarrow \text{Fe}^{2+} + 2e^{-}$ ($-0.440\text{ V}$), $\text{Fe} \rightarrow \text{Fe}^{3+} + 3e^{-}$ ($-0.016\text{ V}$).

## NOTATION

- $a_{i}$ : relative activity of species $i$
- $a_{i}^{\theta}$ : property expressing secondary reference state, $\text{L/mol}$
- $A$ : Helmholtz free energy, $\text{J}$
- $c$ : molar concentration of a single electrolyte, $\text{mol/L}$
- $c_{i}$ : molar concentration of species $i$, $\text{mol/L}$
- $f_{i}$ : molar activity coefficient of species $i$
- $f_{+-}$ : mean molar activity coefficient of an electrolyte
- $F$ : Faraday's constant, $96,487\text{ C/mol}$
- $G$ : Gibbs free energy, $\text{J}$
- $H$ : enthalpy, $\text{J}$
- $i$ : current density, $\text{A/cm}^{2}$
- $I$ : ionic strength, $\text{mol/kg}$
- $K_{\text{sp}}$ : solubility product of sparingly soluble salt, $\text{mol}^{2}\text{/kg}^{2}$
- $K_{w}$ : dissociation constant for water, $\text{mol}^{2}\text{/kg}^{2}$
- $m$ : molality of a single electrolyte, $\text{mol/kg}$
- $m_{i}$ : molality of species $i$, $\text{mol/kg}$
- $M_{i}$ : symbol for the chemical formula of species $i$; or molar mass of species $i$, $\text{g/mol}$
- $n$ : number of electrons involved in electrode reaction
- $n_{i}$ : number of moles of species $i$, $\text{mol}$
- $p$ : pressure, $\text{N/cm}^{2}$
- $p_{i}$ : fugacity of species $i$, $\text{bar}$
- $R$ : universal gas constant, $8.3143\text{ J/mol}\cdot\text{K}$
- $s_{i}$ : stoichiometric coefficient of species $i$ in an electrode reaction
- $S$ : entropy, $\text{J/K}$
- $t_{i}^{0}$ : transference number of species $i$ with respect to the velocity of species $0$
- $T$ : absolute temperature, $\text{K}$
- $U$ : open-circuit cell potential, $\text{V}$; or internal energy, $\text{J}$
- $V$ : volume, $\text{cm}^{3}$
- $V_{i}$ : partial molar volume of species $i$, $\text{cm}^{3}\text{/mol}$
- $w$ : work of transfer, $\text{J/mol}$
- $z_{i}$ : charge number of species $i$
- $\alpha$ : Debye–Hückel constant, $\text{(kg/mol)}^{1/2}$
- $\gamma_{i}$ : molal activity coefficient of species $i$
- $\gamma_{+-}$ : mean molal activity coefficient of an electrolyte
- $\kappa$ : conductivity, $\text{S/cm}$
- $\lambda_{i}$ : absolute activity of species $i$
- $\lambda_{i}^{\theta}$ : property expressing secondary reference state, $\text{kg/mol}$
- $\mu_{i}$ : electrochemical potential of species $i$, $\text{J/mol}$
- $\nu$ : number of moles of ions into which a mole of electrolyte dissociates
- $\nu_{+}, \nu_{-}$ : numbers of cations and anions into which a mole of electrolyte dissociates
- $\rho$ : density, $\text{g/cm}^{3}$
- $\rho_{0}$ : density of pure solvent, $\text{g/cm}^{3}$
- $\tau_{i}^{0}$ : transport number of neutral species $i$ with respect to the velocity of species $0$
- $\phi$ : osmotic coefficient
- $\Phi$ : electric potential, $\text{V}$

## REFERENCES

1. E. A. Guggenheim, “The Conceptions of Electrical Potential Differences Between Two Phases and the Individual Activities of Ions,” Journal of Physical Chemistry, 33 (1929), 842-849. 2. E. A. Guggenheim, Thermodynamics (Amsterdam: North-Holland, 1959). 3. Gilbert Newton Lewis, Merle Randall, Kenneth $S$. Pitzer, and Leo Brewer, Thermodynamics (New York:

McGraw-Hill, 1961), pp. 313 and 300. 4. $V$. Vitagliano and P. A. Lyons, “Diffusion in Aqueous Acetic Acid Solutions,” Journal of the American Chemical Society, 78 (1956), 4538-4542. 5. W. $H$. Smyrl and C. W. Tobias, “The Effect of Diffusion of a Sparingly Soluble Salt on the EMF of a Cell without Transference,” Electrochimica Acta, 13 (1968), 1581-1589. 6. William $H$. Smyrl and John Newman, “Potentials of Cells with Liquid Junctions,” Journal of Physical Chemistry, 72 (1968), 4660-4671. 7. $D$. E. Fenton, J. $M$. Parker, and P. $V$. Wright, “Complexes of Alkali-Metal Ions with Poly(ethylene oxide),” Polymer, 14 (1973), 589. 8. $S$. Lascaud, $M$. Perrier, A. Vallee, $S$. Besner, J. Prud’homme, and $M$. Armand, “Phase Diagrams and Conductivity Behavior of Poly(ethylene oxide)-Molten Salt Rubbery Electrolytes,” Macromolecules, 27 (1994), 7469-7477. 9. Yanping Ma, Marc Doyle, Thomas $F$. Fuller, Marca $M$. Doeff, Lutgard C. De Jonghe, and John Newman, “The Measurement of a Complete Set of Transport Properties for a Concentrated Solid Polymer Electrolyte Solution,” Journal of the Electrochemical Society, 142 (1995), 1859-1869. 10. Danielle $M$. Pesko, Ksenia Timachova, Rajashree Bhattacharya, McKenzie C. Smith, Irune Villaluenga, John Newman, and Nitash P. Balsara, “Negative Transference Numbers in Poly(ethylene oxide)-based Electrolytes,” Journal of the Electrochemical Society, 164 (2017), E3569-E3575. DOI: 10.1149/2.0581711jes 11. Irune Villaluenga, Danielle $M$. Pesko, Ksenia Timachova, Zhange Feng, John Newman, Venkat Srinivasan, and Nitash P. Balsara, “Negative Stefan-Maxwell Diffusion Coefficients and Complete Electrochemical Transport Characterization of Homopolymer and Block Copolymer Electrolytes,” Journal of the Electrochemical Society, 165 (2018), A2766-A2773. DOI: 10.1149/2.0641811jes 12. Wendell $M$. Latimer, The Oxidation States of the Elements and Their Potentials in Aqueous Solutions (Englewood Cliffs, NJ: Prentice-Hall, 1952). Note that Latimer reports $\Phi_{H2|H+} - \Phi_{electrode}$, which is opposite to the international sign convention used in this text. 13. Donald W. Wagman, William $H$. Evans, Vivian B. Parker, Richard $H$. Schumm, Iva Halow, Sylvia $M$. Bailey, Kenneth L. Churney, and Ralph L. Nuttall, “The NBS Tables of Chemical Thermodynamic Properties,” Journal of Physical and Chemical Reference Data, 11 (1982), supplement 2. 14. Marcel Pourbaix, Atlas of Electrochemical Equilibria in Aqueous Solutions (Houston: National Association of Corrosion Engineers, 1974). 15. The chemistry of zinc is actually more complicated; several zinc oxide and hydroxide species exist but have been omitted here for clarity. For more details see James McBreen and Elton J. Cairns, “The Zinc Electrode,” in Heinz Gerischer and Charles W. Tobias, eds., Advances in Electrochemistry and Electrochemical Engineering, Vol. 11 (New York: Wiley, 1978), pp. 273-352.
