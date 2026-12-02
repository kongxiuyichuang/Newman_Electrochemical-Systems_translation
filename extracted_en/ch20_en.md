# Chapter 20: Concentration Overpotential

CONCENTRATION OVERPOTENTIAL

## 20.1 DEFINITION

The concentration overpotential was defined in Section 1.5 as the potential difference between a reference electrode adjacent to the surface, just outside the diffuse double layer, and another reference electrode in the bulk of the solution, minus the potential difference that would exist between these reference electrodes if the current distribution were unchanged but there were no concentration variations between the electrode surface and the bulk solution. These reference electrodes were to involve the same electrode reaction as that under consideration at the working electrode.

This idealized definition is based on the concept of a diffusion layer near the electrode, where the concentration variations occur, and a bulk solution, where the composition is uniform. The ohmic potential is subtracted from the measurement, so that the resulting concentration overpotential is independent of the precise placement of the reference electrode in the bulk solution. The ohmic potential that is subtracted is not the actual ohmic potential drop but is that which would prevail in a solution of uniform composition (with the same current distribution). This has the advantage that this ohmic potential drop can be calculated by solving Laplace’s equation, as in Chapter 18, without explicit consideration of the concentration variations near the electrode, which would destroy the validity of Laplace’s equation in this region. We shall see how this works in the next chapter, where we want to treat the current distribution below, but at an appreciable fraction of, the limiting current.

In Section 1.5, we also considered another possible decomposition of the potential variation in the solution, in which the ohmic portion is that which would disappear immediately if the current density were to become zero everywhere. This decomposition has the practical disadvantage that in most geometries interruption of the external current to an electrode does not automatically ensure that the local current density is everywhere equal to zero,[1] even in the absence of concentration variations near electrodes. It has the theoretical disadvantage that the calculation of the ohmic potential drop would then include directly some of the effect of the variation of composition.

According to the development in Chapter 2, the potential $V_{r}$ of a movable reference electrode (relative to a fixed reference electrode) varies with position as

$$
\nabla V_{r} = -\sum_{i} \frac{s_{i}}{nF} \nabla\mu_{i}, \tag{20.1}
$$

where the electrode reaction for the reference electrode is given by equation 2.6. By selecting an ionic species $n$, we can write this as

$$
\nabla V_{r} = \frac{1}{z_{n}F} \nabla\mu_{n} - \sum_{i} \frac{s_{i}}{nF} (\nabla\mu_{i} - \frac{z_{i}}{z_{n}} \nabla\mu_{n}), \tag{20.2}
$$

since

$$
\sum_{i}z_{i}s_{i} = -n. \tag{20.3}
$$

Substitution of equation 2.68 yields

$$
\nabla V_{r} = - \frac{\mathbf{i}}{\kappa} - \sum_{i} \frac{s_{i}}{nF} (\nabla\mu_{i} - \frac{z_{i}}{z_{n}} \nabla\mu_{n}) - \sum_{j} \frac{t_{j}^{0}}{z_{j}F} (\nabla\mu_{j} - \frac{z_{j}}{z_{n}} \nabla\mu_{n}). \tag{20.4}
$$

The first two terms on the right are the ohmic potential drop and the terms relating to the specific electrode reaction. The last two terms are expressed in terms of the gradients of the electrochemical potentials of neutral combinations of ions and are zero in the absence of concentration variations, in which case $\kappa$ is a constant.

Let us introduce the concentrations into equation 20.4 by means of equation 11.69. Then we have

$$
\nabla V_{r} = - \frac{\mathbf{i}}{\kappa} - \frac{RT}{nF} \sum_{i}s_{i}\nabla \ln c_{i}f_{i,n} - \frac{RT}{F} \sum_{j} \frac{t_{j}^{0}}{z_{j}} \nabla \ln c_{j}f_{j,n}, \tag{20.5}
$$

where $f_{i,n}$ is the molar activity coefficient of species $i$ referred to the ionic species $n$ (see equation 11.71). The last term represents the diffusion potential (see equation 11.11).

If we subtract the ohmic drop that would exist in the absence of concentration variations and integrate across the diffusion layer, we obtain the concentration overpotential as defined above

$$
\eta_{c} = \int_{0}^{\infty}i_{y}( \frac{1}{\kappa} - \frac{1}{\kappa_{\infty}} )dy + \frac{RT}{nF} \sum_{i}s_{i}\ln \frac{(c_{i}f_{i,n})_{\infty}}{(c_{i}f_{i,n})_{0}} + \frac{RT}{F} \int_{0}^{\infty}\sum_{j} \frac{t_{j}^{0}}{z_{j}} \frac{\partial \ln c_{j}f_{j,n}}{\partial y} \tag{20.6}
$$

where $\infty$ denotes the bulk solution and 0 denotes the electrode surface (outside the diffuse double layer). The current density $i_{y}$ is approximately constant in the diffusion layer and can be taken to be equal to $i_{n}$, the value at the electrode. For dilute solutions, we can neglect the activity coefficients and let the transference numbers be given by equation 11.9, with the result

$$
\eta_{c} = i_{n}\int_{0}^{\infty}( \frac{1}{\kappa} - \frac{1}{\kappa_{\infty}} )dy + \frac{RT}{nF} \sum_{i}s_{i}\ln \frac{c_{i\infty}}{c_{i0}} + F\int_{0}^{\infty}\sum_{j} \frac{z_{j}D_{j}}{\kappa} \frac{\partial c_{j}}{\partial y} dy, \tag{20.7}
$$

where the Nernst-Einstein relation 11.41 has been used. Equation 20.7 can be compared with equation 30 of Ref. [2].

Subtraction of $i_{y}/\kappa_{\infty}$ in the integrals in equations 20.6 and 20.7 corresponds to subtracting the ohmic contribution that would exist in the absence of concentration variations. The concentration overpotential is, thus, the potential difference of a concentration cell plus an ohmic contribution due to the variation of conductivity within the diffusion layer, which can logically be associated with concentration variations near electrodes.

## 20.2 BINARY ELECTROLYTE

The potentials of concentration cells involving solutions of a single electrolyte were treated in Section 2.6. On the basis of equation 2.85, the concentration overpotential in this case can be expressed as

$$
\eta_{c} = i_{n}\int_{0}^{\infty}( \frac{1}{\kappa} - \frac{1}{\kappa_{\infty}} )dy - \frac{\nu RT}{F} \int_{0}^{\infty}( \frac{t_{-}^{0}}{z_{+}\nu_{+}} - \frac{s_{-}}{n\nu_{-}} + \frac{s_{0}c}{nc_{0}} ) \frac{\partial \ln cf_{+-}}{\partial y} dy. \tag{20.8}
$$

For dilute solutions, this reduces to

$$
\begin{aligned}
\eta_{c} &= \frac{i_{n}}{z_{+}\nu_{+}F^{2}(z_{+}u_{+} - z_{-}u_{-})} \int_{0}^{\infty}( \frac{1}{c} - \frac{1}{c_{\infty}} ) dy \\
&\quad + \frac{z_{+} - z_{-}}{z_{+}} \frac{RT}{F} ( \frac{t_{-}^{0}}{z_{-}} + \frac{s_{-}}{n} )\ln \frac{c_{\infty}}{c_{0}} .
\end{aligned} \tag{20.9}
$$

(In equation 20.8, $c_{0}$ is the solvent concentration; in equation 20.9, it is the value of $c$ at the electrode.)

It is tempting to try to simplify this expression for the concentration overpotential even further. For the purpose of evaluating the integral in equation 20.9, the concentration profile could be approximated as (compare Figure 17.1)

$$
\begin{aligned}
c &= c_{0} + (c_{\infty} - c_{0}) \frac{y}{\delta} for y < \delta \\
&= c_{\infty} for y > \delta,
\end{aligned} \tag{20.10}
$$

where $\delta$ is given by

$$
\frac{\partial c}{\partial y} = \frac{c_{\infty} - c_{0}}{\delta} aty = 0. \tag{20.11}
$$

Then

$$
\int_{0}^{\infty}( \frac{1}{c} - \frac{1}{c_{\infty}} )dy = \frac{\delta}{c_{\infty} - c_{0}} \ln \frac{c_{\infty}}{c_{0}} - \frac{\delta}{c_{\infty}} = \frac{\ln (c_{\infty}/c_{0}) - (c_{\infty} - c_{0})/c_{\infty}}{\partial c/\partial y_{y=0}} . \tag{20.12}
$$

Now |

$$
\frac{i_{n}}{F} ( \frac{s_{-}}{n} + \frac{t_{-}^{0}}{z_{-}} ) = \nu_{-}D \frac{\partial c}{\partial y} |_{y=0}. \tag{20.13}
$$

Consequently, with the Nernst-Einstein relation 11.41, the concentration overpotential becomes

$$
\begin{aligned}
\eta_{c} &= \frac{RT}{z_{+}z_{-}F} \frac{z_{+} - z_{-}}{1 + (z_{-}s_{-}/nt_{-}^{0})} \\
&\quad \times{[1 + \frac{z_{-}s_{-}}{n} (2 + \frac{z_{-}s_{-}}{nt_{-}^{0}} )]\ln \frac{c_{\infty}}{c_{0}} - t_{+}^{0}(1 - \frac{c_{0}}{c_{\infty}} )}
\end{aligned} \tag{20.14}
$$

and, for a metal deposition reaction ($s_{-} = 0$), this reduces to

$$
\eta_{c} = \frac{(z_{+} - z_{-})RT}{z_{+}z_{-}F} [\ln \frac{c_{\infty}}{c_{0}} - t_{+}^{0}(1 - \frac{c_{0}}{c_{\infty}} )]. \tag{20.15}
$$

This is the basis for Problem 1.1.

## 20.3 SUPPORTING ELECTROLYTE

For solutions with an excess of supporting electrolyte, it should be possible to neglect conductivity variations in the diffusion layer. Then equation 20.7 for the concentration overpotential becomes

$$
\eta_{c} = \frac{RT}{nF} \sum_{i}s_{i}\ln \frac{c_{i\infty}}{c_{i0}} + \frac{F}{\kappa_{\infty}} \sum_{j}z_{j}D_{j}(c_{j\infty} - c_{j0}). \tag{20.16}
$$

Now, the last term is also on the order of the reactant concentration divided by the supporting electrolyte concentration and can be neglected, with the result

$$
\eta_{c} = \frac{RT}{nF} \sum_{i}s_{i}\ln \frac{c_{i\infty}}{c_{i0}} . \tag{20.17}
$$

## 20.4 CALCULATED VALUES

The most salient feature of the concentration overpotential is that it becomes infinite when the concentration of one of the reactants becomes zero at the electrode, corresponding to the limiting current. The concentration overpotential also allows us to calculate the current-potential relationship for a complete cell, as presented in Figures 1.12 and 1.13. (There we see that the surface overpotential also becomes infinite at the limiting current because the exchange current density goes to zero.) For many cell geometries, the calculations are more difficult. This is treated in Chapter 21.

The nature of concentration overpotentials can be revealed by some examples. Figure 1.11 was calculated for a rotating disk electrode[3] by using equation 20.6 or 20.8, that is, without approximations for dilute solutions. The values of $i$ and $\eta_{c}$ are those for the center of the disk, in case the current distribution is nonuniform.

Tables 20.1 and 20.2 give values of $\eta_{c}$ calculated according to equation 20.7 for a rotating-disk electrode. The concentration profiles were calculated with the computer program in Appendix C for the effect of migration on limiting currents, but with a nonzero value for the reactant concentration at the electrode. Thus, approximations for dilute solutions are already introduced: Variations of activity coefficients are neglected, equations 11.7 and 11.9 are used for the conductivity and transference numbers, and the Nernst-Einstein relation 11.41 is used.

In Table 20.1 for copper deposition, comparison with equations 20.15 and 20.17 is made, thus providing a check on the error involved in the additional approximations used to derive these equations. The presence of the diffusion potential shows up in this table. For example, the value -$6.69\,\text{mV}$ for $c_{R0}/c_{R\infty} = 0.7$ and $r = 0.25$ is greater in magnitude than the corresponding values for $r = 0$ and $r = 1$. In Table 20.2 for the reduction of ferricyanide ions, equation 20.17 works well throughout the range of the table, being exact for $r = 1$.

Table 20.1 Values of concentration overpotential $\etac$ (in mV) for copper deposition on a rotating disk from solutions of copper sulfate and sulfuric acid, with complete dissociation of bisulfate ions

| $c_{R0}/c_{R\infty}$ |  |  |  |  |  |  |
| $r^{a}$ | 0.1 | 0.25 | 0.5 | 0.7 | 0.9 | 0.95 |
| $0^{b}$ | -49.84 | -27.85 | -12.63 | -6.06 | -1.67 | -0.800 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 0 | -50.52 | -28.27 | -12.79 | -6.10 | -1.67 | -0.798 |
| 0.25 | -37.35 | -23.94 | -12.65 | -6.69 | -2.01 | -0.984 |
| 0.5 | -34.23 | -21.62 | -11.38 | -6.04 | -1.83 | -0.897 |
| 0.7 | -32.18 | -19.96 | -10.33 | -5.43 | -1.63 | -0.799 |
| 0.9 | -30.39 | -18.48 | -9.35 | -4.85 | -1.44 | -0.704 |
| 0.99 | -29.66 | -17.87 | -8.95 | -4.61 | -1.36 | -0.663 |
| $1^{c}$ | -29.58 | -17.81 | -8.90 | -4.58 | -1.35 | -0.659 |

^aar $= c\infty H+/2c\infty$ SO2-. bEquation20.154. cEquation20.17.

Table 20.2 Values of concentration overpotential $\etac$ (in mV) for reduction of ferricyanide ions on a rotating disk from solutions equimolar in potassium ferricyanide and potassium ferrocyanide and with various amounts of added potassium hydroxide

| $c_{R0}/c_{R\infty}$ |  |  |  |  |  |  |
| $r^{a}$ | 0.1 | 0.25 | 0.5 | 0.7 | 0.9 | 0.95 |
| 0 | -74.22 | -48.67 | -27.15 | -15.14 | -4.84 | -2.41 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 0.25 | -74.85 | -49.22 | -27.57 | -15.42 | -4.95 | -2.46 |
| 0.5 | -75.47 | -49.79 | -28.02 | -15.73 | -5.08 | -2.53 |
| 0.7 | -76.04 | -50.32 | -28.44 | -16.03 | -5.20 | -2.59 |
| 0.9 | -76.78 | -51.01 | -29.00 | -16.44 | -5.36 | -2.68 |
| 0.99 | -77.21 | -51.41 | -29.34 | -16.68 | -5.46 | -2.73 |
| 1 | -77.27 | -51.47 | -29.38 | -16.71 | -5.47 | -2.74 |

^aar $= c\infty OH-/c\infty$ K+.

## PROBLEMS

20.1 For the electrode reaction Pb(s) $+ SO_{4}^{2-} \rightleftharpoons PbSO_{4}(s) + 2e^{-}$ in a sulfuric acid solution supposed to be dissociated into hydrogen and sulfate ions, show that the concentration overpotential can be approximated as $(z_{+} - z_{-})RT c c_{0}$ $\eta = - [ln^{\infty} - t^{0}$ (1 $-$ )] .

$^{c} z_{+}z_{-}F c_{0}^{-} c_{\infty}$

20.2 For the electrode reaction $PbO_{2}(s) + SO_{4}^{2-} + 4H^{+} + 2e^{-} \rightleftharpoons PbSO_{4}(s) + 2H_{2}O$ in a sulfuric acid solution supposed to be dissociated into hydrogen and sulfate ions, show that the concentration overpotential can be approximated as $(z_{+} - z_{-})RT 1 + 3t^{0} c t_{+}^{0}t_{-}^{0} c_{0}$ $\eta = [^{-} ln^{\infty} - (1 -$ )] .

$^{c} z_{+}z_{-}F 1 + t_{-}^{0} c_{0} 1 + t_{-}^{0} c_{\infty}$

20.3 For an anode, equation 20.15 can give negative values for $\eta_{c}$. Explain how this situation arises and discuss whether any basic physical laws are violated by having a negative overpotential at an anode.

20.4 Using the ferrous-ferric redox reaction $Fe^{2+} \rightleftharpoons Fe^{3+} + e^{-}$ in an excess of supporting electrolyte as an example, show that equations 8.23 and 8.24 can be rearranged to yield the rate equation $c_{10} (1 - \beta)nF c_{20} \beta nF$ $i = i^{\infty}$ { $exp$ [ $\eta] - exp [- \eta]}$ , $^{0} c_{1\infty} RT c_{2\infty} RT$ where species 1 is the ferrous ion, species 2 is the ferric ion, $\eta$ is the total overpotential $\eta_{s} + \eta_{c}$, and $i_{0}^{\infty}$ is the exchange current density at the bulk composition, having the composition dependence $i_{0}^{\infty} = nFk_{c}^{1-\beta} k_{a}^{\beta} c_{1\infty}^{\beta}c_{2\infty}^{1-\beta}$ if the rules for reaction orders after equation 8.28 are followed.

## NOTATION

- $c$ concentration of binary electrolyte, $mol/cm^{3}$

- $c_{i}$ concentration of species $i, mol/cm^{3}$

- $D$ diffusion coefficient of binary electrolyte, $cm^{2}/s$

- $D_{i}$ diffusion coefficient of species $i, cm^{2}/s$

- $f_{i,n}$ molar activity coefficient of species $i$ referred to species $n$

- $f_{+-}$ mean molar activity coefficient of binary electrolyte

- $F$ Faraday’s constant, 96,$487\,\text{C}$/mol

- $i$ current density, $A/cm^{2}$

- $n$ number of electrons involved in the electrode reaction

- $R$ universal gas constant, $8.3143\,\text{J/mol}$\cdot $K$

- $s_{i}$ stoichiometric coefficient of species $i$ in electrode reaction

- $t_{i}^{0}$ transference number of species $i$ with respect to the velocity of species 0

- $T$ absolute temperature, $K$

- $u_{i}$ mobility of species $i, cm^{2} mol/J\cdot s$

- $V_{r}$ potential of a reference electrode, $V$

- $y$ normal distance from an electrode, $\text{cm}$

- $z_{i}$ charge number of species $i$

- $\delta$ equivalent diffusion-layer thickness, $\text{cm}$

- $\eta_{c}$ concentration overpotential, $V$

- $\kappa$ conductivity, $\text{S/cm}$

- $\mu_{i}$ electrochemical potential of species $i$, $\text{J/mol}$

- $\nu \nu_{+} + \nu_{-}$

- $\nu_{+}, \nu_{-}$ numbers of cations and anions produced by dissociation of one molecule of electrolyte

- Subscripts

- 0 at the electrode surface

- $\infty$ in the bulk solution

## REFERENCES

1. John Newman, “Ohmic Potential Measured by Interrupter Techniques,” Journal of the Electrochemical Society, 117 (1970), 507-508.

2. John Newman, “The Effect of Migration in Laminar Diffusion Layers,” International Journal of Heat and Mass Transfer, 10 (1967), 983-997.

3. J. Newman and $L$. Hsueh, “The Effect of Variable Transport Properties on Mass Transfer to a Rotating Disk,” Electrochimica Acta, 12 (1967), 417-427.
