# Chapter 23: Semiconductor Electrodes

SEMICONDUCTOR ELECTRODES Solid-state semiconductors have very low concentrations of mobile charge carriers, and the use of a semiconductor electrode can move the region with limitations of diffusion and migration from the solution side of the interface to the electrode side, with the creation of spatially large double-layer or space-charge regions. Illumination of such semiconductor electrodes can create additional charge carriers in the very region where interesting things are happening and provides an additional way to investigate the system.

Semiconductor electrodes can also have practical applications in sensors or perhaps solar energy conversion to:

1. Decompose water and provide a fuel for later use.

2. Operate on redox couples and store chemical energy within the cell or in auxiliary tanks.

3. Produce electrical energy directly.

At one time there was hope that a liquid, solid interface with a polycrystalline semiconductor would provide an inexpensive junction. Formation of a solid junction by diffusion of a dopant gave best results with single crystals because diffusion rates are much higher along grain boundaries. However, newer technologies of vapor or plasma deposition of thin films allow construction of solar cells with polycrystalline materials and remove this disadvantage of solid-state devices. At the same time, additional research with liquid-junction solar cells showed that corrosion is hard to avoid because of the necessity of matching band gaps to the energy of redox couples and the stability limitations of available materials.

Semiconductor electrodes are developed here as an extension of conventional systems governed by thermodynamic, transport, and kinetic considerations. Included is a tutorial on the mechanism of cell operation, including descriptions of band bending and straightening, interfacial phenomena, and current flow. Electrons and holes can be treated as chemical species, with activity-coefficient corrections if necessary. The semiconductor is then similar to a dilute electrolytic solution, but with homogeneous reactions involving generation and recombination of electrons and holes and with a fixed background charge due to the dopant atoms (in analogy to ion-exchange membranes).

Recent reviews include those of Uosaki and Kita[1] and Orazem and Newman.[2]

## 23.1 NATURE OF SEMICONDUCTORS

Conduction and Valence Bands in Solids The inner shells of electrons in an atom are associated with the corresponding nucleus and are not free to move in a solid. The outer shell of electrons may be involved in covalent bonding with adjacent atoms, or they may be associated with the crystal structure as a whole.

The quantum mechanical energy states associated with isolated atoms become merged in a solid. The states of a given energy in the isolated atoms then form, in the solid, a band of energies closely spaced within a narrow range. If an energy band is full, that is, the number of electrons matches the number of energy states available, then the electrons are not free to move within the solid because there are no adjacent sites of equal or nearly equal energy. This situation would correspond to a pure insulator at low temperatures, but it can be modified by one of three situations.

1. At low temperatures the electrons occupy the lowest available energy states. The highest-energy occupied band is called the valence band, and the lowest-energy unoccupied band is called the conduction band. As the temperature is increased, a larger proportion of electrons will have the energy to occupy states in the conduction band, and this will leave unoccupied states in the valence band. If the energy gap between the bands is modest, this effect will occur at modest temperatures, and the material is called a semiconductor rather than an insulator.

2. Impurity atoms in the lattice may have a different number of outer-shell electrons from the rest of the atoms. An extra electron will occupy a state in the conduction band, while a deficiency of an electron will create an unoccupied state in the valence band. Again, the situation will depend on temperature with the excess or deficient electron being localized with the impurity atom at very low temperatures. Such an impurity atom is said to be nonionized.

3. Two bands at the margin of occupied and unoccupied states may overlap in energies to form what is, in essence, a half-filled band. Here the electrons are free to move because there are always adjacent sites of nearly equal energy, and metallic conduction prevails, even down to very low temperatures.

Defects in the lattice structure of the solid can lead to electron energy states that do not match with energies of the bands. These are called trap states or simply traps and are of greater interest if the energy level lies between the valence and conduction bands. More nearly perfect crystals will have a lower density of trap states. Surfaces involve a discontinuity in the lattice structure and therefore a higher concentration of trap states, which are commonly called surface states. Again, more nearly perfect surfaces, perhaps those formed by etching, will have fewer surface states than less perfect surfaces such as those formed by machining. Trap states, both in the bulk and at a surface, can have a significant role in facilitating transfer of electrons between the conduction and valence bands.

Electrons have a spin $of_{2}^{1}$ and therefore obey Fermi-Dirac statistics. This means that the probability of occupancy of a state of energy $E$ is

$$
f(E) = \frac{1}{1 + \exp \frac{E-Ef}{kT}} , \tag{23.1}
$$

where $E_{f}$, called the Fermi energy (or Fermi level), is the energy level at which a state has a 50% probability of being occupied. For a semiconductor, the Fermi level is generally in the gap between the bands, and therefore the state with a 50% probability of being occupied would have to be a trap.

Electrons and Holes as Species The number of electrons in the conduction band can be expressed as an integral over the occupied states:

$$
n = \int_{E_{c}}^{\infty}f(E)N(E)dE, \tag{23.2}
$$

where $n$ is the concentration, in moles per unit volume, or the number density of electrons per unit volume of solid; N(E) is the density of states, per unit volume and per unit of energy, or by dividing by Avogadro’s number it is in moles per unit volume and per unit energy. The upper limit of integration could be taken as the upper energy of the conduction band since N(E) would become zero at the band edge.

Figure 23.1 illustrates the density of states in the relevant regions near the band edges, where N(E) is proportional to the square root of the distance from the band edge (see Problem 23.1). Also indicated are the lower edge $E_{c}$ of the conduction band, the upper edge $E_{v}$ of the valence band, the band gap $E_{g}$, and the Fermi energy $E_{f}$.

We restrict ourselves to temperatures such that all the electrons in the conduction band have energies very close to the lower edge $E_{c}$ of the band. Then all these occupied electronic states have nearly identical properties, and these electrons can be treated as one species. Integration of equation 23.2 allows the Fermi level to be related to the concentration of conduction band electrons, leading to the definition of the activity coefficient $f_{e^{-}}$ of electrons according to

$$
\exp ( \frac{E_{f} - E_{c}}{kT} ) = \frac{n}{N_{c}} f_{e^{-}}, \tag{23.3}
$$

where $N_{c}$ is the effective density of states for the bottom of the conduction band. Because of the way in which the integration is carried out, $N_{c}$ depends on the temperature. Higher energies can effectively be occupied at higher temperatures, and $N_{c}$ increases with $T$ (see Problem 23.1). The integration gives the composition dependence of $f_{e^{-}}$ shown in Figure 23.2 or approximately by

![Figure 23.1: Density of states N(E) versus energy level near the band edges. More, unfilled bands would lie above the energies shown, and more, filled bands would lie below.](images/Figure_23_1.png)

![Figure 23.2: Activity coefficients of holes and electrons.](images/Figure_23_2.png)

$$
\ln f_{e^{-}} = 0.334 \frac{n}{N_{c}} . \tag{23.4}
$$

See also Problem 23.5.

On the other hand, the valence band is mostly occupied, and it is convenient to place emphasis on the unoccupied states, which are termed holes since an electron can be put into them and they become occupied. The unoccupied states, at ordinary temperatures, are concentrated near the top of the valence band, and they can be treated collectively as the species, holes. Integration over unoccupied states in the valence band is similar to integration over occupied states in the conduction band and leads to

$$
\exp ( \frac{E_{v} - E_{f}}{kT} ) = \frac{p}{N_{v}} f_{h^{+}}, \tag{23.5}
$$

where $p$ is the concentration of holes, $N_{v}$ is the effective density of states for the top of the valence band, $E_{v}$ is the energy of the top of the valence band, and the activity coefficient $f_{h^{+}}$ is also given by Figure 23.2. It follows that the gap energy mentioned earlier is related to $E_{c}$ and $E_{v}$ :

$$
E_{g} = E_{c} - E_{v}. \tag{23.6}
$$

The Fermi-Dirac distribution has some interesting properties. We can see that f(E), the probability of occupancy, and 1 $-$ f(E), the probability of vacancy, have symmetric forms. The distribution goes properly from 1 at low energies to 0 at high energies, is sharp at low temperatures and more diffuse at high temperatures, and forces, even at low temperatures, occupancy of successively higher energy states until all the electrons have been accounted for.

When the Fermi energy is not close to the band edges, it frequently becomes convenient to adopt the Boltzmann approximation, whereby the 1 in the denominator is neglected and we have

$$
n \approx N_{c}\exp ( \frac{E_{f} - E_{c}}{kT} ) \tag{23.7}
$$

and

$$
p \approx N_{v} \exp ( \frac{E_{v} - E_{f}}{kT} ). \tag{23.8}
$$

The product of the electron and hole concentrations then becomes independent of the Fermi level:

$$
np \approx N_{c}N_{v} \exp ( \frac{-E_{g}}{kT} ), \tag{23.9}
$$

a formula that reminds us of the mass-action law of chemical thermodynamics. We should keep in mind, however, that replacement of the original Fermi-Dirac distribution in equation 23.1 by a Boltzmann distribution could imply probabilities of occupancy greater than 1 or accumulation of electrons into low energy states.

Doping Values of $N_{c}$ and $N_{v}$ can be quite low at least in comparison with aqueous electrolytic solutions. For a gallium arsenide semiconductor at $300\,\text{K}$, we use the values $N_{c} = 7.80 \times 10^{-7} mol/cm^{3}$ or $4.7 \times 10^{17}/cm^{3}$ and $N_{v} = 1.16 \times 10^{-5} mol/cm^{3}$ or $7 \times 10^{18}/cm^{3}$. Furthermore, with $E_{g} = 1.4\,\text{J}$/C, one can estimate a further reduction in the concentration of mobile charges according to equation 23.9:

$$
\sqrt{np} \approx (N_{c}N_{v})^{1/2}\exp ( \frac{-E_{g}}{2kT} ) = 5.228 \times 10^{-18} mol/cm^{3}. \tag{23.10}
$$

An important characteristic of semiconductors is that their properties can be modified greatly by adding small concentrations of dopant atoms to the intrinsic semiconductor. Atoms that can ionize to yield an additional electron are called donors, and their use produces n-doped semiconductors. Atoms that ionize by consuming or localizing an electron are called acceptors, and their use produces p-doped semiconductors. In the case of a compound semiconductor like CdS, a slight deficiency of $S$ atoms constitutes n-doping. For a group $IV$ semiconductor such as germanium or silicon, an element such as arsenic will be a donor while indium will be an acceptor.

In reality, the ionization level of acceptors and donors will depend on the temperature and the local Fermi level. We shall simplify the situation by assuming complete ionization under the conditions of interest. Thus, the concentrations $N_{a}$ and $N_{d}$ of acceptors and donors will imply a level of fixed charge in the semiconductor, positive if $N_{d} > N_{a}$, and vice versa. The charge is fixed because the acceptor and donor atoms are assumed to be immobile. Thus the electric charge density within the semiconductor is taken to be

$$
\rho_{e} = F(p - n + N_{d} - N_{a}). \tag{23.11}
$$

An appropriate level of doping would be between the intrinsic carrier concentration given by equation 23.10 and a value on the order of $N_{c}$ or $N_{v}$ . Smaller values would have negligible effect, and larger values would promote metallic properties. In the given range, the conductivity of the semiconductor can be varied by many orders of magnitude. The dopant level can vary with position. Furthermore, at different positions within the semiconductor with a given dopant level, the carrier concentrations can be reduced below $|N_{d} - N_{a}|$ and toward the value given by equation 23.10 (a situation called depletion) or increased toward a value of $N_{c}$ or $N_{v}$ (a situation called degeneracy, where the Fermi-Dirac distribution is not well approximated by the Boltzmann distribution). For GaAs we shall consider dopant levels in the range from $10^{13}$ to $10^{18}/cm^{3}$.

Electrical State Variable The numerical values given above for intrinsic concentrations of holes and electrons and for common dopant levels emphasize the fact that we are dealing with a very dilute solution, in fact, a very good approximation to the ideal-dilute solution mentioned in the last part of Section 3.5. Consequently, although the conductivity and the concentrations of charge carriers can change by many orders of magnitude, the basic character and composition remain fixed, and other properties such as mobilities or the band-gap energy are largely independent of dopant and charge carrier concentrations. Of course, extremely large dopant concentrations would change the basic character of the semiconductor, giving a variation of band-gap energy and perhaps a change of crystal structure. The environment of individual electrons and holes would change, much as the environment of individual ions changes in concentrated electrolytic solutions.

But let us stress the dilute nature of the semiconductor. Different regions of the semiconductor have nearly identical chemical composition, and the concept of the electrostatic potential loses some of the ambiguity associated with it in more concentrated solutions. To be specific, we can think of $\Phi$ as the cavity potential in this chapter. Figure 23.3 sketches the energy levels in the junction between two metals. The work function is the energy required to be imparted to electrons in order to free them from the metal. As the sketch suggests, the electron when free of the metal is at the cavity potential, and this is pictured as an electron in a cavity near the surface of the metal so that stray, external electric fields will not act on the electron or cause charge to accumulate at the metal-vacuum interface (see Figure 3.5). The Fermi level characterizes the energy of electrons in the metal, and as the sketch suggests, the work function is the difference between $-e\Phi$ and $E_{f}$.

The Fermi level itself can be associated with the electrochemical potential of electrons in the metals. In fact, the relationship is

$$
\mu_{e^{-}} = LE_{f} + constant, \tag{23.12}
$$

where $L$ is Avogadro’s number. The Fermi level is the same in the two metals in Figure 23.3, so that the electrons can be equilibrated between them. Since the work functions are different, the cavity potential must vary across the metal junction, as sketched in the figure. Consideration of Poisson’s equation 3.8 or Gauss’s law 3.11 suggests that there must be a double layer of charge at the junction between the two metals. Because of the high concentrations of electrons in the metals, the charge layer is very narrow.

The situation at a metal junction can be contrasted with the semiconductor junction in Figure 23.4. Here the junction is formed in one material by doping the left region with an excess of acceptor atoms and the right region with an excess of donor atoms. The Fermi level lies closer to the conduction band in the n-doped region. Since the Fermi level or electrochemical potential is uniform at equilibrium, the bands must bend from one region to the other. The work function is seen to depend upon the doping level. Because the concentration of charge carriers is much less than in the metals, the double charge layer is much thicker, perhaps 10 to $200\,\text{nm}$. The energies $E_{v}$ , $E_{c}$, and $-e\Phi$ all bend together, and it is convenient to use a single variable to characterize the electrical state. Thus, we can write

![Figure 23.3: Junction between two metals.](images/Figure_23_3.png)

![Figure 23.4: Junction between semiconductors of different doping levels.](images/Figure_23_4.png)

$$
E_{v} = E_{v}^{*} - e\Phi \tag{23.13}
$$

and

$$
E_{c} = E_{v}^{*} + E_{g} - e\Phi, \tag{23.14}
$$

where $E_{v}^{*}$ is a fixed value, independent of the electrical state, and equal to the valence band energy relative to vacuum. The relationship of band bending to the concentrations of holes and electrons is given by Poisson’s equation 3.8, which takes the form

$$
\frac{d^{2}\Phi}{dx^{2}} = - \frac{F}{\epsilon} (p - n + N_{d} - N_{a}). \tag{23.15}
$$

In the bulk of the n-doped region, electroneutrality prevails, and the electron concentration is higher than in the p-doped region. The converse statement is true for holes. While the dopant concentration might change somewhat abruptly at the junction, the concentrations of holes and electrons change gradually, while preserving the equilibrium relationship given by equation 23.9. The fixed dopant charges are not balanced by the carrier concentrations in the junction region, and a net charge distribution or double charge layer results. One can visualize this by taking the second derivative of the potential distribution in Figure 23.4 (see Figure 23.5).

![Figure 23.5: Potential, field, and charge density. Dopant levels are 2\times1016 and 6\times1016/cm3 in the p- and n-doped regions, respectively. T = 300K, and Eg = 1.4J/C.](images/Figure_23_5.png)

The nature of the semiconductor in the region of band bending is similar to that of the diffuse layer in an electrolytic solution at an electrode (Section 7.4). The approximations of ideal-dilute solutions hold better because of the lower concentrations, and the greater thickness of the region permits a greater opportunity to probe it. (Recall that the Debye length for electrolytic solutions is typically 0.1 to $1\,\text{nm}$.) One way to probe this region is to shine light on it and to study the behavior of holes and electrons generated by the illumination. This also provides the concept for direct conversion of solar energy into electrical energy. The greater thickness allows substantial variation in the potential across the region of band bending (such as that depicted in Figure 23.4), even though the electric field is smaller than that in the electrolytic double layer. The fixed charge associated with the dopant atoms is also important because it can force an even greater thickness to the region of space charge or departure from electroneutrality. The depletion region can be thicker than the Debye length for the semiconductor.

Band bending in semiconductors can also occur near the boundary of the semiconductor with a metal, a gas, or an electrolytic solution. Such a boundary can be expected to have a higher density of defects than the junction depicted in Figure 23.4, where the dopant level varies from left to right. These surface states or surface traps, alluded to earlier, are analogous to specifically adsorbed ions in the inner Helmholtz plane on the solution side of an interface. These states can number from $10^{10}$ to $10^{16} /cm^{2}$ (corresponding to 0.0016 to 1600 $\mu C/cm^{2}$) and are most important when their energy levels lie between $E_{v}$ and $E_{c}$. Attraction or repulsion of electrons by these surface states can also lead to a space-charge region within the semiconductor near the surface, like specific adsorption at an electrode-solution interface. The magnitude of the space charge can also be modified by polarizing the interface, like an ideally polarizable electrode. Similarly, electrode reactions, including corrosion of the semiconductor, can spoil the ideally polarizable nature of an interface.

Electrochemical Potentials It is particularly auspicious to treat the electrochemical potentials of electrons and holes by relating them to the concentrations and the electrostatic potential (see equation 3.16)

$$
\mu_{i} = \mu_{i}^{\theta} + RT \ln (c_{i}f_{i}) + z_{i}F\Phi. \tag{23.16}
$$

The very low concentrations would suggest that the activity coefficients could be taken to be unity (see Figure 23.2 and equation 23.4). The condition where $f_{i} = 1$ (infinite dilution) basically determines the value of the secondary-reference-state quantity $\mu_{i}^{\theta}$ .

The use of the Boltzmann approximation to the Fermi-Dirac statistics is equivalent to setting the activity coefficients to unity, and both approximations break down together when the concentration of holes or electrons approaches the effective density of states in the appropriate electron band.

In the semiconductor, the combination of holes and electrons is a possible homogeneous reaction

$$
e^{-} + h^{+} \rightleftharpoons 0. \tag{23.17}
$$

If this reaction is equilibrated, then

$$
\mu_{e^{-}} + \mu_{h^{+}} = 0, \tag{23.18}
$$

and a single Fermi level is adequate. In nonequilibrium situations, perhaps produced by electrochemical reaction or by illumination, this relationship does not hold, and one should use separate values for the electrochemical potentials. This is equivalent to using separate quasi-Fermi levels for the holes and electrons. The departure from equation 23.18 provides the driving force for the reaction of holes and electrons-perhaps thermal generation in a depletion region or recombination of excess holes and electrons created by illumination.

Within the semiconductor there are three unknowns or variables, $n, p$, and $\Phi$, whose values need to be determined as functions of position and time, a situation comparable to the binary electrolyte (see Section 11.4). Additional variables, such as the electrochemical potentials, are to be expressed in terms of $n, p$, and $\Phi$. Material balances on electrons and holes constitute two governing equations. Since the semiconductor is not electrically neutral, Poisson’s equation 23.15 prevails instead of the electroneutrality relation (see Section 11.8). The semiconductor material, including any dopants, plays the role of a solvent. The presence of the immobile dopant charges leads to behavior different from the binary electrolyte studied earlier.

The “nearly identical composition” of the semiconductor allows us to avoid certain philosophical questions that arise in somewhat more concentrated solutions. We have not heretofore inquired into the meaning of activity coefficients in a region of nonzero electric charge density nor have we sought to measure physical properties like diffusion coefficients in such regions. Notice that a theoretical model is used here to provide numerical values of activity coefficients, and there is no treatment of effects like variations of the composition of the medium. Any composition dependence of diffusion coefficients is also likely to be ignored.

Diffusion, Migration, and Homogeneous Reaction Equation 11.64 describes the flux densities of electrons and holes in terms of the gradient of the electrochemical potential. Within the solid semiconductor, the convective velocity can be taken to be zero, and with equation 23.16 for the chemical potential, we have

$$
\mathbf{N}_{i} = -D_{i}\nabla c_{i} - D_{i}c_{i}\nabla \ln f_{i} - \frac{z_{i}D_{i}F}{RT} c_{i}\nabla\Phi. \tag{23.19}
$$

The activity-coefficient term can frequently be neglected.

The diffusion coefficients themselves are much larger than we might expect from values for aqueous solutions, and this can compensate partially for the small charge carrier concentrations when the conductivity is computed. For GaAs at $300\,\text{K}$, we shall use the values 220 and $6.46\,\text{cm}^{2}$/s for the diffusion coefficients of electrons and holes, respectively.

Electrons and holes can recombine according to equation 23.17 and thereby annihilate each other. Physically, an electron is transferred from the conduction band to the valence band. The reverse reaction is the thermal generation of electrons and holes, whereby electrons are transferred from the valence band to the conduction band. At equilibrium, the rates of these two processes are equal, and equation 23.18 relates the electrochemical potentials of the species. This leads, in turn, to a relationship between the concentrations of holes and electrons (see equation 23.10)

$$
np = \frac{n_{i}^{2}}{f_{e^{-}}f_{h^{+}}} = \frac{N_{c}N_{v} \exp (-E_{g}/kT)}{f_{e^{-}}f_{h+}} . \tag{23.20}
$$

Let us take the activity coefficients to be unity. When the electron is transferred directly from band to band, the net rate of the thermal generation-recombination reaction can be written

$$
r = k_{th} - k_{rec}np = k_{rec}(n_{i}^{2} - np), \tag{23.21}
$$

whereby the recombination partial reaction is taken to be first order in both electrons and holes and the thermal generation to be independent of these concentrations. More complicated mechanisms have also been envisioned. Specifically, the processes can occur through intermediate trap states whose energy level lies within the band gap. Analysis of this mechanism can lead to the rate expression

$$
r = \frac{N_{t}k_{2}k_{4}(n_{i}^{2} - np)}{k_{1} + k_{2}p + k_{3} + k_{4}n} , \tag{23.22}
$$

where $N_{t}$ is the density of traps ($mol/cm^{3}$) and $k_{1}, k_{2}, k_{3}$, and $k_{4}$ are rate constants for processes of transfer of an electron between the valence band and the trap states, the trap states and the valence band, the trap states and the conduction band, and the conduction band and the trap states, respectively. The latter rate expression shows how the kinetics of the process is facilitated by an increase in the density of traps, which we can equate to a lack of perfection of the crystal structure. In principle, the band-to-band process and the trap-facilitated process can proceed in parallel.

For a doped semiconductor it is convenient to use the term minority carrier to refer to the species, electrons or holes, inherently reduced to a low level by the doping process. Departures from equilibrium concentrations would be more noticeable for the minority carrier. If excess minority carriers are injected into an electrically neutral, bulk semiconductor, they will recombine with pseudo-first-order kinetics. The lifetime $\tau$ of such minority carriers (the time required for decay by a factor of $1/e$) would be

$$
\tau = \frac{1}{k_{rec} N_{d} - N_{a}} \tag{23.23}
$$

for the band-to-band kinetic mechanism and

$$
\tau = \frac{k_{1} + k_{2}p + k_{3} + k_{4}n}{N_{t}k_{2}k_{4} N_{d} - N_{a}} \tag{23.24}
$$

for the trap-intermediate mechanism. In the latter expression, the majority concentration, $n$ or $p$, would be replaced by $|N_{d} - N_{a}|$ and the minority concentration by zero. The diffusion length $L_{i}$ of minority carriers, characteristic of the distances over which an excess over the equilibrium concentration can exist, is then given by

$$
L_{i} = (D_{i}\tau)^{1/2}. \tag{23.25}
$$

The photoresponse is an important aspect of semiconductor electrodes. Light, with photons having energy greater than the band-gap energy $E_{g}$, shining on the material generates electrons and holes independently of the thermal generation-recombination process described above. The rate is proportional to the light intensity, and the semiconductor is more or less transparent to the light. Consequently, we shall express the rate of generation of holes and electrons as

$$
r = \eta mq_{0}e^{-my}, \tag{23.26}
$$

where $q_{0}$ is the incident flux density $(mol/cm^{2}\cdot s), \eta$ is the fraction of the incident photons with energy greater than the band-gap energy, $m$ is the absorption coefficient ($cm^{-1}$), and $y$ is the distance in the direction of the light in the semiconductor. A photon must have an energy of $E_{g}$ in order to transfer an electron from the valence band to the conduction band. It is a challenge to recover as large a fraction of the energy $E_{g}$ as possible in the form of electrical or chemical energy. We investigate this in more detail in Section 23.3.

## 23.2 ELECTRIC CAPACITANCE AT THE SEMICONDUCTOR-SOLUTION INTERFACE

Let the system now consist of a doped semiconductor in contact with an electrolytic solution. We can think in terms of Figures 23.4 and 23.5 with the p-doped semiconductor region replaced by an electrolytic solution, and at first let us imagine that no electrochemical reactions occur at the interface and we have the analogue of the ideally polarizable electrode of Chapter 7. The profiles of potential, electric field, and charge density depicted in Figure 23.5 for distances greater than zero could still apply to the semiconductor region, at least under certain external conditions. If the potential of the semiconductor is changed relative to a reference electrode in the solution and the electrode remains ideally polarizable, the potential and charge distributions within the semiconductor will also change. The analysis of these changes leads to the electric capacitance of the semiconductor in a manner similar to that in Section 7.4 for the electrolytic solution. In fact, in the situation discussed here, there will also be a double layer in the solution since the charge must balance between the semiconductor and the solution in such a way that the interface as a whole remains electrically neutral-where the interface is defined to include any region of nonzero charge density even though this may extend $1000\,\text{nm}$ into the semiconductor.

At steady-state, equilibrium conditions, the charge density will depend on the local value of the electric potential. Let

$$
\phi = \frac{e\Phi - E_{v}^{*} + E_{f}}{kT} . \tag{23.27}
$$

The Fermi level will be uniform within the semiconductor at equilibrium, and one can solve for the value of $\phi$ in the bulk of the semiconductor by the requirement that the charge density be zero. Let this value be denoted $\phi_{fb}$, where “fb” denotes “flat band,” the condition where the potential is uniform.

The charge density of equation 23.11 becomes

$$
\rho_{e}(\phi) = F(N_{v}e^{-\phi} - N_{c}e^{\phi-E_{g}/kT} + N_{d} - N_{a}) \tag{23.28}
$$

with the use of the Boltzmann approximation of equations 23.7 and 23.8. When the activity coefficients are included, the expression is more complicated, but $\rho_{e}$ is still a function of $\phi$. The electric field, $E = - d\Phi/dy$, also becomes a function of $\phi$, and Poisson’s equation 3.8 takes the form

$$
\frac{d^{2}\Phi}{dy^{2}} = - \frac{dE}{dy} = - \frac{dE}{d\Phi} \frac{d\Phi}{dy} = E \frac{dE}{d\phi} \frac{e}{kT} = - \frac{\rho_{e}}{\epsilon} \tag{23.29}
$$

or

$$
\frac{dE^{2}}{d\phi} = - \frac{2kT}{\epsilon e} \rho_{e}(\phi) \tag{23.30}
$$

(compare equation 7.35). Integration gives

$$
E^{2} = - \frac{2kT}{\epsilon e} \int_{\phi_{fb}}^{\phi} \rho_{e}(\phi)d\phi. \tag{23.31}
$$

The surface charge density in the space-charge region of the semiconductor is given by

$$
q_{sc} = \int_{0}^{\infty}\rho_{e}dy = -\int_{0}^{\infty}\epsilon \frac{d^{2}\Phi}{dy^{2}} dy = \epsilon \frac{d\Phi}{dy} |_{y=0} = -\epsilon E(\phi_{0}), \tag{23.32}
$$

where $\phi_{0}$ is the value of $\phi$ at $y = 0$ (compare equation 7.33). One could go on to get the spatial distribution of $\rho_{e}, \phi$, and $E$ by means of an equation like 7.39; in fact, this was done to construct Figure 23.5. However, this is not necessary in order to obtain the capacitance $C_{sc}$ of the space-charge region in the semiconductor since $C_{sc}$ is related to $q_{sc}$:

$$
C_{sc} = - \frac{dq_{sc}}{d\Phi_{0}} = \frac{\epsilon F}{RT} \frac{dE(\phi_{0})}{d\phi_{0}} . \tag{23.33}
$$

Since $E$ is given by equation 23.31, the differentiation can be carried out to yield

$$
C_{sc} = - \frac{\rho_{e}(\phi_{0})}{E(\phi_{0})} . \tag{23.34}
$$

Figure 23.6 shows the semiconductor capacitance. (This is plotted versus $\Phi_{fb} - \Phi_{0}$ because of the custom in electrochemistry to use the potential of the electrode relative to the solution, rather than the reverse.) In contrast to the capacitance given by equation 7.48 or 7.49 for the diffuse double layer in an electrolytic solution, the minimum in $C_{sc}$ does not occur at the flat-band potential. The presence of the dopant and the immobile charge has made the capacitance asymmetric with respect to $\phi_{fb}$. Already at $\phi_{fb}$ there are very few holes in the n-doped material, and this situation prevails for most of the potential range. Displacement of the potential such that $\phi_{fb} < \phi_{0}$ draws even more electrons toward the interface, and the excess charge is relatively closer to the interface because of the exponential nature of the Boltzmann relation. Consequently, $C_{sc}$ increases, just as in the case of $C_{d}$, because the effective distance of separation in the capacitor decreases. Eventually, $C_{sc}$ levels off somewhat because $f_{e^{-}}$ increases, reflecting some saturation of the occupancy of states near the interface.

![Figure 23.6: Capacity of the space-charge region.](images/Figure_23_6.png)

Displacement of the potential such that $\phi_{fb} > \phi_{0}$ drives the electrons away from the interface, so that the excess charge is due to the immobile dopant atoms. Increasing $\phi_{fb} - \phi_{0}$ causes more immobile charge to be exposed, thereby increasing the effective separation distance of the capacitor and decreasing the value of $C_{sc}$. Eventually, the polarization becomes so extreme that the hole concentration becomes significant near the interface. Now the increase in charge occurs at a small effective separation distance, and $C_{sc}$ increases. When the inherent minority carrier concentration ($p$ in this case) rises and becomes significant compared to $|N_{d} - N_{a}|$, inversion is said to have occurred.

The Mott-Schottky plot in Figure 23.7 produces a straight line of $1/C_{sc}^{2}$ versus potential over a significant range of potential. This can be understood by a rearrangement of equation 23.34:

$$
\frac{1}{C_{sc}^{2}} = \frac{E^{2}(\phi_{0})}{\rho_{e}^{2}(\phi_{0})} = \frac{-2RT}{\epsilon F\rho_{e}^{2}(\phi_{0})} \int_{\phi_{fb}}^{\phi_{0}} \rho_{e}(\phi)d\phi. \tag{23.35}
$$

For $\phi_{0}$ somewhat below $\phi_{fb}, \rho_{e}(\phi_{0})$ becomes essentially equal to $F(N_{d} - N_{a})$, due to the dopant atoms, and the slope of the Mott-Schottky plot becomes

$$
\frac{d(1/C_{sc}^{2})}{d(\Phi_{fb} - \Phi_{0})} = \frac{2}{\epsilon F(N_{d} - N_{a})} . \tag{23.36}
$$

The straight-line plot fails in the vicinity of $\phi_{fb} \leq \phi_{0}$ because the majority carriers are now accumulating at the interface. $C_{sc}$ increases (or $1/C_{sc}^{2}$ decreases) as $\phi_{fb} - \phi_{0}$ decreases, but not as fast as required by equation 23.36. The straight-line plot also fails for significantly large values of $\phi_{fb} - \phi_{0}$, where inversion eventually occurs, the effective separation distance of the capacitor decreases, and $C_{sc}$ increases (or $1/C_{sc}^{2}$ decreases). Reference to Figure 23.6 suggests that the straight-line behavior in Figure 23.7 would extend out to about $\phi_{fb} - \phi_{0} = 1.1\,\text{V}$.

![Figure 23.7: Capacity in a Mott-Schottky plot.](images/Figure_23_7.png)

The Mott-Schottky plot has a significant place in the study of semiconductor electrodes and yields information on the flat-band potential (from the intercept at $1/C_{sc}^{2} = 0$) and the effective dopant level near the interface (from the slope). The intercept is displaced from the flat-band potential by an amount $RT/F$ for n-doping and -RT/F for p-doping if the Boltzmann approximation can be applied. Of course, significant potentials can lead to decomposition of the semiconductor or to electrochemical reaction of species in the solution, and the condition of an ideally polarizable electrode is violated.

Other parts of the interface, such as the inner region and the diffuse layer in the solution, have their own capacitances that can be regarded as being in series with the capacitance of the space-charge region (see, e.g., equation 7.53).

## 23.3 LIQUID-JUNCTION SOLAR CELL

Let us now add explicitly the possibility of an electrochemical reaction and of generation of electrons and holes by means of illumination (see Figure 23.8). Figure 23.9 shows potential profiles under three conditions: (a) at open circuit in the dark, (b) at open circuit with illumination at an intensity that approximates solar radiation that, because of the angle of the sun, has passed through twice as much air as when the sun is directly overhead (atmospheric mass 2, or AM-2), and (c) with illumination and passing current in the anodic direction such that the semiconductor electrode potential, relative to a reference electrode, is almost the same as it was in case (a). These examples are taken from the work of Orazem.[3,4]

More details need to be specified. The semiconductor is n-GaAs doped to a level of $6 \times 10^{16}/cm^{3}$. The electrolytic solution concentrations are $1\,\text{M}$ KOH, $0.8\,\text{M}$ $K_{2}Se$, and $0.1\,\text{M}$ $K_{2}Se_{2}$, and the electrode reaction is

$$
2Se^{2-} \rightarrow Se_{2}^{2-} + 2e^{-}. \tag{23.37}
$$

The Debye length is about $17\,\text{nm}$ for the semiconductor and $0.2\,\text{nm}$ for the solution. With a band gap of $1.4\,\text{J}$/C, the band bending for curve (a) is substantial. In fact, the electron and hole concentrations, as shown in Figure 23.10, vary so that electrons are the major charge carriers at the right while holes are in excess at the semiconductor-solution interface (inversion), and the intervening region is largely depleted.

Curves (a) in Figures 23.9 and 23.10 show band bending in the dark. This must result from an equilibrium distribution of charge among the space-charge region, the diffuse layer, the inner Helmholtz plane, and the inner surface states. The affinity of different regions for the various species is built into the system model through various equilibrium constants associated with possible chemical reactions. The 13 interfacial reactions depicted in Figure 23.8 include three major classes:

![Figure 23.8: Sketchoftheliquid-junctionphotovoltaiccell,showingassumedinterfacialreactions.Source:Mark E. Orazem and John Newman 1984.[5] Reproduced with permission of The Electrochemical Society, Inc.](images/Figure_23_8.png)

![Figure 23.9: Potential distribution for the photoelectrochemical cell with no interfacial kinetic limitations. Curve (a), open circuit in the dark; curve (b), open circuit under 882W/m2 illumination; and curve (c), near short circuit (i = -23.1mA/cm2) under illumination. The semiconductor is n-GaAs, and the solution contains 0.8 M K2Se, 0.1 M K2Se2, and 1 M KOH.](images/Figure_23_9.png)

![Figure 23.10: Concentrationdistributionsforthephotoelectrochemicalcellwithnointerfacialkineticlimitations. Curves and conditions are as in Figure 23.9. Concentrations are made dimensionless with the net dopant concentration Nd -Na. Source: Mark E. Orazem and John Newman 1984.[4] Reproduced with permission of The Electrochemical Society, Inc.](images/Figure_23_10.png)

1. Reactions of electrons (reactions 1, 10, and 11) or holes (reactions 2, 12, and 13) with surface states or the transfer (reactions 3 and 4) of electrons between surface states of different energy.

These are all reactions involving transfer of an electron from one energy level to another and are similar to the thermal generation-recombination reactions that can occur within the bulk of the semiconductor, although the densities of states and inherent rate constants can be quite different in the interfacial region.

2. Adsorption-desorption reactions (8 and 9) of $Se^{2-}$ and $Se_{2}^{2-}$ ions between the outer and inner Helmholtz planes.

3. The charge-transfer process (reactions 5, 6, and 7) where an adsorbed ion reacts with electrons from the surface states to produce the other ion of the redox couple.

While the values could be different from those built into this model, it is the parameters of the interfacial reactions that determine the amount of band bending. Even with current flowing and with illumination, the overall behavior of the system must be the composite result of the interaction of factors that we should understand and describe separately. A somewhat more general discussion of interfacial reactions is included in the next section.

Illumination of the semiconductor generates electrons and holes, generally tending to increase their concentrations relative to those prevailing at equilibrium. The potential gradient already established tends to drive the holes toward the semiconductor-solution interface and the electrons in the opposite direction.

In the absence of current flow, the electrons and holes accumulate in different regions and establish an electric field opposing that originally present in the dark. Thereby, the band bending in Figure 23.9 is decreased. If the counterelectrode is equilibrated with the same redox reaction, then the open-circuit cell potential was zero in the dark, and the decreased band bending under illumination causes the semiconductor electrode to become negative relative to the counterelectrode (or a redox reference electrode). Equilibrium no longer prevails; charge carriers are being generated by the photons and are recombining with a dissipation of energy. When the illuminated cell is shorted, this situation causes current to flow in the external circuit from the counterelectrode to the semiconductor electrode, thereby making the latter carry out an anodic reaction, such as that expressed in equation 23.37. Since the holes are regarded as a separate species and have accumulated near the interface, the anodic reaction could also be written as

$$
2Se^{2-} + 2h^{+} \rightarrow Se_{2}^{2-}. \tag{23.38}
$$

Mechanistically, this is regarded as different from equation 23.37. The occurrence of the anodic reaction or reactions allows the generated holes and electrons to pass out of the semiconductor, permitting their concentrations to drop and the band bending to increase toward that which had prevailed at equilibrium in the dark.

Figure 23.11 shows several current-potential curves for the system, with the doping level as a parameter. The curve labeled $0.896 \times 10^{-7} equiv/cm^{3}$ corresponds most closely to the parameters of Figures 23.9 and 23.10. The curves show an open-circuit potential and a limiting current. The former is determined by the degree of band bending in the dark and unbending under illumination (see Figure 23.9). This is affected, in turn, by the generation of holes and electrons by the light and by the rate of recombination, which occurs primarily at the boundary of the semiconductor and is affected by the rate constants for reactions of electrons. Thus, a semiconductor material with fewer defects at the surface will exhibit a higher open-circuit potential.

![Figure 23.11: Computed current-potential curves for an n-type GaAs anode with dopant concentration as a parameter. The semiconductor is 10Debye lengths thick in each case. Source: Mark E. Orazem and John Newman 1984.[4] Reproduced with permission of The Electrochemical Society, Inc.](images/Figure_23_11.png)

The observed limiting current is due to limitations of mass transfer and generation of holes in the semiconductor. An increase in the rate constants for reactions of electrons also decreases the limiting current by encouraging recombination at the interface rather than reaction with ions of the solution. The strength of the illumination, after correction for reflection losses, has a major effect on the limiting current since the illumination produces the charge carriers.

Other losses in the system, such as low rate constants for the ion-adsorption or charge-transfer reactions or the solution resistance, lower the cell potential in the range of intermediate currents, between open circuit and the limiting value, producing current-potential curves with a point of inflection.[4] This adversely affects the power performance of the cell.

Figure 23.11 emphasizes the effect of dopant level, a parameter subject to control in design and manufacture. One should like to optimize the dopant level, semiconductor thickness, and solar absorption coefficient in relation to each other so that the light is absorbed in the region of band bending and the generated charge carriers can be driven to the surface and the current collector. In Figure 23.11 a high open-circuit potential is observed with a low dopant concentration because the semiconductor is thicker and the band bending occurs over a greater distance. At higher dopant levels, the band bending is confined to a smaller region near the surface and is not matched with the absorption coefficient. Very low doping levels require the holes to diffuse farther to the interface, and recombination can occur leading to lower limiting currents.

The effect of varying the semiconductor thickness at constant doping level is described in Ref. [4], where other factors are also explored. Optimization of cell design with respect to shadowing and cell resistance due to placement of the counterelectrode has been investigated.[6]

## 23.4 GENERALIZED INTERFACIAL KINETICS

Often we wish to treat the kinetics of interfacial reactions. Sometimes we wish to recognize the overall reaction, which represents a boundary condition on adjacent phases; sometimes we wish to treat a detailed and complex reaction mechanism in which there may be both consecutive and parallel reactions and a number of intermediate species that do not appear in the overall reaction. Sometimes the interface is broken down to include at least one surface phase, or adsorbed layer, and perhaps several regions, as in Figure 23.8, where one sees an inner Helmholtz plane and a plane of inner surface states, as well as a diffuse layer in the solution and a space-charge region within the semiconductor. At times, these diffuse regions are treated like the adjacent bulk phases, having spatial extent but not being electrically neutral, and at other times one seeks a treatment that lumps these regions into a simpler, overall treatment. The purpose of the detailed treatment of complex mechanisms is to show the processes involved and to yield a suitable mathematical approximation to kinetic behavior, but it is also necessary to ensure that the kinetic treatment yields the correct thermodynamic behavior under equilibrium conditions.

Let us treat a reaction involving species at two planes, $\alpha$ and $\delta$ (see Figure 23.12). Electrons should have no special role; they constitute just one of several species-in fact, they may be a species present at both planes $\alpha$ and $\delta$. In order to have a defined direction, let $\alpha$ be closer to the “electrode terminal” and $\delta$ be closer to the “electrolytic solution” so that there is a specific direction for anodic charge transfer. In some examples the distinction may be arbitrary. Some examples of possible meanings for $\alpha$ and $\delta$ are:

![Figure 23.12: Planes in the interfacial region between an electrode and a solution. Species at plane \alpha, which is closer to the electrode terminal, can react with species at plane \delta, which is closer to the solution. Reaction can include transfer of an ion or molecule from plane \delta to plane \alpha.](images/Figure_23_12.png)

1. $\alpha = m$ and $\delta = 0$ for the overall reaction between metal and solution, where 0 denotes the solution “just outside the diffuse part of the double layer.”

2. $\alpha = m$ and $\delta = 1$ for charge transfer between a metal and the inner Helmholtz plane.

3. $\alpha = 1$ and $\delta = 2$ for ion adsorption between the inner Helmholtz plane ($\alpha$) and the outer Helmholtz plane ($\delta$).

4. Examples with the semiconductor electrode, for example, $\alpha$ representing the inner surface states and $\delta$ representing the inner Helmholtz plane (see Figure 23.8).

With no explicit mention of electrons, the electrode reaction is written as

$$
\sum_{i}s_{i}M_{i}^{z_{i}} \rightarrow 0. \tag{23.39}
$$

The amount of charge transferred still allows $n$ to be defined:

$$
n = -\sum_{\delta}s_{i}z_{i} = \sum_{\alpha}s_{i}z_{i}, \tag{23.40}
$$

and we shall write the reaction so that $n$ is positive. This means that $s_{i} > 0$ for anodic reactants and $s_{i} < 0$ for cathodic reactants, just as in Section 8.3.

The condition for equilibrium is (compare equation 2.7)

$$
\sum_{i}s_{i}\mu_{i} = 0, \tag{23.41}
$$

and departures from this relationship provide the driving force for the reaction. Consequently the surface overpotential $\eta_{s}$ can be defined by a reinterpretation of equation 8.2:

$$
nF\eta_{s} = \sum_{i}s_{i}\mu_{i}. \tag{23.42}
$$

We probably should reserve the term surface overpotential for an overall electrode reaction; here $\eta_{s}$ is the overpotential of a partial reaction or elementary step. Eventually, one needs to add a subscript, such as $l$, to all quantities referring to a particular reaction. This would include $\eta_{s}, n$, and $s_{i}$, as well as $\beta, k_{f}, k_{b}$, and $K$, introduced later, and the rate $r_{l}$ of the reaction itself.

Following the general dictates of Section 8.2, we should express the kinetics of the rate of reaction as

$$
r_{l} = \frac{i_{l}}{nF} = \frac{i_{0}}{nF} [\exp ( \frac{\alpha_{a}F}{RT} \eta_{s}) - \exp (- \frac{\alpha_{c}F}{RT} \eta_{s})]. \tag{23.43}
$$

According to the model construction of Section 8.3, we should write

$$
\begin{aligned}
r_{l} &= k_{f} (\prod_{si>0}a_{i}^{s_{i}})\exp [ \frac{(1 - \beta)nF}{RT} (\Phi^{\alpha} - \Phi^{\delta})] \\
&\quad - k_{b}(\prod_{si<0}a_{i}^{-s_{i}})\exp [ \frac{-\beta nF}{RT} (\Phi^{\alpha} - \Phi^{\delta})].
\end{aligned} \tag{23.44}
$$

(The subscripts $f$ and $b$ for forward and backward may be more general than a and $c$ for anodic and cathodic.)

The concentration $c_{i}$ in equation 8.26 has been replaced by the activity $a_{i}$ here so that it can be expressed as either $c_{i}$ or $\Gamma_{i}$ as appropriate to the treatment of the phases or planes $\alpha$ and $\delta$. For a metal electrode, $a_{i}$ for electrons may be taken to be unity and then not appear explicitly in the equation. For a plane or for surface trap states, it is appropriate to treat vacant sites explicitly as a species, with a stoichiometric coefficient and a place as one of the reactants or products in equation 23.44. This is the basis of the kinetic derivation of the Langmuir adsorption isotherm.

With the electrochemical potentials in phases $\alpha$ and $\delta$ written as

$$
\mu_{i}^{\alpha} = \mu_{i}^{A} + RT \ln a_{i}^{\alpha} + z_{i}F\Phi^{\alpha} \tag{23.45}
$$

and

$$
\mu_{i}^{\delta} = \mu_{i}^{\Delta} + RT \ln a_{i}^{\delta} + z_{i}F\Phi^{\delta}, \tag{23.46}
$$

where $\mu_{i}^{A}$ and $\mu_{i}^{\Delta}$ represent secondary-reference-state quantities for the two regions, substitution into equation 23.41 yields a Nernst relation

$$
\Phi^{\alpha} - \Phi^{\delta} = - \frac{RT}{nF} \ln (K \prod_{i}a_{i}^{s_{i}}), \tag{23.47}
$$

where

$$
K = e^{_{-\Delta G}^\circ_{/RT}} \tag{23.48}
$$

and

$$
\Delta G^\circ = -\sum_{\delta}s_{i}\mu_{i}^{\Delta} - \sum_{\alpha}s_{i}\mu_{i}^{A}. \tag{23.49}
$$

Comparison with the rate equation 23.44 at equilibrium shows that

$$
K = \frac{k_{f}}{k_{b}} . \tag{23.50}
$$

Equations 23.48 and 23.50 show that forward and backward rate constants for a complex reaction sequence cannot both be selected arbitrarily; they must be in harmony with the requirements of thermodynamics. Even if chemical thermodynamic data are not available for all the secondary-reference-state quantities for all species in all phases, particularly adsorption planes, calculation of equilibrium constants by means of equation 23.48 provides a convenient way of assuring thermodynamic consistency. It is equivalent to the determination of a set of independent chemical reactions and relating equilibrium constants of dependent reactions to those for the chosen set of independent reactions. Examples of dependent reactions can be found in the text associated with equations 2.129 through 2.137.

In establishing a table of chemical thermodynamic data (secondary-reference-state quantities) one is free to choose arbitrarily the values of the molar enthalpy and entropy of each element in a standard state (primary reference state)-usually the stable form of the element at $298.15\,\text{K}$. One is also free to choose the values for one charged species, due to the arbitrary zero of potential used in defining the electrical state. If one has no interest in relating the definitions of electrical state in phases of different composition, one can choose a charged species in each phase for an arbitrary reference. However, if one wishes the potential difference in equation 23.47 to have some clear meaning, the arbitrary choice is limited to one charged species in one phase. This would be the case if equation 23.47 were to represent the difference of cavity potentials between two phases, but then such cavity-potential measurements would have had to form part of the database used in establishing the secondary-reference-state quantities for charged species in one phase in harmony with those for another phase.

We have emphasized in Chapters 2 and 6 how one can avoid such difficult measurements if one sought the usual thermodynamic and kinetic quantities, such as the open-circuit potentials of cells or overall kinetic relationships. The quasi-electrostatic potential allowed one to do detailed computations accounting for the composition dependence of activity coefficients and transport properties. However, the microscopic model of kinetics among interfacial planes, and in particular the use of Gauss’s law, implies that one would like to use cavity potentials and perhaps be able to discover the seat of the electromotive force of an electrochemical power source.

For (empty) sites in an adsorption plane, the secondary-reference-state quantity $\mu_{i}^{A}$ can also be taken to be zero. Notice that activity coefficients are not generally used when $a_{i}$ in equation 23.44 is replaced by $c_{i}$ or $\Gamma_{i}$, but activity coefficients are implied to belong in equations 23.45 through 23.47, which are more strict, thermodynamically. This is consistent with the way the problem was approached in Chapter 8. In the macroscopic approach, the exchange current density $i_{0}$ depends in an unspecified way on the composition at planes $\alpha$ and $\beta$. This takes care of any thermodynamic requirements but provides no clues about this composition dependence itself. The microscopic model predicts such a dependence in a nonrigorous way and provides a basis for testing the applicability of alternative reaction mechanisms. The formal procedure described here applies also to nonelectrochemical reactions, where $n = 0$.

In the electrochemical case, it should be emphasized that Gauss’s law may need to be included in the set of governing equations in order to relate the potential distribution to the charge distribution that develops at the reaction planes. The use of Gauss’s law here is analogous to the use of Poisson’s equation 23.15 in the semiconductor, together with material balances and transport relations. In the diffuse charge layer in the solution another form of Poisson’s equation is needed, and, in the solution outside the diffuse layer, this reduces to the electroneutrality relation as an additional equation that permits the potential distribution to be determined.

## 23.5 ADDITIONAL ASPECTS

Semiconductor Electrode Kinetics Gerischer[7] has developed a quantum mechanical theory of electrode kinetics and applied it to redox reactions at semiconductor electrodes. Summaries of this work have been given by Vetter,[8] Erdey-Grúz,[9] and Hamnett.[10]

The theory shows:

1. Reaction of redox species in solution with holes is distinguished from that with electrons; that is, reaction 23.38 is different from reaction 23.37.

2. For redox couples with a positive potential, the exchange rate ($i_{0}$) at equilibrium will be higher for the reaction with holes (e.g., reaction 23.38). Conversely, for redox couples with a more negative potential, $i_{0}$ will be higher for the electron reaction.

3. Exponential or Tafel expressions are adequate approximations to the potential dependence of the four partial reactions defined above.

4. Other things being equal, the hole reactions are more favored in the anodic direction while electrons dominate in the cathodic direction. This can be related to the tendency to increase the appropriate charge-carrier concentration at the interface under the direction of polarization indicated. It also means that the symmetry factor $\beta$ is apparently closer to 1 (smaller anodic transfer coefficient) for the electron reactions and closer to zero (large anodic transfer coefficient) for the hole reactions. This can be stated equivalently in terms of Tafel slopes. These conclusions apparently describe the interaction of the semiconductor space-charge region with the interface and not just the kinetics of the interfacial reactions.

5. It is necessary to deal with the space-charge region separately, as discussed in the preceding sections, so that the electron and hole concentrations used are those near the interface (see Figure 23.10) and the potential difference applied to interfacial reactions is not just the applied (or easily measured) potential but is corrected for the potential variation within the space-charge region of the semiconductor, similar to the Frumkin correction in Section 8.4.

Fermi Level in the Solution Gerischer[7] regarded a redox species in solution, such as a $Fe(CN)_{6}^{3-}$ ion, as a possible site for an electron. The occupied site becomes $Fe(CN)_{6}^{4-}$, which we know and regard as a separate ionic species. Gerischer introduced the term Fermi level in the solution to denote a quantity perceived to relate to the electrochemical potential of electrons in the solution. Thus, one might write

$$
\mu_{e^{-}} = \mu_{Fe(CN)_{6}^{4-}} - \mu_{Fe(CN)_{6}^{3-}}. \tag{23.51}
$$

Uosaki and Kita[1] summarized criticisms of this approach.

The Fermi level in solution really represents a definition for a redox couple. One excludes reactions that involve either dissolution of the semiconductor or plating of some material on the semiconductor, both to preserve the structure of the electrode and to allow the Fermi level to refer only to the charge transfer of an electron. Plating and dissolution involve other species in or on the solid surface. If several redox couples are involved, different results would be obtained unless the several species (say, $Fe^{3+}, Fe^{2+}, Cu^{2+}, Cu^{+}$) were equilibrated. Rapid redox equilibration in the bulk can be expected with many couples, but there may be slow couples, and in principle one should go back to a general formulation where an $\eta_{s}$ value can be assigned to each reaction at the surface (see equation 23.42). This nonequilibrium concept should be extended to the semiconductor as well, where the holes and electrons are not in general in equilibrium with each other. Thus, the more general approach, outlined in the preceding sections, ascribes separate electrochemical potentials to each species-electrons and holes in the semiconductor and ionic species in the solution-and describes transport in bulk phases according to the gradient of the electrochemical potential (equation 23.19) and describes reactions between phases or planes by the departures from equilibrium as represented by $\eta_{s}$ (equation 23.42).

A motivation for using the Fermi level in the solution may come from a need to relate energy states in adjacent planes in an absolute manner, a procedure that would aid in the a priori estimation of rate constants for heterogeneous reactions.

In computations, the diffusion and migration terms in equation 23.19 may each be large but nearly cancel to produce a modest flux density $N_{i}$. Under the equilibrium circumstances discussed in Sections 23.2 and 23.3, the canceling is exact, and $N_{i} = 0$. Numerical accuracy can be enhanced by using the defined quantity

$$
A_{i} = c_{i}\exp ( \frac{z_{i}F}{RT} \Phi), \tag{23.52}
$$

which has many of the properties of the absolute activity (see $\lambda_{i}$ in Section 2.3). Equation 23.19 then becomes

$$
\mathbf{N}_{i} = -D_{i}c_{i}\nabla \ln A_{i}. \tag{23.53}
$$

Potential Distribution across Phases In earlier chapters, potential distributions are described only within a given phase, and potential differences between phases are understood to have an unspecified additive constant included because of the difficulty of defining and ascertaining the difference in electrical state between phases or regions of different composition. Thus the macroscopically defined surface overpotential $\eta_{s}$ is quickly introduced, and otherwise one focuses on the overall potential of complete cells, with both leads made of the same material. The quasi-electrostatic potential and the potentials of reference electrodes are introduced to probe the potential variation within a solution in a manner that can be related to the customary experimental measurements, which rely on a reference electrode.

This general approach leaves the student unclear about the seat, or exact location, of the electromotive force in a lead-acid battery or a hydrogen, oxygen fuel cell, where the positive electrode is the cathode on discharge. It is appropriate to retain this uncertainty because the equilibrium, open-circuit potential of the cell is determined largely by thermodynamic principles, and thus it involves reactions at both electrodes.

In idealized models one uses an electrostatic potential that is usually defined more vaguely. This occurs notably in Debye-H¨uckel theory of the distribution of ions around a central ion (Section 4.1), in the diffuse-layer structure (Section 7.4), and in models of electrode kinetics (Section 8.3). The semiconductors studied in this chapter conform well to the conditions of ideal-dilute solutions and prompt us to regard the potential being discussed to be the cavity potential. Another factor favoring this approach is the spatial extent of the charge region in the semiconductor, which allows us to imagine a macroscopic cavity being placed in the region. Such a cavity is too large to place at the inner Helmholtz plane or other planes directly at an interface. The general difficulty of making a cavity potential measurement and the eventual cancellation of the numerical value in most experiments governed by thermodynamics, interfacial kinetics, and transport phenomena discourage us from using the cavity potential extensively as an aid in treating electrochemical systems. The semiconductor system, with the important effects of light absorption in the region of band bending, prompts us to make more extensive use of the cavity potential in this application.

Figure 23.13 is a sketch of the variation of the cavity potential across the cell

$$
Pt \;\middle|\; \overset{K_{2}Se, K_{2}Se_{2},}{KOH, H_{2}O} \;\middle|\; n-GaAs \;\middle|\; Pt \tag{23.54}
$$

at equilibrium in the dark. We should obtain zero for the overall open-circuit potential independently of whether the electrode is Pt, C, or n-GaAs (in the absence of side reactions) and independent of whether we write the electrode reaction according to equation 23.37 or 23.38.

![Figure 23.13: Variation of cavity potential \Phi from a platinum counterelectrode, through an electrolytic solution andasemiconductorelectrode,andintoaplatinumcurrentcollector.Potentialjumpsoccuratthephaseboundaries, but the overall cell potential is zero at open circuit in the dark.](images/Figure_23_13.png)

With reference to Figure 23.9 one should be able to redraw Figure 23.13 to show the potential distribution with illumination. Unbending of the bands produces a nonzero open-circuit potential, and this is the source of the electromotive force of the cell. With passage of current in the illuminated cell, the bands bend again, and the cell potential decreases toward zero, but now with a current produced by the illumination.

Corrosion A semiconductor corrodes if it becomes unstable and decomposes under the operating conditions. At any electrode, oxidation or reduction reactions can be expected to occur, and consideration must be given to finding a stable electrode material and a compatible electrolytic environment without compromising the original purpose of the system. For example, GaAs could react anodically:

$$
GaAs + 6h^{+} + 2H_{2}O \rightarrow Ga^{3+} + AsO_{2}^{-} + 4H^{+}. \tag{23.55}
$$

According to the methods of Section 2.9, and with the help of tables of chemical thermodynamic data, $U^{\theta} = 0.057\,\text{V}$ for this reaction. Thus, GaAs would be expected to be unstable in the presence of a more positive redox couple, such as $Fe(CN)_{6}^{4-}/Fe(CN)_{6}^{3-}$ for which $U^{\theta} = 0.36\,\text{V}$. Similarly, a ferrous-ferric couple will corrode iron and many other metals.

Some semiconductors, such as CdS, will be subject to both anodic decomposition, such as

$$
CdS + 2h^{+} \rightarrow Cd^{2+} + S, \tag{23.56}
$$

or cathodic decomposition, such as

$$
CdS + 2e^{-} \rightarrow Cd + S^{2-}. \tag{23.57}
$$

A semiconductor stable at open-circuit in the dark may decompose under illumination or upon passage of current. In this case one must be able to evaluate $\eta_{s}$ for a decomposition reaction like equation 23.55, but this evaluation must be made under conditions prevailing at the interface. In particular, one must keep track of the variation of $\mu_{h^{+}}$ (or, equivalently, the quasi-Fermi level for holes or $ln A_{h^{+}}$ ) through the semiconductor, perhaps with a detailed model such as that used to obtain Figures 23.9 and 23.10. For assessing whether a given reaction can occur, one needs a combination of the potential and the hole concentration, which may be varying in an offsetting manner. (See the discussion preceding equation 23.52.) As a challenge, the student can try to sketch the variation of $ln A_{i}$ for holes and electrons under conditions of open-circuit illumination [curves (b) on Figures 23.9 and 23.10].

## PROBLEMS

23.1 If N(E) $= A_{c}(E - E_{c})^{1/2}$ near the band edge and if this form can be used effectively for all states with a significant probability of being occupied and if $E_{c} - E_{f}$ is large compared to kT, show that $√\pi$ $N = (kT)^{3/2}A$ .

$^{c} 2^{c}$ This value of $N_{c}$ corresponds to filling the conduction band to what level, expressed in units of kT, above the bottom of the band?

23.2 (a) What value of the activity coefficient would be obtained from Debye-Hückel theory (equation 4.21) for the intrinsic GaAs semiconductor? What value would be obtained with a doping level of $6 \times 10^{16}/cm^{3}?$ Assume that the permittivity of the material is $1.06 \times 10^{-12} C/V\cdot\text{cm}$.

(b) Calculate also the Debye length for these two cases, using equation 4.9. Remember to include the dopant in the sums over ionic species, even though they are not mobile.

23.3 (a) Estimate the Fermi-level position within the gap of GaAs for an n-doping level of $6 \times 10^{16}/cm^{3}$ and for a p-doping level of $2 \times 10^{16}$. How much is the work function changed by doping? Use the Boltzmann approximations for hole and electron concentrations, and set the electric charge density to zero in the bulk of the semiconductor.

(b) Calculate $n$ and $p$ for the two doping levels. If these two doping levels correspond to the regions in Figure 23.4, relate the overall band bending to a formula such as $RT n_{right} RT p_{left}$ $\Delta\Phi = ln = ln$ .

$F n_{left} F p_{right}$

23.4 Analyze the kinetics of the ferricyanide reduction if it is assumed to occur in the following three steps:

1. Adsorption of ferricyanide ion (from the outer Helmholtz plane to the inner Helmholtz plane):

$Fe(CN)_{6}^{3-} \rightleftharpoons [Fe(CN)_{6}^{3-}]_{ads}$.

2. Transfer of an electron from the metal to the adsorbed ion:

$e^{-} + [Fe(CN)_{6}^{3-}]_{ads} \rightleftharpoons [Fe(CN)_{6}^{4-}]_{ads}$.

3. Desorption of ferrocyanide ion (from the inner Helmholtz plane to the outer Helmholtz plane):

$[Fe(CN)_{6}^{4-}]_{ads} \rightleftharpoons [Fe(CN)_{6}^{4-}]$.

You need not treat the diffuse part of the double layer or the diffusion layer. Three potentials are involved: $\Phi_{m}$ of the metal, $\Phi_{1}$ of the inner Helmholtz plane, and $\Phi_{2}$ of the outer Helmholtz plane. Two volume concentrations, $c_{3}$ and $c_{4}$ of the ferricyanide and ferrocyanide ions at the outer Helmholtz plane, are involved. Surface concentrations $\Gamma_{3}$ and $\Gamma_{4}$ of the adsorbed species at the inner Helmholtz plane will eventually need to be eliminated from an overall kinetic expression. The potential $\Phi_{I}$ should also be eliminated. The total concentration of sites in the inner Helmholtz plane can be represented as $\Gamma_{max}$. Ferricyanide ions and ferrocyanide ions are the only charged adsorbed species.

You will need to formulate Butler-Volmer kinetic rate expressions for each of the three processes. You will need to formulate additional applications of Gauss’s law. Assume steady state, and take the current density to be specified.

Obtain a clear statement of the governing equations and independent variables before undertaking to eliminate the dependent variables. You are seeking an overall kinetic relation showing how the current density depends on the potential difference $\Phi_{m} - \Phi_{2}$ and the concentrations at the outer Helmholtz plane:

$i = f (\Phi_{m} - \Phi_{2}, c_{3}, c_{4})$.

23.5 (a) By substitution of N(E) and $N_{c}$ from Problem 23.1 and f(E) from equation 23.1 into equation 23.2, show that the electron concentration can be expressed as $n 2^{\infty}$ √x $dx$ $= \int$ , $N_{c} √\pi_{0} 1 + Be^{x}$ where $B = exp[(E_{c} - E_{f})/kT]$ and hence (from the definition 23.3 of $f_{e^{-}}$ ) that[11] $N_{c} √\pi$ $f = =$ .

$^{e^{-}} nB_{xdx}^{\infty√}$ $2B\int_{1+Be^{x}}$

(b) Show that $f_{e^{-}} \rightarrow 1$ as $B \rightarrow \infty$. Discuss whether this is the limit of infinite dilution of electrons in the semiconductor.

Note that evaluation of the above integral[12] gives $n/N_{c}$ as a function of $E_{c} - E_{f}$ and hence gives $f_{e^{-}}$ as a function of either $n/N_{c}$ (plotted in Figure 23.2) or as a function of $(E_{c} - E_{f})/kT$. Some curve fitting leads to the approximate equation 23.4 or to $0.75√\pi + B^{-1}[ln(B + 25)]^{1.5}$ $f =$ $^{e^{-}}$ B[ln(B $+ 25)]^{1.5}$

for $f_{e^{-}}$ as a function of $(E_{c} - E_{f})/kT$. The latter expression is convenient to use when computing the capacity of the space-charge region, leading to Figure 23.6.

## NOTATION

- $a_{i} c_{i}$ or $\Gamma_{i}$

- $A_{c}$ parameter related to $N_{c}$ (see Problem 23.1)

- $A_{i}$ electrically dependent activity, $mol/cm^{3}$

- $c_{i}$ concentration of species $i, mol/cm^{3}$

- $C_{sc}$ capacity of space-charge region, $F/cm^{2}$

- $D_{i}$ diffusion coefficient of species $i, cm^{2}/s$

- $e$ magnitude of electronic charge, $1.602 \times 10^{-19}$ C

- $E$ energy, $\text{J}$

- $E$ electric field, $\text{V/cm}$

- $E_{c}$ energy at lower edge of conduction band, $\text{J}$

- $E_{f}$ Fermi energy, $\text{J}$

- $E_{g}$ band-gap energy, $\text{J}$

- $E_{v}$ energy at upper edge of valence band, $\text{J}$

- $E_{v}^{*}$ value independent of electrical state, $\text{J}$

- $f$ probability of occupancy of a state

- $f_{i}$ activity coefficient of species $i$

- $F$ Faraday’s constant, 96,$487\,\text{C}$/mol

- $\Delta G^\circ$ “standard” Gibbs energy change for a reaction, $\text{J/mol}$

- $i_{0}$ exchange current density, $A/cm^{2}$

- $i_{l}$ current density for reaction $l, A/cm^{2}$

- $k$ Boltzmann constant, $1.38 \times 10^{-23}$ J/K

- $k_{b}$ rate constant in the backward direction

- $k_{f}$ rate constant in the forward direction

- $k_{rec}$ recombination rate constant

- $k_{th}$ thermal-generation rate constant

- $k_{1}, k_{2}, k_{3}, k_{4}$ rate constants for trap processes

- $K$ equilibrium constant $= k_{f} /k_{b}$

- $L$ Avogadro’s number, $6.0225 \times 10^{23}/mol$

- $L_{i}$ diffusion length, $\text{cm}$

- $m$ absorption coefficient, $cm^{-1}$

- $M_{i}$ symbol for the chemical formula of species $i$

- $n$ concentration of electrons, $mol/cm^{3}$

- $n$ number of electronic charges transferred in reaction

- $n_{i}$ intrinsic concentration, $mol/cm^{3}$

- $N_{a}$ acceptor concentration, $mol/cm^{3}$

- $N_{c}$ effective density of states for the bottom of the conduction band, $mol/cm^{3}$

- $N_{d}$ donor concentration, $mol/cm^{3}$

- N(E) density of states, $mol/cm^{3}\cdot\text{J}$

- $N_{i}$ flux density of species $i, mol/cm^{2}\cdot s$

- $N_{t}$ density of trap states, $mol/cm^{3}$

- $N_{v}$ effective density of states for the top of the valence band, $mol/cm^{3}$

- $p$ concentration of holes, $mol/cm^{3}$

- $q_{0}$ incident photon flux density, $mol/cm^{2}\cdot s$

- $q_{sc}$ charge in space-charge region, $C/cm^{2}$

- $r$ rate of generation of holes and electrons, $mol/cm^{3}\cdot s$

- $r_{l}$ net rate of reaction $l, mol/cm^{2}\cdot s$

- $R$ universal gas constant, $8.3143\,\text{J/mol}$\cdot $K$

- $s_{i}$ stoichiometric coefficient

- $T$ absolute temperature, $K$

- $U^{\theta}$ standard electrode or cell potential, $V$

- $x$ distance, $\text{cm}$

- $y$ distance in direction of light path, $\text{cm}$

- $z_{i}$ charge number of species $i$

- $\alpha_{a}, \alpha_{c}$ transfer coefficients

- $\beta$ symmetry factor

- $\Gamma_{i}$ surface concentration of species $i, mol/cm^{2}$

- $\epsilon$ permittivity, $\text{F/cm}$

- $\eta$ fraction of incident light with energy $> E_{g}$

- $\eta_{s}$ surface overpotential, $V$

- $\mu_{i}$ electrochemical potential of species $i$, $\text{J/mol}$

- $\mu_{i}^{A}, \mu_{i}^{\Delta}, \mu_{i}^{\theta}$ secondary-reference-state quantities, $\text{J/mol}$

- $\rho_{e}$ electric charge density, $C/cm^{3}$

- $\tau$ lifetime of minority carriers, $s$

- $\phi$ dimensionless potential

- $\phi_{0}$ value of $\phi$ at interface of electrode with solution

- $\phi_{fb}$ flat-band value of $\phi$

- $\Phi$ cavity potential, $V$

## REFERENCES

1. Kohei Uosaki and Hideaki Kita, “Theoretical Aspects of Semiconductor Electrochemistry,” Modern Aspects of Electrochemistry, No. 18 (New York: Plenum, 1986), pp. 1-60.

2. Mark $E$. Orazem and John Newman, “Photoelectrochemical Devices for Solar Energy Conversion,” Modern Aspects of Electrochemistry, No. 18 (New York: Plenum, 1986), pp. 61-112.

3. Mark Edward Orazem, Mathematical Modeling and Optimization of Liquid-Junction Photovoltaic Cells, Dissertation, University of California, Berkeley, 1983.

4. Mark $E$. Orazem and John Newman, “Mathematical Modeling of Liquid-Junction Photovoltaic Cells. $I$.

Governing Equations,” Journal of the Electrochemical Society, 131 (1984), 2569-2574.

5. Mark $E$. Orazem and John Newman, “Mathematical Modeling of Liquid-Junction Photovoltaic Cells. II.

Effect of System Parameters on Current-Potential Curves,” Journal of the Electrochemical Society, 131 (1984), 2574-2582.

6. Mark $E$. Orazem and John Newman, “Mathematical Modeling of Liquid-Junction Photovoltaic Cells. III.

Optimization of Cell Configurations,” Journal of the Electrochemical Society, 131 (1984), 2582-2589.

7. $H$. Gerischer, “Über den Ablauf von Redoxreaktionen an Metallen und an Halbleitern. III. Halbleiterelektroden,” Zeitschrift für physikalische Chemie N.F., 27 (1961), 48-79.

8. Klaus J Vetter. Electrochemical Kinetics (New York: Academic, 1967), pp. 121-128.

9. Tibor Erdey-Grúz, Kinetics of Electrode Processes (New York: Wiley-Interscience, 1972), pp 379-383.

10. Andrew Hamnett, “Semiconductor Electrochemistry,” in $R. G$. Compton, ed., Comprehensive Chemical Kinetics, Vol. 27, Electrode Kinetics: Reactions (Amsterdam: Elsevier, 1987), pp. 61-246, particularly pp. 124-128.

11. Arthur J. Rosenberg, “Activity Coefficients of Electrons and Holes at High Concentrations,” Journal of Chemical Physics, 33 (1960), 665-667.

12. J. McDougall and Edmund C. Stoner, “The computation of fermi-dirac functions,” Philosophical Transactions of the Royal Society of London, A 237 (1938), 67-104.
