# Chapter 13: Thermal Effects

THERMAL EFFECTS Electrochemical systems have a complicated interplay of mass-transfer and chemical reactions, as described in previous chapters. But situations are seldom isothermal. Heat is generated and carried out of the system, and temperatures are also modified by evaporation, condensation, and precipitation. In this chapter, we need to describe how mass transfer is modified in a nonuniform temperature field and then discuss the basic relationship for heat transfer in regions of complex chemical composition. The combined set of gradients and of heat- and mass-transfer rates is coupled so that heat transfer influences mass transfer, and vice versa, within a given phase. Interphase mass transfer can also generate heat in a way that is particularly important in electrochemical systems. In Section 13.3, reversible and irreversible heat generation is addressed to show how it depends on current and surface overpotential. Section 13.4 treats some aspects of quantifying the electrical state in these complex systems, a function served by reference electrodes in isothermal systems. This section also shows an alternative and perhaps easier method of calculating heat generation at an interface without using a calorimeter. This entails measuring the open-circuit potentials of electrodes as a function of the temperature of individual electrodes, allowing us to pinpoint at which electrode the heat is being generated. A similar measurement of the temperature dependence of the open-circuit potential for a whole cell permits the reversible heat generation in a complete cell to be related to the entropy change for the cell reaction.

Hirschfelder et al.[1] have given a complete and rigorous description of the governing transport laws. Our purpose here is to show how these equations apply also to electrochemical systems if we treat $\mu_{i}$ as the electrochemical potential for an ionic species (instead of the chemical potential). Agar[2] and Denbigh[3] give readable accounts of irreversible thermodynamics that find application here.

## 13.1 THERMAL DIFFUSION

The multicomponent diffusion equation 12.1 relates the driving force for diffusion to resistive forces due to the relative motion of the species. The generalization for cases where there are simultaneously gradients of temperature and pressure would be[1]

$$
\begin{aligned}
&\quad c_{i}(\nabla\mu_{i} + S_{i}\nabla T - \frac{M_{i}}{\rho} \nabla p) - RT \sum_{j} \frac{c_{i}c_{j}}{c_{T}\mathcal{D}_{ij}} ( \frac{D_{j}^{T}}{\rho_{j}} - \frac{D_{i}^{T}}{\rho_{i}} )\nabla \ln T \\
&= RT \sum_{j} \frac{c_{i}c_{j}}{c_{T}\mathcal{D}_{ij}} (\mathbf{v}_{j} - \mathbf{v}_{i}),
\end{aligned} \tag{13.1}
$$

where $S_{i}$ and $D_{i}^{T}$ are the partial molar entropy and the thermal diffusion coefficient of species $i$. The first modification is that the driving force for diffusion and migration is now written according to the first term of this equation. These driving forces now sum to zero even when the temperature and pressure vary. Furthermore, they describe properly equilibrium in a gravitational or centrifugal field (see Problem 13.1). Also, $\nabla\mu_{i}$ by itself is meaningless if $\nabla T \neq$ 0 because primary reference states for entropy do not then cancel.

The second modification is the inclusion of thermal diffusion, represented by the terms in $\nabla ln T$ in equation 13.1. The gradient of the temperature is a new driving force in the system, in addition to the $n - 1$ driving forces $c_{i}[\nabla\mu_{i} + S_{i}\nabla T - (M_{i}/\rho)\nabla p]$, which will be written for brevity occasionally as $d_{i}$. The gradient of pressure is not really an independent driving force for heat and mass transfer; rather, it is a driving force for fluid flow, as discussed in Chapter 15. The temperature gradient can contribute to mass transport, as shown in equation 13.1. This process is called thermal diffusion, also known as the Soret effect, whereby a temperature gradient maintained across a solution can lead to a variation in composition. The converse process, called the Dufour effect, is mentioned in the next section. Thermal diffusion is not, however, usually important in industrial systems. The thermal diffusion coefficients $D_{i}^{T}$ are additional transport properties, of which only $n - 1$ are independent since they always appear as differences as in equation 13.1. It would make more sense to call $D_{i}^{T} /\rho_{i}$ the thermal diffusion coefficient since this quantity has the units of $cm^{2}/s$ and $D_{A}^{T} /\rho_{A} - D_{B}^{T} /\rho_{B}$ is approximately constant for a binary solution. Therefore, we define a redundant set of coefficients

$$
A_{j}^{i} = \frac{D_{j}^{T}}{\rho_{j}} - \frac{D_{i}^{T}}{\rho_{i}} \tag{13.2}
$$

so as to achieve an economy of notation and so that $A_{j}^{i}$ has the units of $cm^{2}/s$.

For a binary electrolyte, we can combine equation 13.1 to yield

$$
\mathbf{N}_{+} = - \frac{\nu_{+}\mathcal{D}}{\nu RT} \frac{c_{T}}{c_{0}} c(\nabla\mu_{e} + S_{e}\nabla T - \frac{M_{e}}{\rho} \nabla p) + \frac{\mathbf{i}t_{+}^{0}}{z_{+}F} + c_{+}\mathbf{v}_{0} + c_{+}\mathcal{D}\sigma\nabla T. \tag{13.3}
$$

This is a generalization of equation 12.8, $\mathcal{D}$ and $t_{+}^{0}$ being defined by equations 12.10 and 12.11, and $\sigma$, called the Soret coefficient, is

$$
\sigma = \frac{1}{\mathcal{D}T} (t_{-}^{0}A_{0}^{+} + t_{+}^{0}A_{0}^{-}). \tag{13.4}
$$

With a mass-fraction driving force and a mass-average reference velocity, equation 12.19 now becomes

$$
\begin{aligned}
\mathbf{N}_{+} &= - \nu_{+} \frac{\rho D}{M_{e}} \nabla\omega_{e} + \frac{\mathbf{i}t_{+}}{z_{+}F} + c_{+}\mathbf{v} - \frac{\nu_{+}\mathcal{D}c_{T}c}{\nu} \frac{M_{0}}{RT\rho} (V_{e} - \frac{M_{e}}{\rho} )\nabla p \\
&\quad + c_{+}\omega_{0}\sigma\mathcal{D}\nabla T,
\end{aligned} \tag{13.5}
$$

where $D$ is given by equation 12.12 and $t_{+}$ is given below equation 12.17. Consequently, the differential material balance 12.17 is replaced by $\partial\omega_{e} M_{e}\mathbf{i} \cdot \nabla t_{+} M_{0} M_{e} \nabla p$ $\rho$ ( $+ \mathbf{v} \cdot \nabla\omega$ ) $=\nabla \cdot (\rho D\nabla\omega$ ) $- + \nabla \cdot [\mathcal{D}c \omega (V -$ ) ] $\partial t^{e}^{e} z_{+}\nu_{+}F \nu^{T}^{e}^{e} \rho RT$

$$
- \nabla \cdot (\omega_{e}\omega_{0}\rho\mathcal{D}\sigma\nabla T). \tag{13.6}
$$

Consideration of entropy production and the second law of thermodynamics shows that $\sigma$ is governed by the inequality

$$
\sigma^{2} \leq \frac{c_{T}k'}{\nu c_{0}c\mathcal{D}RT^{2}} , \tag{13.7}
$$

where $k'$ is the thermal conductivity (see Section 13.2). Thus, $\sigma$ can be either positive or negative, depending on whether the solvent or the electrolyte migrates toward the hot wall under the influence of thermal diffusion.

By following the development in Sections 12.6 and 12.7, we can invert equation 13.1 and then derive the result

$$
\mathbf{i} = - \frac{\kappa}{F} \sum_{i} \frac{t_{i}^{0}}{z_{i}} (\nabla\mu_{i} + S_{i}\nabla T - \frac{M_{i}}{\rho} \nabla p) - F\sum_{i}z_{i}c_{i}A_{i}^{0}\nabla \ln T, \tag{13.8}
$$

where the transference numbers $t_{i}^{0}$ and the conductivity $\kappa$ are given by equations 12.63 and 12.60, respectively.

For a binary electrolyte, this equation becomes

$$
\begin{aligned}
\mathbf{i} &= - \frac{\kappa t_{+}^{0}}{z_{+}\nu_{+}F} (\nabla\mu_{e} + S_{e}\nabla T - \frac{M_{e}}{\rho} \nabla p) - z_{+}\nu_{+}FcA_{+}^{-}\nabla \ln T \\
&\quad - \frac{\kappa}{z_{-}F} (\nabla\mu_{-} + S_{-}\nabla T - \frac{M_{-}}{\rho} \nabla p).
\end{aligned} \tag{13.9}
$$

The total derivative of $\mu_{e}$ is

$$
\begin{aligned}
\nabla\mu_{e} &= ( \frac{\partial\mu_{e}}{\partial m} )_{T,p}\nabla m + ( \frac{\partial\mu_{e}}{\partial T} )_{m,p}\nabla T + ( \frac{\partial\mu_{e}}{\partial p} )_{m,T}\nabla p \\
&= \nu RT(1 + \frac{\partial \ln \gamma_{\pm}}{\partial \ln m} )_{T,p} \frac{\nabla m}{m} - S_{e}\nabla T + V_{e} \nabla p,
\end{aligned} \tag{13.10}
$$

and, therefore, the first term in parentheses in equation 13.9 could also be written as

$$
\nabla\mu_{e} + S_{e}\nabla T - \frac{M_{e}}{\rho} \nabla p = \frac{\nu RT}{\omega_{e}\omega_{0}} (1 + \frac{\partial \ln \gamma_{\pm}}{\partial \ln m} )_{T,p}\nabla\omega_{e} + (V_{e} - \frac{M_{e}}{\rho} )\nabla p. \tag{13.11}
$$

Note that a different combination of thermal diffusion coefficients occurs in equation 13.9 from that which occurs in equations 13.3, 13.4, and 13.6. In equation 13.9, the $A_{+}^{-}\nabla ln T$ term is new and shows how a temperature gradient influences current flow directly. Thus, we see that the fluxes of heat, mass, and charge are all interrelated at some level.

It is even more difficult to define an electric potential in a solution of varying temperature than in one of varying composition. Even with reference electrodes, thermoelectric effects between the electrode leads and the potential-measuring device must be taken into account (see Section 13.4 and Newman[4]). Equation 13.9 is the analogue of equation 11.23 or 12.27 representing conduction effects, or the generalization of Ohm’s law. For the present, we shall let $\nabla\mu_{-} + S_{-}\nabla T - (M_{-}/\rho)\nabla p$ represent the effect of a spatial variation of the electrical state of the solution.

Tyrrell[5] has summarized some measurements of Soret coefficients in electrolytic solutions. The value of $\sigma$ is about 2 to $5 \times 10^{-3} K^{-1}$.

## 13.2 HEAT GENERATION, CONSERVATION, AND TRANSFER

Electrolytic solutions are described by the same basic equations as nonelectrolytic solutions, caution being used to regard the chemical potential $\mu_{i}$ as the electrochemical potential if it applies to an ionic species. The first law of thermodynamics is used to deduce a differential energy balance, which includes the kinetic energy of the flowing fluid. The momentum equation 15.4 is used to subtract this mechanical energy, yielding a thermal energy balance. By means of the appropriate thermodynamic relationships for mixtures, this can be put into the form[6]

$$
\begin{aligned}
&\quad \rhôC_{p}( \frac{\partial T}{\partial t} + \mathbf{v} \cdot \nabla T) + ( \frac{\partial \ln \rho}{\partial \ln T} )_{p,\omega} ( \frac{\partial p}{\partial t} + \mathbf{v} \cdot \nabla p) \\
&= -\nabla \cdot \mathbf{q} - \tau∶\nabla\mathbf{v} + \sum_{i}H_{i}(\nabla^{i} \cdot \mathbf{J}_{i} - R_{i}).
\end{aligned} \tag{13.12}
$$

The last term on the right represents thermal effects due to diffusion, migration, and chemical reaction. Here, $J_{i}$ is the flux density of species $i$ relative to the mass-average velocity:

$$
\mathbf{J}_{i} = \mathbf{N}_{i} - c_{i}\mathbf{v}. \tag{13.13}
$$

The second and third terms on the right and the last term on the left represent irreversible and reversible conversion of mechanical energy into thermal energy, $\tau$ being the stress (see Section 15.2). The term $-\tau :\nabla v$ is referred to as the viscous dissipation.

The heat flux $q$ can be expressed as

$$
\mathbf{q} = \sum_{i}H_{i}\mathbf{J}_{i} - k\nabla T + \mathbf{q}^{(x)}, \tag{13.14}
$$

the three terms being, respectively, heat carried by the interdiffusion of the species, heat transfer by conduction with the thermal conductivity $k$, and the Dufour energy flux density given by

$$
\mathbf{q}^{(x)} = -\sum_{i} \frac{D_{i}^{T}}{\rho_{i}} c_{i}(\nabla\mu_{i} + S_{i}\nabla T - \frac{M_{i}}{\rho} \nabla p). \tag{13.15}
$$

The Dufour effect is the converse of thermal diffusion, treated in Section 13.1, and accounts for the balance of the heat induced by interdiffusion. The thermal diffusion coefficients $D_{i}^{T}$ are the same as those introduced in the preceding section. Again, the Dufour effect is not usually important in industrial systems. Substitution of equation 13.14 into equation 13.12 yields

$$
\begin{aligned}
&\quad \rhôC_{p}( \frac{\partial T}{\partial t} + \mathbf{v} \cdot \nabla T) + ( \frac{\partial \ln \rho}{\partial \ln T} )_{p,\omega} ( \frac{\partial p}{\partial t} + \mathbf{v} \cdot \nabla p) \\
&= \nabla \cdot (k\nabla T) - \nabla \cdot \mathbf{q}^{(x)} - \sum_{i}\mathbf{J}_{i}^{i}\cdot \nabla H_{i} - \tau∶\nabla\mathbf{v} - \sum_{i}H_{i}R_{i}.
\end{aligned} \tag{13.16}
$$

The thermal effect due to diffusion and migration now appears in a modified form.

For water at $20^\circ\text{C}$, $\partial ln \rho/\partial T = - 0.207 \times 10^{-3} K^{-1}$. Sincê $C_{p} = 4.1819\,\text{J}$/g $\cdot K$, a change in pressure of $1\,\text{bar}$ in the last term on the left in equation 13.16 corresponds to a temperature change of only $0.00145\,\text{K}$ in the first term. Consequently, the pressure term in equation 13.16 is usually negligible for condensed phases. More generally, the pressure changes in a system would be calculated by solving the fluid mechanics (Chapter 15).

For a binary electrolyte, the heat flux can be expressed as

$$
-k\nabla T + \mathbf{q}^{(x)} = -k'\nabla T + \mathcal{D}T\sigma\mathbf{d}_{e} + \frac{z_{+}c_{+}F}{\kappa} A_{+}^{-}\mathbf{i}. \tag{13.17}
$$

Here the current density has been introduced from equation 13.9 to avoid using the potential in the solution. This also means that a somewhat different thermal conductivity is measured if no current is ever allowed to pass through the solution:

$$
k' = k - \frac{(z_{+}\nu_{+}Fc)^{2}}{\kappa T} (A_{-}^{+})^{2}. \tag{13.18}
$$

If we go a step farther and require that all species fluxes be zero, then we have

$$
\mathbf{q} = -k^{''}\nabla T, \tag{13.19}
$$

where

$$
k^{''} = k' - \frac{\mathcal{D}Rc_{0}c}{c_{T}} T^{2}\sigma^{2}. \tag{13.20}
$$

Thus, a measurement of the heat flux yields the thermal conductivity $k^{''}$ rather than $k'$ if no special attention is given to the fact that the composition varies within the system and the system is allowed to reach steady state with respect to thermal diffusion. A separate measurement of the Soret coefficient is necessary to yield $k'$. Evidently caution needs to be used in reporting or using thermal conductivities in the literature. However, the differences among $k, k'$, and $k^{''}$ are generally small (see Problem 13.11). A multicomponent version of $k^{''}$ is given later in equation 13.26. In summary, $k$ applies when $d_{i} = 0$, $k'$ applies when $i = 0$, and $k^{''}$ is evidently the thermal conductivity that would naturally be measured if mass-transfer rates were zero in an experiment, a situation that can be realized more easily than trying to maintain all $d_{i}$ equal to zero. (The second law of thermodynamics shows that $k^{''}$ is never negative; cf. equation 13.7.)

An important difference between electrical and nonelectrical systems is the conversion of electrical energy to thermal energy, called Joule heating, due to the passage of electric current. This arises from the first term in the heat-flux equation 13.14. For example, the current density $i$ can be related to the flux densities, $i = F\sum_{i}z_{i}J_{i}$, and in a solution of uniform temperature, pressure, and composition, the partial molar enthalpy is related to the electrochemical potential and hence to the electric potential

$$
\nabla H_{i} = \nabla\mu_{i} = z_{i}F\nabla\Phi, \tag{13.21}
$$

as used in this sense already in Section 2.2. Consequently,

$$
-\nabla \cdot \sum_{i}H_{i}\mathbf{J}_{i} = -\sum_{i}\mathbf{J}_{i} \cdot \nabla H_{i} = -\mathbf{i} \cdot \nabla\Phi = \frac{\mathbf{i} \cdot \mathbf{i}}{\kappa} . \tag{13.22}
$$

Thus, we conclude that the first term in equation 13.14 is by no means negligible and that the third term on the right in equation 13.16 can be associated in part with Joule heating.

For a constant value of $k'$ or for constant values of $\rho$ and̂ $C_{p}$, it is appropriate to define a thermal diffusivity as $k'/\rhôC_{p}$. The thermal energy balance 13.16 then resembles the equation of convective diffusion 11.21 but with source terms for generation of heat by Joule heating, viscous dissipation, and chemical reaction. For water at $20^\circ\text{C}$, the value of the thermal diffusivity is $1.43 \times 10^{-3} cm^{2}/s$, about 100 times larger than diffusion coefficients encountered in aqueous solutions.

## 13.3 HEAT GENERATION AT AN INTERFACE

Let us make an energy balance on an interface where a single electrode reaction

$$
\sum_{i}s_{i}M_{i}^{z_{i}} \rightarrow 0 \tag{13.23}
$$

is occurring at a steady state (thereby excluding the storage of energy in a charged electric double layer, see Chapter $7).^{*}$ The total energy flux density must then be continuous:

$$
\Delta[( \frac{1}{2} \rho v^{2} + \rhôU + p)v_{y} + q_{y}] = 0, \tag{13.24}
$$

where $y$ is the distance from the electrode into the solution and $v_{y}$ is measured relative to the interface.

One can use equation 13.1 to replace driving forces $d_{i}$ with flux densities $N_{i}$ in the thermal-flux-density equations 13.14 and 13.15. After substantial algebraic manipulation,[4] this can be rearranged into the convenient or canonical form

$$
\mathbf{q} = \sum_{i}H_{i}\mathbf{J}_{i} - k^{''}\nabla T - RT \sum_{i}\mathbf{N} \sum_{ij} \frac{c_{j}A_{j}^{i}}{c_{T}\mathcal{D}_{ij}} , \tag{13.25}
$$

where $c c$

$$
k^{''} = k - \frac{R}{2} \sum_{i}\sum_{j} \frac{i j}{c_{T}\mathcal{D}_{ij}} (A_{j}^{i})^{2}. \tag{13.26}
$$

With neglect of the kinetic energy and the use of the relationship $H_{i} = \mu_{i} + TS_{i}$, the energy balance 13.24 becomes

$$
-k^{''} \frac{\partial T}{\partial y} + k_{I}^{''} \frac{\partial T_{I}}{\partial y} = i_{y}\eta_{s} + i_{y}\Pi, \tag{13.27}
$$

where $I$ denotes the electrode phase,

$$
\eta_{s} = \frac{1}{nF} \sum_{i}s_{i}\mu_{i} \tag{13.28}
$$

is the surface overpotential (8.2 or 23.42) for the electrochemical reaction, and

$$
\Pi = \frac{T}{nF} \sum_{i}s_{i}S_{i} - \frac{RT}{nF} (\sum_{i}s \sum_{ij} \frac{c_{j}A_{j}^{i}}{c_{T}\mathcal{D}_{ij}} )_{soln} - \frac{RT}{nF} (\sum_{i}s \sum_{ij} \frac{c_{j}A_{j}^{i}}{c_{T}\mathcal{D}_{ij}} )_{I} \tag{13.29}
$$

is the Peltier coefficient. In this way, $i_{y}\eta_{S}$ represents irreversible heat generation at the interface, and $i_{y}\Pi$ is reversible heat generation. $\Pi$ has two distinctly different kinds of terms. The sum of partial molar entropies, even though it includes electrically charged species on either side of the interface, represents the major contribution to the reversible heat generation at an interface and predominately quantifies how much heat is generated at each electrode in a cell. The terms in thermal diffusion coefficients represent a correction that would be zero if the Dufour energy were negligible. This is written as two separate terms to remind us that the sums over $j$ include only species in the phase that $s_{i}$ represents.

The term Seebeck coefficient, or possibly galvanic Seebeck coefficient, is sometimes used for $-\Pi/T$.

For a whole electrochemical cell, the reversible heat effects at the two electrodes subtract to yield a quantity that is frequently measured. Then $Q_{rev} = I(\Pi_{neg} - \Pi_{pos})$, where $Q_{rev}$ is the heat generated in the cell and $I$ is the current at the negative (or left) electrode, taken to be positive for an anodic current at that electrode. For example, for cell 2.106, involving a silver-silver chloride electrode and a hydrogen electrode, the reversible heat generated is

$$
Q_{rev} = \frac{IT}{F} (S_{HCl}^{\beta} + S_{Ag}^{\lambda} - \frac{1}{2} S_{H_{2}}^{\alpha} - S_{AgCl}^{\varepsilon}), \tag{13.30}
$$

the quantity in parentheses being the entropy change for the overall cell reaction:

$$
\frac{1}{2} H_{2} + AgCl \rightleftharpoons Ag + HCl. \tag{13.31}
$$

Here we have ignored the difference between phases $\beta$ and $\delta$. The entropy change for the overall cell reaction can be obtained from the temperature coefficient of the reversible cell potential (see equation 2.107):

$$
S_{HCl}^{\beta} + S_{Ag}^{\lambda} - \frac{1}{2} S_{H_{2}}^{\alpha} - S_{AgCl}^{\varepsilon} = F( \frac{\partial U}{\partial T} )_{p}, \tag{13.32}
$$

so that equation 13.30 becomes

$$
Q_{rev} = IT( \frac{\partial U}{\partial T} )_{p}, \tag{13.33}
$$

$U$ being the potential at the positive (or right) electrode, relative to the negative (or left) electrode. It should be noted that the reversible heat for an electrochemical cell is not related to the enthalpy change for the reaction but to the entropy change. The enthalpy change is appropriate for pressure-volume systems but not to electrical systems. (Similarly, the Peltier heat can be related to the change of potential when the temperature of one electrode is changed. This allows us to attribute the heat generation locally, to one electrode or the other. See the next section.)

Some texts use a quantity called the heat of transfer, $Q_{i}^{*}$, instead of thermal diffusion coefficients, $A_{j}^{i}$. For a binary electrolyte, one can state the relationship, based on Denbigh,[3] pp. 78 ff, as

$$
Q_{+}^{*} = - \frac{z_{+}z_{-}\nu_{+}\nu_{-}F^{2}c}{\nu_{+}\kappa} A_{+}^{-} - \frac{\nu RT^{2}c_{0}t_{-}^{0}}{\nu_{+}c_{T}} \sigma. \tag{13.34}
$$

A symmetric form applies for $Q_{-}^{*}$. Diffusion of the electrolyte in the absence of current flow might be expected to involve the quantity

$$
Q_{e}^{*} = \nu_{+}Q_{+}^{*} + \nu_{-}Q_{-}^{*} = - \frac{\nu RT^{2}c_{0}}{c_{T}} \sigma, \tag{13.35}
$$

without the appearance of the term $A_{+}^{-}$.

A suitable multicomponent form for $Q_{i}^{*}$ is

$$
Q_{i}^{*} = -RT \sum_{j} \frac{c_{j}A_{j}^{i}}{c_{T}\mathcal{D}_{ij}} , \tag{13.36}
$$

a form suggested by equation 13.25.

## 13.4 THERMOGALVANIC CELLS

Calculation of the heat generation at an interface requires knowledge of $\Pi$. In this section, we describe how to use experimental data to calculate $\Pi_{i}$ for each electrode in a cell. This permits us to specify at which electrode the reversible heat is being generated.

Figure 13.1 shows a simple thermogalvanic cell where an aqueous solution of copper sulfate is confined between two horizontal copper electrodes, the upper of which is maintained at a higher temperature than the lower. What will be the potential difference measured between the two copper wires, which are brought to the same temperature at the potentiometer? In this experiment we consider the steady state (after Soret diffusion has occurred) in the absence of current so that all the species fluxes are zero. In addition, we neglect the pressure variation induced by the gravitational field.

![Figure 13.1: Thermogalvanic cell.](images/Figure_13_1.png)

In this situation, equation 13.3 or 13.5 reduces to

$$
\nabla\mu_{e} + S_{e}\nabla T = \frac{\nu c_{0}RT\sigma}{c_{T}} \nabla T \tag{13.37}
$$

or

$$
\nabla \ln m = \frac{\nabla\omega_{e}}{\omega_{e}\omega_{0}} = \frac{\mathcal{D}\sigma}{D} \nabla T = \frac{c_{0}\sigma\nabla T}{c_{T}(1 + \frac{\partial \ln \gamma_{\pm}}{\partial \ln m} )} , \tag{13.38}
$$

where the coefficient of $\nabla T$ in the last expression is called the practical Soret coefficient. These equations thus describe how the variation in the solution composition is related to the Soret coefficient $\sigma$ or how the Soret coefficient can be determined by measuring this variation in composition. Equation 13.1 becomes

$$
\nabla\mu_{+} = -S_{+}\nabla T + R( \frac{c_{0}A_{0}^{+}}{c_{T}\mathcal{D}_{0+}} + \frac{c_{-}A_{-}^{+}}{c_{T}\mathcal{D}_{+-}} )\nabla T \tag{13.39}
$$

or

$$
\frac{\nabla\mu_{+}}{z_{+}F} = ( \frac{Rc_{0}T\sigma\mathcal{D}}{z_{+}Fc_{T}\mathcal{D}_{0+}} + \xi_{+})\nabla T, \tag{13.40}
$$

where

$$
\xi_{+} = \frac{z_{+}c_{+}F}{\kappa T} A_{-}^{+} - \frac{S_{+}}{z_{+}F} \tag{13.41}
$$

and might be called a thermoelectric coefficient (see Problem 13.2). Equation 13.40 is used to assess the variation of the electrical state within the solution. We generalize the analysis to include different reactions at the electrodes but still restrict it to a binary electrolyte. Thus, it can apply not only to the $CuSO_{4}$ thermocell but also to a hydrogen/oxygen fuel cell or to the hydrogen/silver-silver chloride cell 2.106.

Just as in Chapter 2, we can write

$$
FU = F(\Phi_{2} - \Phi_{1}) = \mu_{e^{-}}^{(1)}(T_{1}) - \mu_{e^{-}}^{(2)}(T_{1}). \tag{13.42}
$$

Since the lower lead in Figure 13.1 is isothermal, there is no variation of $\mu_{e^{-}}^{(1)}$, but for the upper lead (see Problem 13.2)

$$
\mu_{e^{-}}(T_{2}) - \mu_{e^{-}}(T_{1}) = F\int_{T_{1}}^{T_{2}} \xi_{lead} dT, \tag{13.43}
$$

where

$$
\xi_{lead} = \frac{1}{F} [-S_{e^{-}} + \frac{Rc_{+}A_{+}^{-}}{c_{T}\mathcal{D}_{+-}} ]_{lead}. \tag{13.44}
$$

Substituting successively into the equation for $FU$, we have $FU = \mu_{e^{-}}^{(1)}(T_{1}) - \mu_{e^{-}}^{(2)}(T_{2}) + F \int \xi_{lead}^{(2)} dT$

$$
= \sum_{i\neq e-} ( \frac{s_{i,1}}{n_{1}} - \frac{s_{i,2}}{n_{2}} )\mu_{i}(T_{1}) +^{1} \sum_{i\neq e-} \frac{s_{i,2}}{n_{2}} [\mu_{i}(T_{1}) - \mu_{i}(T_{2})] + F\int_{T_{1}}^{T_{2}} \xi_{lead}^{(2)} dT. \tag{13.45}
$$

The first term we recognize as $FU_{2,1}(T_{1})$, the open-circuit potential of an isothermal cell at $T_{1}$.

Next we have to evaluate the differences between $\mu_{i}$ at the two temperatures, which generally requires integration of a form like equation 13.39 or 13.40 across the solution from one temperature to the other. However, extraneous phases such as Ag, $H_{2}$, and AgCl in cell 2.106 are not solution components and require only integration of the molar entropy. Hence we have

$$
\begin{aligned}
FU &=FU_{2,1}(T_{1}) + \sum_{i\neq e-}_{n_{2}} \int_{_{T1}dT}^{T_{2}} dT + F\int_{T_{1}}^{T_{2}} \xi_{lead} dT \\
&=FU_{2,1}(T_{1}) - \sum_{i\neq e-} \frac{s_{i,2}}{n_{2}} \int_{T_{1}}^{T_{2}} S_{i} dT - \int_{T_{1}}^{T_{2}} [ \frac{s_{+,2}}{n_{2}} Q_{+}^{*} + \frac{s_{-,2}}{n_{2}} Q_{-}^{*} + \frac{s_{0,2}}{n_{2}} Q_{0}^{*}] \\
&\quad + F\int_{T_{1}}^{T_{2}} \xi_{lead}^{(2)} dT.
\end{aligned} \tag{13.46}
$$

Forms of $Q_{+}^{*}, Q_{-}^{*}$, and $Q_{0}^{*}$ can be found in equation 13.34 and in Problem 13.12. We now have, after a little algebra,

$$
\begin{aligned}
FU &=FU_{2,1}(T_{1}) - \sum_{i\neq e-} \frac{s_{i,2}}{n_{2}} \int_{T_{1}}^{T_{2}} S_{i} dT + \int_{T_{1}}^{T_{2}} \frac{z_{+}\nu_{+}F^{2}cA_{+}^{-}}{\kappa T} dT \\
&\quad +\int_{T_{1}}^{T_{2}} \frac{\nu RT^{2}}{c_{T}} \sigma( \frac{c_{0}t_{-}^{0}}{\nu_{+}} \frac{s_{+,2}}{n_{2}} + \frac{c_{0}t_{+}^{0}}{\nu_{-}} \frac{s_{-,2}}{n_{2}} - \frac{cs_{0,2}}{n_{2}} ) \frac{dT}{T} + F\int_{T_{1}}^{T_{2}} \xi_{lead}^{(2)} dT
\end{aligned} \tag{13.47}
$$

Comparison with equation 13.29 shows that the open-circuit potential is

$$
U = U_{2,1}(T_{1}) - \int_{T_{1}}^{T_{2}} \frac{\Pi_{2}}{T} dT. \tag{13.48}
$$

By modifying the derivation appropriately, this can also be written as

$$
U = U_{2,1}(T_{2}) - \int_{T_{1}}^{T_{2}} \frac{\Pi_{1}}{T} dT. \tag{13.49}
$$

Hence,

$$
( \frac{\partial U}{\partial T_{1}} )_{T_{2}} = \frac{\Pi_{1}}{T_{1}} \tag{13.50}
$$

and

$$
( \frac{\partial U}{\partial T_{2}} )_{T_{1}} = - \frac{\Pi_{2}}{T_{2}} . \tag{13.51}
$$

A side problem is that $\Pi_{1} - \Pi_{2} \neq - T\Delta S/nF$, but instead there is an extra term involving $\sigma$ for a lead-acid cell (see Ref. [4]) and possibly for cell 2.106, but not for the $CuSO_{4}$ system or for the hydrogen/oxygen fuel cell.

## 13.5 CONCLUDING STATEMENTS

The differential energy balance 13.16 is the basis for calculating the temperature profile across an electrochemical cell. Heat conduction can carry thermal energy in or out or through the cell, and Joule heating represents an irreversible source of thermal energy. The energy flux equations are given in Section 13.2. Reversible and irreversible heat sources at an electrode boundary are in equation 13.27. Standard heat-transfer boundary conditions of conduction, convection, and/or radiation apply at the periphery of the cell. In many cases, the electrochemical cell is thermally thin, so that temperature gradients within the cell are not important, but one needs to calculate the temperature rise within the cell, as heat is generated and carried out of the cell. In that case, the simplified energy balance in equation 22.19 can be used, where $I$ is positive on discharge (or when anodic at the negative electrode). Measuring $\partial U/\partial T$ separately for each electrode, with respect to a second electrode at a fixed temperature, yields the Peltier heat (see equation 13.50), which forms the basis for splitting the reversible heat between the two electrodes. The simplified energy balance (22.19) does not include heats of mixing; these heat effects observed on relaxation after the current is interrupted are discussed in more detail in studies on a general energy balance (Bernardi et al.[7] and Thomas and Newman[8]). $U - T \partial U/\partial T$ is the thermoneutral potential or enthalpy potential; when $V$ is less than $U - T \partial U/\partial T$ and $I$ is positive, heat is exothermic, and the temperature will increase.

## PROBLEMS

13.1 (a) Show that, for gravitational equilibrium in a region of uniform temperature, the variation of the chemical potential of a species is given by $M_{i}$ $\nabla\mu = \nabla p$.

$^{i} \rho$ Do this by consideration of a reversible process of removing a mole of the species at one point in the field, moving it against the force of gravity, and reintroducing it at another point. If possible, avoid assuming that the gravitational field is uniform.

Consideration of the process gives some justification for the expression for the driving force for diffusion, $c_{i}[\nabla\mu_{i} + S_{i}\nabla T - (M_{i}/\rho)\nabla p]$, since this driving force should reduce to zero in such an equilibrium situation.

(b) Consider whether this relation correctly describes the equilibrium distributions of concentration in a centrifuge.

(c) The molar mass of NaCl is $58.44\,\text{g/mol}$, and that of $H_{2}O$ is 18.015. If sea water is $0.5\,\text{M}$ in NaCl and $55\,\text{M}$ in $H_{2}O$ at the surface, would the equilibrium concentrations of both $H_{2}O$ and NaCl be higher at a depth of $2000\,\text{m}$?

13.2 (a) A thermocouple consists of metal $I$ and metal II, one junction being at temperature $T$ and the other junction being at temperature $T_{R}$, at which temperature the measurement of potential is made. With no current being passed, show that the potential difference measured (see Figure 13.2) is $\Phi_{\Pi} - \Phi_{I} = \int (\xi_{\Pi} - \xi_{I}) dT$, where, for each metal, $D_{-}^{T} D_{+}^{T} z_{-}c_{-}F S_{-}$ $\xi =$ ( $-$ ) $+$ , $\rho_{-} \rho_{+} \kappa T z_{-}F$ the metals being regarded as composed of electrons and metal ions. The electrons are equilibrated between the two metals at the temperature $T$. This problem gives some insight into what quantity $\xi$ can be determined from the properties of the thermocouple.

![Figure 13.2: Thermocouple.](images/Figure_13_2.png)

(b) For given sizes of the wires, what current would be passed through the thermocouple when the ends are shorted together?

(c) It is desired to study the potential of a concentration cell in liquid ammonia at $223\,\text{K}$:

Cu W Pb NaSCN, transition NaSCN, Pb W Cu.

$_{283}_{223} NH_{3}, Pb^{2+}$ region $NH_{3}, Pb^{2+}_{223}_{293}$ The tungsten rods coming from the cell make contact with copper wires, but through inadvertence these contacts are made at slightly different temperatures, 283 and $293\,\text{K}$.

Show that the error introduced into the measurement of the cell potential at $223\,\text{K}$ is $\Delta\Phi = \int (\xi_{w} - \xi_{Cu})dT$.

13.3 Treat again the open-circuit potential of the thermogalvanic cell where it is assumed that a temperature distribution is established rapidly so that the composition of the solution remains equal to the initial (uniform) composition. Note that this might be a natural assumption for the thermocouple system in Problem 13.1, where one of the leads is an alloy.

13.4 Another thermogalvanic cell with different electrode reactions might be $|_{T_{1}} Pb|_{T_{1}} PbSO_{4}|_{T_{1}} H_{2}SO_{4}, H_{2}O|_{T_{2}} PbSO_{4}|_{T_{2}} PbO_{2}|_{T_{2}} Pb|_{T_{1}}$ .

The end leads are held at the same temperature, $T_{1}$, to permit an unambiguous definition of the potential. The two half-cells are at different temperatures, as shown. Temperature gradients exist across the $H_{2}SO_{4}$ solution and one of the Pb leads. Obtain an expression for the thermal-galvanic potential, and compare this with expressions you obtain for the Peltier coefficient and the thermogalvanic coefficient.

13.5 How would the potential of the cell in Problem 13.4 change if the Pb lead were replaced by a Cu lead, with another Cu lead also being added to the Pb lead on the other side of the cell?

13.6 Repeat the task of Problem 13.4, but with the hydrogen/silver-silver chloride cell 2.97. Write out $\Pi$ for each electrode of cell 2.97 and show that the thermal diffusion terms cancel to yield $Q_{rev}$ according to equation 13.30.

13.7 Take $\sigma$ and $A_{-}^{+}$ to be two properties of a binary electrolytic solution. Show that any other combination of $D_{i}^{T}$ , such as $A_{+}^{0}$, can be expressed as a linear combination of these two.

13.8 Obtain a concentration profile of a binary solution at steady state with respect to the Soret effect. Use equation 13.38 with the approximation $\mathcal{D} = D$.

13.9 For the copper sulfate solution of Section 13.4, show that equation 13.40 is replaced by $\nabla\mu_{+}/z_{+}F = \xi_{+} \nabla T$, if the solution composition (m) is uniform. Also obtain a revised form for equation 13.47 for this situation.

13.10 Estimate the magnitude of the correction term in equation 13.20. Compare this with the magnitude of the thermal conductivity of water at $20^\circ\text{C}$ ($0.60\,\text{W}$/m $\cdot K$).

13.11 Show that $\sum_{i}c_{i}Q_{i}^{*} = 0$.

13.12 For a binary electrolyte, show that $Q_{0}^{*} = vcRT^{2}\sigma/c_{T}$ .

## NOTATION

- $A_{j}^{i}$ modified thermal diffusion coefficient, $cm^{2}/s$

- $c$ molar concentration of a single electrolyte, $mol/cm^{3}$

- $c_{i}$ concentration of species $i, mol/cm^{3}$

- $c_{T}$ total solution concentration, $mol/cm^{3}$

- $C_{p}$ heat capacity at constant pressure, J/g $\cdot K$

- $D$ measured diffusion coefficient of electrolyte, $cm^{2}/s$

- $D_{i}^{T}$ thermal diffusion coefficient of species $i, g/cm\cdot s$

- $\mathcal{D}$ diffusion coefficient of electrolyte, based on a thermodynamic driving force, $cm^{2}/s$

- $\mathcal{D}_{ij}$ diffusion coefficient for interaction of species $i$ and $j, cm^{2}/s$

- $e^{-}$ symbol for the electron

- $F$ Faraday’s constant, 96,$487\,\text{C}$/mol

- $H_{i}$ partial molar enthalpy of species $i$, $\text{J/mol}$

- $i$ current density, $A/cm^{2}$

- $I$ cell current, $\text{A}$

- $J_{i}$ molar flux density of species $i$ relative to the mass-average velocity, $mol/cm^{2} \cdot s$

- $k$ thermal conductivity, J/cm $\cdot s \cdot K$

- $k'$ thermal conductivity, J/cm $\cdot s \cdot K$

- $k^{''}$ thermal conductivity, J/cm $\cdot s \cdot K$

- $m$ molality of a single electrolyte, $\text{mol/kg}$

- $M_{i}$ symbol for the chemical formula of species $i$

- $M_{i}$ molar mass of species $i$, $\text{g/mol}$

- $n$ number of electrons involved in electrode reaction

- $n$ number of species present in the solution

- $N_{i}$ flux density of species $i, mol/cm^{2} \cdot s$

- $p$ pressure, $N/cm^{2}$

- $q$ heat-flux density, $J/cm^{2} \cdot s$

- $q^{(x)}$ Dufour energy flux density, $J/cm^{2} \cdot s$

- $q'$ conduction and Dufour energy flux density, $J/cm^{2} \cdot s$

- $Q_{rev}$ reversible heat-transfer rate, $\text{J/s}$

- $Q_{i}^{*}$ heat of transfer of species $i$, $\text{J/mol}$

- $R$ universal gas constant, $8.3143\,\text{J/mol}$ $\cdot K$

- $R_{i}$ rate of homogeneous production of species $i, mol/cm^{3} \cdot s$

- $s_{i}$ stoichiometric coefficient of species $i$ in electrode reaction

- $S_{i}$ partial molar entropy of species $i$, J/mol $\cdot K$

- $t$ time, $s$

- $t_{i}$ transference number of species $i$ with respect to the mass-average velocity

- $t_{i}^{0}$ transference number of species $i$ with respect to the velocity of species 0

- $T$ absolute temperature, $K$

- $U$ reversible cell potential, $V$

- $U$ internal energy per unit mass, $\text{J/g}$

- $v$ mass-average velocity, $\text{cm/s}$

- $v_{i}$ velocity of species $i$, $\text{cm/s}$

- $V_{i}$ partial molar volume of species $i, cm^{3}/mol$

- $y$ distance from electrode, $\text{cm}$

- $z_{i}$ charge number of species $i$

- $\gamma_{+-}$ mean molal activity coefficient of an electrolyte

- $\eta_{s}$ surface overpotential, $V$

- $\kappa$ conductivity, $\text{S/cm}$

- $\mu_{e}$ chemical potential of an electrolyte, $\text{J/mol}$

- $\mu_{i}$ electrochemical potential of species $i$, $\text{J/mol}$

- $v$ number of moles of ions into which a mole of electrolyte dissociates

- $v_{+},v_{-}$ numbers of cations and anions into which a molecule of electrolyte dissociates

- $\xi$ thermoelectric coefficient, $V/K$

- $\Pi$ Peltier coefficient, $V$

- $\rho$ density, $g/cm^{3}$

- $\rho_{i}$ mass of species $i$ per unit volume, $g/cm^{3}$

- $\sigma$ Soret coefficient, $K^{-1}$

- $\tau$ stress, $N/cm^{2}$

- $\Phi$ electric potential, $V$

- $\omega_{i}$ mass fraction of species $i$

- Subscripts

- $e$ electrolyte

- 0 solvent

## REFERENCES

1. Joseph O. Hirschfelder, Charles $F$. Curtiss, and $R$. Byron Bird, Molecular Theory of Gases and Liquids (New York: Wiley, 1954), $p$. 718.

2. J. $N$. Agar, “Thermogalvanic Cells,” in Paul Delahay, ed., Advances in Electrochemistry and Electrochemical Engineering (New York: Interscience, 1963), pp. 31-121.

3. $K. G$. Denbigh, The Thermodynamics of the Steady State (London: Methuen, 1951).

4. John Newman, “Thermoelectric Effects in Electrochemical Systems,” Industrial and Engineering Chemistry Research, 34 (1995), 3208-3216.

5. $H$. J. $V$ Tyrrell. “Thermal-Diffusion Phenomena in Electrolytes and the Constants Involved,” in Electrochemical Constants, National Bureau of Standards ($U. S.$) Circular 524 (1953), pp. 119-129.

6. $R$. Byron Bird, Warren $E$. Stewart, and Edwin $N$. Lightfoot, Transport Phenomena (New York: Wiley, 2002), 2nd edition (equation $F$, Table 19.2-4).

7. $D$. Bernardi, $E$. Pawlikowski, and J. Newman, “A General Energy Balance for Battery Systems,” Journal of the Electrochemical Society, 132 (1985), 5-12.

8. Karen $E$. Thomas and John Newman, ‘Thermal Modeling of Porous Insertion Electrodes,” Journal of the Electrochemical Society, 150 (2003), A176-A192.
