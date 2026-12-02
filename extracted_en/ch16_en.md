# Chapter 16: Fundamental Equations

FUNDAMENTAL EQUATIONS

## 16.1 TRANSPORT IN DILUTE SOLUTIONS

The laws of transport in dilute solutions have been known for many years and have been developed in Chapter 11. The four principal equations in dilute-solution theory are presented in Section 11.1. The flux of a solute species is due to migration in an electric field, diffusion in a concentration gradient, and convection with the fluid velocity.

$$
\mathbf{N}_{i} = -z_{i}u_{i}Fc_{i}\nabla\Phi - D_{i}\nabla c_{i} + \mathbf{v}c_{i}. \tag{16.1}
$$

A material balance for a small-volume element leads to the differential conservation law:

$$
\frac{\partial c_{i}}{\partial t} = -\nabla\cdot\mathbf{N}_{i} + R_{i}. \tag{16.2}
$$

Since reactions are frequently restricted to the surfaces of electrodes, the bulk reaction term $R_{i}$ is often zero in electrochemical systems. To a very good approximation, the solution is electrically neutral,

$$
\sum_{i}z_{i}c_{i} = 0, \tag{16.3}
$$

except in the diffuse part of the double layer very close to an interface. The current density in an electrolytic solution is due to the motion of charged species:

$$
\mathbf{i} = F\sum_{i}z_{i}\mathbf{N}_{i}. \tag{16.4}
$$

These laws provide the basis for the analysis of electrochemical systems. The flux relation, equation 16.1, defines transport coefficients-the mobility $u_{i}$ and the diffusion coefficient $D_{i}$ of an ion in a dilute solution. The dilute-solution theory has been applied fruitfully to many electrochemical systems. We furthermore assume that the physical properties are constant. The dominant factors are then revealed in the simplest manner, and the results have the widest range of applicability.

Many electrochemical systems involve flow of the electrolytic solution. For a fluid of constant density $\rho$ and viscosity $\mu$, the fluid velocity is to be determined from the Navier-Stokes equation (see Chapter 15):

$$
\rho( \frac{\partial\mathbf{v}}{\partial t} + \mathbf{v}\cdot\nabla\mathbf{v}) = -\nabla p + \mu\nabla^{2}\mathbf{v} + \rho\mathbf{g} \tag{16.5}
$$

and the continuity equation

$$
\nabla\cdot\mathbf{v}=0. \tag{16.6}
$$

## 16.2 ELECTRODE KINETICS

The differential equations describing the electrolytic solution require boundary conditions for the behavior of an electrochemical system to be predicted. The most complex of these concerns the kinetics of electrode reactions, treated in Chapter 8. A single electrode reaction can be written in symbolic form as

$$
\sum_{i}s_{i}M_{i}^{z_{i}} \rightarrow ne^{-}. \tag{16.7}
$$

Then the normal component of the flux of a species is related to the normal component of the current density, that which contributes to the external current to the electrode.

$$
N_{in} = - \frac{s_{i}}{nF} i_{n}. \tag{16.8}
$$

This equation is restricted not only to a single electrode reaction but also to the absence of an appreciable charging of the double layer, a process that does not follow Faraday’s law.

Next, one needs an equation describing the kinetics of the electrode reaction, that is, an equation that relates the normal component of the current density to the surface overpotential at that point and the composition of the solution just outside the diffuse part of the double layer. The motivation of the electrochemical engineer in this regard is basically different from that of an electrochemist. The object is to predict the behavior of a complex electrochemical system rather than to elucidate the mechanism of an electrode reaction. To accomplish this objective, one needs an equation that describes accurately how the interface behaves during the passage of current, and, for this purpose, the interface includes the diffuse part of the double layer.

The surface overpotential $\eta_{s}$ can be defined as the potential of the working electrode relative to a reference electrode of the same kind located just outside the double layer. Then one seeks a kinetic expression of the form

$$
i_{n} = f(\eta_{s},c_{i}), \tag{16.9}
$$

where charging of the double layer is again ignored. The concentrations $c_{i}$ here refer to the point just outside the double layer. Such an expression thus describes the interface since $i_{n}, \eta_{s}$, and $c_{i}$, are all local quantities. In particular, the concentration variation between the interface and the bulk solution and the ohmic potential drop in the solution have only an incidental bearing on events at the interface. At the same time, no attempt is made to give a separate account of the diffuse part of the double layer.

The function $f$ in equation 16.9 is, in general, complicated. However, there is ample evidence that there is a large class of electrode reactions for which the current density depends exponentially on the surface overpotential in the following form:

$$
i_{n} = i_{0}[\exp ( \frac{\alpha_{a}F}{RT} \eta_{s}) - \exp (- \frac{\alpha_{c}F}{RT} \eta_{s})], \tag{16.10}
$$

where $i_{0}$ is the exchange current density and depends on the concentrations $c_{i}$. This latter dependence can frequently be expressed as a product of powers of the concentrations (see Section 8.3). In this equation, $i_{n}$ and $\eta_{s}$ are positive for anodic processes, negative for cathodic processes. Both $\alpha_{a}$ and $\alpha_{c}$ are kinetic parameters and must be determined to agree with experimental data. A rereading of Section 1.3 may be useful at this point.

## NOTATION

- $c_{i}$ concentration of species $i, mol/cm^{3}$

- $D_{i}$ diffusion coefficient of species $i, cm^{2}/s$

- $e^{-}$ symbol for the electron

- $f$ function in expression of electrode kinetics

- $F$ Faraday’s constant, 96,$487\,\text{C}$/mol

- $g$ acceleration of gravity, $cm/s^{2}$

- $i$ current density, $A/cm^{2}$

- $i_{0}$ exchange current density, $A/cm^{2}$

- $M_{i}$ symbol for the chemical formula of species $i$

- $n$ number of electrons transferred in electrode reaction

- $N_{i}$ flux density of species $i, mol/cm^{2}\cdot s$

- $p$ pressure, $N/cm^{2}$

- $R$ universal gas constant, $8.3143\,\text{J/mol}$\cdot $K$

- $R_{i}$ rate of homogeneous production of species, $mol/cm^{3}\cdot s$

- $s_{i}$ stoichiometric coefficient of species $i$ in electrode reaction

- $t$ time, $s$

- $T$ absolute temperature, $K$

- $u_{i}$ mobility of species $i, cm^{2}\cdot mol/J\cdot s$

- $v$ fluid velocity, $\text{cm/s}$

- $z_{i}$ charge number of species $i$

- $\alpha_{a}, \alpha_{c}$ transfer coefficients

- $\eta_{s}$ surface overpotential, $V$

- $\mu$ viscosity, $mPa\cdot s$

- $\rho$ density, $g/cm^{3}$

- $\Phi$ electric potential, $V$
