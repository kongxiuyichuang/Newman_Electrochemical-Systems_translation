# Chapter 14: Transport Properties

TRANSPORT PROPERTIES

## 14.1 INFINITELY DILUTE SOLUTIONS

In infinitely dilute solutions, there is one diffusion coefficient $D_{i}$ for each solute species. This transport property describes interaction between this species and the solvent. The properties of aqueous solutions were reviewed in Section 11.7, where it was indicated that the mobility $u_{i}$ is related to the diffusion coefficient by the Nernst-Einstein relation 11.41.

## 14.2 SOLUTIONS OF A SINGLE SALT

Sections 12.2 and 12.4 indicate that the solutions of a single salt are characterized by three transport properties: the conductivity $\kappa$, the diffusion coefficient $D$, and the transference number $t_{+}^{0}$. These can be measured as functions of the concentration as well as the temperature, as reviewed by Robinson and Stokes.[1] The conductivity is commonly measured in terms of the alternating current resistance between two electrodes placed in the solution. The Hittorf method of measuring transference numbers involves the determination of the concentration changes near the anode and the cathode when a current is passed. The moving-boundary method, generally regarded as being more accurate than the Hittorf method, measures the rate of movement of the boundary between, say, solutions of $NH_{4}NO_{3}$ and $AgNO_{3}$ when a current is passed through that boundary.[2] Diffusion coefficients can be measured by following the concentration changes across a porous glass diaphragm. Also, accurate results can be obtained by measuring optically the concentration changes that take place when two solutions of different concentration are placed in contact with each other. This can be done either at very short times, in which case the initial boundary should be sharp, or at very long times[3] with the diffusion taking place in a restricted space about $7\,\text{cm}$ high.

Over the years, a surprisingly large amount of data has been taken on the transport properties of solutions of single salts. Landolt-Börnstein[4] is a good source of conductivity data, and Kaimakov and Varshavskaya[5] have searched the literature for transference numbers. Robinson and Stokes[1] have compiled data on diffusion coefficients and activity coefficients, and Chapman and Newman[6] have collected data for a number of systems.

The conductivity, diffusion coefficient, and transference number represent three quite different transport properties. We might hope to find a more unified treatment by dealing with the equivalent transport coefficients $\mathcal{D}_{0+}, \mathcal{D}_{0-}$, and $\mathcal{D}_{+-}$ defined by equation 12.1. These can be obtained from the measured values of $\kappa, D$, and $t_{+}^{0}$ by solving equations 12.10, 12.11, and 12.23:

$$
\mathcal{D}_{0-} = \frac{z_{+}}{z_{+} - z_{-}} \frac{\mathcal{D}}{t_{+}^{0}} , \tag{14.1}
$$

$$
\mathcal{D}_{0+} = \frac{-z_{-}}{z_{+} - z_{-}} \frac{\mathcal{D}}{1 - t_{+}^{0}} , \tag{14.2}
$$

$$
\frac{1}{\mathcal{D}_{+-}} = \frac{z_{+}z_{-}c_{T}F^{2}}{RT\kappa} - \frac{z_{+} - z_{-}}{z_{+}\nu_{+}} \frac{c_{0}t_{+}t_{-}^{0}}{c\mathcal{D}} . \tag{14.3}
$$

We see that first we need to determine $\mathcal{D}$ from $D$ according to equation 12.12:

$$
D = \mathcal{D} \frac{c_{T}}{c_{0}} (1 + \frac{d\ln \gamma_{+-}}{d\ln m} ), \tag{14.4}
$$

which requires a knowledge of the activity coefficient (see Problem 2.1).

These are more than 30 binary systems[3] with sufficient data to justify calculating values of $\mathcal{D}_{ij}$. Figure 14.1 shows the multicomponent diffusion coefficients of KCl in water at $25^\circ\text{C}$. We may note that the coefficients for interactions of the ions with the solvent are reasonably constant, while that for ion-ion interactions shows roughly a square-root-of-concentration dependence characteristic of the On this basis, we define a function $G$:

![Figure 14.1: Multicomponent diffusion coefficients of KC1-H2O at 25 C.](images/Figure_14_1.png)

$$
G = \frac{z_{+}\mathcal{D}_{0+} - z_{-}\mathcal{D}_{0-}}{\mathcal{D}_{+-}} \frac{\sqrt{c}}{c_{0}} \frac{1 + \sqrt{q}}{z_{+}^{2}z_{-}^{2}q} ( \frac{z_{+}\nu_{+}}{z_{+} - z_{-}} )^{1/2}T^{3/2}, \tag{14.5}
$$

where

$$
q = \frac{-z_{+}z_{-}}{z_{+} - z_{-}} \frac{\lambda_{+}^{0} + \lambda_{-}^{0}}{z_{+}\lambda_{+}^{0} - z_{-}\lambda_{-}^{0}} , \tag{14.6}
$$

and $\lambda_{i}^{0}$ is the ionic equivalent conductance at infinite dilution. The quantity $G$ is essentially $√c/\mathcal{D}_{+-}$, the other factors being based on the theory for dilute solutions. Figure 14.2 shows some calculated $G$ values for several chloride systems. For electrostatic ionic interactions, with neglect of electrophoresis, the limiting value for dilute solutions would be about 2860. We see that this value appears to be more characteristic of concentrated solutions.

Figure 14.3 shows $\mathcal{D}_{0-}$ values for several chloride solutions and accentuates the concentration dependence relative to the logarithmic scale used in Figure 14.1. The behavior definitely depends on the nature of the counterion. We might think that multiplication by a viscosity factor would help (see equation 11.51). The reader can judge from Figure 14.4.

Figures 14.5 and 14.6 show the dependence on temperature. To a first approximation, the temperature dependence is given by the temperature dependence of the limiting value $\mathcal{D}_{0i}^{0}$ as $c$ approaches zero.

![Figure 14.2: Empirical function G for various systems.](images/Figure_14_2.png)

![Figure 14.3: Diffusion coefficient of chloride ion in various aqueous solutions at 25 C.](images/Figure_14_3.png)

## 14.3 MIXTURES OF POLYMERS AND SALTS

Salts dissolve in polymers such as poly(ethylene oxide) (PEO), as discussed in Section 2.9.[7,8] One can either mix the salt with a PEO homopolymer to get a homogeneous mixture that is analogous to classical electrolytes or one could mix the salt with a block copolymer. A diblock copolymer is a molecule wherein two chemically dissimilar chains are covalently bonded to each other. Polymers are usually immiscible in each other. The presence of the covalent bond restricts the phase separation to molecular length scales. An example of a block copolymer is a polystyrene-block-poly(ethylene oxide) (SEO) copolymer.[9] If the molar masses of the polystyrene (PS) and PEO blocks are roughly equal, one obtains alternating PS-rich and PEO-rich lamellae. Mixing salt into such copolymers results in salt-free PS-rich lamellae that are nonconducting but mechanically rigid, and salt-containing PEO-rich lamellae. Ion transport is facilitated by soft polymers such as PEO. In SEO-based electrolytes, the PS-rich domains provide mechanical rigidity while the PEO-rich lamellae provide avenues for ion transport. Schematics of homopolymer and block copolymer electrolytes are shown in Figure 14.7. Also shown in the figure is an electron micrograph of a block copolymer electrolyte.

Sections 12.2 and 12.4 are applicable to these mixtures, and they are also characterized by a thermodynamic factor and three transport properties, $\kappa, D$, and $t_{+}^{0}$. We first discuss characterization of homogeneous electrolytes comprising mixtures of PEO (molar mass $= 5\,\text{kg/mol}$) and lithium bis(trifluoromethanesulfonyl) imide (LiTFSI). This is followed by a discussion of characterization of composite electrolytes such as SEO mixed with LiTFSI. The dependence of $\kappa$ and $D$ on $m$ is shown in Figure 14.8a and $b$. The thermodynamic factor and $t_{+}^{0}$ are measured using a combination of experiments.[10,11] One of these experiments comprises placing an electrolyte film between two lithium foils, applying small constant potential, $\Phi_{ss}$, across the foils and measuring the time dependence of the current density. The current density data can be used to determine $t_{+,id}$, the approximate transference number based on the assumption of an ideal, dilute electrolyte, using equation 12.49. The measured dependence of $t_{+}^{0}, D, t_{+,id}$, and $U$ on $m (U$ versus $m$ data are shown in Figure 2.2) can be used to determine the transference number using the following equation,

![Figure 14.4: Diffusion coefficient of chloride ion with a viscosity factor.](images/Figure_14_4.png)

![Figure 14.5: Lithium ion diffusion coefficient in lithium chloride solutions at various temperatures.](images/Figure_14_5.png)

$$
t_{+}^{0} = 1 + ( \frac{1}{t_{+,id}} - 1) \frac{z_{+}\nu_{+}FDc}{\kappa} ( \frac{d\ln m}{dU} ). \tag{14.7}
$$

![Figure 14.6: Chloride ion diffusion coefficient in lithium chloride solutions at various temperatures.](images/Figure_14_6.png)

![Figure 14.7: Chemical formulae and schematic depictions of (a) homopolymer and (b) block copolymer electrolytes. The arrows in (a) and (b) represent one of the possible pathways for salt diffusion in the homopolymer and block copolymer electrolytes, respectively. In the block copolymer, diffusion is limited to the bright phase. (c) An electron micrograph of a block copolymer electrolyte: polystyrene-b-poly(ethylene oxide) with a lithium salt. The conducting domains appear bright in the micrograph.](images/Figure_14_7.png)

Equation 14.7 is derived by combining equations 2.119, 12.41, 12.48, and 12.49. Properties of the mixture are shown in Figure 14.8. The dependence of $t_{+,id}$ and $t_{+}^{0}$ on $m$ is shown in Figure 14.8c. There is a marked difference between $t_{+}^{0}$ and $t_{+,id}$, indicating that the assumption of ideality does not apply to PEO/LiTFSI mixtures. The dependence of $t_{+}^{0}$ on $m$ is characterized by two maxima separated by a sharp minimum; $t_{+}^{0}$ is even negative in the vicinity of the minimum. In contrast, the dependence of $t_{+,id}$ on $m$ is characterized by one shallow minimum with no negative values.

Knowledge of $t_{+}^{0}$ enables determination of the thermodynamic factor with the equation

$$
(1 + \frac{d\ln \gamma_{\pm}}{d\ln m} ) = - \frac{F}{2RT(1 - t_{+}^{0})} ( \frac{dU}{d\ln m} ), \tag{14.8}
$$

![Figure 14.8: Complete characterization of ion transport in a polymer electrolyte (PEO/LiTFSI) at 90 C. (a) Conductivity, \kappa; (b) salt diffusion coefficient, D; (c) cation transference number, t+0; and (d) the thermodynamic factor as a function of molality, m. The approximate transference number based on the assumption of an ideal](images/Figure_14_8.png)

electrolyte, $t_{+,id}$, is also shown in (c).

which is obtained by rewriting equation 2.119. Figure 14.8d is a plot of the thermodynamic factor versus $m$. The fact that the thermodynamic factor of PEO/LiTFSI mixtures deviates from unity is another indication that the system is nonideal.

The Stefan-Maxwell diffusion coefficients, $\mathcal{D}_{ij}$, of PEO/LiTFSI can be calculated from the data in Figure 14.8 using equations 14.1 through 14.4, and the results are given in Figure 14.9. The data in this figure should be contrasted with the $\mathcal{D}_{ij}$ versus concentration curves for KCl/water solutions shown in Figure 14.1. The simplest of the PEO/LiTFSI Stefan-Maxwell diffusion coefficients, $\mathcal{D}_{0+}$ is a decaying function of salt concentration (or molality). This is qualitatively similar to the dependence of $\mathcal{D}_{0+}$ on salt concentration of KCl/water mixtures. The plots of $\mathcal{D}_{0-}$ and $\mathcal{D}_{+-}$ versus $m$ of PEO/LiTFSI are qualitatively different from the corresponding plots of KCl/water mixtures. In particular, there are concentration ranges over which the diffusion coefficients are negative, separated from a range where the diffusion coefficients are positive. The singularities are poles: $\mathcal{D}_{0-}$ approaches $+\infty$ as $t_{+}^{0}$ approaches 0 from one side, and $\mathcal{D}_{0-}$ approaches $-\infty$ as $t_{+}^{0}$ approaches 0 from the other side. For example, $\mathcal{D}_{0-}$ swings from $+\infty$ to $-\infty$ as salt concentration changes from $m = (2.967 - \delta)$ to ($2.967 + \delta$) mol/kg, where $\delta$ is infinitesimally small. Similar swings are seen in $\mathcal{D}_{+-}$. Singularities in $\mathcal{D}_{ij}$ occur when the denominators of equations 14.1 to 14.3 approach zero. In the vicinity of singularities, when a particular $\mathcal{D}_{ij}$ is large, transport is governed by the other relevant Stefan-Maxwell diffusion coefficients; $\mathcal{D}_{ij}$ appear in the denominator of the right side of equation 12.1. For example, in the vicinity of $m = 2.73\,\text{mol/kg}$ where $\mathcal{D}_{0-}$ approaches either $+\infty$ or $-\infty$, the flux of the anion is entirely determined by the magnitude and sign of $\mathcal{D}_{+-.}$ In Figure 14.9d, we plot $1/\mathcal{D}_{0-}$ and $1/\mathcal{D}_{+-}$ versus $m$ for PEO/LiTFSI. These plots are significantly simpler than plots of $\mathcal{D}_{0-}$ and $\mathcal{D}_{+-}$ versus $m$ (Figure 14.9b and $c$). In cases where poles are obtained in $\mathcal{D}_{ij}$ versus salt concentration plots, it is preferable to change the ordinate to $1/\mathcal{D}_{ij}$. Thus, in Figure 14.9d, the plotted quantities pass through zero only when $t_{+}^{0}$ passes through zero in Figure 14.8.

![Figure 14.9: (a-c) Stefan-Maxwell diffusion coefficients of PEO/LiTFSI electrolytes as a function of molality. (d) Reciprocal of the Stefan-Maxwell diffusion coefficients in (b) and (c) as a function of molality.](images/Figure_14_9.png)

The inescapable physical implication of negative transference numbers is that LiTFSI does not dissociate only into $Li^{+}$ and $TFSI^{-}$ ions that migrate independently under the influence of the applied electric field. When $t_{+}^{0}$ is negative, it implies that when a field is applied to an electrolyte with uniform composition, both the $Li^{+}$ and $TFSI^{-}$ are driven to the positive electrode. This, in turn, may imply the presence of a multitude of charged clusters in the electrolyte. If, for example, there are three species in solution, $Li^{+}, TFSI^{-}$, and $[Li(TFSI)_{2}]^{-}$, then a negative transference number would arise if the dominant mobile species are $TFSI^{-}$ and $[Li(TFSI)_{2}]^{-}$ (the $Li^{+}$ ions are not as mobile due to specific interactions between the ions and ether oxygens in the PEO). The Stefan-Maxwell diffusion coefficient $\mathcal{D}_{ij}$ quantifies the frictional interactions between all manifestations of species $i$ and $j$ in the electrolyte, including free ions and clusters. A powerful attribute of the Stefan-Maxwell formalism is that it averages over the interactions in the entire solution, regardless of the nature of the associations that underlie the averaged behavior. A limitation of the Stefan-Maxwell formalism is that it does not provide direct information on the nature of the associations that underlie the measured averages. For example, the negative transference numbers in these electrolytes may arise due to the presence of $[Li(TFSI)_{2}]^{-}$ or $[Li_{2}(TFSI)_{3}]^{-}$ or some other negatively charged cluster. Such information must be provided by other independent experiments (e.g., spectroscopic experiments like Raman or nuclear magnetic resonance (NMR)). (Compare Section 4.7.)

Measurement of $\kappa, D, t_{+}^{0}$, and the thermodynamic factor of electrolytes enables predictions of the kind shown in Figures 14.10 through 14.12 (taken from Ref. [12]). Consider the passage of a steady current density $i_{ss}$ through a PEO/LiTFSI electrolyte of a given average molality ($m_{av}$) and thickness $L$, placed between two lithium electrodes. This scenario is discussed in Section 12.6. The salt concentration profile, m(x), in the electrolyte can be calculated using equation 12.40 since D(m), $t_{-}^{0}(m)$, and $c_{0}(m)$ are known. Similarly, the potential profile, $\Phi(x)$, in the electrolyte can be calculated using equation 12.44 since Ne(m) and $\kappa(m)$ are known. It is important to note that this potential is not the electrostatic potential. It is the potential of an electrode at open-circuit relative to a similar electrode at a fixed point in the electrolyte, as discussed in Sections 3.4 (see Figure 3.7) and 12.4. The same reaction, $Li_{(s)} \rightleftharpoons Li^{+} + e^{-}$, occurs on both electrodes. Results for salt concentration and potential profiles obtained for selected $m_{av}$ values as a function of increasing $i_{ss}$ are shown in Figures 14.10 and 14.11. At low current densities, the variation of salt concentration is small, and the transport properties are nearly constant. It is therefore not surprising that the concentration and potential profiles are linear at $i_{ss}L = 0.001\,\text{mA/cm}$. In this case, the results are similar to the simple model described in Section 11.8. Deviations from linearity can be seen at the intermediate current density ($i_{ss}L = 0.01\,\text{mA/cm}$). At high current density ($i_{ss}L = 0.04\,\text{mA/cm}$), the profiles are highly nonlinear. The steep molality and potential gradients seen in Figures 14.10c and 14.11c occur in the range $m = 3$ to $4\,\text{mol/kg}$, where $t_{+}^{0}$ is negative and $\mathcal{D}_{0-}$ exhibits singularities.

The potential difference, $\Phi_{ss}$, required to maintain a steady $dc$ current $i_{ss}$ across an electrolyte of thickness $L$ can readily be measured for PEO/LiTFSI electrolytes using a potentiostat. Ordinarily $\Phi_{ss}/L$ is taken to be the potential gradient. Figure 14.11 shows that this is true only in the small-current limit ($i_{ss}L = 0.001\,\text{mA/cm}$). At higher current densities, the potential gradient in the electrolyte deviates significantly from $\Phi_{ss}/L$, as seen in Figure 14.11b and $c$. The dependence of the driving force for current, $\Phi_{ss}/L$, in $500-\mu m$ thick PEO/LiTFSI electrolytes as a function of the average electrolyte molality $m_{av}$ is shown in Figure 14.12 (molality is dependent on position under an electric field). The dashed curve in Figure 14.12 compares experimental data and theoretical predictions (e.g., Figure 14.11). It is evident that the nonmonotonic dependence of $\Phi_{ss}/L$ on salt concentration seen in experiments is approximately consistent with theoretical predictions. The agreement should be better if the curves in Figure 14.8 more accurately represented the actual data.

Many practical applications use composite electrolytes. In lithium-ion and lead-acid batteries, the electrolyte is contained within a porous nonconducting film that separates the two electrodes. The separator/electrolyte system is one example of a composite electrolyte. Here conduction occurs exclusively through one of the phases of the composite. Hydrated Nafion, the electrolyte used in the hydrogen fuel cell, is also a composite electrolyte. Here the proton transport occurs exclusively in the hydrated channels that form by self-assembly in a tetrafluoroethylene matrix. The SEO/LiTFSI electrolyte shown in Figure 14.7 is a similar composite wherein conduction occurs exclusively through the PEO-rich lamellae. If the composite has only one conductive phase, then it can be completely characterized by the same parameters discussed in Section 14.2. Treatment of transport through composites dates back to Maxwell[13] and Brugeman[14] as discussed in Chapter 22.

![Figure 14.10: Concentration profiles in PEO/LiTFSI electrolytes predicted using characterization data shown in Figure 14.8. Curves depend on the product of steady-state current density (iss) and electrode separation (L), given at the top of parts a-c. Same scale applies to all figures.](images/Figure_14_10.png)

A schematic of a composite block copolymer electrolyte is shown in Figure 14.13a. In this case, a useful starting point is a model by Sax and Ottino.[15] In this model, the conductivity of the composite, $\kappa$, is given by

$$
\kappa(m) = \frac{\varepsilon\kappa_{0}(m)}{\tau} , \tag{14.9}
$$

where $\varepsilon$ is the volume fraction of the conducting phase, $\tau$ is a tortuosity factor, and $\kappa_{0}$ is the conductivity of the pure conducting phase. There are many ways to define salt concentration in a composite electrolyte. In this treatment, $m$ for a composite electrolyte refers to the salt concentration in the conducting phase (not the “superficial” salt concentration based on the volume of the entire electrolyte). For the example in Figure 14.13a, the pure conducting phase is PEO/LiTFSI with a salt molality $m$. The model assumes that the presence of the nonconducting phase does not alter the properties of the electrolyte. Effects such as changes in salt distribution at the boundary between the two phases are ignored. Both $\varepsilon$ and $\tau$ are assumed to be independent of salt concentration.

The importance of both $\varepsilon$ and $\tau$ can be appreciated by considering transport through a single coherently ordered grain, shown in Figure 14.13b. The conductivity through the single grain is equal to $\varepsilon\kappa_{0}$ in the direction parallel to the lamellae, since one must account for the presence of the insulating domains. The conductivity perpendicular to the lamella is zero. In order to model the composite pictured in Figure 14.13a, however, one must account for the tortuous paths that the ions must take to travel from one electrode to the other, which we do by introducing the tortuosity $\tau$. For randomly oriented lamellae,[9,16] $\tau = 3/2$. For many other morphologies, $\tau$ is a function of $\varepsilon.[13,14]$ This is discussed in Chapter 22.

![Figure 14.11: ](images/Figure_14_11.png)

![Figure 14.12: Characteristics of lithium-polymer-lithium cells with L =500 \mum (thickness of the polymer electrolyte) for a constant steady-state current, iss =0.02mA/cm2. The cell potential, \phiss, normalized by L, is plotted as a function of average molality, mav. The circles represent experimental measurements. The solid curve represents theoretical predictions based on the characterization data in Figure 14.8 and equations 12.40 and 12.44.](images/Figure_14_12.png)

![Figure 14.13: (a) Schematic of a composite electrolyte with a lamellar morphology with many randomly oriented grains sandwiched between two electrodes. (b) Schematic of a grain showing the salt localized in one of the lamellae.](images/Figure_14_13.png)

Consider a relaxation experiment in the grain in Figure 14.13b, wherein a salt concentration gradient is created by applying a field and is allowed to relax by turning the field off. The diffusion coefficient, $D$, characterizing this relaxation process is equal to that obtained in the pure conducting phase. In other words, $D$ is independent of $\varepsilon$. This is consistent with experiments on block copolymer electrolytes.[17] However, the salt diffusion through a sample comprising multiple grains (Figure 14.13a) must depend on $\tau$. The relationship of the salt diffusion coefficient $D$ in the composite to the salt diffusion coefficient $D_{0}$ of the conducting phase, is thus given by:[16]

$$
D(m) = \frac{D_{0}(m)}{\tau} . \tag{14.10}
$$

This constitutes the definition of the effective diffusion coefficient $D$ in a composite.

The transference number is a measure of the mobility of one ion relative to the other. Since the effect of $\varepsilon$ and $\tau$ on the motion of both ions is similar, $t_{+}^{0}$ in the composite electrolyte is identical to that in the pure electrolyte, $t_{+,0}^{0}$.

$$
t_{+}^{0}(m) = t_{+,0}^{0}(m). \tag{14.11}
$$

The open-circuit potential $U$ of a cell containing a composite electrolyte is affected only by the concentration of ions in the conducting domains next to the electrodes (see Chapter 6). Thus, $U$ of a composite electrolyte with molality $m$ is identical to that in the pure electrolyte with the same molality. Therefore, if one were to characterize a composite electrolyte by measuring $\kappa, D, t_{+,id}$, and $U$ as functions of $m$, then the transference number of the composite must be calculated using a slight modification of equation 14.7,

$$
t_{+}^{0} = 1 + ( \frac{1}{t_{+,id}} - 1) \frac{z_{+}\nu_{+}FDc\varepsilon}{\kappa} ( \frac{d\ln m}{dU} ), \tag{14.12}
$$

while 14.8 applies without change. The parameter $\varepsilon$ enters equation 14.12 because of the dependence of $\kappa$ and $D$ on $\varepsilon$. Note that the parameters in equation 14.12 correspond to the composite. Measurement of $\kappa, D, t_{+}^{0}$, and the thermodynamic factor of composite electrolytes enables predictions of the kind shown in Figures 14.10 to 14.12.

The treatment above is for a composite containing a concentrated electrolyte. For dilute electrolytes, equation 11.49 can be used to relate conductivity to ion diffusivities. If a dilute electrolyte were contained within a composite, then the analogous expression would be:

$$
\kappa = \frac{F^{2}z_{+}c_{+}\varepsilon(z_{+}D_{+} - z_{-}D_{-})}{RT} , \tag{14.13}
$$

where $\kappa, D_{+}$, and $D_{-}$ refer to the conductivity and ion diffusion coefficients in the composite.

## 14.4 TYPES OF TRANSPORT PROPERTIES AND THEIR NUMBER

Complete characterization of a multicomponent solution with respect to its transport properties is an ambitious project because there are so many of them and they vary in a complex fashion with composition and temperature. Let us make sure that we can, at least, count them.

We characterize a solution by its number $n_{C}$ of thermodynamically independent components. This means that the detailed speciation is not considered. In transport phenomena we follow the same guidelines, although some speciation may be involved if we consider homogeneous chemical reactions.

Even though we do not consider detailed speciation, we generally regard an electrolytic solution to have one more species than the number of thermodynamically independent components. Electroneutrality constrains the latter. For example, a binary electrolytic solution contains anions, cations, and solvent.

The number of transport properties is determined by the number of species. Without considering thermal effects, we $have^{1}/_{2}n(n - 1)$ transport properties of the type $\mathcal{D}_{ij}$ for mass transfer, where $n$ is the number of species. For practical purposes we can split these $into^{1}/_{2}n_{C}(n_{C} - 1)$ transport properties that characterize interdiffusion of chemical components even in the absence of an electric current. For an electrolytic solution there are an additional $n_{C}$ transport properties that characterize electrolytic conduction; these can be thought of as one electrical conductivity $\kappa$ and $n_{C} - 1$ independent transference numbers $t_{i}^{0}$ relative to a suitable reference velocity. Since $n = n_{C} + 1$, the total number of mass-transport properties $is^{1}/_{2}n_{C}(n_{C} - 1) + n_{C} =^{1}/_{2}n(n - 1)$.

Table 14.1 Transport properties and their numbera

| $n_{C}$ | $n$ | Example | $M$ | MD | ME | $T$ | TS | TE | Total |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | 1 | Diamond | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| 1 | 2 | Cu wire | 1 | 0 | 1 | 1 | 0 | 1 | 3 |
| 2 | 2 | Sucrose, $H_{2}O$ | 1 | 1 | 0 | 1 | 1 | 0 | 3 |
| 2 | 3 | $H_{2}SO_{4}, H_{2}O$ | 3 | 1 | 2 | 1 | 1 | 1 | 6 |
| 3 | 3 | Ethanol, sucrose, $H_{2}O$ | 3 | 3 | 0 | 1 | 2 | 0 | 6 |
| 3 | 4 | $CuSO_{4}, H_{2}SO_{4}, H_{2}O$ | 6 | 3 | 3 | 1 | 2 | 1 | 10 |

^a$aM= 1/2n(n-1),masstransport;MD=$ 1/2n $(n -1),chemicaldiffusion;ME=n$ ifn>n $,electrolytictransport;T=1$,

The addition of thermal effects adds $n$ thermal transport properties. There is one thermal conductivity $k$ and $n - 1$ independent thermal diffusion coefficients $D_{i}^{T}$ . Of the latter, $n_{C} - 1$ are of the Soret type and describe steady-state concentration variations. For an electrolytic solution there is also one of the thermoelectric type, and this can be measured only by difference with another electrically conducting material.

Table 14.1 gives examples of systems with various numbers of components and species as well as the number and classification of transport properties. These represent materials of increasing complexity, adding one more species with each line and alternating between electrically neutral materials and electrically conducting materials. For the second entry, in addition to a copper wire, one should mention a molten salt like NaCl or a pure ionic liquid. In these three cases, there is no interdiffusion. The cation transference number of molten NaCl is either unity or zero, depending on whether the anion or the cation velocity is used as the reference. It carries no significance. Some controversy was involved here in the past because people claimed to be able to measure the transference number of a single molten salt, when they were really measuring a transference number relative to another medium, such as a fritted disk. For the fourth entry in Table 14.1, a sulfuric acid solution, another example is a molten mixture of two salts or ionic liquids with a common ion, such as a mixture of NaCl and KCl.[19]

## 14.5 INTEGRAL DIFFUSION COEFFICIENTS FOR MASS TRANSFER

In practice, we are often interested in mass transfer to an electrode from a multicomponent solution, such as deposition of copper from a solution of copper sulfate and sulfuric acid. However, all the transport properties of such a solution may not be known. What solution property can we measure that will allow us to predict accurately the behavior of the system?

Usually the process will obey approximately the equation of convective diffusion 11.31 with an effective diffusion coefficient that we desire to predict. This will be called an integral diffusion coefficient because it represents an average over the behavior and properties encountered in the diffusion layer near an electrode. The thesis is suggested that this diffusion coefficient should be measured in a system with similar hydrodynamic conditions. For example, an integral diffusion coefficient measured with a rotating disk electrode (see Section 17.2) should be applicable to mass transfer in an annulus or pipe (see Section 17.4). This integral diffusion coefficient is different from the integral diffusion coefficient measured with a diaphragm cell.[20] Similarly, the integral diffusion coefficient measured in transient mass transfer to an electrode at the end of a stagnant diffusion cell should be applicable to a growing mercury drop (see Section 17.9). These latter diffusion coefficients are called polarographic diffusion coefficients.

The validity of the use of an integral diffusion coefficient is influenced by the following effects: the value of the Schmidt number $\nu/D_{i}$, the nonzero interfacial velocity, the effect of ionic migration, and the variations of transport properties with composition. Each effect has been treated individually by several workers, mostly in nonelectrolytic systems.

The treatment of mass transfer is simplified at the high Schmidt numbers that prevail in electrolytic solutions (see Sections 17.5 and 17.6). The correction for the fact that the Schmidt number is not infinite can differ among several hydrodynamic situations; the correction is usually no more than a few percent. The high value of the Schmidt number allows justification for assuming that the other effects are properly accounted for.

The effect of nonzero interfacial velocity due to the high mass-transfer rate can also be expressed as a correction factor to the mass-transfer coefficient in the absence of an interfacial velocity. This correction factor depends on the mass-flux ratio and, in the limit of large Schmidt numbers, has been shown to be the same for arbitrary, two-dimensional boundary layers[21] and for the rotating disk.[20]

Similarly, the effect of ionic migration in the diffusion layer can also be expressed as a correction factor for the mass-transfer rate in the absence of migration[22] (see also Chapter 19). For large Schmidt numbers, one correction factor has been shown to apply to arbitrary two-dimensional and axisymmetric diffusion layers,[23] including the rotating disk, and another to the transient processes of a growing mercury drop and an electrode at the end of a stagnant diffusion cell.[22]

Acrivos[24] has shown that in the limit of high Schmidt numbers one effective diffusion coefficient should apply to mass transfer at the limiting rate from a given solution for arbitrary boundary layer flows, even though the physical properties vary with composition in the diffusion layer.

These considerations lead us to conclude that one effective or integral diffusion coefficient should describe mass transfer at the limiting current from a given solution for arbitrary two-dimensional and axisymmetric diffusion layers in laminar forced convection. This integral diffusion coefficient will depend upon the bulk composition of the solution. Somewhat different integral diffusion coefficients may apply to free convection, turbulent flow, or the transient processes cited above. However, these diffusion coefficients should be closer to each other than to the value obtained with a diaphragm cell, which is a completely different situation from mass transfer to an electrode with the flow of current.

Two electrode reactions have proved to be particularly popular for experimental mass-transfer studies. These are deposition of copper,

$$
Cu^{2+} + 2e^{-} \rightarrow Cu, \tag{14.14}
$$

from solutions of copper sulfate and sulfuric acid and the reduction of ferricyanide ions,

$$
Fe(CN)_{6}^{3-} + e^{-} \rightarrow Fe(CN)_{6}^{4-}, \tag{14.15}
$$

from solutions using NaOH, KOH, or $KNO_{3}$ as a supporting electrolyte. Selman[25] has analyzed the available literature on integral diffusion coefficients for these solutions.

## PROBLEM

14.1 The simplest ternary ionic solution is one containing a single electrolyte, one of whose ions is present in two isotopic forms. An example would be a sodium chloride solution containing stable sodium ions and radioactive sodium ions. We assume that these ions are identical except that the radioactive ions are tagged. Let the solvent be denoted by 0, the cations by 1 and 2, and the anion by 3. There are six transport properties for this system, $\mathcal{D}_{01}, \mathcal{D}_{02}, \mathcal{D}_{03}, \mathcal{D}_{12}, \mathcal{D}_{13}$, and $\mathcal{D}_{23}$. On the assumption that there is no isotope effect, five of these can be predicted from the values of $\mathcal{D}_{0+}, \mathcal{D}_{0-}$, and $\mathcal{D}_{+-}$ of the binary untagged solutions, while the last can be obtained from the value of the self-diffusion coefficient $D_{*}$ describing the diffusion of tagged electrolyte in a solution whose total electrolyte concentration is uniform. This gives a way of getting at the concentration dependence of $\mathcal{D}_{12}$ related to interactions of ions of the same charge, something that cannot be ascertained from binary solutions of a single salt. In the following, assume that $f_{1}^{\nu+}f_{3}^{\nu-} = f_{2}^{\nu+}f_{3}^{\nu-} = f_{+-}^{\nu}$.

(a) Show that $\mathcal{D}_{01}, \mathcal{D}_{02}, \mathcal{D}_{03}, \mathcal{D}_{12}$, and $\mathcal{D}_{13}$ are given by $\mathcal{D}_{13} = \mathcal{D}_{23} = \mathcal{D}_{+-}, \mathcal{D}_{01} = \mathcal{D}_{02} = \mathcal{D}_{0+}$, and $\mathcal{D}_{03} = \mathcal{D}_{0-}$, where $\mathcal{D}_{+-}, \mathcal{D}_{0+}$, and $\mathcal{D}_{0-}$ are to be evaluated at the total electrolyte concentration, $c = (c_{1} + c_{2})/\nu_{+}$.

(b) Show that $\mathcal{D}_{12}$ can be obtained from measured values of $D_{*}$ according to the relation $c_{+}$ $\mathcal{D}_{12} =$ .

$c_{T} /D_{*} - c_{0}/\mathcal{D}_{0+} - c_{-}/\mathcal{D}_{+-}$

(c) Show that as the total electrolyte concentration approaches zero, $D_{*}$ approaches $\mathcal{D}_{0+}$.

## NOTATION

- $c$ concentration of a single electrolyte, $mol/cm^{3}$

- $c_{0}$ concentration of solvent, $mol/cm^{3}$

- $c_{T}$ total solution concentration, $mol/cm^{3}$

- $D$ measured diffusion coefficient of electrolyte, $cm^{2}/s$

- $D_{i}$ diffusion coefficient of species $i, cm^{2}/s$

- $\mathcal{D}$ diffusion coefficient of electrolyte, based on a thermodynamic driving force, $cm^{2}/s$

- $\mathcal{D}_{ij}$ diffusion coefficient for interaction of species $i$ and $j, cm^{2}/s$

- $F$ Faraday’s constant, 96,$487\,\text{C}$/mol

- $G$ function related to $\mathcal{D}_{+-}, K^{3/2}\cdot(liter/mol)^{1/2}$

- $m$ molality of a single electrolyte, $\text{mol/kg}$

- $q$ see equation 14.6

- $R$ universal gas constant, $8.3143\,\text{J/mol}$\cdot $K$

- $t_{i}^{0}$ transference number of species $i$ relative to the solvent velocity

- $T$ absolute temperature, $K$

- $u_{i}$ mobility of species $i, cm^{2}\cdot mol/J\cdot s$

- $z_{i}$ charge number of species $i$

- $\gamma_{+-}$ mean molal activity coefficient of an electrolyte

- $\kappa$ conductivity, $\text{S/cm}$

- $\lambda_{i}^{0}$ equivalent ionic conductance of species $i$ at infinite dilution, $S\cdot cm^{2}/mol$

- $\mu$ viscosity, $mPa\cdot s$

- $\nu$ kinematic viscosity, $cm^{2}/s$

- $\nu_{+}$ number of cations into which a molecule of electrolyte dissociates

## REFERENCES

1. $R$. A. Robinson and $R. H$. Stokes, Electrolyte Solutions (London: Butterworths, 1965).

2. Paul Milios and John Newman, “Moving Boundary Measurement of Transference Numbers,” Journal of Physical Chemistry, 73 (1969), 298-303.

3. Thomas W. Chapman, The Transport Properties of Concentrated Electrolytic Solutions, dissertation, University of California, Berkeley, November 1967 (UCRL-17768).

4. A. Eucken, ed., Landolt-Börnstein, Zahlenwerte und Funktionen aus Physik, Chemie, Astronomie, Geophysik und Technik, 6th ed., Vol. 2, part 7 (Berlin: Springer, 1960).

5. $E$. A. Kaimakov and $N. L$. Varshavskaya, “Measurement of Transport Numbers in Aqueous Solutions of Electrolytes,” Uspekhi Khimii, 35 (1966), 201-288.

6. Thomas W. Chapman and John Newman, A Compilation of Selected Thermodynamic and Transport Properties of Binary Electrolytes in Aqueous Solution, Lawrence Radiation Laboratory, University of California, Berkeley, May 1968 (UCRL-17767).

7. $D. E$. Fenton, J. $M$. Parker, and P. $V$. Wright, “Complexes of Alkali-Metal Ions with Poly(Ethylene Oxide),” Polymer, 14 (1973), 589.

8. $S$. Lascaud, $M$. Perrier, A. Vallee, $S$. Besner, J. Prud’homme, and $M$. Armand, “Phase Diagrams and Conductivity Behavior of Poly(Ethylene Oxide)-Molten Salt Rubbery Electrolytes,” Macromolecules, 27 (1994), 7469-7477.

9. Mohit Singh, Omolola Odusanya, Gregg $M$. Wilmes, Hany $B$. Eitouni, Enrique $D$. Gomez, Amish J. Patel, Vincent $L$. Chen, Moon Jeong Park, Panagiota Fragouli, Hermis Iatrou, Nikos Hadjichristidis, David Cookson, and Nitash P. Balsara, “Effect of Molecular Weight on the Mechanical and Electrical Properties of Block Copolymer Electrolytes”, Macromolecules, 40 (2007), 4578-4585.

10. Yanping Ma, Marc Doyle, Thomas $F$. Fuller, Marca $M$. Doeff, Lutgard C. De Jonghe, and John Newman, “The Measurement of a Complete Set of Transport Properties for a Concentrated Solid Polymer Electrolyte Solution,” Journal of the Electrochemical Society, 142 (1995), 1859-1869.

11. Danielle $M$. Pesko, Ksenia Timachova, Rajashree Bhattacharya, Mackensie C. Smith, Irune Villaluenga, John Newman, and Nitash P. Balsara, “Negative Transference Numbers in Poly(Ethylene Oxide)-based Electrolytes,” Journal of the Electrochemical Society, 164 (2017), E3569-E3575.

12. Danielle $M$. Pesko, Zhange Feng, Simar Sawhney, John Newman, Venkat Srinivasan, and Nitash P.

Balsara, “Comparing Cycling Characteristics of Symmetric Lithium-Polymer-Lithium Cells with Theoretical Predictions,” Journal of the Electrochemical Society, 165 (2018), A3014-A3021.

13. James Clerk Maxwell, A Treatise on Electricity and Magnetism, 3rd ed., vol. $l$ (Oxford: Clarendon, 1904), pp. 435-449.

14. $D$. A. $G$. Bruggeman, “Berechnung verschiedener physikalischer Konstanten von heterogenen Substanzen.

$I$. Dielektrizitatskonstanten und Leitfiihigkeiten derMischkorper aus isotropen Substanzen,” Annalen der Physik, ser. 5, 24 (1935), 636-664.

15. J. Sax and J. $M$. Ottino, “Modeling of Transport of Small Molecules in Polymer Blends: Application of Effective Medium Theory,” Polymer Science and Engineering, 23 (1983), 165-176.

16. Irune Villaluenga, Danielle $M$. Pesko, Ksenia Timachova, Zhange Feng, John Newman, Venkat Srinivasan, and Nitash P. Balsara, “Negative Stefan-Maxwell Diffusion Coefficients and Complete Electrochemical Transport Characterization of Homopolymer and Block Copolymer Electrolytes,” Journal of the Electrochemical Society, 165 (2018), A2766-A2773.

17. Scott A. Mullin, Gregory $M$. Stone, Ashoutosh Panday, and Nitash P. Balsara, “Salt Diffusion Coefficients in Block Copolymer Electrolytes,” Journal of the Electrochemical Society, 158 (2011), A619-A627.

18. J. Newman, “Thermoelectric Effects in Electrochemical Systems,” I&EC Research, 34 (1995) 3208-3216.

19. $R$. Pollard and J. Newman, “Transport Equations for a Mixture of Two Binary Molten Salts in a Porous Electrode,” Journal of the Electrochemical Society, 126 (1979), 1713-1717.

20. J. Newman and $L$. Hsueh, “The Effect of Variable Transport Properties on Mass Transfer to a Rotating Disk,” Electrochimica Acta, 12 (1967), 417-427.

21. Andreas Acrivos, “The asymptotic form of the laminar boundary-layer mass-transfer rate for large interfacial velocities,” Journal of Fluid Mechanics, 12 (1962), 337-357.

22. John Newman, “The Effect of Ionic Migration on Limiting Currents,” Industrial and Engineering Chemistry Fundamentals, 5 (1966), 525-529.

23. John Newman, “The Effect of Migration in Laminar Diffusion Layers,” International Journal of Heat and Mass Transfer, 10 (1967), 983-997.

24. Andreas Acrivos, “Solution of the Laminar Boundary Layer Energy Equation at High Prandtl Numbers,” The Physics of Fluids, 3 (1960), 657-658.

25. Jan Robert Selman, Measurement and Interpretation of Limiting Currents, dissertation, University of California, Berkeley, June 1971 (UCRL-20557).
