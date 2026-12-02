# Chapter 3: The Electric Potential

THE ELECTRIC POTENTIAL In Chapter 2, we discuss the thermodynamics of electrochemical cells without the introduction of electric potentials except the potential difference between two phases of identical composition, namely the terminals of the cell. Much of the electrochemical literature is written in terms of electrical potentials of various kinds, and it is necessary to set our minds straight on these matters and to investigate how potentials might be used in electrochemistry. Much of the confusion in electrochemistry arises from uncertainty in the use of these concepts.

## 3.1 THE ELECTROSTATIC POTENTIAL

Electrostatic theory deals with purely electrical forces between bodies and not with any specific chemical forces such as exist between molecules. The systems treated are usually macroscopic bodies separated by a vacuum, and the specific forces are not important. For this reason, the concepts developed in electrostatic theory are not directly applicable to energetic relationships within condensed phases.

The electric force f between two bodies of charges $q_{1}$ and $q_{2}$, separated by a distance $r$, is given by

$$
f = \frac{q_{1}q_{2}}{4\pi\epsilon r^{2}} , \tag{3.1}
$$

where $\epsilon$ is the permittivity of the medium surrounding the bodies. The force is directed along the line joining the bodies and is repulsive if the two charges are of the same sign and attractive if the charges are of opposite sign.

The permittivity $\epsilon_{0}$ of a vacuum has the value $\epsilon_{0} = 8.8542 \times 10^{-14}\,\text{F/cm} = 8.8542 \times 10^{-14}\,\text{C/V}\cdot\text{cm}$. If the bodies are immersed in a dielectric medium composed of polarizable matter, the force between them will be different from that in a vacuum. The ratio $\epsilon/\epsilon_{0}$ is called the relative dielectric constant of the medium. For water, the value of this ratio is 78.303 at $25^\circ\text{C}$.

The force on a body is the sum of the forces exerted on it by all the other bodies in the system. For the development of the theory, it is convenient to define the electric field E so that the electric force

$$
𝐟 = q𝐄. \tag{3.2}
$$

The electric field is defined at all points in the medium by supposing that a test charge $q$ can be introduced to test the force, and hence the electric field E by means of equation 3.2, without disturbing the other charges comprising the system.

In this manner, it is possible to obtain differential equations describing the variation of the electric field. For example, the curl of the electric field is $zero:^{*}$

$$
\nabla \times 𝐄 = 0. \tag{3.3}
$$

This allows us to introduce the electrostatic potential $\Phi$, so that the electric field can be expressed as the negative gradient of this scalar quantity:

$$
𝐄 = -\nabla\Phi. \tag{3.4}
$$

This is permissible since the curl of the gradient of any scalar field is zero:

$$
\nabla \times \nabla\Phi = 0. \tag{3.5}
$$

The variation in the electric field is also related to the charge distribution in the system by Poisson’s

$$
\nabla \cdot (\epsilon𝐄) = -\nabla \cdot (\epsilon\nabla\Phi) = \rho_{e}, \tag{3.6}
$$

where $\rho_{e}$ is the electric charge density per unit volume. For a medium of uniform dielectric constant, this is equivalent to the expression of the electrostatic potential in terms of the charges:

$$
\Phi(\mathbf{r}) = \sum_{i} \frac{q_{i}}{4\pi\varepsilon |\mathbf{r} - \mathbf{r}_{i}|}, \tag{3.7}
$$

where the sum includes all the charges in the system.

Equation 3.6 provides a differential equation for the determination of the electrostatic potential in terms of the charge distribution. For a medium of uniform dielectric constant, this becomes

$$
\nabla^{2}\Phi = - \frac{\rho_{e}}{\epsilon} , \tag{3.8}
$$

and in a medium with no free charges, it reduces to Laplace’s equation

$$
\nabla^{2}\Phi = 0. \tag{3.9}
$$

At the interface between two phases, the tangential component of the electric field is continuous. The relationship between the normal components of the electric field in the two phases can be obtained by applying equation 3.6 to a pill box enclosing a portion of the interface (see Figure 3.1). We include the possibility that the surface charge density at the interface is not zero. By means of the divergence theorem, equation 3.6 can be written in terms of integrals over the surface and the volume of an

$$
\oint\epsilon𝐄 \cdot 𝐝𝐒 = \int\rho_{e}dV. \tag{3.10}
$$

This is an expression of Gauss’s law, which says that the integral of the outward normal component of $\epsilon$ E over the surface of a closed region is equal to the charge enclosed. Application of this result to the interface in Figure 3.1 gives the relationship between the normal components of the electric field:

$$
\epsilon_{1}E_{n1} - \epsilon_{2}E_{n2} = \sigma, \tag{3.11}
$$

where $\sigma$ is the charge per unit area at the interface.

A considerable body of electrostatic theory has been $developed,^{[1-3]}$ concerned with the solution of equations 3.8 and 3.9 for a variety of geometries and boundary conditions. We have not discussed the magnetic effects that arise when the electric field varies in time and electric currents are present.

We conclude this section with an example. Consider two metal spheres, each 1 cm in radius and with a distance of 10 cm between their centers (see Figure 3.2). We want to charge each sphere to an average of 10 $\mu$ $\text{C/cm}^{2}$ by transporting 125.7 $\mu$ C or 1.3 $\times 10^{-9}$ mol of electrons from one sphere to the other. The capacity of this system should be about 0.618 $\times 10^{-12} F$. Hence, we can estimate that the final potential difference between the spheres will be 2.04 $\times 10^{8} V$.

This example shows that large potentials are required to effect a modest separation of electrical charge.

![Figure 3.1: Normal components of the electric field at an interface. The interface may have a charge 𝜎 per unit area.](images/Figure_3_1.png)

![Figure 3.2: Potential difference between two metal spheres for an average surface charge of 10 μC/cm2.](images/Figure_3_2.png)

## 3.2 INTERMOLECULAR FORCES

The intermolecular potential energy relation for two ions is given an idealized representation in Figure 3.3. The corresponding intermolecular force is shown in Figure 3.4. The noteworthy feature of these interactions is how slowly they go to zero at large distances of separation.

$$
\left.\begin{aligned} f &= \frac{q_1 q_2}{4\pi\varepsilon r^2} \\ w &= \int_r^\infty f\,dr = \frac{q_1 q_2}{4\pi\varepsilon r} \end{aligned}\right\} \quad \text{as } r \rightarrow \infty \tag{3.12}
$$

Because they obey the Coulomb force law at large distances, they are called ions, to distinguish them from neutral nonpolar molecules or neutral polar molecules, for which the interaction energy is

$$
w = -\frac{\text{constant}}{r^6} \quad \text{as } r \rightarrow \infty \tag{3.13}
$$

![Figure 3.3: Intermolecular potential energy for two ions at a distance r apart.](images/Figure_3_3.png)

![Figure 3.4: Intermolecular force between two ions.](images/Figure_3_4.png)

At close distances of approach, the interionic interaction depicted in Figures 3.3 and 3.4 departs from equations 3.12. Since the nature of this deviation at short distances depends on the specific nature of the ions, this deviation is sometimes referred to as the short-range specific interaction force. Of course, the decomposition of the single curves of Figures 3.3 and 3.4 into coulombic parts and specific-interaction parts is artificial. It is the intermolecular interaction itself that determines the behavior of ions.

The asymptotic behavior expressed by equations 3.12 is sufficiently common and causes such difficulties as to warrant a special treatment. A large body of knowledge included in electrostatic and electromagnetic theory has been developed to deal with coulombic interactions. This involves, for example, the electrostatic potential given by equation 3.7.

The results and methods of electrostatic theory can be applied most directly to dilute, ionized gases. The restriction to a dilute, ionized gas is useful for two reasons:

1. There is a large fraction of free space, and we can imagine inserting a probe among the ions without actually disturbing them. In a condensed phase, on the other hand, all space is occupied.

2. All the ions are widely separated, so that an ion interacts at close range with no more than one other ion at a time. This close range interaction can be called a collision. A nonionized gas can be treated by consideration of binary interactions or binary collisions.[4] In an ionized gas where the inverse square law applies, an ion interacts at all times with all other ions in the system. Some progress can be made by introducing an electric potential that accounts for interactions between distant ions. A binary collision is then an interaction with another ion at small distances where the coulombic force law no longer holds, and this can be treated separately.

Even in this case, however, it remains a fact that the separation of the intermolecular force law into different parts, say, an electric part and a specific chemical part, is without any physical basis. The same difficulty arises in attempts to separate electrochemical potentials, used in Chapter 2, into chemical potentials and electric potentials.

The electrostatic theory can be modified somewhat to handle condensed phases that involve a dilute dispersion of charged particles in an otherwise uniform, dielectric medium. In this case, the electric field due to the charged particles induces dipoles in the dielectric medium or causes a preferential orientation of permanent dipoles. The presence of all these charges induced in the medium can be accounted for by introducing an averaged electric field and an averaged electrostatic potential. The sum in equation 3.7 then extends over the permanently charged particles but not over the charges induced in the dielectric medium. The average of E and $\Phi$ is taken over spatial regions of at least molecular dimensions and accounts for the dipole charges not included in the sum by the use of the permittivity $\epsilon$ of the dielectric medium rather than the permittivity $\epsilon_{0}$ of free space.

This treatment of a condensed phase can be justified only when the charged particles are so far apart that the coulombic interaction applies, just as for a dilute, ionized gas. Also, there should be enough dielectric between charged particles to permit the averaging. Thus, both $\Phi$ and $\epsilon$ are macroscopic concepts, and it is not meaningful to discuss variations of $\Phi$ and $\epsilon$ over distances of molecular dimensions. The evaluation of the energy required to move a charged particle from one phase to another requires, in addition, consideration of the energy of interaction with the dielectric solvent and the nature of the charge distribution near the interface.

Although concentrated ionic solutions defy exact treatment on an electrostatic basis, the coulombic inverse square law has many important consequences. For example, the coulombic attraction between charges is so strong that large departures from electrical neutrality are precluded in electrolytic solutions. This conclusion remains valid even though the interionic forces depart from Coulomb’s law at small distances.

The electrostatic model of a dilute dispersion of charged particles in a dielectric medium is applied fruitfully in the theory of Debye and Hückel for the activity coefficients of extremely dilute electrolytic solutions. Although the result and the model are applicable only in the limit of infinite dilution, the strong departures from ideal-solution behavior can be clearly attributed to the inverse square law governing the force between ions at large distances. The same model can be applied to determine the consequences of these long-range forces on other properties of the solution, notably the conductivity, at high dilutions.

Long-range forces are also important in electrode reactions. In a nonequilibrium double layer, there can be extremely large forces acting on an ion; and one is led to say that there is a very large gradient of potential in the double layer at an electrode surface even though the rigorous definition of this potential may be difficult.

## 3.3 OUTER AND INNER POTENTIALS

The outer potential, also called the cavity or Volta potential, is frequently used in electrochemistry. It is defined in terms of the energy required to move a charged particle from a point just outside one phase to a point just outside another phase:

$$
𝑤_{i} = z_{i}F(\Phi^{\beta} - \Phi^{\alpha}). \tag{3.14}
$$

In order to avoid the influence of external fields, it is imagined that the charged particle is moved from a macroscopic cavity in one phase to a macroscopic cavity in the other phase (see Figure 3.5), and this is the origin of the term cavity potential.

By moving the particle only to a point outside each phase, only the long-range forces of charges in that phase are able to act on the test particle; the short-range, specific forces are not encountered. For this reason, the outer potential is independent of the ion type used for the test particle. Differences in outer potentials are measurable since they are differences in the potential of two points in a phase of uniform composition, namely the external medium. However, the accurate measurement of differences in outer potentials is a difficult experimental undertaking. Outer potentials can be used to characterize the electrical state of a phase, but they do not have any direct thermodynamic relevance and require difficult experimental measurements that are not necessary for any thermodynamic discussion.

The inner potential, also called the Galvani potential, relates to the energy required to move an idealized charged particle to a point inside a phase. It is generally conceded that inner potentials are not measurable, and they do not need to occupy our attention further. The difference between the inner potential and the outer potential is called the surface potential, another unmeasurable quantity.

![Figure 3.5: Movement of a charged particle from a cavity in one phase to a cavity in another phase. This thought experiment is used to define the Volta potential and the contact potential difference between two metals.](images/Figure_3_5.png)

## 3.4 POTENTIALS OF REFERENCE ELECTRODES

From a practical point of view, the potential that is measured in an electrochemical system in order to assess the electrical state of part of the system is that of a reference electrode. For our present discussion, we mean an electrode that can be inserted directly into the solution at any point. In particular, we exclude reference electrodes that are in a separate vessel and connected to the point in question by a capillary probe, unless the solution in the capillary probe and the auxiliary vessel is of the same composition as the solution at the point where we intend to insert the probe. This restriction is imposed in order to avoid the uncertainties associated with liquid junctions. In practical measurements, this restriction cannot always be observed. Reference electrodes are discussed in more detail in Chapter 5.

A reference electrode should behave reversibly with respect to one of the ions in the solution. The material presented in Chapter 2 shows that the reference electrode will provide, in essence, a measure of the electrochemical potential of that ion. Figure 3.6 shows how Ag-AgCl electrodes might be used to measure the potential difference between two solutions. Equation 2.112 indicates that the measured potential difference is related to the difference in electrochemical potential of chloride ions between

$$
-F(\Phi^{\alpha} - \Phi^{\beta}) = \mu_{Cl-}^{\alpha} - \mu_{Cl-}^{\beta}. \tag{3.15}
$$

In Figure 3.7, the two reference electrodes are placed in the same vessel. By moving electrode $\alpha$ in the solution, one can investigate the spatial variation of the electrochemical potential of chloride ions even though the concentration of electrolyte is not uniform and a current passes between the two working electrodes.

Reference electrodes provide the most convenient means for assessing the electrical state of an electrolytic solution.

![Figure 3.6: Use of reference electrodes to investigate the potential in a solution. Silver–silver chloride reference electrodes are represented by 𝛼 and 𝛽. The vessel on the left also contains two working electrodes.](images/Figure_3_6.png)

![Figure 3.7: Use of reference electrodes to investigate potential variations within a solution.](images/Figure_3_7.png)

## 3.5 THE ELECTRIC POTENTIAL IN THERMODYNAMICS

The potential sought in thermodynamics is one related to the energy required for the reversible transfer of ions from one phase to another. This, of course, is the electrochemical potential of an ionic species. The electrostatic potential, aside from the problems involved in its definition in condensed phases, is not directly related to reversible work. Although the electrostatic potential can be avoided in thermodynamics, electrochemical potentials being used in its stead, there does remain a need to characterize the electrical state of a phase.

Frequently, the electrochemical potential of an ionic species is split into an electrical term and a

$$
\mu_{i} = \mu_{i}^{chem} + z_{i}F\Phi = RT \ln \lambda_{i}^{\theta} m_{i}\Gamma_{i} + z_{i}F\Phi, \tag{3.16}
$$

where $\Phi$ is the “electrostatic” potential and $\Gamma_{i}$, is an activity coefficient that now is supposed to be independent of the electrical state of the phase. We should first note that this decomposition is not necessary, since the relevant formulas of thermodynamic significance have already been derived in Chapter 2.

The electrostatic potential $\Phi$ could be defined so that it is measurable or unmeasurable. Depending upon how well defined $\Phi$ is, so $\Gamma_{i}$ is just as well or poorly defined. It is possible to proceed with only a vague concept of the electrostatic potential, as supplied by electrostatic theory, and never bother to define carefully just what is meant. If the analysis is consistent, physically meaningful results can be obtained by recombining poorly defined terms at the end of the analysis.

Any definition of $\Phi$ that is chosen should satisfy one condition. It should reduce to the definition 2.9 used for the difference in electric potential between phases of identical composition. Thus, if $\alpha$ and $\beta$ are phases of identical composition, then

$$
\mu_{i}^{\alpha} - \mu_{i}^{\beta} = z_{i}F(\Phi^{\alpha} - \Phi^{\beta}). \tag{3.17}
$$

The potential $\Phi$, thus, provides a quantitative measure of the electrical state of one phase relative to a second phase of identical composition. Several possible definitions of $\Phi$ satisfy this condition.

The outer potential, which is measurable in principle, can be used for $\Phi$. It has the disadvantages of difficulty of measurement and lack of relevance in thermodynamic calculations. It has the advantage of giving a definite meaning to $\Phi$, and, at the end of the analysis, its definition cancels out so that its value need never be actually measured.

A second possibility is to use the potential of a suitable reference electrode. Since the reference electrode is reversible to an ion in the solution, this is equivalent to using the electrochemical potential of an ion, or $\mu_{i}/z_{i}F$. The arbitrariness of this definition is apparent from the need to select a particular reference electrode or ionic species for the definition. This choice has the added disadvantage that $\mu_{i}$ is equal to minus infinity for a solution in which this ionic species is absent. Thus, it does not conform to our usual concept of an electrostatic potential; this is because $\mu_{i}$ relates to reversible work. This choice of the potential does have the advantage of being related to a measurement, with reference electrodes, commonly made in electrochemistry.

A third possibility should occupy our attention here. Select an ionic species $n$ and define the quasi-electrostatic potential $\Phi$ as follows:

$$
\mu_{n} = RT \ln c_{n} + z_{n}F\Phi. \tag{3.18}
$$

Then, the electrochemical potential of any other species can be expressed as

$$
\begin{aligned} \mu_{i} &= RT \ln c_{i} + z_{i}F\Phi + RT \left( \ln f_{i} - \frac{z_{i}}{z_{n}} \ln f_{n} \right) \\ &\quad + RT \left( \ln a_{i}^{\theta} - \frac{z_{i}}{z_{n}} \ln a_{n}^{\theta} \right). \end{aligned} \tag{3.19}
$$

One should recognize that the combinations of $f_{i}’s$ and $a_{i}^{\theta}$ ’s in parentheses are well defined and independent of the electrical state, according to the rules laid down in Section 2.3. At constant temperature, the gradient of the electrochemical potential is then

$$
\nabla\mu_{i} = RT\nabla \ln c_{i} + z_{i}F\nabla\Phi + RT\nabla(\ln f_{i} - \frac{z_{i}}{z_{n}} \ln f_{n}) . \tag{3.20}
$$

(In certain applications it will be more natural to use molalities or mole fractions ($c_{i}/c_{T}$; see Section 12.3) in the definition of the quasi-electrostatic potential.)

The arbitrariness of this definition of $\Phi$ is again apparent from the need to select a particular ionic species $n$. This definition of $\Phi$ has the advantage of being related unambiguously to the electrochemical potentials and it conforms to our usual concept of an electrostatic potential. It can be used in a solution of vanishing concentration of species $n$ because of the presence of the term RT ln $c_{n}$ in equation 3.18.

In the limit of infinitely dilute solutions, the activity-coefficient terms in equations 3.19 and 3.20 disappear due to the choice of the secondary reference state 2.19. In this limit, the definition of $\Phi$ becomes independent of the choice of the reference ion $n$. This forms the basis of what should be termed the dilute-solution theory of electrolytic solutions. At the same time, equations 3.19 and 3.20 show how to apply activity-coefficient corrections to dilute-solution theory without the utilization of the activity coefficients of individual ions. In infinitely dilute solutions, the lack of dependence on the ion type $n$ is related to the ability to measure differences in electric potential between phases of identical composition. Such solutions are of essentially the same composition in the sense that an ion in solution is subject only to interactions with the solvent, and even the long-range electrical interactions with other ions are not felt. This concept becomes practically useful in semiconductor electrodes (see Chapter 23).

The introduction of such an electric potential is useful in the calculation of transport processes in electrolytic solutions.[5] Smyrl and Newman use the term quasi-electrostatic potential for the potential so defined.

We have discussed here possible ways of using the electric potential in electrochemical thermodynamics. The use of the potential in transport theory is basically the same as its use in thermodynamics. By using electrochemical potentials, it is possible to avoid the electric potential, although its introduction may be useful or convenient. In the kinetics of electrode processes, it is possible to use a Gibbs energy change as a driving force for the reaction. This is equivalent to the use of the surface overpotential defined in Section 1.3.

An electric potential also finds use in microscopic models, such as the Debye-Hückel theory alluded to earlier and developed in the next chapter. Such a potential cannot always be defined with rigor. A clear distinction should always be made between macroscopic theories—such as thermodynamics, transport phenomena, and fluid mechanics—and microscopic theories—such as statistical mechanics and the kinetic theory of gases and liquids. Microscopic theories explain the behavior of, predict the values of, and provide means to correlate macroscopic properties, such as activity coefficients and diffusion coefficients, on the basis of molecular or ionic properties. Quantitative success is seldom achieved without some additional empiricism. The macroscopic theories, on the other hand, provide both the framework for the economical measurement and tabulation of macroscopic properties and the means for using these results to predict the behavior of macroscopic systems.

NOTATION $\alpha_{i}^{\theta}$ property expressing secondary reference state, liter/mol B magnetic induction, $V\cdot s/cm^{2}$ $c_{i}$ concentration of species $i$, mol/liter $D$ electric displacement, $\text{C/cm}^{2}$ E electric field, V/cm f force, J/cm $f_{i}$ molar activity coefficient of species $i$ $F$ Faraday’s constant, 96,487 C/mol $H$ magnetic field strength, A/cm $m_{i}$ molality of species $i$, mol/kg $q$ electric charge, C $r$ distance or position, cm $R$ universal gas constant, 8.3143 $J/mol\cdot K$ $S$ surface area, $cm^{2}$ $T$ absolute temperature, $K$ $V$ volume, $cm^{3}$ $w$ work or interaction energy $z_{i}$ charge number of species $i$ $\Gamma_{i}$ activity coefficient $\epsilon$ permittivity, F/cm $\epsilon_{0}$ permittivity of free space, 8.8542 $\times 10^{-14}$ F/cm $\lambda_{i}^{\theta}$ property expressing secondary reference state, kg/mol $\mu$ magnetic permeability, $\Omega \cdot$ s/cm $\mu_{i}$ electrochemical potential of species $i$, J/mol $\rho_{e}$ electric charge density, $\text{C/cm}^{3}$ $\sigma$ surface charge density, $\text{C/cm}^{2}$ $\Phi$ electric potential, $V$

## REFERENCES

1. John David Jackson, Classical Electrodynamics, 2nd ed. (New York: Wiley, 1975). 2. James Clerk Maxwell, A Treatise on Electricity and Magnetism, Vol. $I$ (Oxford: Clarendon Press, 1892). 3. $K$. J. Binns and P. J. Lawrenson, Analysis and Computation of Electric and Magnetic Field Problems (New York: Macmillan, 1963). 4. Sydney Chapman and $T. G$. Cowling, The Mathematical Theory of Non-uniform Gases (Cambridge: University Press, 1939). 5. William $H$. Smyrl and John Newman, “Potentials of Cells with Liquid Junctions,” Journal of Physical Chemistry, 72 (1968), 4660-4671.
