# Chapter 6: Potentials of Cells with Junctions

POTENTIALS OF CELLS WITH JUNCTIONS In this chapter, we build on the material developed in Chapter 2, on thermodynamics in terms of electrochemical potentials. Numerical values of cell potentials can now be calculated from standard electrode potentials, ionic concentrations, and methods for estimating activity coefficients and liquid-junction potentials.

Taylor[1] showed clearly that the problems of measuring liquid-junction potentials and individual ionic activity coefficients are inexorably tied up with each other. Also of interest here is the work of MacInnes,[2] Wagner,[3] and Smyrl and Newman.[4]

## 6.1 NERNST EQUATION

The Nernst equation was defined at the end of Section 2.7. We can state here a more definite procedure for arriving at the appropriate form of the Nernst equation for a particular cell. We use cell 2.114 as an example.

1. Write down the expression for the cell potential using chemical potentials and electrochemical potentials as indicated in Chapter 2. For cell 2.114, this is given by equation 2.115:

$$
FU = \frac{1}{2} \mu_{H_{2}}^{\alpha} - \mu_{Ag}^{\lambda} + \mu_{AgCl}^{\epsilon} - \mu_{H^{+}}^{\beta} - \mu_{Cl^{-}}^{\delta}. \tag{6.1}
$$

2. Use equation 3.19 to express the electrochemical potentials of ions in solution. For gaseous components, use the fugacity as outlined in Problem 2.14. For the chemical potentials of pure phases, replace the superscript with 0. For alloys, use the expression for the activity, for example, equation 2.43. For equation 2.115, we now have

$$
\begin{aligned}
FU &= \frac{1}{2} \mu_{H_{2}}^{*} - \mu_{Ag}^{0} + \mu_{AgCl}^{0} - RT \ln (a_{H^{+}}^{\theta}a_{Cl^{-}}^{\theta}) + \frac{1}{2} RT \ln p_{H_{2}}^{\alpha} \\
&\quad - RT \ln (c_{H^{+}}^{\beta}c_{Cl-}^{\delta}) - RT \ln (f_{H^{+}}^{\beta}f_{Cl^{-}}^{\beta}) + F(\Phi^{\delta} - \Phi^{\beta}),
\end{aligned} \tag{6.2}
$$

where the chloride ion has been chosen as species $n$ in using equation 3.19.

3. Identify the standard cell potential, using equation 2.20 where necessary. Equation 6.2 becomes

$$
\begin{aligned}
FU &= FU^{\theta} + \frac{1}{2} RT \ln p_{H_{2}}^{\alpha} - RT \ln \frac{c_{H^{+}}^{\beta}c_{Cl^{-}}^{\delta}}{\rho_{0}^{2}} \\
&\quad - RT \ln (f_{H^{+}}^{\beta} f_{Cl^{-}}^{\beta}) + F(\Phi^{\delta} - \Phi^{\beta}),
\end{aligned} \tag{6.3}
$$

where $FU^{\theta}$ corresponds to entry 7 in Table 2.2.

4. Set all ionic activity coefficients equal to 1, and neglect any difference in quasi-electrostatic potential between points in the solution. Equation 6.3 becomes

$$
FU = FU^{\theta} + \frac{1}{2} RT \ln p_{H_{2}}^{\alpha} - RT \ln \frac{c_{H^{+}}^{\beta}c_{Cl^{-}}^{\delta}}{\rho_{0}^{2}} . \tag{6.4}
$$

The potential difference $\Phi^{\delta} - \Phi^{\beta}$ in equations 6.2 and 6.3 can be called a liquid-junction potential. These quasi-electrostatic potentials are referred to the chloride ion. The ionic activity coefficients always appear in the equation in a manner that compensates for the arbitrary choice of species $n$. In writing the Nernst equation, both the liquid-junction potential and the ionic activity coefficients are discarded. It would be somewhat inconsistent to retain one but not the other in view of their dependence upon the choice of species $n$.

The rest of this chapter provides a basis for assessing the error involved in the Nernst equation. We can assert at the outset that we should rather seek other approximations for the cells of Section 2.6, involving a single electrolyte of varying concentration.

## 6.2 TYPES OF LIQUID JUNCTIONS

The potentials of cells with liquid junctions are assessed, using equation 2.68 to evaluate the variation of the electrochemical potential of an ion in the junction region. As already noted in Chapter 2, the integration of this equation requires a knowledge of the concentration profiles except in the simple case of a two-component solution, an electrolyte and a solvent or two electrolytes with a common ion in a fused salt. Consequently, we discuss first the popular models of liquid junctions.

1. Free-diffusion junction. At time zero, the two solutions are brought into contact to form an initially sharp boundary in a long, vertical tube. The solutions are then allowed to diffuse into each other, and the thickness of the region of varying concentration increases with the square root of time. Even if the transport properties are concentration dependent and the activity coefficients are not unity, the potential of a cell containing such a junction should be independent of time.

2. Restricted-diffusion junction. The concentration profiles are allowed to reach a steady state by one-dimensional diffusion in the region between $x = 0$ and $x = L$, in the absence of convection.

The composition at $x = 0$ is that of one solution and, at $x = L$, that of the other solution. The potential of a cell containing such a junction is independent of $L$ (as well as time). The condition of no convection is usually not specified (i.e., zero solvent velocity or zero mass-average velocity, etc.).

3. Continuous-mixture junction. At all points in the junction, the concentrations (excluding, we suppose, that of the solvent) are assumed to be linear combinations of those of the solutions at the ends of the junction. This assumption obviates the problem of calculating the concentration profiles by the laws of diffusion.

4. Flowing junction. In some experiments, the solutions are brought together and allowed to flow side by side for some distance. It is sometimes supposed that observed potentials should approximate those given by a free-diffusion boundary.

5. Electrode of the second kind. To these we add the region of varying composition produced when a sparingly soluble salt is brought into contact with a solution containing a common ion. We might use a model similar to the free-diffusion junction if we imagine the salt to be introduced at the bottom of a vertical tube containing the solution. The sparingly soluble salt will then diffuse up the tube, and the concentration at the bottom will be governed by the solubility product.

## 6.3 FORMULAS FOR LIQUID-JUNCTION POTENTIALS

Substitution of equation 3.19 into equation 2.66 yields (see equation 12.49)

$$
F\nabla\Phi = - \frac{F}{\kappa} \mathbf{i} - RT \sum_{i} \frac{t_{i}^{0}}{z_{i}} \nabla \ln c_{i} - RT \sum_{i} \frac{t_{i}^{0}}{z_{i}} \nabla(\ln f_{i} - \frac{z_{i}}{z_{n}} \ln f_{n}), \tag{6.5}
$$

where $\Phi$ is the quasi-electrostatic potential referred to species $n$. Integration of this equation across the junction region in the absence of current is the basis of the calculation of liquid-junction potentials.

For solutions so dilute that the activity coefficients can be ignored, it becomes immaterial which species is chosen for species $n$. In these dilute solutions, we can use equation 11.9 to express the transference numbers, with the result that

$$
F\nabla\Phi = - \frac{F}{\kappa} \mathbf{i} - RT \frac{\sum_{i} z_{i}u_{i}\nabla c_{i}}{\sum_{j} z_{j}^{2}u_{j} c_{j}} , \tag{6.6}
$$

where $u_{i}$ is the mobility of species $i$.

It is now a relatively simple matter to perform the integration for the continuous-mixture junction, where the concentrations are given by

$$
c_{i} = c_{i}^{II} + \xi(c_{i}^{I} - c_{i}^{II}) \tag{6.7}
$$

and where $\xi$ varies from 0 in solution II to 1 in solution $I$. Equation 6.6, in the absence of current, becomes

$$
F\nabla\Phi = -RT \frac{A\nabla\xi}{B^{II} + (B^{I} - B^{II})\xi} , \tag{6.8}
$$

where

$$
A = \sum_{i}z_{i}u_{i}(c_{i}^{I} - c_{i}^{II}), B^{I} = \sum_{i}z_{i}^{2}u_{i}c_{i}^{I}, B^{II} = \sum_{i}z_{i}^{2}u_{i}c_{i}^{II}. \tag{6.9}
$$

Integration gives

$$
\Phi^{I} - \Phi^{II} = - \frac{RT}{F} A \frac{\ln (B^{I}/B^{II})}{B^{I} - B^{II}} . \tag{6.10}
$$

This is the Henderson formula[5,6] for the junction potential of a continuous-mixture junction, valid under the conditions cited in its derivation. Because of its simplicity, it is useful for estimating liquid-junction potentials. The ionic mobilities $u_{i}$ in A and $B$ can be replaced by the ionic diffusion coefficients $D_{i}$ (see Table 11.1).

Planck[7,8] has obtained an implicit expression for the liquid-junction potential for the restricted-diffusion junction for univalent ions where activity coefficients can be ignored. MacInnes[2] has reproduced the derivation of Planck’s formula.

The Goldman[9] constant-field equation for liquid-junction potentials is popular among biologists. Although its basis has been justifiably criticized,[10] it predicts values that are in reasonable accord with those obtained by other methods.

## 6.4 DETERMINATION OF CONCENTRATION PROFILES

The concentration profiles in the junction region are governed by the laws of diffusion in cases 1, 2, and 5 of Section 6.2, the free-diffusion and restricted-diffusion junctions and the electrode of the second kind. The transport laws are developed in Section 11.1 for dilute solutions and in Section 12.1 for concentrated solutions. We treat solutions so dilute that we can neglect the interaction of the diffusing species with the other components except the solvent. The appropriate form of the diffusion law is developed in Section 11.9 (see also Section 12.5 and Ref. [4]). However, the activity coefficients are not assumed to be unity. Instead, Guggenheim’s expression for dilute solutions of several electrolytes is used (see Section 4.5 and Problem 4.4).

To determine the concentration profiles in liquid junctions, then, involves solving the diffusion equation 11.72 or 12.29 in conjunction with the first equation of Problem 4.4 and with the material-balance equation 11.3, the electroneutrality equation 11.4, and the condition of zero current.

This problem can be solved numerically for the various models of liquid junction. In the case of restricted diffusion, the equations are already ordinary differential equations. For free diffusion and for an electrode of the second kind, the similarity transformation Y $=$ y/√t reduces the problem to ordinary differential equations. These coupled, nonlinear, ordinary differential equations can be solved readily by the method outlined in Appendix C. The equations can be linearized about a trial solution, producing a series of coupled, linear differential equations. In finite-difference form, these give coupled, tridiagonal matrices that can be solved on a digital computer. The nonlinear problem can then be solved by iteration.

## 6.5 NUMERICAL RESULTS

We present here calculated[4] values of the liquid-junction potential $\Delta\Phi$ for the several models (Section 6.2) for the junctions between solutions of various compositions. No detailed concentration profiles will be given since the potentials of cells with liquid junctions can be calculated directly from the tabulated values of $\Delta\Phi$, without further reference to the concentration profiles, as indicated in the next section. The tabulation of the values of $\Delta\Phi$, rather than the potentials of complete cells, is convenient because these values relate to the junction itself, whereas more than one combination of electrodes is possible for a given junction. In addition to $\Delta\Phi$, only thermodynamic data are needed to calculate potentials of complete cells, as the entire effect of the transport phenomena is included in $\Delta\Phi$.

The value of $\Delta\Phi$ depends on the choice of the reference ion $n$. In each case, this is the last ion for a given junction in the tables. For infinitely dilute solutions, $\Delta\Phi$ becomes independent of this choice and, furthermore, depends only on the ratios of concentrations of the ions in the end solutions. Solutions of zero ionic strength ($f_{i} = 1$) are indicated by an asterisk, but the concentrations are given nonzero values so that these ratios will be clear. These junctions also provide a basis for comparison with more concentrated solutions, to indicate the effect of the activity coefficients.

Table 6.1 gives values of $\Delta\Phi$ for the continuous-mixture, restricted-diffusion, and free-diffusion junctions. Table 6.2 gives values of $\Delta\Phi$ for an electrode of the second kind, where AgCl, with a solubility $product^{*}$ of $10^{-10} (mol/liter)^{2}$, diffuses into hydrochloric acid solutions of various concentrations. For solutions of zero ionic strength, the values of $\Delta\Phi$ for the continuous-mixture and restricted-diffusion

Table 6.1 Values of $\Delta\Phi$ for various junctions and various models at $25^\circCa$

| mol/liter | $\Phi_{1}-\Phi_{2}$ (mV) |  |  |  |  |
| Restricted | Continuous |  |  |  |  |
| Ion | Solution 1 | Solution 2 | Free diffusion | diffusion | mixture |
| $H^{+}$ | 0.2 | 0.1 | $-$ | $-$ | -10.31 |
| :---: | :---: | :---: | :---: | :---: | :---: |
| $Cl^{-}$ | 0.2 | 0.1 | $-$ | $-$ | $-11.43^{*}$ |
| $K^{+}$ | 0.2 | 0.1 | $-$ | $-$ | 1.861 $(2.05)^{b}$ |
| $Cl^{-}$ | 0.2 | 0.1 | $-$ | $-$ | $0.335^{*}$ |
| $K^{+}$ | 0 | 0.01 | -33.50 | -32.65 | -33.75 |
| $H^{+}$ | 0.02 | 0 | $-34.67^{*}$ | $-33.80^{*}$ | $-34.95^{*}$ |
| $Cl^{-}$ | 0.02 | 0.01 |  |  |  |
| $K^{+}$ | 0 | 0.1 | -27.31 $(-27.08)^{c}$ | -27.45 | -27.47 |
| $H^{+}$ | 0.1 | 0 | (28.25, $18^\circ)^{d}$ | $-26.85^{*}$ | (28.10, $18^\circ)^{d}$ |
| $Cl^{-}$ | 0.1 | 0.1 | $(-28.3)^{e}-26.69^{*}$ | $-26.85^{*}$ |  |
| $K^{+}$ | 0 | 0.2 | -27.92 | -28.04 | -28.09 |
| $H^{+}$ | 0.2 | 0 | $-26.69^{*}$ | $-26.85^{*}$ | $-26.85^{*}$ |
| $Cl^{-}$ | 0.2 | 0.2 |  |  |  |
| $K^{+}$ | 0 | 0.2 | -22.58 | -23.03 | -22.31 |
| H+ | 0.1 | 0 | $-20.24^{*}$ | $-20.74^{*}$ | $-19.96^{*}$ |
| $Cl^{-}$ | 0.1 | 0.2 |  |  |  |
| $K^{+}$ | 0 | 0.05 | -20.70 | -21.09 | -20.23 |
| $H^{+}$ | 0.02 | 0 | $-18.50^{*}$ | $-18.97^{*}$ | $-18.02^{*}$ |
| $Cl^{-}$ | 0.02 | 0.05 |  |  |  |
| $K^{+}$ | 0 | 0.1 | -18.02 | -17.89 | -16.84 |
| $H^{+}$ | 0.02 | 0 | $-14.05^{*}$ | $-14.12^{*}$ | $-12.90^{*}$ |
| $Cl^{-}$ | 0.02 | 0.1 |  |  |  |
| $K^{+}$ | 0 | 0.1 | -15.91 | -14.99 | -14.04 |
| $H^{+}$ | 0.01 | 0 | $-10.85^{*}$ | $-10.30^{*}$ | $-9.09^{*}$ |
| $Cl^{-}$ | 0.01 | 0.1 |  |  |  |
| $K^{+}$ | 0 | 0.1 | -27.24 | -27.38 | -27.40 |
| $H^{+}$ | 0.09917 | 0 | $(-27.98)^{f}$ | $-26.77^{*}$ | $-26.76^{*}$ |
| $Cl^{-}$ | 0.09917 | 0.1 | $-26.60^{*}$ |  |  |
| $K^{+}$ | 0 | 0.1 |  |  |  |
| $H^{+}$ | 0.09917 | 0 | -27.39 | -27.48 | -27.55 |
| $NO_{3}^{-}$ | 0 | 0.05 | $-26.53^{*}$ | $-26.62^{*}$ | $-26.70^{*}$ |
| $Cl^{-}$ | 0.09917 | 0.05 |  |  |  |
| $K^{+}$ | 0.1 | 0.1 | -0.157 | -0.157 | -0.157 |
| $NO_{3}^{-}$ | 0.05 | 0 | $-0.423^{*}$ | $-0.423^{*}$ | $-0.423^{*}$ |
| $Cl^{-}$ | 0.05 | 0.1 |  |  |  |

^a$*Thesolubilityproductactuallyis1.77\times10-10$ (mol/kg)2 (seeProblem2.13).

Table 6.1 (Continued) Values of $\Delta\Phi$ for various junctions and various models at $25^\circCa$ continued

| mol/liter | $\Phi_{1}-\Phi_{2}$ (mV) |  |  |  |  |
| Restricted | Continuous |  |  |  |  |
| Ion | Solution 1 | Solution 2 | Free diffusion | diffusion | mixture |
| $Na^{+}$ | 0.1 | 0 |  |  |  |
| :---: | :---: | :---: | :---: | :---: | :---: |
| $H^{+}$ | 0 | 0.05 | 28.58 | 29.64 | 28.10 |
| $ClO_{4}^{-}$ | 0 | 0.05 | $26.72^{*}$ | $27.90^{*}$ | $26.22^{*}$ |
| $Cl^{-}$ | 0.1 | 0 |  |  |  |
| $Na^{+}$ | 0.1 | 0 |  |  |  |
| $H^{+}$ | 0 | 0.1 | 32.83 | 33.50 | 33.50 |
| $ClO_{4}^{-}$ | 0 | 0.1 | $32.35^{*}$ | $33.11^{*}$ | $32.57^{*}$ |
| $Cl^{-}$ | 0.1 | 0 |  |  |  |
| $Na^{+}$ | 0.2 | 0 |  |  |  |
| $H^{+}$ | 0 | 0.2 | 33.29 | 33.88 | 33.53 |
| $ClO_{4}^{-}$ | 0 | 0.2 | $32.35^{*}$ | $33.11^{*}$ | $32.57^{*}$ |
| $Cl^{-}$ | 0.2 | 0 |  |  |  |
| $Na^{+}$ | 0.05 | 0 |  |  |  |
| $H^{+}$ | 0 | 0.1 | 38.77 | 38.31 | 39.26 |
| $ClO_{4}^{-}$ | 0 | 0.1 | $39.96^{*}$ | $39.58^{*}$ | $40.48^{*}$ |
| $Cl^{-}$ | 0.05 | 0 |  |  |  |
| $Cu^{2+}$ | 0 | 0.1 |  |  |  |
| $Ag^{+}$ | 0.2 | 0 | $-6.22^{*}$ | $-6.22^{*}$ | $-6.22^{*}$ |
| $NO_{3}^{-}$ | 0.2 | 0 |  |  |  |
| $ClO_{4}^{-}$ | 0 | 0.2 |  |  |  |

^aaValuesforfi $=1areindicatedbyanasterisk.Thelastionisthereferenceion.Experimentalvaluesaregiveninparentheses$. bShedlovskyandMacInnes.[11] cChloupeketal.[12] dGuggenheimandUnmack.[13] eGrahameandCummings.[14] fFinkelsteinandVerdier.[15]

Table 6.2 Values of $\Delta\Phi$ for a Ag-AgCl electrode in HCl solutions at $25^\circCa$

| HCl, bulk (mol/liter) | $\Phi_{0}-\Phi_{\infty}$ (mV) | $c_{Cl^{-}}^{0}/c_{Cl^{-}}^{\infty}$ | $(\mu_{Cl^{-}}^{\infty} -\mu_{Cl^{-}}^{0})/F(mV)$ |
| :---: | :---: | :---: | :---: |
| $10^{-4}$ | 0.0198 | 1.00961 | -0.226 |
| $5\times10^{-5}$ | 0.0737 | 1.0392 | -0.914 |
| $2\times10^{-5}$ | 0.359 | 1.200 | -4.32 |
| $10^{-5}$ | 0.915 | 1.604 | -11.22 |
| $5\times10^{-6}$ | 1.780 | 2.539 | -22.16 |
| $2\times10^{-6}$ | 3.21 | 5.499 | -40.58 |

junctions agree with the values calculated from the formulas of Henderson and Planck, respectively (see Section 6.3). In Figure 6.1 are presented the results of more extensive calculations on the HCl-KCl junction. Some of the results in Table 6.2 have already been presented in Table 2.1 and discussed in connection with the errors in an electrode of the second kind in very dilute solutions. Table 6.2 shows that only a small part of the error is a “liquid-junction potential.”

![Figure 6.1: Calculated values of \Delta\Phi for free-diffusion, restricted-diffusion, and continuous-mixture boundaries between HCl and KCl. (a-c) graphs are for given concentrations of KCl on one side of the boundary. (d-f) graphs are for a given ratio of concentrations on the two sides of the boundary. The dashed lines represent ideal-solution calculations; the solid lines include activity-coefficient corrections.](images/Figure_6_1.png)

The only junction for which our calculations can be compared with other calculations and with experimental results is the $0.1\,\text{M}$ HCl-$0.1\,\text{M}$ KCl junction. MacInnes and Longsworth[16] have made calculations for this junction of the free-diffusion type and reported a value of $28.19\,\text{mV}$ to compare with $27.31\,\text{mV}$ of the present study. Spiro[17] has discussed cells with liquid junctions, including salt bridges, for junctions of constant ionic strength across the junction and of the continuous-mixture type and has included activity-coefficient corrections. For this HCl-KCl junction, Spiro calculated $29.07\,\text{mV}$, and we calculate $27.47\,\text{mV}$. The experimental results are given in Table 6.1. For further discussion of these comparisons, see Ref. [4].

## 6.6 CELLS WITH LIQUID JUNCTION

Once the concentration profiles are known for a liquid-junction region, it is then possible to calculate the effect of the nonuniform composition on the cell potential. The procedure involves first the treatment of electrode equilibria. This allows the expression of the cell potential in terms of a difference in the electrochemical potential of ions in the solutions adjacent to the two electrodes (see Chapter 2). The evaluation of this difference involves the integration of equation 2.68 across the junction region. Alternatively, one can proceed as in Section 6.1 to obtain an expression involving the liquid-junction potential, which has been evaluated in the course of determining the concentration profiles.

For the cells of Section 2.6, involving a single electrolyte of varying concentration, one should proceed directly with the evaluation of the integral since transference numbers and activity coefficients are usually known accurately for solutions of a single electrolyte and the cell potential does not depend on the method of forming the junction.

For cell 2.114, involving a junction between perchloric acid and a sodium chloride solution, the cell potential was expressed in Section 6.1 as

$$
\begin{aligned}
FU &= FU^{\theta} + \frac{1}{2} RT \ln p_{H_{2}}^{\alpha} - RT \ln \frac{c_{H^{+}}^{\beta}c_{Cl^{-}}^{\delta}}{\rho_{0}^{2}} \\
&\quad - RT \ln (f_{H^{+}}^{\beta}f_{Cl^{-}}^{\beta}) + F(\Phi^{\delta} - \Phi^{\beta}),
\end{aligned} \tag{6.11}
$$

where $FU^{\theta}$ corresponds to entry 7 in Table 2.2 and $\Phi$ is referred to the chloride ion. In this case, it is particularly convenient to use the quasi-electrostatic potential since it is no longer necessary to select an intermediate solution in the junction (see equation 2.116). Evaluation of the terms in equation 6.11 for $c_{HClO_{4}}^{\beta} = 0.05\,\text{M}$ and $c_{NaCl}^{\delta} = 0.1\,\text{M}$ and a fugacity of hydrogen of $1\,\text{bar}$ gives

$$
U = 0.222 + 0 + 0.136 + 0.0096 + 0.0281 = 0.396 V, \tag{6.12}
$$

where the term 0.0281 corresponds to the continuous-mixture junction in Table 6.1.

A salt bridge is often used to separate two electrolytic solutions, and sometimes the stated purpose is “to eliminate liquid-junction potentials.” We should now be in a position to evaluate whether this purpose is achieved, if we could define the liquid-junction potential that is supposed to be eliminated. (Recall that the definition in Section 6.1 depends on the choice of the reference species $n.$) Such a salt bridge might be

$$
\overset{HCl (0.1M}{in H_{2}O)} \;\middle|\; \overset{KCl (0.2M}{in H_{2}O)} \;\middle|\; \overset{HCl (0.2M.}{in H_{2}O)} \tag{6.13}
$$

It seems clear that the salt bridge does not make the value of $\mu_{Cl^{-}}$ equal in the two hydrochloric acid solutions. The value of $\Delta\Phi$ (referred to the chloride ion) for this combination of junctions is $5.78\,\text{mV}$ if the junctions are of the continuous-mixture type. This can be compared with the value $\Delta\Phi = 10.31\,\text{mV}$ for a single, direct junction between 0.1 and $0.2\,\text{M}$ HCl solutions.

If the transference numbers of KCl were equal to 0.5 and if departures of activity coefficients from unity could be ignored, the liquid-junction potential of the combination of two junctions of the salt bridge should decrease as the concentration of KCl increases. If one insists on using salt bridges, one might consider as an alternative the series of junctions

$$
\overset{HCl (0.1M}{in H_{2}O)} \;\middle|\; \overset{KCl (0.1M}{in H_{2}O)} \;\middle|\; \overset{KCl (0.2M}{in H_{2}O)} \;\middle|\; \overset{HCl (0.2M ,}{in H_{2}O)} \tag{6.14}
$$

for which $\Delta\Phi = 1.24\,\text{mV}$ and for which the value of $\Delta\Phi$ would approach zero as all the concentrations were reduced in proportion if the transference numbers of KCl were 0.5.

## 6.7 ERROR IN THE NERNST EQUATION

The approximations made in the Nernst equation are to ignore liquid-junction potentials and to ignore the activity coefficients of ionic species in solution. Table 6.1 gives an idea of the range of magnitude of liquid-junction potentials. In the example treated in equation 6.11, the activity-coefficient term amounts to $10\,\text{mV}$, and the liquid-junction potential amounts to $28\,\text{mV}$.

Before one can decide whether it is more serious to neglect activity coefficients or liquid-junction potentials, one should inquire into the effect of using different species for the reference species $n$. The effect, of course, cancels if both activity coefficients and liquid-junction potentials are retained. For the junction between solutions $\delta$ and $\epsilon$, this difference can be expressed as

$$
F(\Phi_{n^{*}}^{\delta} - \Phi_{n^{*}}^{\epsilon}) = F(\Phi_{n}^{\delta} - \Phi_{n}^{\epsilon}) + \frac{RT}{z_{n^{*}}} (\ln \frac{f_{n^{*}}^{\delta}}{f_{n^{*}}^{\epsilon}} - \frac{z_{n^{*}}}{z_{n}} \ln \frac{f_{n}^{\delta}}{f_{n}^{\epsilon}} ), \tag{6.15}
$$

where the species chosen for $n$ is denoted by a subscript on the quasi-electrostatic potential. The activity coefficients can be evaluated by the formalism of Problem 4.4.

For the junction $\epsilon \delta$ $0.1\,\text{N}$ KCl $0.1\,\text{N}$ HCl, we have

$$
(\Phi_{K^{+}}^{\delta} - \Phi_{K^{+}}^{\epsilon}) - (\Phi_{Cl^{-}}^{\delta} - \Phi_{Cl^{-}}^{\epsilon}) = 0.87 mV \tag{6.16}
$$

and

$$
(\Phi_{H^{+}}^{\delta} - \Phi_{H^{+}}^{\epsilon}) - (\Phi_{K^{+}}^{\delta} - \Phi_{K^{+}}^{\epsilon}) = 0. \tag{6.17}
$$

For the junction $\epsilon \delta$ $0.2\,\text{N}$ KCl $0.1\,\text{N}$ HCl, we have

$$
(\Phi_{K^{+}}^{\delta} - \Phi_{K^{+}}^{\epsilon}) - (\Phi_{Cl^{-}}^{\delta} - \Phi_{Cl^{-}}^{\epsilon}) = 4.01 mV \tag{6.18}
$$

and

$$
(\Phi_{H^{+}}^{\delta} - \Phi_{H^{+}}^{\epsilon}) - (\Phi_{K^{+}}^{\delta} - \Phi_{K^{+}}^{\epsilon}) = -0.87 mV. \tag{6.19}
$$

For the junction $\epsilon \delta$ $0.1\,\text{N}$ KCl $0.05\,\text{N}$ $KNO_{3}$, $0.05\,\text{N}$ KCl, we have

$$
(\Phi_{K^{+}}^{\delta} - \Phi_{K^{+}}^{\epsilon}) - (\Phi_{Cl^{-}}^{\delta} - \Phi_{Cl^{-}}^{\epsilon}) = -0.54 mV \tag{6.20}
$$

and

$$
(\Phi_{NO_{3}^{-}}^{\delta} - \Phi_{NO_{3}^{-}}^{\epsilon}) - (\Phi_{Cl^{-}}^{\delta} - \Phi_{Cl^{-}}^{\epsilon}) = 0. \tag{6.21}
$$

These examples show that liquid-junction potentials can be uncertain by several millivolts, depending on which species is selected for ion $n$, and this uncertainty can be as large as the magnitude of $\Delta\Phi$ itself in some cases.

Next, let us analyze the cell $\alpha \beta \delta$ transition $\epsilon \chi \alpha'$

$$
Pt(s) \;\middle|\; Li(Hg) \;\middle|\; \overset{LiNO_{3}, KNO_{3}}{in H_{2}O} \;\middle|\; \overset{region}{(KNO_{3} in H_{2}O)} \;\middle|\; \overset{AgNO_{3}, KNO_{3}}{in H_{2}O} \;\middle|\; Ag(s) \;\middle|\; Pt \tag{6.22}
$$

in which $KNO_{3}$ is present throughout the cell at the same concentration. The transition region contains concentration gradients of both $LiNO_{3}$ and $AgNO_{3}$. (Compare with cell 2.108.) The cell potential can be expressed as

$$
FU = -F(\Phi^{\alpha} - \Phi^{\alpha'}) = \mu_{Li}^{\beta} - \mu_{Ag}^{\chi} + \mu_{Ag^{+}}^{\epsilon} - \mu_{Li^{+}}^{\delta} \tag{6.23}
$$

or

$$
FU = FU^{\theta} + RT \ln \frac{a_{Li}^{\beta}c_{Ag^{+}}^{\epsilon}}{c_{Li^{+}}^{\delta}} + RT \ln \frac{f_{Ag^{+}}^{\epsilon}f_{K^{+}}^{\delta}}{f_{Li^{+}}^{\delta}f_{K^{+}}^{\epsilon}} + F(\Phi^{\epsilon} - \Phi^{\delta}), \tag{6.24}
$$

where $\Phi$ is referred to the potassium ion and

$$
FU^{\theta} = \mu_{Li}^{0} - \mu_{Ag}^{0} + RT \ln \frac{\lambda_{Ag^{+}}^{\theta}}{\lambda_{Li^{+}}^{\theta}} \tag{6.25}
$$

and

$$
a_{Li}^{\beta} = \frac{\lambda_{Li}^{\beta}}{\lambda_{Li}^{0}} . \tag{6.26}
$$

The activity-coefficient term in equation 6.24 can be expressed as

$$
\ln \frac{f_{Ag^{+}}^{\epsilon}f_{K^{+}}^{\delta}}{f_{Li^{+}}^{\delta}f_{K^{+}}^{\epsilon}} = 2(\beta_{AgNO_{3}}' - \beta_{KNO_{3}}')c_{NO_{3}^{-}}^{\epsilon} - 2(\beta_{LiNO_{3}}' - \beta_{KNO_{3}}')c_{NO_{3}^{-}}^{\delta}. \tag{6.27}
$$

Evaluation for $c_{KNO_{3}} = 0.1\,\text{M}$, $c_{AgNO_{3}}^{\epsilon} = 0.01\,\text{M}$, and $c_{LiNO_{3}}^{\delta} = 0.01\,\text{M}$ gives a contribution to $U$ of -$2.0\,\text{mV}$ from the activity-coefficient term and a contribution of -$0.47\,\text{mV}$ from the liquid-junction potential. In this case, the Nernst equation is seen to be fairly accurate, the error from the activity coefficients being somewhat larger than the error from the liquid-junction potential.

If we adopt the condition

$$
c_{Ag^{+}}^{\epsilon} = c_{Li^{+}}^{\delta} \ll c_{K^{+}}, \tag{6.28}
$$

then the expression for the cell potential becomes

$$
FU = FU^{\theta} + RT \ln a_{Li}^{\beta} + 2RT(\beta_{AgNO_{3}}' - \beta_{LiNO_{3}}')c_{NO_{3}^{-}}. \tag{6.29}
$$

Thus, the measured cell potential should be a linear function of $c_{NO_{3}^{-}}$ . As $c_{NO_{3}^{-}} \rightarrow 0$, the standard cell potential can be determined from the intercept. It would not be necessary to extrapolate to the low concentrations necessary for cells without transference. Thus, a cell with a supporting electrolyte throughout, although it is not useful for determining activity coefficients, can be useful for determining standard cell potentials.

## 6.8 POTENTIALS ACROSS MEMBRANES

In many cells of interest, a membrane forms all or part of the junction region. Equation 2.66 can still be used to assess variations of electrochemical potentials across the membrane, although there may be some uncertainty about the values of the transference numbers in the region where the chemical potentials vary.

Membranes can belong to four classes. Some are relatively inert, electrically, such as cellulose acetate membranes used to desalt water by reverse osmosis. A porous glass disk could be in this class. Ion-exchange membranes have charged groups bonded to the membrane matrix.[18] Consequently, they tend to exclude co-ion of the same charge as the bound charge. Thus, the transference numbers of anions are small in a cation-exchange resin. Such membranes are used to desalt water by electrodialysis. The third class includes glass, ceramics, and solid electrolytes.[19,20] A glass membrane in which the transference number for hydrogen ions is one in the region where the chemical potentials vary is used to form an electrode that is, in essence, reversible to the hydrogen ion just like the hydrogen electrode. Such electrodes are used in the measurement of pH since they are more convenient than hydrogen electrodes. Biological membranes[21,22] constitute an interesting class that has been the subject of extensive investigation to determine how living cells transport material and operate to create nerve impulses.

## 6.9 CHARGED MEMBRANES IMMERSED IN AN ELECTROLYTIC SOLUTION

Ion-exchange and fuel cell membranes are often polymeric in nature with ions of fixed charge covalently bound to the polymer chains. The simplest manifestation is a physically or chemically crosslinked polymer; the crosslinks prevent the membrane from dissolving when it is immersed in an electrolyte. Such a membrane immersed in an electrolytic solution is shown in Figure 6.2. At equilibrium, thermodynamics dictates the extent to which the membrane (the polymer could be of any shape, e.g., beads) soaks up the solvent and the ions. The electrolytic solution is labeled $s$, and the polymeric membrane phase is labeled $m$. For concreteness, we assume that the bound ions are negatively charged with charge number $z_{-}^{b}$, and the concentration of the bound ions in the equilibrated membrane is $c_{-}^{b}$. The membrane is electrically neutral, and it contains positively charged counterions with charge number $z_{+}$. The electrolytic solution contains positively charged ions that are identical to those in the membrane. If this were not the case, and if the electrolyte is in large excess, ion exchange will occur, and the majority of the ions in both phases will be the same. The negatively charged ions in the solution have a charge number, $z_{-}$.

![Figure 6.2: Schematic of a charged crosslinked polymer membrane with negative charges covalently bound to the polymer chains in contact with an electrolytic solution. Some of the ions in the electrolytic solution enter the membrane.](images/Figure_6_2.png)

At equilibrium, the chemical potential of each mobile species in the two phases is equal.

$$
\mu_{i}^{m} = \mu_{i}^{s}, \tag{6.30}
$$

where $i$ refers to the species (solvent [e.g., water] and the mobile positive and negative ions). For simplicity, we ignore the solvent, and examine only the consequences of ionic equilibria. This is often referred to as the Donnan equilibrium. We take the positive ion to define the quasi-electrostatic potential, $\Phi^{m}$ and $\Phi^{s}$ of both phases. From equation 3.18

$$
\mu_{+}^{s} = RT \ln c_{+} + z_{+}F\Phi^{s} \tag{6.31}
$$

and

$$
\mu_{+}^{m} = RT \ln c_{+}^{m} + z_{+}F\Phi^{m}, \tag{6.32}
$$

where $c_{+}$ is the concentration of positive ions in the solution. For simplicity, the symbols without superscript refer to the solution. Then the electrochemical potential of the mobile negative ion, which is the same ion in both phases, is given by equation 3.19,

$$
\mu_{-}^{s} = RT \ln c_{-} + z_{-}F\Phi^{s} + RT (\ln f_{-} - \frac{z_{-}}{z_{+}} \ln f_{+}) + RT (\ln a_{-}^{\theta} - \frac{z_{-}}{z_{+}} \ln a_{+}^{\theta}) \tag{6.33}
$$

and

$$
\mu_{-}^{m} = RT \ln c_{-}^{m} + z_{-}F\Phi^{m} + RT (\ln f_{-}^{m} - \frac{z_{-}}{z_{+}} \ln f_{+}^{m}) + RT (\ln a_{-}^{\theta,m} - \frac{z_{-}}{z_{+}} \ln a_{+}^{\theta,m}) \tag{6.34}
$$

where the superscript $\theta$ implies the secondary reference state. We use the same secondary reference states to define the chemical potential in both phases.

Equations 6.31 and 6.32 give

$$
F(\Phi^{s} - \Phi^{m}) = \frac{RT}{z_{+}} \ln ( \frac{c_{+}^{m}}{c_{+}} ). \tag{6.35}
$$

The same secondary reference state eliminates the terms involving them when equations 6.33 and 6.34 are substituted into equation 6.30. Equations 6.30, 6.33, and 6.34 then give

$$
F(\Phi^{s} - \Phi^{m}) = \frac{RT}{z_{-}} \ln ( \frac{c_{-}^{m}}{c_{-}} ) + \frac{RT}{z_{-}} \ln ( \frac{f_{-}^{m}}{f_{-}} ) - \frac{RT}{z_{+}} \ln ( \frac{f_{+}^{m}}{f_{+}} ). \tag{6.36}
$$

Elimination of the potential difference between equations 6.35 and 6.36 gives

$$
( \frac{c_{+}^{m}}{c_{+}} ) \frac{1}{z+} \mathcal{F} = ( \frac{c_{-}^{m}}{c_{-}} ) \frac{1}{z-} , \tag{6.37}
$$

where

$$
\mathcal{F} = ( \frac{f_{+}^{m}}{f_{+}} ) \frac{1}{z+} ( \frac{f_{-}^{m}}{f_{-}} )^{-} \frac{1}{z-} \tag{6.38}
$$

is an electrically neutral combination of activity coefficients in the two phases.

Electroneutrality of the two phases can be expressed as,

$$
z_{+}c_{+} + z_{-}c_{-} = 0 \tag{6.39}
$$

and

$$
z_{+}c_{+}^{m} + z_{-}c_{-}^{m} + z_{-}^{b}c_{-}^{b} = 0. \tag{6.40}
$$

The ionic species in the solution phase is represented by $(M^{z_{+}} )_{\nu_{+}} (X^{z_{-}} )_{\nu_{-}}$ , where

$$
z_{+}\nu_{+} + z_{-}\nu_{-} = 0. \tag{6.41}
$$

Combination of equations 6.37 and 6.39 through 6.41 yields

$$
f_{m}^{-} \frac{1}{\nu+} W^{-} \frac{\nu-}{\nu+} + W = -Q, \tag{6.42}
$$

where $f_{m}$ is the mean molar activity coefficient of the ions in the membrane divided by that in the solution phase,

$$
f_{m} = ( \frac{f_{+}^{m}}{f_{+}} )^{\nu_{+}}( \frac{f_{-}^{m}}{f_{-}} )^{\nu_{-}}, \tag{6.43}
$$

W is the ratio of the coion concentration in the membrane and in the electrolytic solution,

$$
W = \frac{c_{-}^{m}}{c_{-}} , \tag{6.44}
$$

and $Q$ is the ratio of charge densities in the membrane and in the electrolytic solution concentration.

$$
Q = \frac{z_{-}^{b}c_{-}^{b}}{z_{+}c_{+}} . \tag{6.45}
$$

Equation 6.42 is our main result. It enables calculation of the concentration of the coions in the membrane as a function of the charge on the membrane and concentration of the external electrolytic solution. It is interesting that the solution to the problem is given by a relatively simple relationship between three dimensionless quantities. $Q$ is negative, reflecting the fact that our membrane is negatively charged. If we assume $f_{m} = 1$, that is, the activity coefficients in the membrane and the electrolytic solution are identical (they need not be unity), then one can assume a value for W and calculate the corresponding $Q$. Results for the $cases_{\nu_{+}}^{\nu_{-}} =_{2}^{1}$ , 1, and 2 are plotted in Figure 6.3. The concentration of the counterion in the membrane is readily obtained using equation 6.40.

In our discussion thus far, the charge density in the membrane is equal to $Fz_{-}^{b}c_{-}^{b}$. This is obtained if the membrane is completely ionized. The extent of ionization in polymers is, however, affected by coulombic repulsion along the polymer backbone. In highly charged systems, this repulsion results in partial ionization, that is, a significant number of counterions stay in close proximity to the bound ions. This phenomenon is sometimes called counterion condensation.[23] In this case, $c_{-}^{b}$ must be interpreted as the effective charge concentration within the membrane. The dilute charged membrane is similar to semiconducting solids discussed in Chapter 23, where it is assumed that the charged moieties are ionized.

If $c_{-}^{b}$ is determined independently, measurement of $c_{+}^{m}$ as a function of $c_{+}$ (e.g., by titration of the coions in the membrane) yields the activity coefficient in the equilibrated membrane relative to the external solution. Equation 6.42 can be used with experimentally determined values of W as a function of $Q$ to yield $f_{m}$. The mean molal activity coefficient of the electrolyte can be calculated if it has been characterized (e.g., Tables 4.1 to 4.3, and Figures 4.2 and 4.3) or measured using the approach described in Section 4.6. It is useful to recall that the secondary reference state for the activity coefficients is generally taken to be an infinitely dilute electrolytic solution.

![Figure 6.3: Dependence of the coion and counterion concentrations in the membrane on concentration of the electrolytic solution for different values of v-/v+. Ion concentrations in the membrane are normalized by the charge concentration within the membrane, assumed to be negatively charged. fm has been taken to be unity.](images/Figure_6_3.png)

The potential difference measured between the two equilibrated phases with a reference electrode reversible to one of the mobile ions is zero. It is thus unrelated to the quasi-electrostatic potential difference between the phases, ($\Phi^{s} - \Phi^{m}$), which is clearly nonzero. Measurement of the coion concentration in the membrane in conjunction with equation 6.35 enables measurement of ($\Phi^{s} - \Phi^{m}$).

Finally, membranes with positive bound charges can be treated analogously; the coions will now be positive, and excluded as in Figure 6.3, and the counterions will be negative.

## PROBLEMS

6.1 Treat the potential of the cell $\alpha \beta \delta \epsilon \alpha'$ Pt(s), HCl in transition $KNO_{3}$ K(Hg) Pt(s).

$H_{2}(g) H_{2}O$ region in $H_{2}O$

(a) Express the cell potential in terms of chemical potentials and electrochemical potentials of species (except electrons) in the various phases, by means of an equilibrium relationship for each electrode and definitions of chemical potentials of neutral components.

(b) Discuss briefly how to treat the junction region by means of equation 2.66 or 2.68.

(c) What is the expression for the standard cell potential, and what is its value?

(d) Re-express the result of part (a), using the quasi-electrostatic potential. Be sure to specify the reference ion in defining the quasi-electrostatic potential.

(e) State the Nernst equation for this cell.

(f) Solutions $\beta$ and $\delta$ each have $0.1\,\text{mol/kg}$ electrolyte concentrations. Obtain a numerical estimate of any activity coefficient combination appearing in the result for part (d). State separately the contribution due to the Debye-Hückel term and that due to terms beyond the Debye-Hückel term.

(g) Would you expect the magnitude of the liquid-junction potential appearing in the result of part (d) to be (choose one): (i) about $2\,\text{mV}$, (ii) about $10\,\text{mV}$, or (iii) about $30\,\text{mV}$?

6.2 Deposition of copper on an electrode of extended surface area is used to remove cupric ions from dilute aqueous waste solutions containing sodium sulfate and sulfuric acid as supporting electrolytes. If the electrode at the stream exit can be maintained at -$0.25\,\text{V}$ relative to a normal calomel electrode without excessive hydrogen evolution, what is the minimum concentration of copper to which the exit stream can be reduced? Express your answer also in mg/liter. (The molar mass of copper is $63.5\,\text{g/mol}$.) You can use Nernst equations and neglect liquid-junction potentials and activity-coefficient corrections.

6.3 Estimate as accurately as possible the potential of the cell $2\,\text{M}$ $FeCl_{3}$ Fe $2\,\text{M}$ $FeCl_{2}$ Membrane $0.5\,\text{M}$ $FeCl_{2}$ Inert in $H_{2}O$ in $H_{2}O$ graphite.

Show all terms you can symbolically. Some parameters may be hard to estimate, but the terms in which they appear may be small. Make the best effort you can to estimate the total cell potential numerically without spending too much time getting accurate parameter values.

6.4 For the cell $\alpha \beta \delta \epsilon \lambda \phi \alpha'$ Pt(s) Hg(l) $Hg_{2}Cl_{2}(s)$ KCl saturated transition Hg ions in Hg(l) Pt(s), in $H_{2}O$ region $4\,\text{M}$ NaCl soln Reaction $FU^{\theta} U^{\theta}$ (V)

1. $Hg_{2}^{2+} \rightarrow 2Hg^{2+} + 2e^{-}_{2}^{1} \mu_{H_{2}}^{*} -_{2}^{1} RT ln \lambda_{Hg_{2}^{2+}}^{\theta} + RT ln \lambda_{Hg^{2+}}^{\theta} /\lambda_{H^{+}}^{\theta}$ 0.920

2. Hg $\rightarrow Hg^{2+} + 2e^{-}_{2}^{1} \mu_{H_{2}}^{*} -_{2}^{1} \mu_{Hg}^{0} +_{2}^{1} RT ln \lambda_{Hg^{2+}}^{\theta} /(\lambda_{H^{+}}^{\theta} )^{2}$ 0.8545 3. 2Hg $\rightarrow Hg_{2}^{2+} + 2e^{-}_{2}^{1} \mu_{H_{2}}^{*} - \mu_{Hg}^{0} +_{2}^{1} RT ln \lambda_{Hg_{2}^{2+}}^{\theta} /(\lambda_{H^{+}}^{\theta} )^{2}$ 0.789

4. Hg $+ 2Cl^{-} \rightarrow HgCl_{2} + 2e^{-}_{2}^{1} \mu_{H_{2}}^{*} -_{2}^{1} \mu_{Hg}^{0} - RT ln \lambda_{Cl^{-}}^{\theta} +_{2}^{1} RT ln \lambda_{HgCl_{2}}^{\theta} /(\lambda_{H^{+}}^{\theta} )^{2}$ 0.4768

5. Hg $+ 3Cl^{-} \rightarrow HgCl_{3}^{-} + 2e^{-}_{2}^{1} \mu_{H_{2}}^{*} -_{2}^{1} \mu_{Hg}^{0} -_{2}^{3} RT ln \lambda_{Cl^{-}}^{\theta} +_{2}^{1} RT ln \lambda_{HgCl_{3}^{2-}}^{\theta} /(\lambda_{H^{+}}^{\theta} )^{2}$ 0.4434

6. Hg $+ 4Cl^{-} \rightarrow HgCl_{4}^{2-} + 2e^{-}_{2}^{1} \mu_{H_{2}}^{*} -_{2}^{1} \mu_{Hg}^{0} -$ 2RT $ln \lambda_{Cl^{-}}^{\theta} +_{2}^{1} RT ln \lambda_{HgCl_{4}^{2-}}^{\theta} /(\lambda_{H^{+}}^{\theta} )^{2}$ 0.4138

7. $Hg_{2}^{2+} + 6Cl^{-} \rightarrow 2HgCl_{3}^{-} + 2e^{-}_{2}^{1} \mu_{H_{2}}^{*} -_{2}^{1} RT ln \lambda_{Hg_{2}^{2+}}^{\theta} (\lambda_{H^{+}}^{\theta} )^{2} - RT ln (\lambda_{Cl^{-}}^{\theta} )^{3}/\lambda_{HgCl_{3}^{-}}^{\theta}$ 0.09787

8. $Hg_{2}^{2+} + 8Cl^{-} \rightarrow 2HgCl_{4}^{2-} + 2e^{-}_{2}^{1} \mu_{H_{2}}^{*} -_{2}^{1} RT ln \lambda_{Hg_{2}^{2+}}^{\theta} (\lambda_{H^{+}}^{\theta} )^{2} - RT ln (\lambda_{Cl^{-}}^{\theta} )^{4}/\lambda_{HgCl_{4}^{2-}}^{\theta}$ 0.03852 the potential of the right electrode is maintained at -$0.1\,\text{V}$ relative to the left electrode. Estimate numerical values for the total mercury concentration and its distribution among the principal mercury species present if the system is essentially at equilibrium and the standard electrode potentials for a number of mercury species in chloride solution are given in the preceding table. The saturated KCl solution can be taken to be $4.17\,\text{M}$. Ignore activity-coefficient and liquid-junction-potential corrections in your calculations.

6.5 For the cell of Problem 6.4, obtain a numerical estimate of the liquid-junction potential. Again, you may take all activity coefficients to be unity.

$6.6\,\text{A}$ cell for the production of $Cl_{2}$ and NaOH could be represented as follows:

$\alpha \beta \delta \alpha'$ Pt(s) NaOH in transition NaCl in Pt(s) .

$H_{2}(g) H_{2}O$ region $H_{2}O Cl_{2}(g)$ $2.8\,\text{mol/kg}$ $3.2\,\text{mol/kg}$ Obtain an expression for the open-circuit cell potential in terms of chemical potentials and electrochemical potentials of specified species in specified phases. Identify an expression for the standard cell potential, and obtain a numerical value for this quantity.

6.7 For the cell of Problem 6.6, obtain the Nernst equation for the open-circuit potential of the cell.

6.8 For the cell of Problem 6.6, estimate a numerical value for the liquid-junction potential. Make sure that your method and assumptions are clear.

6.9 At a point in the transition region of the cell of Problem 6.6, the NaOH molality is $2.5\,\text{mol/kg}$, and the NaCl molality is $0.2\,\text{mol/kg}$. Explain, with formulas, how you would evaluate the relevant activity coefficients of the solutes and the osmotic coefficient of the solvent. Record numerical values for substantially all the parameters you would use in the evaluation. However, you need not actually perform the calculations.

6.10 What would be good reference electrodes to use (not gas electrodes such as $Cl_{2}$ or $H_{2}$) to probe the potential in the solution on each side of the cell in Problem 6.6?

$6.11\,\text{A}$ $0.1\,\text{mol/kg}$ KOH solution is used to absorb carbon dioxide from an air stream in a packed column. Before the fluid leaves the bottom of the column, essentially all of the KOH is converted to $KHCO_{3}$. Estimate the electrostatic potential of the liquid at the top of the column relative to the liquid at the bottom. Where did the $H$ come from in the $KHCO_{3}?$ Assume dilute solutions and the absence of current flow. The temperature is $25^\circ\text{C}$.

6.12 One region of an electrochemical cell contains $0.2\,\text{mol/kg}$ HCl in $H_{2}O$. A second region contains $0.1\,\text{mol/kg}$ HCl in $H_{2}O$. The less dense solution is placed above the more dense solution in a vertical tube, and the two solutions are allowed to diffuse into each other. Each solution has immersed within it a silver-silver chloride electrode and a hydrogen electrode-a total of four electrodes (see Figure 6.4). Calculate, to the best of your ability, the activity coefficient $\gamma_{\pm}$ of HCl in each solution. Show your work.

6.13 Treat the potential difference of the two cells each comprised of one hydrogen electrode and one Ag-AgCl electrode in a solution of essentially uniform composition. That is, with reference to Figure 6.4, calculate numerical values for $U_{4} - U_{2}$ and also $U_{3} - U_{1}$.

6.14 Consider the junction between the two solutions (see Figure 6.4).

(a) Would you expect the electrostatic potential to be more positive in the $0.1\,\text{mol/kg}$ solution or in the $0.2\,\text{mol/kg}$ solution?

(b) Describe qualitatively the mechanism by which this electrostatic difference between the two solutions is established.

(c) Would a different numerical value result for this potential difference if the junction were formed by steady-state diffusion across a porous glass plug instead of by transient diffusion in an unrestricted manner? Explain.

![Figure 6.4: Four electrodes in a cell with a liquid junction.](images/Figure_6_4.png)

6.15 Treat the potential difference $U_{2} - U_{1}$ between the two hydrogen electrodes in the cell of Problem 6.12. Obtain a numerical value. Summarize the potentials of the four electrodes by giving numerical values for electrodes 2, 3, and 4, all referred to electrode 1. (The result of Problem 6.13 is also needed for this summary.)

6.16 What equation would you try to solve for the concentration profile in the junction region in the cell of Problem 6.12? What numerical value(s) might be appropriate for any physical properties appearing in this equation? (You may need to study Chapter 11 or 17 for this part of the problem.)

After having determined the concentration profile, what equation would you try to solve for the profile of the electrostatic potential in the junction region? What numerical value(s) would you use for any physical properties appearing in this equation? How might you go about determining a distribution of electric charge within the junction region, after having determined both the concentration and potential profile?

## NOTATION

- $a_{i}$ relative activity of species $i$

- $a_{i}^{\theta}$ property expressing secondary reference state, $\text{liter/mol}$

- $c_{i}$ molar concentration of species $i$, $\text{mol/liter}$

- $D_{i}$ diffusion coefficient of species $i, cm^{2}/s$

- $f_{i}$ molar activity coefficient of species $i$

- $F$ Faraday’s constant, 96,$487\,\text{C}$/mol

- $i$ current density, $A/cm^{2}$

- $L$ thickness of restricted-diffusion junction, $\text{cm}$

- $p_{i}$ partial pressure or fugacity of species $i$, $\text{bar}$

- $R$ universal gas constant, $8.3143\,\text{J/mol}$\cdot $K$

- $t_{i}^{0}$ transference number of species $i$ with respect to the velocity of species 0

- $T$ absolute temperature, $K$

- $u_{i}$ mobility of species $i, cm^{2}\cdot mol/J\cdot s$

- $U$ open-circuit cell potential, $V$

- $U^{\theta}$ standard cell potential, $V$

- $x$ distance, $\text{cm}$

- $z_{i}$ charge number of species $i$

- $\kappa$ conductivity, $\text{S/cm}$

- $\lambda_{i}$ absolute activity of species $i$

- $\lambda_{i}^{\theta}$ property expressing secondary reference state, $\text{kg/mol}$

- $\mu_{i}$ electrochemical potential of species $i$, $\text{J/mol}$

- $\rho_{0}$ density of pure solvent, $g/cm^{3}$

- $\Phi$ electric potential, $V$

## REFERENCES

1. Paul $B$ Taylor. “Electromotive Force of the Cell With Transference and Theory of Interdiffusion of Electrolytes,” Journal of Physical Chemistry, 31 (1927), 1478-1500.

2. Duncan A MacInnes. The Principles of Electrochemistry (New York: Dover, 1961).

3. Carl Wagner, “The Electromotive Force of Galvanic Cells Involving Phases of Locally Variable Composition,” Advances in Electrochemistry and Electrochemical Engineering, 4 (1966), 1-46.

4. William $H$. Smyrl and John Newman, “Potentials of Cells with Liquid Junctions,” Journal of Physical Chemistry, 72 (1968), 4660-4671.

5. P. Henderson, “Zur Thermodynamik der Flüssigkeitsketten,” Zeitschrift für physikalische Chemie, 59 (1907), 118-127.

6. P. Henderson, “Zur Thermodynamik der Flüssigkeitsketten,” Zeitschrift für physikalische Chemie, 63 (1908), 325-345.

7. Max Planck, “Ueber die Erregung von Electricität und Wärme in Electrolyten,” Annalen der Physik und Chemie, NF, 39 (1890), 161-186.

8. Max Planck, “Ueber die Potentialdifferenz Zwischen Zwei Verdünnten Lösungen Binärer Electrolyte,” Annalen der Physik und Chemie, NF, 40 (1890), 561-576.

9. David $E$. Goldman, “Potential, Impedance, and Rectification in Membranes,” Journal of General Physiology, 27 (1943), 37-60.

10. $D$. Allen Zelman, “An Analysis of the Constant Field Equation,” Journal of Theoretical Biology, 18 (1968), 396-398.

11. $F$. Shedlovsky and $D$. A. MacInnes, Journal of the American Chemical Society, 59 (1937), 503.

12. J. $B$. Chloupek, $V. Z$. Kanes, and $B$. A. Danesova, Collection of Czechoslovak Chemical Communications, 5 (1933), 469, 527.

13. $E$. A. Guggenheim and A. Unmack, Kongelige Danske videnskabernes selskab, Matematisk-Fysiske Meddelelser, 10 (14) (1931), 1.

14. $D$. C. Grahame and J. $I$. Cummings, Office of Naval Research Technical Report 5, 1950.

15. $N$. P. Finkelstein and $E. T$. Verdier, “Liquid Junction Potentials at Mixed Electrolyte Salt Bridges” Transactions of the Faraday Society, 53 (1957), 1618.

16. $D$. A. MacInnes and $L. G$. Longsworth, “The Potentials of Galvanic Cells with Liquid Junctions,” Cold Spring Harbor Symposia on Quantitative Biology, 4 (1936), 18-25.

17. $M$. Spiro, “The Calculation of Potentials Across Liquid Junctions of Uniform Ionic Strength,” Electrochimica Acta, 11 (1966), 569-580.

18. $G$. J. Hills, “Membrane electrodes,” in David J. $G$. Ives and George J. Janz, eds., Reference Electrodes (New York: Academic, 1961), pp. 411-432.

19. $R. G$. Bates, “The glass electrode,” in David J. $G$. Ives and George J. Janz, eds., Reference Electrodes (New York: Academic, 1961), pp. 231-269.

20. George Eisenman, ed., Glass Electrodes for Hydrogen and Other Cations (New York: Marcel Dekker, 1967).

21. Kenneth $S$. Cole, Membranes, Ions and Impulses (Berkeley: University of California Press, 1968).

22. J. Walter Woodbury, Stephen $H$. White, Michael C. Mackey, William $L$. Hardy, and David $B$. Chang, “Bioelectrochemistry,” in Henry Eyring, ed., Physical Chemistry, An Advanced Treatise, Vol. IXB (New York: Academic, 1970), pp. 903-983.

23. $G. S$. Manning, “Limiting Laws and Counterion Condensation in Polyelectrolyte Solutions II. Self-diffusion of the Small Ions,” Journal of Chemical Physics, 51 (1969), 934-938.

## PART B

ELECTRODE KINETICS AND OTHER INTERFACIAL PHENOMENA The second major area of fundamental electrochemistry necessary in the analysis of electrochemical systems is a knowledge of what goes on at the interface. This part deals with various aspects of this area of electrochemistry, in particular, with models of the structure of the double layer and with the kinetics of electrode processes. Finally, it deals with electrokinetic and electrocapillary phenomena; although these frequently can be ignored in the analysis of electrochemical systems, they are fundamental parts of electrochemistry and colloid chemistry.
