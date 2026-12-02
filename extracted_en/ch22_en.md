# Chapter 22: Porous Electrodes

POROUS ELECTRODES Porous electrodes have numerous industrial applications primarily because they promote intimate contact of the electrode material with the solution and possibly a gaseous phase. Advantages are:

1. The intrinsic rate of the heterogeneous electrochemical reaction may be slow. A porous electrode can compensate for this by providing a large interfacial area per unit volume (e.g., $10^{4} cm^{-1}$).

2. Double-layer adsorption constitutes the basis for novel separation processes involving cycling of the electrode potential. Just as in conventional fluid-solid adsorption, a high specific interfacial area is desirable.

3. Important reactants may be stored in the solution in close proximity to the electrode surface.

This permits sustained high-rate discharge of the lead-acid cell.

4. A dilute contaminant can be removed effectively with a flow-through porous electrode. The proximity of the flowing stream to the electrode surface is again important.

5. Nonconducting reactants of low solubility can also be stored close to the electrode surface. For example, another solid phase (as in batteries) or a gas phase (as in fuel cells) may be incorporated into the system, or the reactants may be dissolved and forced through a porous electrode.

6. The compactness of porous electrodes can reduce the ohmic potential drop by reducing the distance through which current must flow. This has obvious advantages in reducing the losses in batteries and fuel cells. It may also permit operation without side reactions by providing potential control for the desired process.

If porous electrodes were trivially different from plane electrodes, there would be no motivation for their separate study. But here inherent complications arise because of the intimate contact between electrode and solution-the ohmic potential drop and the mass transfer occur both in series and in parallel with the electrode processes, with no way to separate them. One needs to develop an intuitive feeling for how and why the electrode processes occur nonuniformly through the depth of the electrode. Finally, we seek methods for designing a porous electrode for a particular application in such a way as to maximize the efficiency.

Even if we restrict ourselves to flooded porous electrodes (without a separate gaseous phase), a broad subject area remains. Battery electrodes illustrate an industrially important application of porous-electrode theory. Flow-through porous electrodes can be used for recovery and removal of electropositive metals (Ag, Au, Cu, Hg) from dilute solutions, for electro-organic synthesis, and for oxidation of unwanted organic pollutants and surfactants. Transient double-layer charging and adsorption are of interest in the determination of the internal area of porous electrodes, in some separation processes, and in the interpretation of impedance measurements on porous electrodes.

This chapter draws heavily on the reviews of Newman and Tiedemann.[1,2] These sources contain additional details and historical information.

## 22.1 MACROSCOPIC DESCRIPTION OF POROUS ELECTRODES

Porous electrodes consist of porous matrices of a single reactive electronic conductor or mixtures of solids that include essentially nonconducting, reactive materials in addition to electronic conductors. An electrolytic solution fills the void spaces of the porous matrix. At a given time, there may be a large range of reaction rates within the pores. The distribution of these rates will depend on physical structure, conductivity of the matrix and of the electrolyte, and on parameters characterizing the electrode processes themselves.

To perform a theoretical analysis of such a complex problem, it is necessary to establish a model that accounts for the essential features of an actual electrode without going into exact geometric detail. Furthermore, the model should be described by parameters that can be obtained by suitably simple physical measurements. For example, a porous material of arbitrary, random structure can be characterized by its porosity (void volume fraction), average surface area per unit volume, volume-average resistivity, and so forth. Similarly, one can use a volume-average resistivity to describe the electrolytic phase in the voids. A suitable model would involve averages of various variables over a region of the electrode small with respect to the overall dimensions but large compared to the pore structure. In such a model, rates of reactions and double-layer charging in the pores will have to be defined in terms of transferred current per unit volume.

Some authors represent the structure with straight pores, perpendicular to the external face of the electrode, and a one-dimensional approximation is introduced and justified on the basis of the small diameter of the pore compared to its length. As de Levie[3] points out, the mathematical equations are then essentially identical with those of the macroscopic model, although a parameter such as the diffusion coefficient has a different interpretation. We prefer to speak in terms of the macroscopic model.

Average Quantities In this macroscopic treatment, we disregard the actual geometric detail of the pores. Thus, we can define a potential $\Phi_{1}$ in the solid, conducting matrix material and another potential $\Phi_{2}$ in the pore-filling electrolyte. These quantities, and others to be defined shortly, are assumed to be continuous functions of time and space coordinates. In effect, the electrode is treated as the superposition of two continua, one representing the solution and another representing the matrix. In the model, both are present at any point in space.

Averaging is to be performed in a volume element within the electrode. The porosity is the void volume fraction $\epsilon$ within the element, and this is taken here to be filled with electrolytic solution. The element also contains representative volumes of the several solid phases that may be present. Let $c_{i}$ be the solution-phase concentration of species $i$, averaged over the pores. The superficial concentration is thus $\epsilon c_{i}$. For flow-through electrodes, $c_{i}$ is the preferred average concentration because it is continuous as the stream leaves the electrode. Furthermore, $c_{i}$, rather than $\epsilon c_{i}$, is likely to be used to correlate the composition dependence of diffusion coefficients, activity coefficients, and the conductivity of the solution phase.

The specific interfacial area a is the surface area of the pore walls per unit volume of the total electrode. Let $j_{in}$ be the pore-wall flux density of species $i$ averaged over this same interfacial area. The pore-wall flux density to be averaged is the normal component of the flux density of species $i$ at the pore wall, relative to the velocity of the pore wall, and in the direction pointing into the solution. The pore wall may be moving slightly because of a dissolution process. Thus, $aj_{in}$ represents the rate of transfer of the species from the solid phases to the pore solution (per unit volume of the total electrode).

Next, let $N_{i}$ be the average flux density of species $i$ in the pore solution when averaged over the cross-sectional area of the electrode. Thus, for a plane surface, of normal unit vector $n$, cutting the porous solid, $n\cdot N_{i}$ represents the amount of species $i$ crossing this plane in the solution phase, but referred to the projected area of the whole plane rather than to the area of an individual phase.

The superficial current density $i_{2}$ in the pore phase is due to the movement of charged species (compare equation 16.4):

$$
\mathbf{i}_{2} = F\sum_{i}z_{i}\mathbf{N}_{i}. \tag{22.1}
$$

Similarly, the current density $i_{1}$ in the matrix phase is defined to refer to the superficial area and not to the area of an individual phase.

Material Balance for Solutes Within a pore, in the absence of homogeneous chemical reactions, a differential material balance can be written for a species $i$. This equation can be integrated over the volume of the pores in an element of the electrode, and surface integrals can be introduced by means of the divergence theorem. Careful use of the definitions of average quantities yields[4] the material balance for species $i$:

$$
\frac{\partial\epsilon c_{i}}{\partial t} = aj_{in} - \nabla\cdot\mathbf{N}_{i}. \tag{22.2}
$$

This result applies to the solvent as well as the solutes.

Three different averages are represented in equation 22.2: $c_{i}$ is an average over the volume of the solution in the pores; $j_{in}$ is an average over the interfacial area between the matrix and the pore solution; and $N_{i}$ is an average over a cross section through the electrode, cutting matrix and pore. It should be borne in mind that the averages ideally involve a volume that is large compared to the pore structure and small compared to the regions over which considerable macroscopic variations occur.

Equation 22.2 states that the concentration can change at a point within the porous electrode because the species moves away from the point (divergence of the flux density $N_{i}$) or because the species is involved in electrode processes (faradaic electrochemical reactions or double-layer charging) or simple dissolution of a solid material. This latter term, $aj_{in}$ resembles the term that would describe the bulk production of a species by homogeneous chemical reactions. In the macroscopic model, the transfer or creation from the matrix phases appears to occur throughout the bulk of the electrode because of the averaging process.

Material Balance for Insertion Electrodes A significant class of electrodes involves insertion or intercalation in which an ion from the solution enters into the crystal lattice of a solid. At the same time, electrons enter or leave the crystal to maintain electroneutrality. This process represents an oxidation or reduction of the crystal. The open-circuit potential of the crystal, relative to a reference electrode, will depend on the concentration $c_{s}$ of intercalating ions. The nickel (NiOOH)/metal hydride (MH) battery is an example of a system with two insertion electrodes, whose reactions can be written as $NiOOHH_{y+\delta} + \delta OH^{-} \rightarrow NiOOHH_{y} + \delta H_{2}O + \delta e^{-}$ and $MH_{x+\delta} + \delta OH^{-} \rightarrow MH_{x} + \delta H_{2}O + \delta e^{-}$.

As written, an inserted proton (H) and a hydroxyl ion ($OH^{-}$) react to yield water.

With no volume changes in the insertion material and constant transference number, a mass balance on the inserted species is

$$
\frac{\partial c_{s}}{\partial t} = \nabla\cdot D\nabla c_{s} \tag{22.3}
$$

with a boundary condition that the flux density at the surface is equal to the rate of the electrochemical reaction.

The material ($MH_{x}$ or $NiOOHH_{y}$) has a well-defined potential relative to a reference electrode, such as mercury/mercuric oxide (Hg/HgO) in an aqueous KOH solution. This potential increases continuously as more protons are extracted from the solid. There are many more examples in lithium batteries.

Electroneutrality and Conservation of Charge A volume element within the porous electrode will be, in essence, electrically neutral because it requires a large electric force to create an appreciable separation of charge over an appreciable distance. We shall also take each phase separately to be electrically neutral. For the solution phase, this takes the form of equation 16.3. Our assumption here means that the interfacial region that comprises the electric double layer (where departures from electroneutrality are significant) constitutes only a small volume compared to any of the phases or the electrode itself. This will not be true for finely porous media and very dilute solutions, where the diffuse layer may be more than $10\,\text{nm}$ thick. Furthermore, we make no attempt here to treat electrokinetic effects like electro-osmosis and the streaming potential (see Chapter 9).

It is a consequence of the assumption of electroneutrality that the divergence of the total current density is zero. For the macroscopic model, this is expressed as (compare equation 11.14)

$$
\nabla\cdot\mathbf{i}_{1} + \nabla\cdot\mathbf{i}_{2} = 0; \tag{22.4}
$$

charge that leaves the matrix phases must enter the pore solution. In fact, combination of equations 22.1, 22.2, and 16.3 gives

$$
\nabla\cdot\mathbf{i}_{2} = aF\sum_{i}z_{i}j_{in} = ai_{n}, \tag{22.5}
$$

where $i_{n}$ is the average transfer current density (positive in the direction from the matrix phase into the solution phase); $\nabla \cdot i_{2}$ is the transfer current per unit volume of the electrode ($A/cm^{3}$) and is positive for an anodic current.

Faradaic Processes For a single electrode reaction, as represented in equation 16.7, Faraday’s law is expressed as (compare equation 16.8)

$$
aj_{in} = - \frac{as_{i}}{nF} i_{n} = - \frac{s_{i}}{nF} \nabla\cdot\mathbf{i}_{2} \tag{22.6}
$$

if the electrode is operating in a steady state or a pseudo-steady-state where double-layer charging can be ignored. Equation 22.2 becomes

$$
\frac{\partial\epsilon c_{i}}{\partial t} = -\nabla\cdot\mathbf{N}_{i} - \frac{s_{i}}{nF} \nabla\cdot\mathbf{i}_{2}. \tag{22.7}
$$

The polarization equation describes the faradaic transfer of charge from the matrix to the solution. This can be written in the general Butler-Volmer form (compare equation 16.10):

$$
\nabla\cdot\mathbf{i}_{2} = ai_{0}[\exp ( \frac{\alpha_{a}F\eta_{s}}{RT} ) - \exp (- \frac{\alpha_{c}F\eta_{s}}{RT} )], \tag{22.8}
$$

with the surface overpotential $\eta_{s} = \Phi_{1} - \Phi_{2} - U$, where $U$ is the open-circuit value of $\Phi_{1} - \Phi_{2}$ at the prevailing composition at the surface of the pores. The open-circuit cell potential $U$ can be taken to be zero if $\Phi_{2}$ is assessed with a reference electrode of the same kind as the working electrode, which we shall assume to be the case in Section 22.2. However, for insertion electrodes, $U$ is also a function of the amount of intercalation that has occurred, that is, it is a function of the concentration $c_{s}$ in the solid material.

Capacitive Processes In addition to faradaic reactions, electrode processes can involve charging of the electric double layer at the interface between the pore solution and the conducting phases of the matrix. For dependent variables we may choose $q$, the surface charge density on the electrode side of the double layer, and $\Gamma_{i}$, the surface excess or surface concentration of a solute species $i$. Here, we mean averages over the surface of the pores. These surface quantities can be taken to depend on the solution-phase composition, as represented by $c_{i}$ and on the electrode potential $\Phi_{1} - \Phi_{2}$, where $\Phi_{2}$ is measured with a given reference electrode. Since the interface as a whole is electrically neutral and the charge on the solution side of the double layer is comprised of the contributions of adsorbed solute species, the surface charge is related to the species surface excesses:

$$
q = -F\sum_{i}z_{i}\Gamma_{i}. \tag{22.9}
$$

A separate material balance can be written for a solute species at the interface (see Problem 9.5). In the absence of electrokinetic effects, that is, ignoring translation of the solution side of the double layer in a direction parallel to the surface, this becomes

$$
\frac{\partial a\Gamma_{i}}{\partial t} = aj_{in,faradaic} - aj_{in} = - \frac{as_{i}}{nF} i_{n,faradaic} - aj_{in}, \tag{22.10}
$$

where the subscript faradaic refers to charge or mass that is actually transported through the interface or is involved in a charge-transfer reaction. It is assumed in the last form that only a single electrode reaction is involved.

Addition of equation 22.10 according to equation 22.5 gives

$$
\nabla\cdot\mathbf{i}_{2} = ai_{n,faradaic} + \frac{\partial aq}{\partial t} ; \tag{22.11}
$$

the current transferred from the matrix to the solution is involved either in double-layer charging or in faradaic electrode reactions. One can use equation 7.27 to introduce the double-layer capacitance C into this equation.

Treatment of the concentration dependence of the surface excesses is just as complicated as it was for a nonporous electrode, and fundamental data are just as incomplete. The differential double-layer capacity is relatively easy to measure, and data are available over a wider range of concentrations than for $\Gamma_{i}$.

Transport Processes In the matrix phase, the movement of electrons is governed by Ohm’s law:

$$
\mathbf{i}_{1} = -\sigma\nabla\Phi_{1}, \tag{22.12}
$$

where $\sigma$ is the effective conductivity of the matrix. This quantity will be affected by the volume fraction of the conducting phase or phases, the inherent conductivity of each conducting solid phase, and the manner in which granules of conducting phases are connected together.

In a dilute electrolytic solution within the pores, the flux density of mobile solutes can be attributed to diffusion, dispersion, migration, and convection (compare equation 16.1):

$$
\frac{\mathbf{N}_{i}}{\epsilon} = -(D_{i} + D_{a})\nabla c_{i} - z_{i}u_{i}Fc_{i}\nabla\Phi_{2} + \frac{\mathbf{v}c_{i}}{\epsilon} . \tag{22.13}
$$

Since $N_{i}$ is the superficial flux density based on the area of both matrix and pore, one can think of $N_{i}/\epsilon$ as the flux density in the solution phase. Similarly, $v/\epsilon$ will be roughly the velocity in the solution phase if we take $v$ to be the superficial bulk fluid velocity, for example, the volumetric flow rate entering the electrode divided by its superficial area.

The ionic diffusion coefficient and mobility of a free solution require a correction for the tortuosity of the pores in order to yield $D_{i}$ and $u_{i}$. A porosity factor has already been taken out; that is, $\epsilon D_{i}$ might logically be regarded to be the effective diffusion coefficient of the species in the pore solution in the same way that $\sigma$ is the effective conductivity of the matrix. The effective conductivity $\kappa$ of the pore solution, introduced later in equations 22.20 and 22.21, is frequently expressed as

$$
\kappa = \kappa_{0}\epsilon^{1.5}, \tag{22.14}
$$

where $\kappa_{0}$ is the conductivity the solution would have outside any porous structure. In a similar manner, the bulk values of diffusion coefficients and mobilities would be multiplied (in the whole chapter) by $\epsilon^{0.5}$ to yield $D_{i}$ and $u_{i}$ values corrected for tortuosity. Equation 22.14 is simple and reasonably accurate; it is generally credited to Bruggeman.[5] Efforts to treat this dependence can be traced back to Maxwell.[6]

The dispersion coefficient $D_{a}$ represents the effect of axial dispersion-the attenuation of concentration gradients as a fluid flows through a porous medium. Plug flow does not prevail in the pores; fluid near the wall moves more slowly than fluid toward the center of the void space. The compensation for this convective nonideality appears as a diffusive phenomenon. However, the dispersion coefficient is not a fundamental transport property-it depends on the fluid mixing and vanishes in the absence of convective fluid motion. A correlation is referred to in Section 22.6 on flow-through porous electrodes.

When equation 22.13 is substituted into equation 22.1, an equation similar to equation 11.11 is obtained-Ohm’s law for solutions is modified by the presence of concentration gradients.

Limiting cases of transport laws are likely to receive special treatment. For example, migration can be neglected for the reaction of a minor component from a solution with excess supporting electrolyte (see Chapter 19). On the other hand, the more sophisticated concentrated-solution theory (see Chapter 12 and below) can replace the dilute-solution approximation.

Concentrated Binary Electrolyte Many battery systems involve solutions of a single electrolyte. Consequently, it is desirable to develop the theory with all possible exactness, particularly since the equations to use are not overly complicated and thermodynamic and transport data are frequently available for binary solutions. Flux densities relative to the mass-average, molar-average, and solvent velocities are stated in Chapter 12. Newman and Chapman[7] showed how the volume-average velocity $v^{◽}$ can be used.

For the binary system, there are three material balances, equation 22.2, one for each species. These three material balances can be rearranged to yield three equivalent expressions that emphasize one physical feature or another. The simplest form is the charge-conservation equation, which takes the form of equation 22.4 for porous electrodes. The second and third forms are

$$
\begin{aligned}
\epsilon \frac{\partial c}{\partial t} + \mathbf{v}^{◽}\cdot\nabla c &= \nabla \cdot [\epsilon(D + D_{a})\nabla c] \\
&\quad + ac_{0}V_{0}( \frac{t_{-}^{0}}{\nu_{+}} j_{+n} + \frac{t_{+}^{0}}{\nu_{-}} j_{-n}) - acV_{0}j_{0n} \\
&\quad - c_{0}V_{0} \frac{\mathbf{i}_{2}\cdot\nabla t_{+}^{0}}{z_{+}\nu_{+}F} + \frac{c\epsilon(D + D_{a})}{c_{0}V_{0}} (\nabla c)\cdot\nabla V_{e}
\end{aligned} \tag{22.15}
$$

and

$$
\begin{aligned}
\frac{\partial\epsilon}{\partial t} + \nabla\cdot\mathbf{v}^{◽} &=a[V_{0}j_{0n} + \frac{V_{e}t_{-}^{0}}{\nu_{+}} j_{+n} + \frac{V_{e}t_{+}^{0}}{\nu_{-}} j_{-n}] \\
&\quad - V_{e} \frac{\mathbf{i}_{2}\cdot\nabla t_{+}^{0}}{z_{+}\nu_{+}F} - \epsilon \frac{D + D_{a}}{c_{0}V_{0}} (\nabla c)\cdot\nabla V_{e}.
\end{aligned} \tag{22.16}
$$

Remember that these three equations have been manipulated substantially from the original material balances. Equation 22.15 can be regarded as an equation for the concentration of the electrolyte, a variant of equation 12.14. It is complicated because no approximations have been made. Note that, if the partial molar volume $V_{e}$ of the electrolyte and the transference number $t_{+}^{0}$ are constant, this reduces to

$$
\begin{aligned}
\epsilon \frac{\partial c}{\partial t} + \mathbf{v}^{◽}\cdot\nabla c &=\nabla\cdot[\epsilon(D + D_{a})\nabla c] + ac_{0}V_{0}( \frac{t_{-}^{0}}{\nu_{+}} j_{+n} + \frac{t_{+}^{0}}{\nu_{-}} j_{-n}) \\
&\quad - acV_{0}j_{0n},
\end{aligned} \tag{22.17}
$$

a form very similar to the idealized equation 17.2 of convective diffusion. Equation 22.16 similarly simplifies to

$$
\frac{\partial\epsilon}{\partial t} + \nabla\cdot\mathbf{v}^{◽} = a[V_{0}j_{0n} + \frac{V_{e}t_{-}^{0}}{\nu_{+}} j_{+n} + \frac{V_{e}t_{+}^{0}}{\nu_{-}} j_{-n}]. \tag{22.18}
$$

This can be regarded as an idealized equation of continuity (cf. equation 15.3). The reason for mentioning these equations is that we may wish frequently to approximate $V_{e}$ and $t_{+}^{0}$ as constant while still retaining the composition dependence of $D$ and $\kappa$. The volume-average velocity $v^{◽}$ has the advantage that its divergence becomes close to zero if $V_{e}$ is constant. From these equations one can see explicitly how production or consumption of species $+, -$, and 0 as well as porosity changes and volume changes on mixing influence the concentration of the solution and the fluid velocity. Equation 22.32 (see Section 22.4) can be used to eliminate $\partial\epsilon/\partial t$ from equations 22.16 or 22.18.

Equation 12.27 is used to describe the potential variation in a concentrated binary electrolyte as measured by a reference electrode directly immersed in the solution. ($\nabla\mu_{e}$ can be replaced by a concentration gradient according to equation 2.32.) There is a problem keeping straight what potential is being used. See the discussion in the latter part of Section 12.4. Is the potential measured with an electrode of the same kind as the working electrode, immersed in the same solution, or is it assessed with a reference electrode of a given kind? See Section 5.7. In the former case, the stoichiometric coefficients of the reference electrode should appear in the modified Ohm’s law equation (see equation 12.27); in the latter case, the potential is more like an electrostatic or quasi-electrostatic potential or the potential relative to a given reference electrode. We want to follow the first approach so that liquid junction potentials do not need to be introduced into a discussion where they are otherwise absent. Such questions are raised in Problem 7.4 and answered in Section 5.7.

Thermal Behavior An electrochemical cell frequently changes temperature during operation. As a first approximation, the central part of the cell, containing the electrodes and separator, can be taken to be at a uniform temperature, but one that changes with time. A simple energy balance yields

$$
C_{p} \frac{dT}{dt} = (U - V - T \frac{\partial U}{\partial T} )I + h_{0}(T_{a} - T). \tag{22.19}
$$

The irreversible heat generation term (per unit of separator area) is ($U -$ V)I, where $V$ is the cell potential, $U$ is the open-circuit value of $V$, and $I$ is the current density; $U - V$ can be regarded as the potential loss due to overpotentials and ohmic potential drop, although they may result from complicated processes in both series and parallel connection. The product ($U -$ V)I is always positive because $U - V$ changes sign when $I$ changes sign. The reversible heat-generation term is -TI ($\partial U/\partial T$) and is directly related to the entropy change due to the electrochemical reaction. It changes sign when the current density $I$ changes sign. The heat entering the cell ($W/cm^{2}$) is described by the heat-transfer coefficient $h_{0}$ (based on a unit area of the separator) and the temperature difference $T_{a} - T$, where $T_{a}$ is the ambient temperature. The energy related to the temperature rise is given by $C_{p}(dT/dt)$, where $C_{p}$ is the heat capacity of the cell per unit of separator area. This heat balance and the resulting temperature rise are necessarily simplified, and one may wish to calculate detailed temperature distributions. Bernardi et al.[8] discuss a more general energy balance. The simplified balance ignores heat-of-mixing effects, but these are estimated by Thomas and Newman[9] to be quite modest. See also Chapter 13. Rao and Newman[10] include the local generation of heat in insertion electrodes.

Summary The equations governing porous electrodes are diverse, but they build upon the material in the earlier chapters of the text. Transport in the matrix phase (equation 22.12) and in the solution phase (equation 22.13) enters into material balances (equation 22.2 or 22.17) and involves coupling through polarization relations (equation 22.8) and capacitative effects in such a way that the electrolytic processes may look like a homogeneous term in the material balances (compare equation 16.3). There are several unknowns, such as concentration, potentials, flux densities, and temperature, that are closely coupled and are likely to satisfy nonlinear partial differential equations. Succeeding sections show how some of this works in terms of specific systems, approximations, and boundary conditions.

## 22.2 NONUNIFORM REACTION RATES

This section is designed to illustrate, by means of examples that can be solved analytically, how transport and electrode processes interact to produce nonuniform reaction rates and to set the stage for later developments where many processes are still coupled and where computer solutions may be required to reveal the essential behavior of systems.

Many special cases are treated in the literature. The simplest assume that the solution phase is uniform in composition-either because the current has just been switched on and the concentrations have not had time to change or because there is forced convection through the electrode so as to maintain the composition uniform. Double-layer charging is also to be ignored. One can still vary the relative electric conductivities of the two phases, the thickness of the electrode, and the form of the polarization equation expressing the electrochemical kinetics.

Consider a porous electrode in the form of a slab of thickness $L$, as sketched in Figure 22.1. The electrode is in contact with an equipotential metal surface (a so-called current collector) on one side at $x = L$ and in contact with an electrolytic solution on the other at $x = 0$. In such problems, it is convenient to specify the superficial current density $I$ flowing through the electrode rather than the potential difference across it. Positive values of $I$ will correspond to anodic currents. The structure of the electrode will be taken to be uniform.

The four governing differential equations take on a one-dimensional form. Equation 22.4 expresses conservation of charge. Equation 22.13 can be added over species according to equation 22.1 to yield Ohm’s law for the pore solution

$$
\mathbf{i} = -\kappa\nabla\Phi , \tag{22.20}
$$

![Figure 22.1: Schematic of a one-dimensional porous electrode. Source: Newman and Tobias 1962.[11] Repro- duced with permission of The Electrochemical Society, Inc.](images/Figure_22_1.png)

where

$$
\kappa = \epsilon F^{2}\sum_{i}z_{i}^{2}u_{i}c_{i}, \tag{22.21}
$$

and equation 22.12 is the same law for the matrix. The polarization equation 22.8 describes the transfer of charge from the matrix to the solution.

Sufficient boundary conditions include

$$
i_{2} = -I, i_{1} = 0, \Phi_{2} = 0 at x = 0, \tag{22.22}
$$

$$
i_{2} = 0 at x = L. \tag{22.23}
$$

These say that at the electrode-solution interface ($x = 0$) the current is carried entirely by the pore electrolyte, while at the metal backing the current is carried entirely by the matrix. As an arbitrary reference of potential, we choose $\Phi_{2} = 0$ at $x = 0$. Somewhere within the electrode, between $x = 0$ and $x = L$, the current is transferred from the solution to the matrix, and the rate of reaction is proportional to $di_{2}/dx$.

The reaction distribution is generally nonuniform within the electrode. To minimize the ohmic potential drop, the current tends to divide between the solution and the matrix in proportion to their effective conductivities. However, this requires high reaction rates near $x = 0$ and/or $x = L$. Slow electrode reaction kinetics forces the reaction to be more uniformly distributed in order to reduce the transfer current density. These competing effects of ohmic potential drop and slow reaction kinetics determine the resulting distribution. Figure 22.2 shows an equivalent circuit of the porous electrode (under conditions of a linear polarization equation) illustrating the current flowing through the matrix and solution resistances and the transfer from one phase to the other.

For the problem as formulated above, four dimensionless ratios govern the current distribution. These can be stated as a dimensionless current density (compare equation 18.13)

$$
\delta = \frac{\alpha_{a}FIL}{RT} ( \frac{1}{\kappa} + \frac{1}{\sigma} ), \tag{22.24}
$$

a dimensionless exchange current for the electrode (compare equation 18.11) Fai $L^{2}$ the ratio $\alpha_{a}/\alpha_{c}$ of the transfer coefficients in the polarization equation 22.8, and the ratio $\kappa/\sigma$ of the effective conductivities of the solution and matrix phases.

![Figure 22.2: Electric analog of a porous electrode with ohmic resistances representing matrix and pore solution (upper and lower horizontal resistors) and kinetic resistance (vertical elements). The vertical branches also have elements representing a cell of potential U.](images/Figure_22_2.png)

The first two, $\delta$ and $\nu^{2}$, are ratios of the competing effects of ohmic potential drop and slow electrode kinetics. For large values of either $\delta$ or $\nu^{2}$, the ohmic effect dominates, and the reaction distribution is nonuniform. The ratio $\alpha_{a}/\alpha_{c}$ seems to be unavoidable, but its role is more difficult to discern. For small values of $\kappa/\sigma$, the reaction occurs preferentially near the electrode-solution boundary at the expense of the region near the backing plate.

The description of a porous electrode in the absence of concentration variations is similar to that of the secondary current distribution at a disk electrode, discussed in Section 18.3. It is customary to introduce one of two approximations to the polarization equation 22.8. For very low overpotentials, this can be linearized to read

$$
\frac{di_{2}}{dx} = (\alpha_{a} + \alpha_{c}) \frac{ai_{0}F}{RT} (\Phi_{1} - \Phi_{2}). \tag{22.26}
$$

On the other hand, at very high overpotentials, one or the other of the terms on the right in equation 22.8 can be neglected. The first term is neglected for a cathode, the last term for an anode. This is the Tafel approximation.

For systems with a finite conductivity of each phase, the solution of these equations with the linear electrode kinetics has been given by Euler and Nonnenmacher[12] and restated by Newman and Tobias.[11] These last workers also obtained the solution for Tafel polarization.

Reference [1] reviews in more detail the many special cases that were treated in the early years.

One feature of the results is the nonuniformity of the reaction rate within the electrode. Figure 22.3 shows the distribution of reaction rate for Tafel kinetics and for $\sigma = \kappa$. As in the classical secondary-current-distribution problem, the value of $ai_{0}$ is unimportant as long as the backward reaction can truly be neglected. In the Tafel case, the current distribution depends only on the parameter $\delta$ and on the ratio $\kappa/\sigma$. (For cathodic polarization in the Tafel range, replace $\alpha_{a}$ by $-\alpha_{c}$ in equation 22.24 in order to use these results.) For a small value of $\delta$, the reaction is uniform; but for large values of $\delta$, the reaction takes place mainly at the electrode interfaces. The ratio $\kappa/\sigma$ serves to shift the reaction from one face to the other so that the reaction is somewhat more uniform as $\kappa$ approaches $\sigma$ at constant $\delta$.

![Figure 22.3: Reduced current distribution for Tafel polarization with \sigma = \kappa. Source: Newman and Tobias 1962.[11] Reproduced with permission of The Electrochemical Society, Inc.](images/Figure_22_3.png)

Curves for the linear-polarization equation would have the same general appearance as Figure 22.3. In analogy with the classical problem of the secondary current distribution, the reduced distribution depends only on the parameter $\nu$ and on the ratio $\kappa/\sigma$ and is independent of the magnitude of the current. The distribution becomes nonuniform for large values of $\nu$, that is, for large values of the exchange current density, the specific interfacial area, or the electrode thickness or for small values of the conductivities. The ratio $\kappa/\sigma$ still shifts the reaction from one face to the other.

Potential distributions for Tafel kinetics are illustrated in Figure 22.4 for

$$
\alpha_{a} \frac{Fai_{0}L^{2}}{RT} ( \frac{1}{\kappa} + \frac{1}{\sigma} ) = 0.1. \tag{22.27}
$$

(For Tafel kinetics, with a given value of $I$, changes in $ai_{0}$ merely add a constant to $\Phi_{1} - \Phi_{2}$ without affecting the current or potential distributions in any other way. Remember also that $U$, taken here to be zero, would also add a constant to $\Phi_{1} - \Phi_{2}.$) The slope of the curves gives the current density flowing in either the matrix or the pore solution, according to Ohm’s law. Consequently, the second derivative of either $\Phi_{1}$ or $\Phi_{2}$ is related to the local reaction rate, that is, the rate at which current is transferred from one phase to the other. The difference $\Phi_{1} - \Phi_{2}$ also gives this reaction rate through the polarization equation.

![Figure 22.4: Potential distributions for Tafel polarization with \sigma = \kappa. Here \beta = \alphaaF/RT (or -\alphacF/RT for cathodic currents). Source: Newman and Tiedemann 1975.[1] Reproduced with permission of the American Institute of Chemical Engineers.](images/Figure_22_4.png)

The total potential loss in the electrode, a combination of kinetic or surface overpotential and ohmic potential drop, is given by the difference between the potential $\Phi_{1}$ in the matrix at the current collector and the potential $\Phi_{2}$ in the pore solution at the pore mouth (where $\Phi_{2}$ was actually taken to be zero in equation 22.22). For linear polarization, this loss can be expressed as

$$
\frac{\Phi_{1}(L) - \Phi_{2}(0)}{I} = \frac{L}{\kappa + \sigma} [1 + \frac{2 + (\sigma/\kappa + \kappa/\sigma)\cosh \nu}{\nu \sinh \nu} ]. \tag{22.28}
$$

This formula can be broadened in applicability to include capacitive,[13] intercalation, and impedance[14] effects if one is still willing to ignore concentration changes in the pore electrolyte.

The potential loss for Tafel polarization is plotted in Figure 22.5 under the condition of equation 22.27. This Tafel plot has a slope of 2.303 for low values of $\delta$. As $\delta$ increases, the potential drop due to resistance becomes important. For a high conductivity of one phase, a double Tafel slope results, as pointed out by Ksenzhek and Stender[15] and by Winsel[16] among others. Thus, the lower curve in Figure 22.5 attains a slope of 4.605 for large $\delta$. If both conductivities are nonzero, the ohmic contribution to the potential loss will eventually dominate. Thus, the upper curve in Figure 22.5 becomes linear in $\delta$, not linear in the logarithm of $\delta$. The behavior of both curves for large $\delta$ illustrates the general rule that the ohmic potential drop becomes more important at large currents.

The Tafel approximation becomes poor at low currents. One cannot extrapolate Figure 22.5 since $\beta\Phi_{1}(L)$ should approach zero as $\delta$ approaches zero. The backward reaction should be accounted for, and eventually the linear approximation becomes applicable at very low values of $\delta$. With the restrictions of a semi-infinite electrode and a high conductivity of one phase, the current-potential relation for an electrode with the general electrode kinetics (equation 22.8) is 2ai $\kappa RT \alpha$ FV $\alpha$ FV where $V = \Phi_{1} - \Phi_{2} - U$ with $\Phi_{1}$ measured in the metal at the backing plate and $\Phi_{2}$ measured at $x = 0$, the solution side of the electrode. On the other hand, equation 22.28 is the result without these restrictions but instead restricted to the linear approximation.

![Figure 22.5: Potential of the metal backing plate as it depends on \delta. Here \beta =\alphaaF/RT (or -\alphacF/RT for cathodic currents). Source: Newman and Tobias 1962.[11] Reproduced with permission of The Electrochemical Society, Inc.](images/Figure_22_5.png)

## 22.3 MASS TRANSFER

Steady Mass Transfer A solution-phase reactant will be depleted during the operation of a porous electrode, and diffusion of this species from a reservoir at the face of the electrode represents a loss, in addition to the ohmic potential drop and surface overpotential considered in the previous section.

Two special problems might be defined in this area. The first involves a redox reaction obeying the equation (compare Problem 20.4)

$$
\nabla\cdot\mathbf{i}_{2} = ai_{0}[ \frac{c_{1}}{c_{1}^{0}} \exp ( \frac{\alpha_{a}F\eta}{RT} ) - \frac{c_{2}}{c_{2}^{0}} \exp (- \frac{\alpha_{c}F\eta}{RT} )], \tag{22.30}
$$

where $\eta = \Phi_{1} - \Phi_{2} - U'$ ; $U'$ is the open-circuit value of $\Phi_{1} - \Phi_{2}$ when the concentrations of the reactant and product are $c_{1}^{0}$ and $c_{2}^{0}$ and $i_{0}$ is a constant representing the corresponding exchange current density at the composition $c_{1}^{0}, c_{2}^{0}$, which might conveniently be taken to be the initial concentrations of the reactants or the concentrations prevailing external to the electrode. (The prime is put on $U'$ to emphasize that here we are dealing with potentials relative to a given reference electrode, as defined in Section 5.7.) The reaction is taken to be first order with respect to the reactant and product, at a given electrode potential. Alternatively, $\Phi_{2}$ could be measured with a reference electrode of the same kind as the working electrode, with the local composition. Then equation 22.8 could be used, with the exchange current density depending on the composition as given in equation 8.23. Thus, in equation 22.8 we have $\eta_{s} = \Phi_{1} - \Phi_{2} - U$ with $U$ evaluated at the local composition, but in equation 22.30 we have $\eta = \eta_{s} + \eta_{c} = \Phi_{1} - \Phi_{2} - U'$ with $U'$ evaluated relative to a given reference electrode. See also Chapter 21.

The reactant and product species, whose stoichiometric coefficients are taken to be +1 and -1, move by molecular diffusion alone, since convection is assumed to be absent and migration is negligible if an excess of supporting electrolyte is presumed to be present. This excess of supporting electrolyte is also used to justify the approximation of a constant solution-phase conductivity $\kappa$ and neglect of the diffusion $potential,^{*}$ so that Ohm’s law (equation 22.20) can still be used for the solution phase.

The second special case involves a binary electrolyte, where the solution-phase conductivity can be taken to be proportional to the concentration.* For the first special case, for each species two new parameters are introduced-a diffusion coefficient and a bulk or characteristic concentration $c_{i}^{0}$. These can be combined into the dimensionless group $\gamma_{i} = s_{i}IL/nF\epsilon D_{i}c_{i}^{0}$.

Early analytic and computer solutions for steady mass transfer are reviewed in reference [1]. Noteworthy among them is the occurrence of a double Tafel slope at high polarization. This phenomenon is due to a mass-transfer effect and can be contrasted with the double Tafel slope, mentioned below equation 22.28, due to an ohmic effect. Also of interest is the concept of the penetration depth, characterizing the region in which reaction rates are appreciable, and thereby related directly to the nonuniform reaction rate that characterizes porous electrodes. In Section 22.2 for the case with no concentration gradients and with linear kinetics, this penetration depth is of the magnitude

$$
\frac{L}{\nu} = ( \frac{RT\kappa\sigma}{(\alpha_{a} + \alpha_{c})ai_{0}F(\kappa + \sigma)} )^{1/2}. \tag{22.31}
$$

At high current levels (with Tafel kinetics), $L/\delta$ is a length that is more characteristic of the penetration of the reaction.

For diffusive transport of reactants or consumption of reactants stored in the matrix or the pore solution, other factors will enter into the optimization of the electrode thickness. For large anodic polarization the penetration depth becomes equal to $L/\gamma_{i}$. The distance to which the reaction can penetrate the electrode determines how thick an electrode can be effectively utilized. Electrodes much thinner than the penetration depth behave like plane electrodes with an enhanced surface area. Electrodes much thicker are not fully utilized.

Transient Mass Transfer To follow the course of the discharge of a porous electrode, beginning with a uniform solution composition and following the development toward a steady state, requires a consideration of the time derivative in equation 22.7. The difficulty and complexity of analytic solutions to the coupled governing equations lead us toward computer solutions where drastic assumptions can be avoided and there can be fidelity with the physically based governing equations.

Stein[17] treated the change of sulfuric acid concentration in the pores of a lead-acid battery. The performance during a very-high-rate discharge is limited by a severe depletion of acid directly at the mouth of the pores of the positive plate. To study this effect, Stein was able to avoid consideration of structural changes, and he assumed that the electrode reaction itself occurred reversibly. Doyle and Newman have reviewed some other analytic solutions for transient mass transfer.[18]

A characteristic time for diffusion processes is $L^{2}/D_{i}$. For an electrode thickness of $1\,\text{mm}$ and an effective diffusion coefficient of $10^{-5} cm^{2}/s$, this leads to diffusion times of the order of $1000\,\text{s}$. However, for thick electrodes, the presence of a reservoir of unreacted species in the depth has little effect on the dominant processes occurring near the solution side of the electrode. The penetration depth (e.g., $L/\gamma_{i}$) can then be used rather than $L$ in forming the characteristic time for diffusion. Thus, 90% of the electrode potential change can occur in a time as short as $30\,\text{s}$. (The characteristic time for charging the double-layer capacity is usually much less. The ratio of the double-layer charging time to the diffusion time is $D_{i}aC/\kappa$. This ratio is greater than one only for very high interfacial areas and low conductivities.)

## 22.4 BATTERY SIMULATION

Porous electrodes used in primary and secondary batteries frequently involve solid reactants and products, and the matrix is changed during discharge. Consequently, no steady-state operation is strictly possible. Such systems are complex, and their simulation on the computer will continue to be refined.

For the purposes of modeling, batteries can be grouped under the following types of reaction mechanisms:

1. Solution, Precipitation Electrodes Products (or reactants) can end up in the solution phase and subsequently precipitate on crystals. If these materials are reasonably soluble, they may precipitate at some distance from their original location and such shape change can constitute a failure mechanism.[19] Sparingly soluble products (or reactants) may end up closer to where they started and may be able to be cycled more times. The lead sulfate in a lead-acid system is more benign in this regard, but prolonged standing in a partially discharged state can lead to the growth of larger particles of $PbSO_{4}$, thereby making recharge difficult or impossible on a reasonable time scale.

2. Electrodes with Films The idea is that product species would form a coherent film on the electrode surface, and subsequent reaction might require species involved in the reaction to move or migrate through this film. The solid electrolyte interphase (SEI) on lithium metal in many organic solvents (or even polymers) is an example of this situation. The $Li^{+}$ ions are supposed to migrate through this film and thereby permit charge and discharge of the system and protect the underlying Li. A nonzero transference number for electrons (or holes) may permit reduction of solvent or anion species on the outer surface of the film, thereby constituting a side reaction. On the other hand, the film probably is never perfectly compact and bonded to the Li. Then some buckling and cracking is likely, and there will be a more or less continuous and steady discharge of Li by means of new cracks on the surface. Variations in the compactness and durability of this film would lead to variabilities in the usefulness of different solvents and anions in Li batteries.

3. Intercalation Electrodes Next, there are intercalation materials in which an ion from the solution enters the crystal structure of the active materials, its charge being counterbalanced by electrons (or holes) from the current collector. Examples in the aqueous arena include nickel hydroxide and metal hydride, mentioned in Section 22.1. Lithium-ion batteries rely on having positive and negative electrodes both operating on this principle.[20] Ideally, this insertion of ions is not supposed to change the lattice spacing of the crystal, so that there are no stresses to cause fragmentation and no changes in volume of each phase. In these systems, in contrast to a two-phase electrode like $PbO_{2}/PbSO_{4}$, the open-circuit potential depends on the state of charge or degree of filling of the lattice by ions. Palladium is a metal particularly known for taking $H^{+}$ ions into its lattice (along with counterbalancing electrons). Some of these materials (like NiOOH) show an interesting hysteresis of potential as they are cycled.

4. Alloy Electrodes Alloying the reactive metal can lower its chemical potential and promote the deposition of metal more in the depth of the electrode, in an attempt to avoid dendrites and consequent shorting of the cell. Pollard[21] modeled LiAl porous electrodes.

Structural Changes For a single electrode reaction, a material balance on the solid phases shows how the porosity changes with the extent of reaction at each location within the electrode:

$$
\frac{\partial\epsilon}{\partial t} = -A_{0}\nabla\cdot\mathbf{i}_{2}, \tag{22.32}
$$

where

$$
A_{0} = -_{sol} \sum_{idphases} \frac{s_{i}M_{i}}{\rho_{i}nF} , \tag{22.33}
$$

$M_{i}$ being the molar mass and $\rho_{i}$ the density of the solid phase (taken here to be a pure substance). This formula does not allow for expansion and compression of individual electrodes. Rigorous treatment of volume change of electrodes requires knowledge of the mechanical properties of the battery materials, including the container.

Winsel[16] allowed for the consumption of a solid reactant by setting the transfer current equal to zero at any point in the electrode where the charge passed was equal to that which this fuel could supply. Because of the nonuniform current distribution, the solid fuel is exhausted first at the side of the electrode adjacent to the solution. Cutting off the reaction in this region forces a higher average reaction rate in the remainder of the porous structure (for a constant-current discharge), yielding a higher electrode overpotential. The ohmic potential drop in the solution in the depleted part of the electrode also contributes significantly to the overpotential. This can be compared with the reaction-zone model in the next section.

Alkire et al.[22] treated the change in pore size and solution composition and the attendant fluid flow for dissolution of porous copper in sulfuric acid solution. The treatment of a straight-pore system is particularly appropriate here since they were able to wind copper wire carefully and sinter the coil to produce a uniform pore structure.[23]

Dunning and Bennion[24] developed a battery-electrode model that described mass transfer of sparingly soluble fuel from nonconducting crystallites to electrochemical reaction sites. They obtained an analytic solution exhibiting a limiting current due to internal mass-transfer limitations, and they discussed acceptable limits of the solubility of the sparingly soluble reactant. Self-discharge can impose an upper limit, and adequate power density, a lower limit. The movement of species during the cycling of a secondary cell can impose a perhaps more stringent upper limit to reactant solubility.

Later, Dunning et al.[25] analyzed discharge and cycling, with the internal mass-transfer coefficient dependent on the local state of charge. Their next work[26] included discharge and cycling of silver-silver chloride and cadmium-cadmium hydroxide electrodes in binary electrolytes of NaCl and KOH, respectively. The mechanism of discharge included, in series, the kinetics of dissolution or precipitation of the sparingly soluble fuel, the diffusion to the reaction site, and the electrochemical kinetics of the reaction-with regard for the changes in the areas available for these processes. Also accounted for were porosity changes according to equations 22.32 and 22.33, fluid flow due to the volume changes associated with the electrochemical reaction, concentrated-solution transport theory, and variations in physical properties of the solution.

Thus, a number of factors can affect the extent of utilization of a battery as a function of rate of discharge:

1. Higher current densities yield higher overpotentials, and thus a given cutoff potential is reached sooner.

2. Electrolyte depletion at the pore mouth[17] hastens the end of discharge, particularly at high current densities.

3. Concentration changes in the solid insertion materials lead to higher overpotentials.

4. The pores may become constricted or even plugged with solid reaction products. A nonuniform reaction distribution will accentuate this problem at the mouth of the pores.

5. The reaction surface can become covered with reaction products.

6. Rates of mass transfer between crystallites and the reaction surface may become more limiting as the discharge exhausts the front part of the electrode. This could account for changes in the apparent limit of utilization with current density.

Optimization of Electrode Thickness and Porosity We want to design a battery for optimum cost and energy efficiency. To do this, we could take a battery model that handles consumption of active material, ohmic potential drop, and concentration variations and vary the design, including variation of electrode thickness and porosity, until we obtain the best result. To illustrate the principles we seek to use a very simple model, and leave the actual battery design to more sophisticated programs, which, however, still might follow the methodology illustrated here.

An important characteristic of batteries is that their potential declines through discharge and eventually reaches a voltage cutoff, and the battery is discharged. To simulate this behavior in a simple system, we ignore concentration variations, take the electrode kinetics to be very fast, and take the matrix conductivity to be very high. These conditions create a very nonuniform reaction rate, as demonstrated in Section 22.2, and the sharp reaction zone moves through the electrode, leaving behind a reacted region.[27] This moving reaction zone is depicted in Figure 22.6.

The equivalent circuit shown in Figure 22.7 shows a separator resistance, a pore-electrolyte resistance inside the porous electrode, and a series of exhausted battery elements in the region behind the reaction zone.

Before we can optimize anything, we need to have a mathematical description of the discharge. With a uniform discharge current density, the reaction zone moves at a uniform velocity away from the separator. When it reaches the distant end, at the current collector, the active material is fully exhausted. This is the end of discharge unless the cell potential has already dropped below the cutoff potential. At the cutoff potential, determined by the application, the battery is deemed unable to perform its mission. With a constant-current discharge, it is a valid design point for the cell to run out of active material But how do we determine the current density, as well as the electrode thickness and porosity, the time of discharge, and the separator thickness? The time of discharge $t_{d}$ is taken to be specified by the battery’s mission. We also take the separator thickness $L_{s}$ to be specified on the basis that it should be as thin as possible consistent with its purpose of preventing shorts. Thus, it cannot be optimized simply to maximize the specific energy (J or $W\cdot h$ per unit mass of the battery). This conclusion may not apply to the lead-acid cells or sodium/sulfur cells, where an important reactant is contained in the electrolytic solution. However, it does apply to many alkaline cells and lithium batteries where the main reacting ion, $OH^{-}or Li^{+}$, is produced at one electrode at the same rate that it is consumed at the other, leaving the average concentration of the solution unchanged.

![Figure 22.6: Pictorial of the battery system. Source: Newman 1995.[27] Reproduced with permission of The Electrochemical Society, Inc.](images/Figure_22_6.png)

![Figure 22.7: Equivalent-circuit representation for the reaction-zone model. Source: Newman 1995.[27] Repro- duced with permission of The Electrochemical Society, Inc.](images/Figure_22_7.png)

Optimizing the current density is equivalent to optimizing the size of the cell (i.e., separator area) to perform a given duty. To optimize the current density, and eventually the electrode thickness and porosity, we need expressions for the cell potential and energy delivered during discharge. The reaction zone at a position $x_{r}$ moves through the electrode; a material balance shows that

$$
x_{r} = \frac{It}{(1 - \epsilon)q_{+}} , \tag{22.34}
$$

where $I$ is the current density (taken to be constant with time), $t$ is the time since the beginning of the discharge, $\epsilon$ is the porosity of the positive electrode, and $q_{+}$ is the capacity per unit volume of solid material (active material, conductive additives, and binder). The cell potential $V$ at any given time is the open-circuit potential $U$ minus the ohmic drop required for the ionic current to flow across the separator and through the pores in the positive electrode up to the region $x_{r}$ where the reaction is taking place:

$$
V = U - I( \frac{L_{s}}{\kappa_{s}} + \frac{x_{r}}{\kappa} ) = U - \frac{L_{s}}{\kappa_{s}} I - \frac{I^{2}t}{\kappa(1 - \epsilon)q_{+}} . \tag{22.35}
$$

The energy $E$ (per unit of separator area) delivered is the integral of the instantaneous power;

$$
E = \int_{0}^{t_{d}} VI dt = (U - \frac{L_{s}}{\kappa_{s}} I)It_{d} - \frac{I^{3}t_{d}^{2}}{2k(1 - \epsilon)q_{+}} . \tag{22.36}
$$

Finally, the mass $M$ per unit of separator area can be expressed as

$$
M = \rho_{r}L_{r} + \rho_{s}L_{s} + [\rho_{-}q_{+}(1 - \epsilon)/q_{-} + \epsilon\rho_{s} + (1 - \epsilon)\rho_{+}]L_{+}. \tag{22.37}
$$

The first term on the right represents the remainder of the system, such as any current collector or other sheets between the cells. The second term is the mass of the separator. Here, it is assumed that the negative electrode, with density $\rho_{-}$ and capacity density $q_{-}$, is proportional to the positive electrode in thickness and capacity. If this is not the case, the mass of the negative electrode should be lumped in with the residual mass $\rho_{r}L_{r}$, taken to be constant. The remaining terms are the mass of the positive electrode, including the electrolyte within the pores.

The effective conductivity $\kappa$ of the electrolytic phase in the positive electrode is assumed to be given by the Bruggeman equation 22.14.[5] Here we can take $\epsilon_{s} = 1$, and hence $\kappa_{s} = \kappa_{0}$.

We wish to maximize the value of the energy per unit mass, $E/M$, for a given discharge time $t_{d}$, open-circuit potential $U$, separator thickness $L_{s}$, positive-electrode capacity density $q_{+}$, and separator conductivity $\kappa_{s}$. The other parameters, such as $\rho_{r}, L_{r}, \rho_{s}$, and $\rho_{+}$, are supposed to be fixed. The parameters that are free to be varied to attain the maximum are the discharge current density $I$, the thickness $L_{+}$ of the positive electrode, and the porosity $\epsilon$, representing the volume fraction of the electrolyte in the positive electrode.

It is easiest to maximize first with respect to the discharge current for given $L_{+}$ and $\epsilon$ because the value obtained is then independent of the mass parameters. This yields

$$
I_{opt} = \frac{\kappa_{s}U/L_{s}}{1 + (1 +^{3Ut_{d}\kappa_{s}^{2}} )^{1/2}} . \tag{22.38}
$$

$2\kappa(1 - \epsilon)q_{+}L_{s}^{3}$ However, there are two constraints to consider. At the end of discharge, the cell potential $V$ must be greater than the cutoff potential $V_{c}$. This requires that

$$
I_{opt} \leq \frac{\kappa_{s}U}{L_{s}} \frac{2(1 - V_{c}/U)}{1 + (1 + 4(U - V_{c})t_{d}\kappa_{s}^{2}/\kappa(1 - \epsilon)q_{+}L_{s}^{2})^{1/2}} . \tag{22.39}
$$

Furthermore, the capacity of the positive electrode must not be exhausted, and this is expressed as

$$
I_{opt} \leq \frac{\kappa_{s}U}{L_{s}} \frac{L_{+}L_{s}(1 - \epsilon)q_{+}}{Ut_{d}\kappa_{s}} . \tag{22.40}
$$

The smallest of these three values must be used. The last condition can be replaced by an equality, since otherwise there would remain unused capacity and the situation could be improved by reducing $L_{+}$ until the equality held.

The dimensionless specific energy to be maximized now takes the form

$$
\frac{E\rho_{s}}{MUq_{+}} = \frac{(1 - U)I_{0}T - I_{0}^{3}T^{2}/2\epsilon^{1.5}(1 - \epsilon)}{\rho_{r}L_{r}/\rho_{s}L_{s} + 1 + (L_{+}/L_{s})[\epsilon + (1 - \epsilon)(\rho_{+}/\rho_{s})]} , \tag{22.41}
$$

where $I_{0}$ is the minimum value of $I_{opt}L_{s}/\kappa_{s}U$ governed by equations 22.38 to 22.40 and

$$
T = \frac{U\kappa_{s}t_{d}}{q_{+}L_{s}^{2}} . \tag{22.42}
$$

This can be regarded as a discharge time $t_{d}$ made dimensionless with the other parameters, which thereby achieve increased importance in the design.

Figure 22.8 shows how the dimensionless specific energy depends on electrode thickness and porosity for $T = 100$. The mass in the denominator of equation 22.41 contributes an additional penalty for increasing the thickness of the electrode. At the optimum, $\epsilon = 0.227$ and $L_{+}/L_{s} = 1.95$ (at this value of $T = 100$).

Figure 22.9 shows the optimum electrode thickness, and Figure 22.10 shows the optimum positive-electrode porosity, both as functions of the dimensionless discharge time $T$. For these calculations, the ratio of the cutoff potential to the open-circuit potential is taken to $be_{3}^{2}$ . Also, $\rho_{+} = \rho_{s}$, and $\rho_{r}L_{r} = 0$.

Toward the left on these figures (for high-rate discharges), the ohmic potential drop is important, and the inequality in equation 22.39 becomes an equality. That is, the cell reaches the voltage cutoff at the end of discharge. Above about $T = 50$, the voltage cutoff is no longer reached (for $\rho_{+} = \rho_{s}$ and $\rho_{r}L_{r} = 0$); weight considerations become more important.

Other values of $\rho_{+}/\rho_{s}$, and $\rho_{r}L_{r}/\rho_{s}L_{s}$ are explored by Newman.[27] A larger value of residual mass pushes the optimum porosity up toward the value of 0.6 corresponding to the capacity maximization.[27,28] At the same time, this permits an increase in the optimum electrode thickness because of the more open electrode.

![Figure 22.8: Specific energy for various electrode thicknesses and porosities. The optimum is \epsilon =0.227 and L+/Ls = 1.95. Source: Newman 1995.[27] Reproduced with permission of The Electrochemical Society, Inc.](images/Figure_22_8.png)

![Figure 22.9: Optimumelectrodethicknessasitdependsontheparameterdeterminedbydischargetime,electrode capacity density, open-circuit potential, and separator parameters. Source: Newman 1995.[27] Reproduced with permission of The Electrochemical Society, Inc.](images/Figure_22_9.png)

On the other hand, an increase in the density of the positive electrode material increases the optimum porosity but reduces the optimum electrode thickness since these changes can compensate for the increased mass.

The approximations invoked of fast reactions and no concentration variations are more restrictive than we would like. More complicated computer models, such as those described in the next section, can be used, with the simpler reaction-zone model serving to illustrate the nature of the results and the method of optimizing over first current density and then battery design parameters such as porosity and electrode thickness.

![Figure 22.10: Optimum porosity as it depends on the parameter determined by discharge time, electrode capacity density, open-circuit potential, and separator parameters. Source: Newman 1995.[27] Reproduced with permission of The Electrochemical Society, Inc.](images/Figure_22_10.png)

Another caveat relates to the difficulty of manufacturing electrodes with the porosity specified by the optimization procedures. One then should wish to optimize current density and electrode thickness with the porosity constrained by manufacturability. One can also explore the breadth of the optimization maxima to ascertain the consequences of manufacturing variability as well as those of the inability to produce the optimum porosity.

Figure 22.11 shows a Ragone plot of specific energy versus average specific power; the ratio of these two quantities is the parameter $t_{d}$ or, in dimensionless form, $T$. The three lower curves are calculated with fixed values of electrode thickness and porosity, those selected as optimum values from Figures 22.9 and 22.10 for the three values of $T = 2$, 100, and 5000. These curves illustrate how the compromise between energy and power shifts as one optimizes for different discharge times.

Also shown in Figure 22.11 is a curve where the electrode thickness and porosity are optimized for each point (which corresponds to a given value of $T$). This curve provides an envelope of the best performance attainable and gives some perspective to the compromises represented in the other curves. The system will have a natural minimum practical discharge time corresponding to a $T$ of about 2 or 5. That is to say, selection of a value of $T$ significantly less than 2 makes it impossible to use very much of the capability of the battery to store energy.

In conclusion, the most significant factor affecting the design of a battery is its discharge time. (The next most important is its capacity.) It is shown here how the electrode thickness and porosity are determined by this discharge time for a particularly simple battery model. Shorter discharge times (high-power applications) require thinner electrodes because of the significant ohmic potential drop within the electrode. Longer discharge times permit thicker electrodes. They also allow smaller porosities to get more capacity into a given volume without incurring a large ohmic penalty.

Further examples of optimization are given by Fuller et al.,[29] Thomas et al.,[30] and Fellner and Newman.[31]

![Figure 22.11: Specific energy versus average specific power. For three of the curves, the electrode thickness and porosity are optimized at the values of T given. For the envelope curve, the electrode thickness and porosity are optimized for each point on the curve. Here \rho+/\rhos = b = 1. Source: Newman 1995.[27] Reproduced with permission of The Electrochemical Society, Inc.](images/Figure_22_11.png)

Cell-Sandwich Model The complexity of the factors involved in the analysis of the behavior of porous electrodes leads to the use of a computer. The models of single battery electrodes discussed in the previous sections can be extended to treat both electrodes of a cell simultaneously and thereby give a more realistic treatment without artificial boundary conditions where the other electrode is supposed to be. In the next section, we illustrate the cell-sandwich model with the example of lithium alloy, iron sulfide cells used with a molten electrolyte, but in general we are interested in the spatial distributions of potentials and composition and the overall transient behavior of cell potential and temperature. Figure 22.12 shows a picture of the cell sandwich, with the negative electrode on the left, the separator in the middle, and the positive on the right.

This model was developed first for the lead-acid cell.[32] However, it is much more general and has been applied, with changes in details, to the molten-salt cells (to the FeS electrode with a straightforward reaction sequence[33] or with a more complicated set of reactions[34] or to the $FeS_{2}$ electrode[35]) and to other systems. We mention in particular lithium and lithium-ion batteries with one or two insertion electrodes.[36]

The modeling of porous electrodes involves establishing a number of unknowns which one needs to determine and a set of governing equations. In this application, these equations are likely to include transport processes, such as Ohm’s law in the matrix and the description of migration, diffusion, and convection in the solution, material balances on liquid and solid phases, and kinetics for electrochemical reactions.

For unknowns, as functions of time and position in Figure 22.12, we may cite the following: composition as given by the mole fraction of LiCl in the electrolyte, the potential $\Phi_{1}$ and $\Phi_{2}$ in the matrix of each electrode and in the electrolyte, the superficial current densities in the same phases, the porosity, and the velocity of the electrolyte. There are also the volume fractions of each of the solid phases and the local composition of the alloy in the negative. For overall variables that are functions of time, one may mention the cell potential and the average temperature of the cell sandwich.

![Figure 22.12: Schematic diagram of the LiAl-FeS cell, as an example of the cell-sandwich model. Source: Pollard and Newman 1981.[33] Reproduced with permission of The Electrochemical Society, Inc.](images/Figure_22_12.png)

In many battery systems, the electrolyte can be considered to be a binary mixture, and this makes it possible to apply concentrated-solution transport theory as developed in Chapter 12 (Sections 12.2 through 12.6) or more general equations for a binary molten electrolyte.[37] A single composition variable is sufficient for the electrolyte. For example, a lead-acid battery has an aqueous solution of sulfuric acid, and the concentration of $PbSO_{4}$ can be ignored. The three relevant transport properties are the conductivity, diffusion coefficient, and one transference number, and these are known reasonably well as functions of composition and temperature. A number of batteries use an aqueous KOH solution. Hydrogen, cadmium, iron, and zinc are used for negative electrodes, and the positive can be $Ag/Ag_{2}O$, Ag/AgO, NiOOH, $MnO_{2}$, or air. The solubility of ZnO is high enough in concentrated KOH that one might not want to treat the solution as binary in that case. The sodium/sulfur battery uses sodium polysulfides in the positive electrode compartment, and these can probably be treated as a binary system because the polysulfides are in equilibrium with each other (compare Section 4.7).

Overall, one may then program four to six equations for simultaneous solution as coupled, ordinary, nonlinear, differential equations at each time step, with boundary conditions at two values of $x$ (see Appendix C for some discussion of numerical methods for coupled differential equations). The velocity may be able to be eliminated because of its similarity to the current density $i_{2}$, and the porosity is related to the transfer current density and the time step by equation 22.32 (and the solid-phase volume fractions by similar equations). The polarization equation, relating the transfer current $\nabla\cdot i_{2}$ to the concentration and overpotential, can include complexing and mass transfer of a sparingly soluble reactant and electrochemical kinetics on a surface area that changes with the local state of charge.

The polarization equation is the principal point where the macroscopic theory of porous electrodes will be subject to further refinement, as one tries to account not only for the mechanism of the charge-transfer process but also for the morphology of the electrode, the formation of covering layers or of crystallites of sparingly soluble species, and the transport from such sparingly soluble phases to the site of the charge-transfer process.

The boundary conditions can be made to include a limited reservoir of solution adjacent to the electrode and perhaps even a remote reservoir, connected to the adjacent reservoir by a mass-transfer coefficient. This will allow simulation of the recovery of the electrode potential with time as the electrolyte concentration is restored.

The cell-sandwich model or a summary of its results can be incorporated into a model of grid resistances for battery plates where the current from the reaction sites must be gathered into one conductor for transmission to a subsequent cell in series connection.[38,39] This can be used to optimize current collector thickness and shape.

Lithium Alloy, Iron Sulfide Cells Figure 22.12 shows the cell sandwich that represents a molten-salt cell designed to form part of a high-power battery. The current flows as in the single-electrode system in Figure 22.1, but it now continues through the separator in ionic form and reacts in the counterelectrode. Electrode reactions are indicated for a negative made of LiAl and for one of the reactions of an iron sulfide positive electrode. At the temperatures of molten salts, the electrode kinetics tends to be relatively fast. As an alternative to the reaction of FeS to $Li_{2}FeS_{2}$ (also called X phase), the reaction can go through a complex compound called J phase (which is $LiK_{6}Fe_{24}S_{26}Cl$) according to the following scheme:

$$
26FeS + Li^{+} + Cl^{-} + 6K^{+} + 6e^{-} \rightarrow LiK_{6}Fe_{24}S_{26}Cl + 2Fe \tag{22.43}
$$

followed by the reaction of J phase to other compounds, such as

$$
J + 25Li^{+} + 20e^{-} \rightarrow 13Li_{2}FeS_{2} + 11Fe + 6K^{+} + Cl^{-}. \tag{22.44}
$$

Figure 22.13 shows concentration profiles of LiCl in the LiCl/KCl molten electrolyte for a LiAl/FeS cell discharging through the $Li_{2}FeS_{2}$ (X phase) mechanism. At short times, the concentration profiles reflect the stoichiometry of the electrode reactions. In the negative, $Li^{+}$ ions are injected into the electrolyte, thus raising the mole fraction of LiCl; while in the positive, $Li^{+}$ ions are extracted from the melt, thus lowering the mole fraction of LiCl. The figure shows that the reactions occur relatively close to the separator since the locations of injection and extraction occur close to the separator, and one can see the regions moving into the depth of the electrodes as time progresses. The negative electrode is opening up as the reaction occurs, and the concentration profiles are not very sharp there, while in the positive electrode, the porosity is small after the first reaction, and the progress of the reaction front through the electrode is clearly visible. The reaction zone is also less distinct in the negative electrode because this is an alloy electrode, and changes in the composition of the LiAl alloy result in concentration overpotentials that tend to spread the reaction region over the depth of the electrode. After 2.5 hours, a second reaction front is visible in the positive, before the first reaction front has reached the back of the electrode. The second reaction of $Li_{2}FeS_{2}$ to Fe and $Li_{2}S$ reduces the porosity further, and concentration gradients become even more pronounced in the positive. This eventually leads to precipitation of KCl in the positive, and in the model this causes the cell potential to drop drastically if the precipitate blocks the pore cross section.

![Figure 22.13: Position dependence of mole fraction of LiCl at different discharge times, for X-phase mechanism. Dashed line represents saturation limit for LiCl at 450^\circC. Source: Bernardi et al. 1981.[34] Reproduced with permission of The Electrochemical Society, Inc.](images/Figure_22_13.png)

Figure 22.14 shows contrasting concentration profiles predicted for the reaction through the J phase. Here, the mole fraction rises in the positive as well as the negative in the early stages of discharge because $K^{+}$ ions are extracted in greater numbers than the $Li^{+}$ ions. However, the subsequent reaction in the positive brings the mole fraction down again, and more drastically than in the X-phase mechanism, because no $Li^{+}$ ions were transferred during the early stages of the discharge.

Figure 22.15 shows predicted discharge curves (for the X-phase mechanism) contrasted with experimental cell-potential data. The model results follow the experimental results reasonably well in the latter part of the discharge if precipitation of KCl is precluded in the model. The curves labeled A and $B$ indicate the early termination of the discharge if precipitation is allowed to occur. The discharge curve calculated for the J-phase mechanism is shown in Figure 22.16. The first reaction (equation 22.43) occurs during the first 11% of utilization of the positive electrode, according to this mechanism, and comparison with Figure 22.15 suggests that the high potentials during the early part of discharge may be due to discharge by the J-phase mechanism.

Figure 22.17 shows predicted and experimental results for the discharge of the $LiAl/FeS_{2}$ cell. The top curve, with several line segments, corresponds to a reversible discharge and is based on thermodynamic cell potentials. The model calculations lie slightly below the reversible curve, and the experimental results lie below that. All three curves reflect the reaction sequence believed to apply to the $FeS_{2}$ electrode. In the early stages of discharge, the model results do not show as much polarization as the experimental curve, indicating that the resistances within the electrodes are not properly accounted for. Also, the model results show an end of discharge, due to precipitation, much earlier than the experimental curve. This illustrates the two major discrepancies between the model and the experiment: there is too little voltage loss and too much precipitation.

![Figure 22.14: Composition profile through the cell sandwich, with J-phase mechanism. Source: Pollard and Newman 1988.[33] Reproduced with permission of The Electrochemical Society, Inc.](images/Figure_22_14.png)

![Figure 22.15: Comparison of theoretical and experimental discharge curves for the X-phase mechanism. Source: Bernardi et al. 1981.[34] Reproduced with permission of The Electrochemical Society, Inc.](images/Figure_22_15.png)

![Figure 22.16: Discharge curve with J-phase mechanism.](images/Figure_22_16.png)

Figure 22.18 shows volume fractions of various phases at a point in the discharge of the FeS electrode by means of the X-phase mechanism. Here both reaction fronts can be seen; the front for the first reaction is at about $0.077\,\text{cm}$, and that for the second reaction is at about $0.01\,\text{cm}$. The initial porosity is about 0.5, and this is reduced to about 0.29 after the first reaction and to about 0.06 after the second reaction. However, at the reaction front for the first reaction, the porosity drops sharply to a small value over a very small distance. This is due to the calculated precipitation of KCl in the positive electrode, and this causes the discharge potential to drop considerably, eventually leading to the prediction of the end of discharge.

![Figure 22.17: Comparison of model and experimental results for the potential of the FeS2 electrode in a LiAl-FeS2 cell, relative to a LiAl (\alpha-\beta) reference electrode (450^\circC, 50mA/cm2, xL0iCl = 0.68). The reversible, thermodynamic potential is also shown in order to display more clearly the losses of the system. Source: Bernardi](images/Figure_22_17.png)

and Newman 1987.[35] Reproduced with permission of The Electrochemical Society, Inc.

![Figure 22.18: Volume fraction of solid phases and electrolyte in the positive electrode of LiAl-FeS cell discharging by the X-phase mechanism. Source: Bernardi et al. 1981.[33] Reproduced with permission of The Electrochemical Society, Inc.](images/Figure_22_18.png)

In summary, let us emphasize that models of batteries with porous electrodes can predict polarization characteristics, as well as temperature changes. They can also give details of what is going on inside, such as composition profiles, precipitation of electrolyte, and reaction and porosity distributions, which would be difficult to determine experimentally. These details, as well as attempts to reconcile results with experiments, can enhance our understanding of how such systems operate.

## 22.5 DOUBLE-LAYER CHARGING AND ADSORPTION

A measurement of the double-layer capacity of a porous electrode most directly reflects the active surface area coherently connected electrically and therefore accessible for electrochemical reactions. Changes in the nature of the solid-phase composition, surface crystal structure, adsorbed materials, solution composition, temperature, and electrode potential also influence the measured value. Such results should be useful for the characterization of battery electrodes and may be especially valuable since the electrode is not destroyed, and indeed need not be removed from the cell in which it is being studied.

Johnson and Newman[40] have shown that the current response of a porous electrode to a step change in the potential yields, under certain circumstances, a nearly constant value of i√t, the product of the current density and the square root of time (also indicated by Ksenzhek and Stender[41] and Posey and Morozumi[42]). A value of the double-layer capacity can be inferred from this constant value of i√t. However, most porous electrodes have nonzero resistances that prevent the attainment of a constant value of i√t at short times, and the capacity begins to saturate at long times. Tiedemann and Newman[43] used the same technique to study the $PbO_{2}$ and Pb electrodes in $H_{2}SO_{4}$ solution. A plot of i√t versus √t yields a maximum in i√t, and this value was used to obtain a value for the double-layer capacity. Figure 22.19 shows the comparison between theory and experiment for the charging curve of $PbO_{2}$ in $H_{2}SO_{4}$ solution. Emphasis on the maximum of this charging curve minimizes the ohmic effects at short times as well as the faradaic effects at long times. As faradaic reactions become more important, a positive displacement of the experimental curve from the theoretical curve is observed at long times. However, the shape of the curve near the maximum remains relatively unchanged.

Johnson and Newman also demonstrated that specific adsorption of ions on a porous high-surface-area carbon electrode can be used to bring about a separation or concentration of soluble species. By alternating the applied potential at specified time intervals, a NaCl solution could be desalted during the adsorption cycle and concentrated during the desorption cycle. This technique constitutes a novel means of separation. It can also be used with hard-to-plate ions such as $Zn^{2+}$ and $Pb^{2+}$.

![Figure 22.19: Comparison of experimental and theoretical results for potentiostatic double layer charging of porous PbO2 electrodes. Area = 241cm2, L =0.095cm, temperature = 28^\circC. ◾: freshly prepared PbO2 electrode, \DeltaV = 2.51mV, \lambda = 1.33, aC =23.33F/cm3; •: cycled PbO2 electrode, \DeltaV = 1.52mV, \lambda = 0.768, aC =26F/cm3. (\lambda is a ratio of the external resistance, \Omegacm2, to L/\kappa.) Solid curves are theoretical. Source: Tiedemann and Newman 1975.[43] Reproduced with permission of The Electrochemical Society, Inc.](images/Figure_22_19.png)

Double-layer capacitors are also used for energy storage. They have a fast response time and are not degraded much by the adsorption process, but the energy-storage capability is limited compared to many batteries.

## 22.6 FLOW-THROUGH ELECTROCHEMICAL REACTORS

Flow-through porous electrodes possess inherent advantages over nonporous electrodes with flowing solutions or porous electrodes without flow. This has been well demonstrated by Kalnoki-Kis and Brodd,[44] who showed increases in current by factors of $10^{2}$ to $10^{4}$ at a given overpotential. High specific interfacial area allows the attainment of relatively high volumetric rates of reaction, and the flowing solution eliminates or reduces mass-transport problems. Thick electrodes and low flow rates produce relatively long contact times for treatment of very dilute solutions.

Liebenow[45] showed how mass-transport limitations could be diminished by flowing a solution through an electrode. Heise[46] discussed in great detail the usefulness of flow-through porous electrodes for a number of processes of industrial interest: (i) conversion of manganate to permanganate, ferrous to ferric, nitrate to nitrite, and arsenite to arsenate; (ii) electrowinning of copper; and (iii) electro-organic oxidation and reduction. The advantages and limitations of such electrode systems are also discussed.

In modeling of the system for design purposes, a number of factors might be included in the analysis. Many of these are already relevant for porous electrodes without flow and can be reviewed here:

1. Should a straight-pore model or a homogeneous macroscopic model be used?

2. Should transport processes be described by dilute or concentrated electrolyte theory? How are conductivities and other transport properties to be estimated for porous media? Should ohmic losses in the solid matrix be included?

3. What are the kinetics of the reactions and the effects of side reactions?

4. Is the system isothermal?

5. Is operation steady or transient?

New factors are also introduced specifically for flow-through electrodes. These include:

1. Is the flow uniform through the electrode, or is there channeling?

2. What is the direction of flowing solution with respect to the counterelectrode? The counterelectrode can be upstream or downstream (a flow-through electrode), or it can be beside the working electrode (a so-called flow-by system). Two, rather than one, dimensional consideration of the distributions of concentration, current, and potential may be necessary.

3. How fast can reactants be transported from the flowing solution to the solid surface?

Chemical-engineering correlations of mass-transfer coefficients in packed beds (Bird et al.,[47] Wilson and Geankoplis[48]) have been extended to electrochemical situations by Yip,[49] Gracon,[50] and Appel.[51]

4. Do the flow patterns promote significant axial mixing? This dispersion effect is mathematically similar to diffusion and can be characterized by a dispersion coefficient $D_{a}$. Sherwood et al.[52]

correlated available data on dispersion in packed beds and expressed their results in a figure by plotting a Péclet number proportional to v/a(D $+ D_{a}$) against a Reynolds number proportional to $v/a\nu$, with the Schmidt $number^{†} \nu/D$ as a parameter. At low flow rates, axial mixing becomes less important than molecular diffusion, but the Reynolds number at which this occurs decreases as the Schmidt number becomes larger.

5. What is the approach to limiting current and the degree of conversion?

The extent to which any or all of the above are incorporated into the analysis is dependent on the specific system and given design and optimization requirements. Equations 22.7 (Faraday’s law),

22.30 (the polarization equation), 22.12 (Ohm’s law in the matrix), and 22.13 (the flux density in the solution) facilitate the formulation of the problem, but to effect a solution may require various assumptions.

Design and optimization are specific to the given system and have been discussed by Bennion and Newman[53] and by Gurevich et al.[54] To illustrate the design principles outlined by Bennion and Newman, we examine the removal of $Cu^{2+}$ and $Pb^{2+}$, for example, from a waste stream. The $Pb^{2+}$ turns out to be difficult to remove in a porous electrode[55] and is included in order to show how the design is influenced by the concentration of the feed.

1. We want to promote intimate contact between the electrode and the solution in order to carry out reactions to a high degree of completion. This calls for small flow channels (pores) and hence for a flow-through (or flow-by) porous electrode.

2. Carrying reactions to a high degree of completion also calls for operation at the limiting current, so that the concentration at the walls of the pores is close to zero. This also brings about considerable simplification in the design calculations since it decouples the potential distribution from the mass-transfer rates and current distribution.

3. We want to avoid side reactions. These could range from unwanted evolution of hydrogen or oxygen to competing reactions or subsequent reactions in electro-organic synthesis. Consequently, the potential variation in the solution phase should not exceed a certain limit, one or two tenths of a volt in moderately sensitive cases. This is an application of the principle of electrochemical engineering discussed in Chapter 18 that potentials need to be maintained in certain bounds, a principle that applies in a number of situations ranging from cathodic protection to controlled-potential electrolysis.

To effect this simple design, we begin with the concentration distribution along the length of the pores. With assumptions of negligible migration, appropriate to a dilute solution of $Cu^{2+}$ ions in $H_{2}SO_{4}$ or $Na_{2}SO_{4}$ solution or $Hg^{2+}$ ions in NaCl solution, equation 22.13 becomes

$$
\frac{\mathbf{N}_{ix}}{\epsilon} = -(D_{i} + D_{a}) \frac{\partial c_{i}}{\partial x} + \frac{v_{x}c_{i}}{\epsilon} . \tag{22.45}
$$

We take $D_{i}, D_{a}, \epsilon$, and $v_{x}$ to be constants, independent of $x$. Equation 22.2 gives the material balance. For a steady process, the time derivative vanishes, and $j_{in}$, the flux density from the wall to the pore solution, is described by a mass-transfer coefficient[2,53] $k_{m}$ as

$$
j_{in} = k_{m}(c_{i,0} - c_{i}), \tag{22.46}
$$

where $c_{i,0}$ is the concentration at the surface and $c_{i}$ is the average concentration in the pores.

How $k_{m}$ depends on velocity $v_{x}$ and diffusion coefficient $D_{i}$ is reviewed by Newman and Tiedemann.[2] When equations 22.45 and 22.46 are substituted into the material-balance equation 22.2, we obtain

$$
v_{x} \frac{\partial c_{i}}{\partial x} = (D_{i} + D_{a}) \frac{\partial^{2}c_{i}}{\partial x^{2}} + ak_{m}(c_{i,0} - c_{i}). \tag{22.47}
$$

In a flow-through electrode with significant flow, the diffusion term can be neglected with respect to the convective term on the left. This is discussed more extensively by Newman and Tiedemann.[2] The mass transfer is decoupled from the electrode kinetics by assuming that limiting-current conditions prevail. (Relaxation of this assumption is discussed more extensively by Trainham and Newman.[56]) The equation reduces to

$$
v_{x} \frac{\partial c_{i}}{\partial x} = -ak_{m}c_{i} \tag{22.48}
$$

with the solution

$$
c_{i} = c_{f} \exp (- \frac{ak_{m}x}{v_{x}} ) = c_{f} e^{-ax}, \tag{22.49}
$$

where $\alpha = ak_{m}/v_{x}$ and $c_{f}$ is the feed concentration to the porous electrode.

If we specify also the effluent concentration $c_{L}$, this yields a design equation

$$
L = \frac{v_{x}}{ak_{m}} \ln \frac{c_{f}}{c_{L}} \tag{22.50}
$$

showing how thick the electrode should be made or how slow the fluid velocity $v_{x}$ should be made in order to achieve a specified removal of the solute. One can see that tightening this specification by an additional factor of 10 does not increase the electrode thickness by very much.

Generally one would want to use as high a velocity as possible in order to reduce the capital costs. How large can we make $v_{x}?$ This is determined by the ohmic potential drop in the $x$ direction; we want to maintain the limiting-current condition ($c_{i,0} \approx 0$) along the length without generating too much side reaction at one end or the other. We express this, approximately, as a certain allowed variation of potential drop $\Delta(\Phi_{1} - \Phi_{2})$ along $x$. Figure 22.4 shows potential profiles for one porous-electrode model, where the minimum value of ($\Phi_{1} - \Phi_{2}$) occurs in the interior of the porous electrode. The maximum value usually occurs at one end or the other. (This assumption of a given value of $\Delta|\Phi_{1} - \Phi_{2}|$ is relaxed by Trainham and Newman,[56] but then one needs to account for the side reaction, necessarily encountered as one approaches the limiting current, solve coupled equations for the potential, current density, and concentration, and state an optimization criterion to permit one to decide how much side reaction is permissible.) From a current-potential curve for copper deposition, like that in Figure 1.13, we make the subjective judgment that $\Delta\Phi_{max}$ might be about $0.2\,\text{V}$ to assure that we are close enough to the limiting current but not permitting much side reaction. One should appreciate that this value depends on the chemical system involved. We use $0.1\,\text{V}$ for Pb deposition because it is a less noble metal than Cu, but even this value may be too large. By assuming that $\sigma \gg \kappa$, we can apply $\Delta\Phi_{max}$ as a limit for $\Delta\Phi_{2}$ within the electrode.

Equations 22.7 and 22.45 form the basis for writing Faraday’s law

$$
\frac{di_{2}}{dx} = - \frac{nF}{s_{i}} v_{x} \frac{dc_{i}}{dx} , \tag{22.51}
$$

where axial diffusion is again neglected. For the configuration in Figure 22.20a, the boundary conditions are

$$
i_{2} = I at x = 0, i_{2} = 0 at x = L. \tag{22.52}
$$

![Figure 22.20: Two configurations of a flow-through porous electrode showing the placement of the counterelec- trode (CE) and the current collector (CC). A desirable configuration is to have the CE upstream, as in (a), but the downstream CE in (b) may keep reaction products from the CE out of the working electrode. A third possibility (not shown) is to place the CE along the working electrode.](images/Figure_22_20.png)

Integration with these boundary conditions gives

$$
i_{2} = nFv_{x}c_{f}(e^{-ax} - c_{L}/c_{f}), \tag{22.53}
$$

where we have also chosen $s_{i}$ to be -1, so that $n$ is the number of electrons transferred when one molecule or ion reacts. The integration constant implies an upstream counterelectrode; this would be modified substantially for a downstream counterelectrode, where $i_{2} = 0$ at $x = 0$. (See Problem 22.7.)

We use equation 22.20 for Ohm’s law because we assume the presence of supporting electrolyte. Integration of $i_{2}$ according to this equation gives the potential distribution

$$
\Phi_{2} = \beta[e^{-\alpha x} - 1 - \alpha x \frac{c_{L}}{c_{f}} ], \tag{22.54}
$$

where $\beta = nFv_{x}^{2}c_{f} /ak_{m}\kappa$ and we have taken $\Phi_{2} = 0$ at $x = 0$. Then

$$
\Delta\Phi_{2} = \beta[1 - (\alpha L - 1)e^{-\alpha L}]. \tag{22.55}
$$

In the common case where $\sigma \gg \kappa, \Delta\Phi_{2}$ is essentially the same as $\Delta\Phi_{max}$ because the potential drop in the matrix is negligible. See also Problem 22.7.

When we carry a reaction (or separation) to a high degree of completion, $e^{-\alpha$ L} is very small, and $\Delta\Phi_{2} \approx \beta$. This yields our second design equation

$$
|\Delta\Phi_{\max }| = \frac{nFv_{x}c_{f}}{\kappa} \frac{v_{x}}{ak_{m}} , \tag{22.56}
$$

Table 22.1 Operating conditions, design results, and costs for removal of lead and copper ions from given solutions

| Pb system | Cu system |  |  |
| :---: | :---: | :---: | :---: |
| Feed concentration, mg/liter | 1.45 | 667 |  |
| Product concentration, mg/liter | 0.05 | 1 |  |
| Solution conductivity, S/cm | 0.8 | 0.17 |  |
| Allowable potential variation, $V$ | 0.1 | 0.2 |  |
| Specific electrode area, $cm^{-1}$ | 25 | 25 |  |
| Superficial velocity, cm/s | 0.64 | 0.0036 |  |
| Electrode thickness, cm | 60 | 5 |  |
| Time to plug, days | 377 | 5 |  |
| $/m^{3} | $/kg | $/m^{3} | $/kg |

^aElectrode capital cost 0.2133 1.472 25.4 0.424 Operating labor 0.0173 0.144 4.0 0.067 Electrical energy 0.0020 0.014 3.2 0.053 Pumping energy 0.1267 0.87 0.013 0.0002 Total 0.36 2.49 33 0.544

which can be regarded as the product of a superficial current density ($nFv_{x}c_{f}$) with the reciprocal of the effective conductivity ($1/\kappa$) and an effective depth of penetration of the reaction into the electrode ($v_{x}/ak_{m}$). The mass-transfer coefficient $k_{m}$ itself depends on the velocity, so that $|\Delta\Phi_{max}|$ is proportional to the velocity to about the 1.5 power.

In practice, we would use this equation to determine the maximum permissible velocity or throughput that can be achieved while avoiding side reactions and yet operating near limiting current. Note how the difficulty of the problem (or separation process) is governed by the ratio $c_{f}/\kappa$ of the reactant concentration to the conductivity and by the specific interfacial area a of the electrode. (After allowance for the dependence of $k_{m}$ on a, $|\Delta\Phi_{max}|$ is proportional to a to about the -1.5 power.)

The thickness of the electrode is now determined by the required degree of reaction, given by equation 22.50.

Costs, of course, depend on how $c_{0}, c_{b}^{L}, \kappa$, and a affect $v$ and $L$. Comparisons are given in Table 22.1 for the lead and copper systems. As the feed concentration is increased by a factor of 415, the cost per unit volume of solution goes up by a factor of 90 while the cost per unit mass of dissolved metal goes down by a factor of 4.6. (Costs are in 2002 dollars, approximately.) The pumping power makes a dramatic increase in importance for dilute solutions.

## PROBLEMS

$22.1\,\text{A}$ porous electrode system with an open-circuit potential $U$ of $2.0\,\text{V}$ is to be designed to produce electric power of $25\,\text{kW}$. The porous electrode is separated from a highly reversible plane electrode by a porous fiber material of thickness $L_{s}$ and effective electrolytic conductivity $\kappa_{s}$.

The porous electrode of thickness $L$ can be attributed an infinite matrix conductivity $\sigma$, linear polarization characteristics, an absence of concentration gradients, and an inexhaustable supply of fuel. Under these conditions, the cell potential can be expressed as

$$
V = U - IR, \tag{22.57}
$$

where $I$ is the superficial current density and $R (\Omega cm^{2})$ is the internal resistance of the system, including the porous electrode and the separator. You are to design the system to minimize the capital cost, which is given by

$$
Capital cost = A(a + bL), \tag{22.58}
$$

where A is the superficial area of the electrode system, a $= 8/m^{2} and $b = 0.2/m^{3}.

(a) Show that the optimum superficial current density is given by

$$
I_{opt} = U/2R. \tag{22.59}
$$

(b) Show how to optimize the electrode thickness $L$ with the system always operated at the optimum current density of part (a).

(c) Obtain a numerical value for the optimum electrode thickness when the following design data apply:

$L_{s} = 0.02\,\text{cm}$, $\kappa_{s} = 0.1\,\text{S/cm}$, $\alpha_{a} + \alpha_{c} = 1, \kappa = 0.1\,\text{S/cm}$, a $= 10^{5} cm^{-1}, i_{0} = 10^{-5} A/cm^{2}$, $F/RT = 40\,\text{V}^{-1}$.

$22.2\,\text{A}$ flow-through, porous-electrode, electrochemical reactor is to be used for the recovery of silver from a photographic fixing solution where the silver is present at low concentrations as the complex ion $Ag(S_{2}O_{3})_{2}^{3-}$, that is, it is complexed with thiosulfate. The solution is well supported, and one of the principal ions, the thiosulfate, undergoes a side reaction:

$$
S_{2}O_{3}^{2-} + 8e^{-} + 8H^{+} \rightleftharpoons 2HS^{-} + 3H_{2}O. \tag{22.60}
$$

To design this reactor to operate below the limiting current, you are asked to develop the equations for subsequent computer modeling. The desired computer program is to involve only two unknown functions that are determined simultaneously throughout the thickness of the porous electrode. You should assume that the reactor operates in a steady state with an excess of supporting electrolyte and with no gas phase present. The counterelectrode is upstream. Derive and state the differential equations and boundary conditions that should be programmed for the computer.

$22.3\,\text{A}$ cylindrical configuration is fairly common for porous battery electrodes, particularly those in Leclanché cells and in alkaline-manganese dioxide cells. You are assigned to set up a simple model of such an electrode. Use a macrohomogeneous model with no concentration variations, uniform properties, and linear electrode kinetics. Double-layer charging can also be ignored.

Formulate an ordinary differential equation for a single variable of your choice and specify appropriate boundary conditions for one of the following situations (specify clearly which):

(a) Counterelectrode is outside the electrode of interest, and the current collector is a carbon core at the center of the electrode of interest.

(b) Counterelectrode is inside the electrode of interest, and the current collector is outside.

(c) Counterelectrode is inside the electrode of interest, and the current collector is a perforated, highly conducting, inert sheet at the inner side of the electrode of interest.

The inner radius of the porous electrode is $r_{i}$, and the outer radius is $r_{o}$. Assuming that you have the results of the model you developed above, specify how one is to obtain the following quantities:

$i$. Distribution of $\Phi_{1}$, the potential in the solid matrix, as a function of radial position.

ii. Distribution of $\Phi_{2}$, the potential in the pore solution.

iii. Distribution of $i_{2}$, the superficial current density for the pore solution.

iv. Distribution of $i_{1}$, the superficial current density for the solid matrix.

$v$. Distribution of the reaction rate ($A/cm^{3}$).

vi. Overall potential difference across the porous electrode (minus any open-circuit value).

$22.4\,\text{A}$ porous electrode is claimed to show a double Tafel slope under two disparate conditions.

The condition of uniform composition and Tafel kinetics is not of interest here. Instead look at the situation where ohmic drop is negligible in both the matrix and solution phases and there is a large excess of supporting electrolyte and a small concentration of the critical reactant, which is maintained at a concentration $c_{b}$ at the electrode face at $x = 0$. Formulate a problem (differential equation with complete boundary conditions) for the concentration distribution of this reactant. The geometry is one dimensional, not cylindrical. The diffusion potential is negligible, and the composition dependence of the exchange current density is given by the rules formulated in Section 8.3. This means that the electrode reaction turns out to be first order (in the forward rate for the critical reactant) at a fixed value of the electrode potential $\Phi_{1} - \Phi_{2}$ (compare Problem 20.4).

Solve this problem for the concentration distribution $c_{i}(x)$. You may assume the electrode to be infinitely thick if you wish. Determine whether this solution corresponds to a double Tafel slope at large electrode potentials.

22.5 Discuss what type of reference electrode is imagined to ascertain the solution-phase potential $\Phi_{2}$ in Problem 22.4.

22.6 Derive the “general” porous-electrode equation $\nabla^{2}\eta_{s} = a(1/\kappa + 1/\sigma)f(\eta_{s})$, where $f(\eta_{s})$ represents the rate function, as in equation 8.5, and $\eta_{s} = \Phi_{1} - \Phi_{2} - U$. In this problem, take the composition to be uniform, as in Section 22.2.

22.7 For flow-through porous electrodes, there are several combinations of placement of the counterelectrode and of the current collector, relative to the porous electrode itself. The text treats an upstream counterelectrode. For a system with a downstream counterelectrode and an upstream current collector, but still with the approximation of a limiting-current distribution, derive equations for $c_{i}, i_{2}, \Phi_{2}$, and $\Phi_{1}$ as functions of $x$, the distance through the porous electrode.

Sketch the results, or use a spreadsheet to obtain more quantitative results. Include the cases of $\sigma \gg \kappa$ and $\sigma = 2\kappa$. See Figure 22.20b.

## NOTATION

- a specific interfacial area, $cm^{-1}$

- $A_{0}$ constant defined by equation 22.33

- $c_{i}$ concentration of species $i$ per unit volume of solution, $mol/cm^{3}$

- $c_{i}^{0}$ reference or bulk concentration, $mol/cm^{3}$

- C differential double-layer capacity, $F/cm^{2}$

- $C_{p}$ cell heat capacity per unit of separator area, $J/cm^{2}\cdot K$

- $D_{a}$ dispersion coefficient, $cm^{2}/s$

- $D_{i}$ diffusion coefficient of species $i, cm^{2}/s$

- $F$ Faraday’s constant, 96,$487\,\text{C}$/mol

- $h_{0}$ heat-transfer coefficient, based on separator area, $W/cm^{2}\cdot K$

- $i_{0}$ exchange current density, $A/cm^{2}$

- $i_{1}$ superficial current density in the matrix, $A/cm^{2}$

- $i_{2}$ superficial current density in pore phase, $A/cm^{2}$

- $i_{n}$ transfer current per unit of interfacial area, $A/cm^{2}$

- $I$ superficial current density to an electrode, $A/cm^{2}$

- $j_{in}$ pore-wall flux density of species $i, mol/cm^{2}\cdot s$

- $k_{m}$ coefficient of mass transfer between flowing solution and electrode surface, $\text{cm/s}$

- $L$ thickness of porous electrode, $\text{cm}$

- $M_{i}$ molar mass of species $i$, $\text{g/mol}$

- $n$ number of electrons transferred in electrode reaction

- $n$ normal unit vector

- $N_{i}$ superficial flux density of species $i, mol/cm^{2}\cdot s$

- $q$ surface charge density on solid side of double layer, $C/cm^{2}$

- $R$ universal gas constant, $8.3143\,\text{J/mol}$\cdot $K$

- $s_{i}$ stoichiometric coefficient of species $i$ in electrode reaction

- Sc Schmidt number, $\nu/D$

- $t$ time, $s$

- $T$ absolute temperature, $K$

- $T_{0}$ initial temperature, $K$

- $T_{a}$ ambient temperature, $K$

- $u_{i}$ mobility of species $i, cm^{2}\cdot mol/J\cdot s$

- $U$ open-circuit cell potential, $V$

- $U'$ open-circuit value of $\Phi_{1} - \Phi_{2}, V$

- $v$ superficial fluid velocity, $\text{cm/s}$

- $V$ electrode or cell potential, $V$

- $x$ distance through porous electrode, $\text{cm}$

- $z_{i}$ valence or charge number of species $i$

- $\alpha_{a}, \alpha_{c}$ transfer coefficients

- $\beta \alpha_{a}F/RT$ or $-\alpha_{c}F/RT$

- $\gamma_{i}$ dimensionless diffusion parameter

- $\Gamma_{i}$ surface concentration of species $i, mol/cm^{2}$

- $\delta$ dimensionless current density defined in equation 22.24

- $\epsilon$ porosity or void volume fraction

- $\eta$ overpotential, $V$

- $\eta_{s}$ surface overpotential, $V$

- $\kappa$ effective conductivity of solution, $\text{S/cm}$

- $\kappa_{0}$ free solution conductivity, $\text{S/cm}$

- $\kappa'$ modified solution conductivity, $\text{S/cm}$

- $\lambda$ resistance ratio (see Figure 22.19)

- $\nu$ square root of dimensionless exchange current (see equation 22.25) or kinematic viscosity,

- $cm^{2}/s$

- $\rho_{i}$ density of a solid phase of species $i, g/cm^{3}$

- $\sigma$ effective conductivity of the solid matrix, $\text{S/cm}$

- $\Phi_{1}$ electric potential in the matrix, $V$

- $\Phi_{2}$ electric potential in the solution, $V$

## REFERENCES

1. John Newman and William Tiedemann, “Porous-Electrode Theory with Battery Applications,” AIChE Journal, 21 (1975), 25-41.

2. John $S$. Newman and William Tiedemann, “Flow-through Porous Electrodes,” Advances in Electrochemistry and Electrochemical Engineering, 11 (1978), 353-438.

3. Robert de Levie, “Electrochemical Response of Porous and Rough Electrodes,” Advances in Electrochemistry and Electrochemical Engineering, 6 (1967), 329-397.

4. John Stephen Dunning, Analysis of Porous Electrodes with Sparingly Soluble Reactants, Dissertation, University of California, Los Angeles, 1971.

5. $D$. A. $G$. Bruggeman, “Berechnung verschiedener physikalischer Konstanten von heterogenen Substanzen.

$I$. Dielektrizitätskonstanten und Leitfähigkeiten der Mischkörper aus isotropen Substanzen,” Annalen der Physik, ser. 5, 24 (1935), 636-664.

6. James Clerk Maxwell, A Treatise on Electricity and Magnetism, 3rd ed., vol. 1 (Oxford: Clarendon, 1904), pp. 435-449.

7. John Newman and Thomas W. Chapman, “Restricted Diffusion in Binary Solutions,” AIChE Journal, 79 (1973), 343-348.

8. $D$. Bernardi, $E$. Pawlikowski, and J. Newman, “A General Energy Balance for Battery Systems,” Journal of the Electrochemical Society, 132 (1985), 5-12.

9. Karen $E$. Thomas and John Newman, “Thermal Modeling of Porous Insertion Electrodes,” Journal of the Electrochemical Society, 150 (2003), A176-A192.

10. Lin Rao and John Newman, “Heat Generation Rate and General Energy Balance for Insertion Battery Systems,” Journal of the Electrochemical Society 144 (1997), 2697-2704.

11. John $S$. Newman and Charles W. Tobias, “Theoretical Analysis of Current Distribution in Porous Electrodes,” Journal of the Electrochemical Society, 109 (1962), 1183-1191.

12. J. Euler and W. Nonnenmacher, “Stromverteilung in porösen Elektroden,” Electrochimica Acta, 2 (1960), 268-286.

13. Irene J. Ong and John Newman, “Double-Layer Capacitance in a Dual Lithium Ion Insertion Cell,” Journal of the Electrochemical Society, 146 (1999), 4360-4365.

14. Jeremy P. Meyers, Marc Doyle, Robert $M$. Darling, and John Newman, “Impedance Response of a Porous Electrode Composed of Intercalation Particles,” Journal of the Electrochemical Society, 147 (2000), 2930-2940.

15. O. $S$. Ksenzhek and $V. V$. Stender, “Raspredelenie toka $v$ poristom elektrode,” Doklady Akademii Nauk SSSR, 107 (1956), 280-283.

16. A. Winsel, “Beiträge zur Kenntnis der Stromverteilung in porösen Elektroden,” Zeitschrift für Elektrochemie, 66 (1962), 287-304.

17. Werner Stein, The Physical Processes in the Pores of Plates During the Discharge of a Lead Storage Battery with Large Current Densities, PhD thesis, RheinischWestfalischen Technischen Hochschule Aachen, 1959.

18. $M$. Doyle and J. Newman, “Analysis of capacity-rate data for lithium batteries using simplified models of the discharge process,” Journal of Applied Electrochemistry, 27(7) (1997), 846-856.

19. King Wah Choi, Drannan Hamby, Douglas $N$. Bennion, and John Newman, “Engineering Analysis of Shape Change in Zinc Secondary Electrodes. II. Experimental,” Journal of the Electrochemical Society, 123 (1976), 1628-1636.

20. Karen $E$. Thomas, John Newman, and Robert $M$. Darling, “Mathematical Modeling of Lithium Batteries,” in Walter A. van Schalkwijk and Bruno Scrosati, eds., Advances in Lithium-Ion Batteries (New York: Kluwer Academic/Plenum, 2002).

21. Richard Pollard, Mathematical Modeling of the Lithium-Aluminum Iron Sulfide Battery, Dissertation, University of California, Berkeley, 1979.

22. Richard C. Alkire, Edward A. Grens II, and Charles W. Tobias, “A Theory for Porous Electrodes Undergoing Structural Change by Anodic Dissolution,” Journal of the Electrochemical Society, 116 (1969), 1328-1333.

23. Richard C. Alkire, Edward A. Grens II, and Charles W. Tobias, “Preparation of Uniform Pore Structures for Porous Electrode Studies,” Journal of the Electrochemical Society, 116 (1969), 809-810.

24. J. $S$. Dunning and $D. N$. Bennion, “A Model for Secondary Battery Electrodes,” Proceedings, Advances in Battery Technology Symposium, 5, 135-152 (Southern California-Nevada Section of the Electrochemical Society, December, 1969).

25. John $S$. Dunning, Douglas $N$. Bennion, and John Newman, “Analysis of Porous Electrodes with Sparingly Soluble Reactants,” Journal of the Electrochemical Society, 118 (1971), 1251-1256.

26. John $S$. Dunning, Douglas $N$. Bennion, and John Newman, “Analysis of Porous Electrodes with Sparingly Soluble Reactants II. Variable Solution Properties, Convection, and Complexing,” Journal of the Electrochemical Society, 120 (1973), 906-913.

27. John Newman, “Optimization of Porosity and Thickness of a Battery Electrode by Means of a Reaction-Zone Model,” Journal of the Electrochemical Society, 142 (1995), 97-101.

28. William Tiedemann and John Newman, “Maximum Effective Capacity in an Ohmically Limited Porous Electrode,” Journal of the Electrochemical Society, 122 (1975), 1482-1485.

29. Thomas $F$. Fuller, Marc Doyle, and John Newman, “Simulation and Optimization of the Dual Lithium Ion Insertion Cell,” Journal of the Electrochemical Society, 141 (1994), 1-10.

30. Karen $E$. Thomas, Steve $E$. Sloop, John $B$. Kerr, and John Newman, “Comparison of Lithium-Polymer Cell Performance with Unity and Nonunity Transference Numbers,” Journal of Power Sources, 89 (2000), 132-138.

31. Christian Fellner and John Newman, “High-power Batteries for Use in Hybrid Vehicles,” Journal of Power Sources, 85 (2000), 229-236.

32. William $H$. Tiedemann and John Newman, “Mathematical Modeling of the Lead-Acid Cell,” in Sidney Gross, ed., Proceedings of the Symposium on Battery Design and Optimization (Princeton: The Electrochemical Society, 1979), pp. 23-38.

33. Richard Pollard and John Newman, “Mathematical Modeling of the Lithium-Aluminum, Iron Sulfide Battery $I$. Galvanostatic Discharge Behavior,” Journal of the Electrochemical Society, 128 (1981), 491-502.

34. Dawn Bernardi, Ellen $M$. Pawlikowski, and John Newman, “Mathematical Modeling of LiAl/LiCl,KCl/FeS Cells,” Journal of the Electrochemical Society, 135 (1988), 2922-2931.

35. Dawn Bernardi and John Newman, “Mathematical Modeling of Lithium(alloy), Iron Disulfide Cells,” Journal of the Electrochemical Society, 134 (1987), 1309-1318.

36. Marc Doyle, Thomas $F$. Fuller, and John Newman, “Modeling of Galvanostatic Charge and Discharge of the Lithium/Polymer/Insertion Cell,” Journal of the Electrochemical Society, 140 {1993), 1526-1533.

37. Richard Pollard and John Newman, “Transport Equations for a Mixture of Two Binary Molten Salts in a Porous Electrode,” Journal of the Electrochemical Society, 126 (1979), 1713-1717.

38. William $H$. Tiedemann and John Newman, “Current and Potential Distribution in Lead-Acid Battery Plates,” Sidney Gross, ed., Proceedings of the Symposium on Battery Design and Optimization, vol. 79-1 (Princeton:

The Electrochemical Society, 1979), pp. 39-49.

39. Gary $G$. Trost, Victoria Edwards, and John $S$. Newman, “Electrochemical Reaction Engineering,” in James J.

Carberry and Arvind Varma, eds., Chemical Reaction and Reactor Engineering (New York: Marcel Dekker, 1987), pp. 923-972.

40. A. $M$. Johnson and John Newman, “Desalting by Means of Porous Carbon Electrodes,” Journal of the Electrochemical Society, 118 (1971), 510-517.

41. O. $S$. Ksenzhek and $V. V$. Stender, “Opredelenie udel’noˇı Poverkhnosti Poristykh Elektrodov Metodami Izmereniya Emkosti,” Doklady Akademii Nauk SSSR, 106 (1956), 487-490.

42. $F$. A. Posey and $T$. Morozumi, “Theory of Potentiostatic and Galvanostatic Charging of the Double Layer in Porous Electrodes,” Journal of the Electrochemical Society, 113 (1966), 176-184.

43. William Tiedemann and John Newman, “Double-Layer Capacity Determination of Porous Electrodes,” Journal of the Electrochemical Society, 122 (1975), 70-74.

44. $T$. Kalnoki-Kis and $R$. J. Brodd, “Characterization of Porous Flow Through Electrodes,” Abstract No. 237, Chicago meeting, Journal of the Electrochemical Society, 120 (1973), 109C.

45. Liebenow, “Über die Berechnung der Kapazität eines Bleiakkumulators bei variabelor Stromstärke,” Zeitschrift für Elektrochemie, 4 (1897), 58-63 (particularly $p$. 63).

46. George W. Heise, “Porous Carbon Electrodes,” Transactions of the Electrochemical Society, 75 (1939), 147-166.

47. $R$. Byron Bird, Warren $E$. Stewart, and Edwin $N$. Lightfoot, Transport Phenomena, 2nd edition (New York:

Wiley, 2002), $p$. 441.

48. $E$. J. Wilson and C. J. Geankoplis, “Liquid Mass Transfer at Very Low Reynolds Numbers in Packed Beds,” Industrial and Engineering Chemistry Fundamentals, 5 (1966), 9-14.

49. Harry Hung-Kwan Yip, Mass Transfer Coefficient in Packed Beds at low Reynolds Numbers, MS thesis, University of California, Berkeley, 1973, LBL-1831.

50. Brian Eugene Gracon, Experimental Studies of Flow-through Porous Electrodes, MS thesis, University of Illinois, Urbana, 1974.

51. Peter Willem Appel, Electrochemical Systems: Impedance of a Rotating Disk and Mass Transfer in Packed Beds, Dissertation, University of California, Berkeley, 1976, LBL-5132.

52. Thomas $K$. Sherwood, Robert $L$. Pigford, and Charles $R$. Wilke, Mass Transfer (New York: McGraw-Hill, 1975), $p$. 136.

53. Douglas $N$. Bennion and John Newman, “Electrochemical removal of copper ions from very dilute solutions,” Journal of Applied Electrochemistry, 2 (1972), 113-122.

54. $G$. Gurevich, Yu. $F$. Budeka, and $V. S$. Bagotskiˇı, “Zavisimost’ Raboty Zhidkostnykh Poristykh Elektrodov $s$ Prinuditel’noˇı Podachei Reagenta ot Koeffitsienta Ego ispol’zovaniya,” Elektrokhimiya, 4 (1968), 1251-1252.

55. Gary George Trost, Applications of Porous Electrodes to Metal-Ion Removal and the Design of Battery Systems, Dissertation, University of California, Berkeley, 1983, LBL-16852.

56. James A. Trainham and John Newman, “A Flow-Through Porous Electrode Model: Application to Metal-Ion Removal from Dilute Streams,” Journal of the Electrochemical Society 124 (1977), 1528-1540.
