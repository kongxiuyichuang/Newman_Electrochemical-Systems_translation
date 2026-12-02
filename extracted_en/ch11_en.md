# Chapter 11: Infinitely Dilute Solutions

INFINITELY DILUTE SOLUTIONS

## 11.1 TRANSPORT LAWS

Mass transfer in an electrolytic solution requires a description of the movement of mobile ionic species, material balances, current flow, electroneutrality, and fluid mechanics. Equations for the first four of these are presented in this section and are elaborated upon in the following sections. The medium we wish to describe consists of a nonionized solvent, ionized electrolytes, and uncharged minor components. This description should be restricted to dilute solutions.

The flux density of each dissolved species is given by

$$
_{f}\mathbf{N}_{luxi} = -z_{mi}u_{igi}F_{ra}c_{tioi}\nabla_{n}\Phi -_{d}D_{iffiu}\nabla_{si}c_{oni} +_{con}c_{vie}\mathbf{v}_{ct}._{ion} \tag{11.1}
$$

The flux density $N_{i}$ of species $i$, expressed in $mol/cm^{2}\cdot s$, is a vector quantity indicating the direction in which the species is moving and the number of moles going per unit time across a plane of $1\,\text{cm}^{2}$, oriented perpendicular to the flow of the species. This movement is due first of all to the motion of the fluid with the bulk velocity $v$. However, the movement of the species can deviate from this average velocity by diffusion if there is a concentration gradient $\nabla c_{i}$ or by migration if there is an electric field $- \nabla \Phi$ and if the species is charged ($z_{i}$ is the number of proton charges carried by an ion).

The migration term is peculiar to electrochemical systems or systems containing charged species. Here $\Phi$ is the electrostatic potential whose gradient is the negative of the electric field. These are not quantities that can be measured easily and directly in a liquid solution. The quantity $u_{i}$ is called the mobility and denotes the average velocity of a species in the solution when acted upon by a force of $1\,\text{N}$/mol, independent of the origin of the force. Thus, $z_{i}F$ is the charge per mole on a species. Multiplication by the electric field $- \nabla \Phi$ gives the force per mole. Multiplication by the mobility $u_{i}$ gives the migration velocity, and finally multiplication by the concentration $c_{i}$ gives the contribution to the net flux density $N_{i}$ due to migration in an electric field.

The second and third terms on the right side of equation 11.1 are the usual terms required to describe nonelectrolytic systems. The species will diffuse from regions of high concentration to regions of lower concentration. The three terms on the right in equation 11.1 thus represent three mechanisms of mass transfer: migration of a charged species in an electric field, molecular diffusion due to a concentration gradient, and convection due to the bulk motion of the medium. Equation 11.1 thus serves to define two transport properties, the diffusion coefficient $D_{i}$ and the mobility $u_{i}$.

The current in an electrolytic solution is due to the motion of charged particles, and we can easily express this quantitatively:

$$
\mathbf{i} = F\sum_{i}z_{i}\mathbf{N}_{i}. \tag{11.2}
$$

Here, $i$ is the current density expressed in amperes per square centimeter, and $z_{i}F$ is again the charge per mole.

Next we need to state a material balance for a minor component:

$$
accu \frac{\partial c_{i}}{_{m}\partial_{u}t_{la}} _{tion} = -_{ne}\nabla_{tin}\cdot_{p}\mathbf{N}_{uti} +_{producctihoenm(ii}R_{cnahiloremaocgtieonneso)us}. \tag{11.3}
$$

In engineering parlance, accumulation is equal to input minus output plus production. For a differential volume element, accumulation is simply the time rate of change of concentration.

For the net input, it is necessary to compute the net amount of material brought in by the different fluxes on the various faces of the volume element (see Figure 11.1).

The difference in fluxes contributes to accumulation or depletion.

$N_{ix}|_{x} - N_{ix}|_{x+\Delta$ x} $\partial N_{ix}$ lim $= -$ .

$_{\Delta x\rightarrow0} \Delta x \partial x$ The $\Delta x$ in the denominator comes from dividing by the volume of the element.

The production per unit volume $R_{i}$ involves homogeneous chemical reactions in the bulk of the solution, but not any electrode reactions, which occur at the boundaries of the solution. In electrochemical systems, the reaction is frequently restricted to electrode surfaces, in which case $R_{i}$ is zero.

Finally, we can say that the solution is electrically neutral.

$$
\sum_{i}z_{i}c_{i} = 0. \tag{11.4}
$$

Such electroneutrality is observed in all solutions except in a thin double charge layer near electrodes and other boundaries. This double layer may be of the order of 1 to $10\,\text{nm}$ in thickness. The phenomena related to the double layer at electrodes can usually be taken into account by the boundary conditions. Hence, it is reasonable to adopt equation 11.4 in a description of the bulk of a solution. The validity of this equation will be considered again in Section 11.8.

These four equations provide a consistent description of transport processes in electrolytic solutions, and their physical significance is worth repeating. The first states that species in the solution can move by migration, diffusion, and convection. The second equation merely says that the flux of a charged species constitutes an electric current. The third is a material balance for a species, and the fourth is the condition of electroneutrality. Although the specific description may be refined, any theory of electrolytic solutions needs to consider these physical phenomena.

![Figure 11.1: Accumulation due to differences in the fluxes at the faces of a volume element.](images/Figure_11_1.png)

Note that in order to solve a mass-transfer problem it is necessary to know the convective velocity $v$. This requires the equations of fluid mechanics, which are discussed in Chapter 15. The analysis of electrochemical systems by means of the above differential equations requires in addition a statement of the geometry of the system and of conditions existing at boundaries of the system. Important among these are the electrode kinetics treated in Part $B$. Boundary conditions will be discussed as they arise, mostly in Part $D$ (see also equations 11.25 to 11.27).

We can also obtain physical insight by considering the validity of the above four equations. The validity of the electroneutrality equation 11.4 will be discussed separately in Section 11.8, where we come to the conclusion that electroneutrality is an accurate approximation. Equations 11.2 and 11.3 can be regarded as expressions of basic physical laws, stating that current is due to the motion of charged particles and that individual species either are conserved or take part in homogeneous chemical reactions. However, the rate processes in the expression of the production rate and the flux density introduce uncertainties. The production rate involves chemical kinetics, for which rate expressions are neither predictable nor general. The flux density has been expressed by equation 11.1, but even this breaks down in concentrated solutions.

It is always possible to write mathematical expressions for the basic physical laws of conservation of mass, energy, and momentum in terms of the fluxes of these quantities, but the difficult part is to find correct expressions for these fluxes in terms of the appropriate driving forces in the system. We are not speaking of the microscopic, theoretical explanation of transport properties, but rather of the macroscopic definition of the appropriate transport properties.

The flux equation 11.1 breaks down, first of all, because migration and diffusion fluxes must be defined with respect to some average velocity of the fluid ($v$ in equation 11.1), and the flux relations so defined must be consistent with this choice. We have not been careful to specify the fluid velocity. In a concentrated solution, it is not just the solvent velocity that contributes to the average velocity. This difficulty is avoided here by not applying equation 11.1 to the solvent and by restricting ourselves to dilute solutions where $v$ is essentially the same as the velocity of the solvent.

Furthermore, the flux equation 11.1 incorrectly defines the transport properties; in fact, it defines an incorrect number of transport properties. This situation arises because equation 11.1 considers the interaction or friction force of a solute species with the solvent and essentially neglects interactions with the other solutes.

Finally, the driving force for diffusion should be an activity gradient, and activity gradients are identical to concentration gradients only in extremely dilute solutions. However, in a generalization of equation 11.1, one should avoid the use of single ionic activity coefficients, which are not physically measurable. Furthermore, care is needed in the definition of potentials in media of varying composition (see Chapter 3). One concludes that the correct driving force for both diffusion and migration is the gradient of an electrochemical potential (discussed in Chapter 2), and any decomposition of this into $\nabla c_{i}$ and $c_{i} \nabla \Phi$ is unnecessary.

The multicomponent diffusion equation, presented in Section 12.1, avoids these difficulties. Nevertheless, equation 11.1 is recommended for general use because it is prevalent, both explicitly and implicitly, in the electrochemical literature and because it gives a good account of the physical processes involved without excessive complication. One should remember that it is strictly valid only in dilute solutions.

The remaining sections of this chapter are designed to illustrate further the meaning, the application, and the limitations of the basic transport laws discussed here.

## 11.2 CONDUCTIVITY, DIFFUSION POTENTIALS, AND TRANSFERENCE NUMBERS

Let us expand the expression for the current density in the solution, equation 11.2, in terms of the species fluxes, equation 11.1:

$$
\mathbf{i} = -F^{2}\nabla\Phi\sum_{i}z_{i}^{2}u_{i}c_{i} - F\sum_{i}z_{i}D_{i}\nabla c_{i} + F\mathbf{v}\sum_{i}z_{i}c_{i}. \tag{11.5}
$$

By virtue of electroneutrality, the last term on the right is zero, which is equivalent to saying that bulk motion of a fluid with no charge density can contribute nothing to the current density. When there are no concentration variations in the solution, this equation reduces to the common concept of electrolytic conductance:

$$
\mathbf{i} = -\kappa\nabla\Phi, \tag{11.6}
$$

where

$$
\kappa = F^{2}\sum_{i}z_{i}^{2}u_{i}c_{i} \tag{11.7}
$$

is the conductivity of the solution. This is an expression of Ohm’s law, valid for electrolytes in the absence of concentration gradients.

Still with no concentration variations, we can say that the current carried by species $j$ is

$$
t_{j}\mathbf{i} = -F^{2}z_{j}^{2}u_{j}c_{j}\nabla\Phi = \frac{z_{j}^{2}u_{j}c_{j}}{\sum_{i}z_{i}^{2}u_{i}c_{i}} \mathbf{i}, \tag{11.8}
$$

where

$$
t_{j} = \frac{z_{j}^{2}u_{j}c_{j}}{\sum_{i}z_{i}^{2}u_{i}c_{i}} \tag{11.9}
$$

is the fraction of the current carried by species $j$ and is also known as the transference number. In such a case, it is convenient and proper to identify a migration flux density of species $i$:

$$
\mathbf{N}_{i}^{migr} = -z_{i}u_{i}Fc_{i}\nabla\Phi = \frac{t_{i}}{z_{i}F} \mathbf{i}. \tag{11.10}
$$

When there are concentration gradients, the current density is not proportional to the electric field, and Ohm’s law does not hold. Due to the diffusion current represented by the second term in equation 11.5, the current density could even have a different direction from the electric field. One can turn equation 11.5 around:

$$
\nabla\Phi = - \frac{\mathbf{i}}{\kappa} - \frac{F}{\kappa} \sum_{i}z_{i}D_{i}\nabla c_{i}, \tag{11.11}
$$

and say the same thing backwards. Even in the absence of current, there may be a gradient of potential. The second term in this equation gives rise to what is known as the diffusion potential. If all the diffusion coefficients were equal, this would be zero by electroneutrality. In conductivity measurements an alternating current is used so that concentration differences will not build up (and so as to reduce polarization at the electrodes).

The conductivity and the transference number are additional transport properties, defined in equations 11.7 and 11.9 in terms of the ionic mobilities introduced earlier. These transport properties have relevance in solutions of varying composition, but they do not retain their same physical significance. Ohm’s law is valid, and the transference number has the physical meaning of the fraction of current carried by an ionic species only in the absence of concentration gradients.

When there are concentration gradients, one can identify contributions to the species flux density $N_{i}$ due to migration, molecular diffusion, and convection, according to equation 11.1. However, the current density in equation 11.5 is composed of portions due to migration and to diffusion, and it is no longer proper to identify the migration flux according to the last expression in equation 11.10, although one finds in the literature such deceptively simple statements as

$$
\mathbf{N}_{i}^{diff} = \frac{1 - t_{i}}{z_{i}F} \mathbf{i}. \tag{11.12}
$$

It should be apparent that the transference number and the expression of the migration flux in terms of current density should be used with caution in cases where concentration gradients exist.

## 11.3 CONSERVATION OF CHARGE

It is a physical law of nature that electric charge is conserved. This fact is already built into the basic transport relations. Multiplication of equation 11.3 by $z_{i}F$ and addition over species yield

$$
\frac{\partial}{\partial t} F\sum_{i}z_{i}c_{i} = -\nabla \cdot F\sum_{i}z_{i}\mathbf{N}_{i} + F\sum_{i}z_{i}R_{i}. \tag{11.13}
$$

The last term will be zero as long as all the homogeneous reactions giving rise to the $R_{i}$ are electrically balanced. Then, the term on the left is the time rate of change of the charge density; the first term on the right is minus the divergence of the current density; and the equation describes conservation of charge. In view of the assumption of electroneutrality, the equation reduces to

$$
\nabla \cdot \mathbf{i} = 0. \tag{11.14}
$$

In physical terms, our line of reasoning has been that charge is carried by particles of matter and that conservation (or electrically balanced reaction) of these particles implies conservation of charge.

Insertion of equation 11.5 into equation 11.14 yields

$$
\nabla \cdot (\kappa\nabla\Phi) + F\sum_{i}z_{i}\nabla \cdot (D_{i}\nabla c_{i}) = 0. \tag{11.15}
$$

In the absence of concentration gradients and with a uniform value of the conductivity $\kappa$, this reduces to

$$
\nabla^{2}\Phi = 0, \tag{11.16}
$$

that is, the potential satisfies Laplace’s equation in a region of uniform composition.

## 11.4 THE BINARY ELECTROLYTE

By a binary electrolyte we mean the solution of a single salt composed of one kind of cation and one kind of anion. At times the term has been known to denote a symmetric electrolyte, which dissociates into equal numbers of anions and cations. Let the positive species be denoted by the subscript $+$ and the negative species by the subscript $-$. The mobilities and the diffusion coefficients will be assumed to be constant.

Let $\nu_{+}$ and $\nu_{-}$ be the numbers of cations and anions produced by the dissociation of one molecule of electrolyte. The concentration of the electrolyte is then defined by

$$
c = \frac{c_{+}}{\nu_{+}} = \frac{c_{-}}{\nu_{-}} , \tag{11.17}
$$

so that the electroneutrality equation 11.4 is satisfied. Substitution of the flux equation 11.1 into the material balance equation 11.3 with $R_{i} = 0$ yields equations for each of the ionic species:

$$
\frac{\partial c}{\partial t} + \mathbf{v} \cdot \nabla c = z_{+}u_{+}F\nabla \cdot (c\nabla\Phi) + D_{+}\nabla^{2}c. \tag{11.18}
$$

$$
\frac{\partial c}{\partial t} + \mathbf{v} \cdot \nabla c = z_{-}u_{-}F\nabla \cdot (c\nabla\Phi) + D_{-}\nabla^{2}c. \tag{11.19}
$$

Subtraction gives ( ) ( )

$$
z_{+}u_{+} - z_{-}u_{-} F\nabla \cdot (c\nabla\Phi) + D_{+} - D_{-} \nabla^{2}c = 0. \tag{11.20}
$$

This can be used to eliminate the potential from either of equations 11.18 and 11.19, with the result

$$
\frac{\partial c}{\partial t} + \mathbf{v} \cdot \nabla c = D\nabla^{2}c, \tag{11.21}
$$

where

$$
D = \frac{z_{+}u_{+}D_{-} - z_{-}u_{-}D_{+}}{z_{+}u_{+} - z_{-}u_{-}} . \tag{11.22}
$$

Equation 11.21 is called the equation of convective diffusion. This equation or its analogue applies to heat transfer or nonelectrolytic mass transfer, and its solutions have been extensively studied in the literature. Consequently, it is possible to apply many of these results to electrochemical systems with only minor changes in notation. This will be taken up in Part $D$.

Equation 11.21 shows that in the absence of current a salt, such as copper sulfate in water, will behave like one species because of the requirement of electroneutrality. The observed diffusion coefficient $D$ represents a compromise between the diffusion coefficient of the anion and the cation.[1] If these diffusion coefficients are different, the species will tend to separate, thereby creating a minute charge density that prevents further separation. The charge density creates a nonuniform potential that acts to speed up the ion with the smaller diffusion coefficient and slow down the ion with the larger diffusion coefficient.

But equation 11.21 was derived without assuming that the current density is zero. The interesting and useful conclusion is that the concentration distribution in a solution of a single salt is governed by the same equation as the concentration distribution of a neutral species, even when a current is being passed.

The potential distribution in a solution of a single salt is to be determined from equation 11.20. An integrated form of this equation can be obtained from the expression 11.2 for the current density

$$
- \frac{\mathbf{i}}{z_{+}\nu_{+}F} = (z_{+}u_{+} - z_{-}u_{-})Fc\nabla\Phi + (D_{+} - D_{-})\nabla c. \tag{11.23}
$$

This equation shows directly how the potential gradient is related to the concentration gradient and the difference in diffusion coefficients for the diffusion of a salt in the absence of current:

$$
F\nabla\Phi = - \frac{D_{+} - D_{-}}{z_{+}u_{+} - z_{-}u_{-}} \nabla \ln c. \tag{11.24}
$$

This is the diffusion potential, discussed in connection with equation 11.11, which prevents any substantial separation of charge in a diffusing system. Equation 11.23 is analogous to equation 11.5, while equation 11.20 is analogous to equation 11.14.

In situations where the boundary conditions permit, equation 11.21 can be solved first for the concentration distribution. If the current density distribution is known, the potential distribution can then be readily determined from equation 11.23. If the current density distribution is not known, the potential distribution must be determined from equation 11.20 and the current distribution subsequently from equation 11.23.

However, it is frequently possible to determine the current density distribution at an electrode from the concentration distribution but without the potential distribution. The normal component of the velocity will be zero at the electrode. Let us also assume that only the cation reacts at the electrode, a common situation for a binary electrolyte. Then, the normal components of the cation and anion flux densities at the electrode are

$$
N_{+y} = \frac{i_{y}}{z_{+}F} = -z_{+}u_{+}F\nu_{+}c \frac{\partial\Phi}{\partial y} - D_{+}\nu_{+} \frac{\partial c}{\partial y} , \tag{11.25}
$$

and

$$
N_{-y} = 0 = -z_{-}u_{-}F\nu_{-}c \frac{\partial\Phi}{\partial y} - D_{-}\nu_{-} \frac{\partial c}{\partial y} , \tag{11.26}
$$

where $y$ is the distance from the electrode. Elimination of the potential gradient gives

$$
\frac{i_{y}}{z_{+}\nu_{+}F} = - \frac{z_{-}u_{-}D_{+} - z_{+}u_{+}D_{-}}{z_{-}u_{-}} \frac{\partial c}{\partial y} = - \frac{D}{1 - t_{+}} \frac{\partial c}{\partial y} aty = 0. \tag{11.27}
$$

Here $D$ is given by equation 11.22, and $t_{+}$ is the cation transference number given by equation 11.9, which reduces to $z u$

$$
t_{+} = 1 - t_{-} = \frac{+ +}{z_{+}u_{+} - z_{-}u_{-}} \tag{11.28}
$$

for a binary electrolyte. Equation 11.27 shows that the current density is directly related to the concentration derivative at the electrode.

In this discussion, we have treated the diffusion coefficients and mobilities (but not the conductivity) as constants. Usually these quantities depend upon the concentration. However, restriction to a constant-property fluid is common in the literature and has advantages of simplicity and generality. If we relax the assumption of constant properties, equation 11.23 still stands, but equation 11.21 is to be replaced by

$$
\frac{\partial c}{\partial t} + \mathbf{v} \cdot \nabla c = \nabla \cdot (D\nabla c) - \frac{\mathbf{i} \cdot \nabla t_{+}}{z_{+}\nu_{+}F} , \tag{11.29}
$$

where $D$ is given by equation 11.22 and $t_{+}$ by equation 11.28. The first term on the right is the expected generalization of the diffusion term in the convective-diffusion equation for a varying diffusion coefficient.

## 11.5 SUPPORTING ELECTROLYTE

When the flux equation 11.1 is inserted into the material-balance equation 11.3, one obtains

$$
\frac{\partial c_{i}}{\partial t} + \mathbf{v} \cdot \nabla c_{i} = z_{i}F\nabla \cdot (u_{i}c_{i}\nabla\Phi) + \nabla \cdot (D_{i}\nabla c_{i}) + R_{i}. \tag{11.30}
$$

This also uses the incompressibility of the fluid ($\nabla \cdot v = 0$). The equation is useful for describing the medium since the flux density has been eliminated, and it could therefore be used to determine the concentration distribution when the velocity and potential distributions are known. Equation 11.1 is still useful for formulating boundary conditions.

For a mass-transfer problem in forced convection, the velocity distribution can be assumed to be known, but usually the potential distribution needs to be determined. This means that equation 11.30 for each ionic species must be solved simultaneously, the electroneutrality equation 11.4 providing the additional relation needed to determine the potential. That is to say, all the equations are coupled through the potential. The problem thus posed is quite complicated.

We have already seen the simplification possible when only two ionic species are present. Then the requirement of electroneutrality allows the potential to be eliminated, and the concentration of the electrolyte satisfies the equation of convective diffusion. A similar simplification applies when migration and reactions in the bulk of the solution can be neglected. Then equation 11.30 becomes

$$
\frac{\partial c_{i}}{\partial t} + \mathbf{v} \cdot \nabla c_{i} = D_{i}\nabla^{2}c_{i}, \tag{11.31}
$$

for a constant diffusion coefficient. This is again the equation of convective diffusion.

In mass-transfer studies in electrolytic systems, in studies of electrode kinetics, and in some commercial electrochemical cells, a supporting or indifferent electrolyte is frequently added to increase the conductivity of the solution and thereby reduce the electric field. The mass transfer of minor species then will be primarily due to diffusion and convection, and the effect of migration can be qualitatively dismissed. The concentration distribution is then governed by equation 11.31.

Levich[2] has given a more formal statement of this procedure, one that also allows investigation of the concentration distribution of the major species. Let us develop this for three ionic components, the third of which is present in small amount. We do not consider the possibility of reaction in the bulk of the solution, that is, $R_{i} = 0$. In the zero approximation, one assumes that the minor constituent is absent and solves for the potential and the concentration of the major species by using the method for binary electrolytes (see Section 11.4). Let this solution be denoted by $c_{1}^{0}, c_{2}^{0}$, and $\Phi^{0}$.

Then we can write

$$
\begin{aligned}
c_{1} &= c_{1}^{0} + c_{1}^{(1)}, c_{2} = c_{2}^{0} + c_{2}^{(1)}, \\
c_{3} &= c_{3}^{(1)}, \Phi = \Phi^{0} + \Phi^{(1)}.
\end{aligned} \tag{11.32}
$$

These are substituted into the basic equations; and, in the first approximation, terms of degree greater than one in $c_{1}^{(1)}, c_{2}^{(1)}, c_{3}^{(1)}$, and $\Phi^{(1)}$ are dropped. The equations for the first approximation are then linear.

In many cases of importance, the minor constituent is the only one taking part in electrode reactions, and the zero solution yields constants for $c_{1}^{0}, c_{2}^{0}$, and $\Phi^{0}$. This applies to mass-transfer studies, where the system is selected so that the behavior of the minor component is of interest. For commercial cells, a loss of current efficiency would result if the supporting electrolyte were to participate in electrode reactions, hence the name indifferent electrolyte. For this case, the equations for the first approximation reduce to

$$
(1) \frac{\partial c_{3}^{(1)}}{\partial t} + \mathbf{v} \cdot \nabla c_{3}^{(1)} = D_{3}\nabla^{2}c_{3}^{(1)}, \tag{11.33}
$$

$$
\frac{\partial c_{1}}{\partial t} + \mathbf{v} \cdot \nabla c_{1}^{(1)} = D_{e}\nabla^{2}c_{1}^{(1)} + \frac{z_{3}u_{1}(D_{2} - D_{3})}{z_{1}u_{1} - z_{2}u_{2}} \nabla^{2}c_{3}^{(1)}, \tag{11.34}
$$

and

$$
- \frac{\mathbf{i}}{z_{1}F} = (z_{1}u_{1} - z_{2}u_{2})Fc_{1}^{0}\nabla\Phi^{(1)} + (D_{1} - D_{2})\nabla c_{1}^{(1)} + \frac{z_{3}}{z_{1}} (D_{3} - D_{2})\nabla c_{3}^{(1)}, \tag{11.35}
$$

where

$$
D_{e} = \frac{z_{1}u_{1}D_{2} - z_{2}u_{2}D_{1}}{z_{1}u_{1} - z_{2}u_{2}} \tag{11.36}
$$

is the diffusion coefficient of the supporting electrolyte. Here $c_{2}$ has been eliminated by means of the electroneutrality equation, and the mobilities and diffusion coefficients have been assumed to be constant.

The minor species obeys the equation of convective diffusion with its ionic diffusion coefficient; equation 11.33 is the same as equation 11.31. The supporting electrolyte obeys the equation of convective diffusion with the diffusion coefficient of the salt, but with an additional term of interaction with the minor species. The equations are to be solved in the order given: first, for the concentration of the minor component, second, for the concentration of the supporting electrolyte, and finally, for the potential from equation 11.35. In case the current is not known at this point, one can take the divergence of this equation (see equation 11.14) and solve a second-order differential equation for the potential.

It is not difficult to extend the development to a case where two minor constituents are involved in the electrode reaction but the major species are not involved. An example would be an oxidation-reduction reaction with a supporting electrolyte. Whether the above treatment applies to the reaction of a nonelectrolyte, such as oxygen, will be considered in the problems (see also Section 19.3).

The treatment of a supporting electrolyte can be considered to be the beginning of a perturbation expansion of the problem. The expansion parameter would be a characteristic concentration of the minor species divided by a characteristic concentration of the supporting electrolyte. The procedure is, of course, valid only when this ratio is small. In practice, one is usually content to solve equation 11.33 for the minor component.

The concept of supporting electrolytes raises a number of interesting and paradoxical questions. Some of these are considered in Chapter 19.

## 11.6 MULTICOMPONENT DIFFUSION BY ELIMINATION OF THE ELECTRIC FIELD

Multicomponent diffusion in nonelectrolytic solutions has been treated in the literature. In concentrated solutions, the diffusing species interact with each other; but in dilute solutions, each species diffuses independently according to its own concentration gradient and diffusion coefficient. However, in a dilute electrolytic solution even in the absence of current, the solute species do not diffuse independently. A diffusion potential will be established, and the diffusing ions will interact with it.

Substitution of equation 11.11 into the flux equation 11.1 yields

$$
\mathbf{N}_{i} = \frac{t_{i}}{z_{i}F} \mathbf{i} - D_{i}\nabla c_{i} + \mathbf{v}c_{i} + \frac{t_{i}}{z_{i}} \sum_{j}z_{j}D_{j}\nabla c_{j}. \tag{11.37}
$$

To satisfy the condition of electroneutrality, the concentration of an ionic species $n$ can be eliminated:

$$
z_{n}c_{n} = -\sum_{j\neq n}z_{j}c_{j}, \tag{11.38}
$$

with the result $t t$

$$
\mathbf{N}_{i} = \frac{i}{z_{i}F} \mathbf{i} - D_{i}\nabla c_{i} + \mathbf{v}c_{i} + \frac{i}{z_{i}} \sum_{j}z_{j}(D_{j} - D_{n})\nabla c_{j}. \tag{11.39}
$$

These equations for all minor species except species $n$ can be substituted into the appropriate material balances (equation 11.3) to give

$$
\frac{\partial c_{i}}{\partial t} + \mathbf{v} \cdot \nabla c_{i} = D_{i}\nabla^{2}c_{i} + R_{i} - \frac{\mathbf{i} \cdot \nabla t_{i}}{z_{i}F} - \sum_{j} \frac{z_{j}}{z_{i}} (D_{j} - D_{n})\nabla \cdot (t_{i}\nabla c_{j}). \tag{11.40}
$$

Even in the absence of current and homogeneous chemical reactions, diffusion of species in an electrolytic solution is coupled in much the same way as diffusion in concentrated, multicomponent, nonelectrolytic solutions. One may also note that the migration flux density $-z_{i}u_{i}Fc_{i} \nabla \Phi$ is not the same as $t_{i}i / z_{i}F$ when there are concentration gradients. This was discussed before in connection with equation 11.10.

## 11.7 MOBILITIES AND DIFFUSION COEFFICIENTS

We mentioned in Section 11.1 that a single driving force, the gradient of the electrochemical potential of a species, is appropriate for both diffusion and migration. We are thus led to expect that the ionic mobility and diffusion coefficient are related. This relationship is provided by the Nernst-Einstein equation

$$
D_{i} = RTu_{i}. \tag{11.41}
$$

This equation is strictly applicable only at infinite dilution, although its failure is related to the approximate nature of the flux equation 11.1. The quantities $D_{i}$ and $u_{i}$ in equation 11.41 are not adequately defined at nonzero concentrations, and further inquiry into the nature of this equation should await the consideration of concentrated electrolytes in Chapter 12.

With the Nernst-Einstein relation, equations 11.7 and 11.41 can be combined to give

$$
\kappa = \frac{F^{2}z_{+}c_{+}(z_{+}D_{+} - z_{-}D_{-})}{RT} , \tag{11.42}
$$

and the expression 11.22 for the diffusion coefficient of a binary electrolyte becomes

$$
D = \frac{D_{+}D_{-}(z_{+} - z_{-})}{z_{+}D_{+} - z_{-}D_{-}} . \tag{11.43}
$$

One commonly encounters the statement that “a salt bridge used to eliminate liquid-junction potentials should contain a salt with equal cation and anion transference numbers.” (Liquid-junction potentials are diffusion potentials that arise when one connects two electrolytic solutions of different composition; see Chapter 6.) This can be interpreted with the aid of the Nernst-Einstein equation. For the solution of a single salt, the transference numbers are nominally independent of concentration (due to electroneutrality) and are given by equation 11.28. With equation 11.41 we have

$$
t_{+} = \frac{z_{+}D_{+}}{z_{+}D_{+} - z_{-}D_{-}} , t_{-} = \frac{-z_{-}D_{-}}{z_{+}D_{+} - z_{-}D_{-}} . \tag{11.44}
$$

Table 11.1 Values of equivalent conductances and diffusion coefficients of selected ions at infinite dilution in water at $25^\circ\text{C}$

| $\lambda_{i}^{0}$ | $D_{i}\times10^{5}$ | $\lambda_{i}^{0}$ | $D_{i}\times10^{5}$ |  |  |  |  |
| Ion | $z_{i}$ | ($S\cdot cm^{2}/mol$) | ($cm^{2}/s$) | Ion | $z_{i}$ | ($S\cdot cm^{2}/mol$) | ($cm^{2}/s$) |
| $H^{+}$ | 1 | 349.8 | 9.312 | $OH^{-}$ | -1 | 197.6 | 5.260 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $Li^{+}$ | 1 | 38.69 | 1.030 | $Cl^{-}$ | -1 | 76.34 | 2.032 |
| $Na^{+}$ | 1 | 50.11 | 1.334 | $Br^{-}$ | -1 | 78.3 | 2.084 |
| $K^{+}$ | 1 | 73.52 | 1.957 | $I^{-}$ | -1 | 76.8 | 2.044 |
| $NH_{4}^{+}$ | 1 | 73.4 | 1.954 | $NO_{3}^{-}$ | -1 | 71.44 | 1.902 |
| $Ag^{+}$ | 1 | 61.92 | 1.648 | $HCO_{3}^{-}$ | -1 | 41.5 | 1.105 |
| $Tl^{+}$ | 1 | 74.7 | 1.989 | $HCO_{2}^{-}$ | -1 | 54.6 | 1.454 |
| $Mg^{2+}$ | 2 | 53.06 | 0.7063 | $CH_{3}CO_{2}^{-}$ | -1 | 40.9 | 1.089 |
| $Ca^{2+}$ | 2 | 59.50 | 0.7920 | $SO_{4}^{2-}$ | -2 | 80 | 1.065 |
| $Sr^{2+}$ | 2 | 59.46 | 0.7914 | $Fe(CN)_{6}^{3-}$ | -3 | 101 | 0.896 |
| $Ba^{2+}$ | 2 | 63.64 | 0.8471 | $Fe(CN)_{6}^{3-}$ | -4 | 111 | 0.739 |
| $Cu^{2+}$ | 2 | 54 | 0.72 | $IO_{4}^{-}$ | -1 | 54.38 | 1.448 |
| $Zn^{2+}$ | 2 | 53 | 0.71 | $ClO_{4}^{-}$ | -1 | 67.32 | 1.792 |
| $La^{3+}$ | 3 | 69.5 | 0.617 | $BrO_{3}^{-}$ | -1 | 55.78 | 1.485 |
| $Co(NH_{3})_{6}^{3+}$ | 3 | 102.3 | 0.908 | $HSO_{4}^{-}$ | -1 | 50 | 1.33 |
| $Fe^{2+}$ | 2 | 54 | 0.72 | $Fe^{3+}$ | 3 | 68.4 | 0.61 |

Equality of the transference numbers, coupled with the Nernst-Einstein equation, implies that the diffusion coefficients are equal for symmetric salts ($z_{+} = -z_{-}$). Then, the concentration can vary without giving rise to diffusion potentials (see equation 11.24 or 11.11). (We still do not have a satisfactory answer to the question of what happens at the junctions of the salt bridge with the two solutions we were trying to connect.)

Alternatively, equation 11.11 can now be written, by means of the Nernst-Einstein relation, as

$$
F\nabla\Phi = - \frac{F}{\kappa} \mathbf{i} - RT \sum_{i} \frac{t_{i}}{z_{i}} \nabla \ln c_{i}. \tag{11.45}
$$

Table 11.1 gives an indication of the magnitudes of ionic diffusion coefficients and mobilities. Ionic mobilities are usually not found directly in the literature; instead values of ionic equivalent conductances are reported. These are related to ionic mobilities by

$$
\lambda_{i} = |z_{i}|F^{2}u_{i}. \tag{11.46}
$$

Ionic diffusion coefficients can then be calculated with the aid of the Nernst-Einstein relation:

$$
D_{i} = \frac{RT\lambda_{i}}{z_{i} F^{2}} . \tag{11.47}
$$

Table 11.1 shows that most ionic diffusion coefficients in aqueous solution are about 1 or $2 \times 10^{-5} cm^{2}/s$. Exceptions are hydrogen ions and hydroxyl ions, for which $D_{i}$ values are 9.3 and $5.3 \times 10^{-5} cm^{2}/s$.

The equivalent conductance $\Lambda$ of a single salt is the sum of the values for the two ions

$$
\Lambda = \lambda_{+} + \lambda_{-} \tag{11.48}
$$

and is related to the conductivity of the solution by

$$
\Lambda = \frac{\kappa}{z_{+}\nu_{+}c} . \tag{11.49}
$$

The value of $\Lambda$ will thus be about $100\,\text{S}$\cdot $cm^{2}/mol$ except for acids and bases. The conductivity of the solution is obtained by multiplying $\Lambda$ by the equivalent concentration $z_{+}\nu_{+}c$, but this should be in $mol/cm^{3}$ in order for $\kappa$ to be in S/cm. Thus, the conductivity of $0.6\,\text{M}$ NaCl solution (roughly sea water) will be about $0.04\,\text{S/cm}$ when due allowance is made for the concentration dependence of $\Lambda$.

The transference number of an ion in a binary salt solution will be

$$
t_{+} = 1 - t_{-} = \frac{\lambda_{+}}{\lambda_{+} + \lambda_{-}} \tag{11.50}
$$

and will be close to 0.5 except for acids and bases, where $t_{+}$ can be as high as 0.8 or as low as 0.2. For solutions with an excess of inert electrolyte, the transference number of a minor ionic species is proportional to its concentration and inversely proportional to the concentration of the supporting electrolyte and hence will be small.

Ionic equivalent conductances, such as those in Table 11.1, are ordinarily determined by measuring the equivalent conductance $\Lambda$ and the transference number $t_{+}$ for solutions of single salts and extrapolating the values so obtained to infinite dilution. Equations 11.48 and 11.50 then yield $\lambda_{+}$ and $\lambda_{-}$. Good agreement is usually obtained for, say, $\lambda_{i}$ for chloride ions determined from solutions of NaCl and separately from solutions of KCl. Diffusion coefficients calculated from equation 11.43 are also in good agreement with values measured at high dilution.

An approximate guide to the temperature dependence of ionic diffusion coefficients is provided by the Stokes-Einstein relationship

$$
D_{i} = \frac{RT}{6\pi\mu R_{i}} , \tag{11.51}
$$

where $\mu$ is the viscosity of the solution and $R_{i}$ is the radius of a hydrated ion. Thus, ionic diffusion coefficients and equivalent conductances can vary by 2 to 3 percent per kelvin. This is a fairly strong temperature dependence. Equation 11.51 can also be used to estimate the concentration dependence of ionic diffusion coefficients.

## 11.8 ELECTRONEUTRALITY AND LAPLACE’S EQUATION

The electroneutrality equation 11.4 is not a fundamental law of nature. A more nearly correct relationship would be Poisson’s equation, which, for a medium of uniform dielectric constant, reads (see equation 3.8)

$$
\nabla^{2}\Phi = - \frac{F}{\epsilon} \sum_{i}z_{i}c_{i} \tag{11.52}
$$

and relates the charge density to the Laplacian of the electric potential. The proportionality constant in this equation is Faraday’s constant $F$ divided by the permittivity or dielectric constant $\epsilon$. The value of this proportionality constant is quite large ($1.392 \times 10^{16} V\cdot\text{cm}$/mol for a relative dielectric constant of 78.303), so that what, in terms of concentrations, would be a negligible deviation from electroneutrality amounts to a considerable deviation from Laplace’s equation for the potential.

Another way of saying the same thing is that $F/\epsilon$ is so large that an appreciable separation of charge would require prohibitively large electric forces. Still another way is that the conductivity is so large that any initial charge density would be neutralized very rapidly or would rapidly flow to the boundaries of the solution (see Problem 11.12).

The equations given in Section 11.1, with appropriately stated boundary conditions, are sufficient to describe transport processes in electrolytic solutions. Therefore, the use of both Poisson’s equation and electroneutrality would be inconsistent. The proper thing to do is to replace Poisson’s equation in the analysis by the electroneutrality condition (11.4) on the basis of the large value of $F/\epsilon$. Thus, electroneutrality does not imply Laplace’s equation for the potential

$$
\nabla^{2}\Phi = 0; \tag{11.53}
$$

this would be inconsistent. Of course, one could retain Poisson’s equation and discard the assumption of electroneutrality in the description of electrochemical systems. However, the close adherence of electrolytic solutions to the condition of electroneutrality, as well as the consequent mathematical simplification in the treatment of specific problems, justifies the approach taken here. For the perturbation analysis of phenomena near an electrode with the use of Poisson’s equation, see Refs. [3, 4].

Electroneutrality and Laplace’s equation are firmly entrenched in electrochemistry, but the assumption of electroneutrality does not imply that Laplace’s equation holds for the potential. In many cases, the distribution of potential and current in cells of various configurations is determined from Laplace’s equation for the potential and Ohm’s law

$$
\mathbf{i} = -\kappa\nabla\Phi \tag{11.54}
$$

for the current. This procedure is valid when the current is not appreciably limited by mass transfer of reactants to the electrodes. Then the concentrations are fairly constant, and equation 11.54 applies with a fairly constant conductivity. Conservation of charge then yields Laplace’s equation for the potential (see equations 11.14 through 11.16). This justification of Laplace’s equation is considerably different from the statement that electroneutrality implies Laplace’s equation for the potential. The procedure outlined here can be expected to lead to inconsistencies if one subsequently attempts to investigate the detailed behavior of each species in the solution near electrodes.

It should be pointed out that it is not permissible to neglect the charge density in the electrode double layer, since the electric field is indeed very large in this region. This region may be 1 to $10\,\text{nm}$ in thickness and is treated in Section 7.4. The double layer can legitimately be regarded as part of the interface and not part of the solution. In extremely dilute solutions, the charge density may also be appreciable compared to the total ionic concentration.

Next we illustrate the validity of the assumption of electroneutrality by means of an example. Let us consider a cell in which a binary electrolyte is used to deposit the cation on the cathode while the anode dissolves and replenishes the solution. Let us further simplify the problem by assuming a steady state with no convection and with variations in only one dimension. This is not supposed to represent a common system; it is merely a test of the electroneutrality assumption. Consider a uniunivalent electrolyte, such as silver nitrate, and use the Nernst-Einstein relation (equation 11.41) throughout.

The procedure is to solve the problem using the electroneutrality equation, and, in the end, the deviation from electroneutrality can be assessed by means of Poisson’s equation 11.52. Since the flux of the anion is zero, equation 11.1 yields

$$
Fc \frac{d\Phi}{dx} = RT \frac{dc}{dx} . \tag{11.55}
$$

Equation 11.23 becomes

$$
- \frac{i}{F} = (u_{+} + u_{-})Fc \frac{d\Phi}{dx} + (D_{+} - D_{-}) \frac{dc}{dx} = 2D_{+} \frac{dc}{dx} . \tag{11.56}
$$

Integration gives the steady-state concentration in terms of the current density,

$$
c = c_{avg} - \frac{i}{2D_{+}F} (x - \frac{1}{2} L), \tag{11.57}
$$

where $c_{avg}$ is the average concentration in the cell, $x$ is the distance measured from one electrode, and $L$ is the distance between the electrodes.

Now for

$$
i = \pm \frac{4D_{+}Fc_{avg}}{L} \tag{11.58}
$$

the concentration at one electrode will drop to zero, and the limiting current is attained. A higher current can be passed only if another electrode reaction occurs. Let us operate at half of the limiting current, so that

$$
c = \frac{c_{avg}}{2} (1 + \frac{2x}{L} ). \tag{11.59}
$$

Equation 11.55 gives

$$
\frac{d^{2}\Phi}{dx^{2}} = - \frac{4RT}{F} \frac{1}{(L + 2x)^{2}} . \tag{11.60}
$$

If, at the same time, both electroneutrality and Poisson’s equation were exact, this second derivative would be equal to zero, but it is not. Thus, one can see the incompatibility of these relationships.

Let us test the electroneutrality assumption by calculating the charge density and the difference in concentration of anions and cations required to produce this value of $d^{2}\Phi/dx^{2}$.

$$
\frac{d^{2}\Phi}{dx^{2}} = - \frac{4RT}{F} \frac{1}{(L + 2x)^{2}} = - \frac{F}{\epsilon} (c_{+} - c_{-}). \tag{11.61}
$$

At $25^\circ\text{C}$ and for a relative dielectric constant of 78.303, $RT/F = 25.692\,\text{mV}$, and $\epsilon RT/F^{2} = 1.846 \times 10^{-18}$ mol/cm. For $L = 0.1\,\text{mm}$ and $x = 0.05\,\text{mm}$, this gives

$$
\frac{d^{2}\Phi}{dx^{2}} = -256.92V/cm^{2} \tag{11.62}
$$

and

$$
c_{+} - c_{-} = 1.846 \times 10^{-14} mol/cm^{3} = 1.846 \times 10^{-11} mol/liter. \tag{11.63}
$$

This indicates that the assumption of electroneutrality is very good in electrochemical systems.

## 11.9 MODERATELY DILUTE SOLUTIONS

When the gradient of the electrochemical potential is used as the driving force for diffusion and migration, the flux density equation 11.1 for an ionic component becomes

$$
\mathbf{N}_{i} = -u_{i}c_{i}\nabla\mu_{i} + c_{i}\mathbf{v}. \tag{11.64}
$$

The driving force per mole is $- \nabla \mu_{i}$. Multiplication by the mobility $u_{i}$ gives the velocity for diffusion and migration, and multiplication by the concentration $c_{i}$ gives the contribution to the net flux $N_{i}$. With the use of the Nernst-Einstein relation 11.41, equation 11.64 becomes

$$
\mathbf{N}_{i} = - \frac{D_{i}c_{i}}{RT} \nabla\mu_{i} + c_{i}\mathbf{v}. \tag{11.65}
$$

The use of the electrochemical potential avoids the problem of defining the electric potential in a medium of varying composition. However, substitution of equation 11.64 into the material balance 11.3 yields

$$
\frac{\partial c_{i}}{\partial t} + \mathbf{v} \cdot \nabla c_{i} = \nabla \cdot (u_{i}c_{i}\nabla\mu_{i}) + R_{i}. \tag{11.66}
$$

Here one does not have a simple equation for the concentration, as in the case of the equation of convective diffusion 11.31, since $\mu_{i}$ depends on the local electrical state as well as the local composition.

One way to proceed is to define an electric potential on the basis of a chosen ionic species $n$ (the quasi-electrostatic potential; see equation 3.18):

$$
\mu_{n} = RT \ln c_{n} + z_{n}F\Phi. \tag{11.67}
$$

Then we can write for the gradient of the electrochemical potential of any species

$$
\nabla\mu_{i} = \nabla(\mu_{i} - \frac{z_{i}}{z_{n}} \mu_{n}) + \frac{z_{i}}{z_{n}} \nabla\mu_{n}. \tag{11.68}
$$

The term in parentheses now corresponds to a neutral combination of ions and can be expressed as

$$
\begin{aligned}
\mu_{i} - \frac{z_{i}}{z_{n}} \mu_{n} &= RT [\ln (a_{i}^{\theta}c_{i}f_{i}) - \frac{z_{i}}{z_{n}} \ln (a_{n}^{\theta}c_{n}f_{n})] \\
&= RT (\ln a_{i}^{\theta} - \frac{z_{i}}{z_{n}} \ln a_{n}^{\theta}) + RT (\ln c_{i} - \frac{z_{i}}{z_{n}} \ln c_{n}) \\
&\quad + RT (\ln f_{i} - \frac{z_{i}}{z_{n}} \ln f_{n}).
\end{aligned} \tag{11.69}
$$

These combinations of $a_{i}^{\theta'}s$ and ionic activity coefficients $f_{i}'s$ are well defined according to the considerations of Section 2.3, and there need be no hesitation in their use.

At uniform temperature, equation 11.68 now becomes

$$
\nabla\mu_{i} = RT\nabla \ln c_{i} + z_{i}F\nabla\Phi + RT\nabla(\ln f_{i} - \frac{z_{i}}{z_{n}} \ln f_{n}), \tag{11.70}
$$

and equation 11.65 becomes

$$
\mathbf{N}_{i} = - \frac{z_{i}D_{i}F}{RT} c_{i}\nabla\Phi - D_{i}\nabla c_{i} - D_{i}c_{i}\nabla(\ln f_{i} - \frac{z_{i}}{z_{n}} \ln f_{n}) + c_{i}\mathbf{v}. \tag{11.71}
$$

Let

$$
f_{i,n} = \frac{f_{i}}{f_{n}^{z_{i}/z_{n}}} , \tag{11.72}
$$

so that equation 11.71 can be written as

$$
\mathbf{N}_{i} = - \frac{z_{i}D_{i}F}{RT} c_{i}\nabla\Phi - D_{i}\nabla c_{i} - D_{i}c_{i}\nabla \ln f_{i,n} + c_{i}\mathbf{v}. \tag{11.73}
$$

The electric potential $\Phi$ is introduced because we need a means of assessing the electrical state of the solution. Its arbitrariness is indicated by the necessity of choosing a particular ionic species $n$ in equation 11.67. The advantage of this procedure is that the structure of the equations is now essentially the same as that of the dilute-solution theory of Section 11.1. There are flux equations 11.73 and material-balance equations 11.3 for each species, and these correspond to the unknown flux densities $N_{i}$ and concentrations $c_{i}$. In addition, there is the electroneutrality equation 11.4 corresponding to the unknown potential $\Phi$. Calculation procedures worked out for the dilute-solution theory can still be applied here.

The equations are now more complicated than before because the activity coefficients $f_{i,n}$ relative to species $n$ depend on the local composition of the solution. Here the thermodynamic properties of multicomponent solutions, discussed in Section 4.5, can be applied to express these activity coefficients in terms of the concentrations. This procedure also shows how activity coefficients can be introduced into the dilute-solution theory without using activity coefficients of individual ions. The arbitrariness in the potential $\Phi$ and the reference of ionic activities to the species $n$ reflect in a complementary manner the arbitrariness in selecting species $n$ in equation 11.67. However, the potential $\Phi$ is well defined, though arbitrary, and can be used to determine relationships of the electrical state at phase boundaries.

At the same time, this procedure illuminates the limitations of the dilute-solution theory. For sufficiently dilute solutions, $f_{i,n} \rightarrow 1$ (see equation 2.19). The use of an electric potential $\Phi$ in the dilute-solution theory is therefore not vague; which species $n$ is chosen becomes immaterial when the solution is so dilute that $f_{i,n} \rightarrow 1$. One also sees that variations in $f_{i,n}$ are neglected in the dilute-solution theory. This theory works fairly well in moderately concentrated solutions, not so much because $f_{i,n}$ is close to 1 as because variations in $f_{i,n}$ can be neglected.

The use of electrochemical potentials and the considerations of activity-coefficient variations might appear to be the most important first correction to dilute-solution theory and have been treated as such in references [5, 6] and in Chapter 6 on the calculation of the potentials of cells with liquid junctions. However, the variation of ionic diffusion coefficients with concentration may be equally important. It should also be recalled that interactions between a diffusing species and species other than the solvent are not included in equation 11.65 or 11.73 and that the fluid velocity $v$ has not been carefully defined. These are considered in the next chapter.

## PROBLEMS

11.1 Write down expressions for the diffusion coefficient $D$ of the electrolyte, the cation transference number $t_{+}$, and the conductivity $\kappa$ for solutions of sulfuric acid when the electrolyte is assumed to dissociate either as $H_{2}SO_{4} \rightleftharpoons H^{+} + HSO_{4}^{-}$ or as $H_{2}SO_{4} \rightleftharpoons 2H^{+} + SO_{4}^{2-}$.

Make numerical comparisons for these quantities on the basis of the information given in Section 11.7.

11.2 At the negative electrode in a lead-acid battery, the reaction is Pb(s) $+ SO_{4}^{2-} \rightleftharpoons PbSO_{4}(s) + 2e^{-}$.

Regard the solution as a binary electrolyte of $H_{2}SO_{4}$ dissociated into $H^{+}$ and $SO_{4}^{2-}$ ions and show that the current density at the electrode surface is related to the concentration gradient by $i_{y} D \partial c$ $= -$ at $y = 0$, $z_{-}\nu_{-}F 1 - t_{-} \partial y$ analogous to equation 11.27. Discuss any difficulties presented by the presence of the solid $PbSO_{4}$ at the electrode.

11.3 At the positive electrode in a lead-acid battery, the reaction is $PbO_{2}(s) + SO_{4}^{2-} + 4H^{+} + 2e^{-} \rightleftharpoons PbSO_{4}(s) + 2H_{2}O$.

Regard the solution as a binary electrolyte of $H_{2}SO_{4}$ dissociated into $H^{+}$ and $SO_{4}^{2-}$ ions, and show that the current density at the electrode surface is related to the concentration gradient by $i_{y}$ 2D $\partial c$ $= -$ at $y = 0$, $F 2 - t_{+} \partial y$ analogous to equation 11.27. Discuss any difficulties presented by the presence of the solid $PbSO_{4}$ at the electrode.

11.4 The treatment of supporting electrolyte in Section 11.5 should be applicable to the reaction of a dissolved, neutral species such as oxygen:

$O_{2} + 2H_{2}O + 4e^{-} \rightleftharpoons 4OH^{-}$.

Would the concentration of supporting electrolyte change at all near the electrode surface?

Equation 11.34 suggests that it would not since $z_{3} = 0$ in this case. Sketch the concentration profiles for the various species when the supporting electrolyte is

(a) NaOH

(b) NaCl

(c) HCl Rationalize the shape of each profile in terms of the net flux density of the species determined by the electrode reaction and the contributions of diffusion, migration, and convection to this flux density. Remember that the condition of electroneutrality must be satisfied.

For NaCl as a supporting electrolyte, there must be two minor species, $O_{2}$ and $OH^{-}$. For HCl as a supporting electrolyte, it should be convenient to write the electrode reaction as $O_{2} + 4H^{+} + 4e^{-} \rightleftharpoons 2H_{2}O$.

11.5 The diffusion coefficients of cupric ions and sulfate ions at infinite dilution are $0.713 \times 10^{-5}$ and $1.065 \times 10^{-5} cm^{2}/s$, respectively at $25^\circ\text{C}$. Estimate the transference number of the cupric ion at infinite dilution and compare with the value 0.363 at a concentration of $0.1\,\text{M}$. Note that the Nernst-Einstein equation $D_{i} = RTu_{i}$ relates the diffusion coefficient to the mobility.

11.6 The conductivity of aqueous sodium chloride solutions becomes proportional to the concentration such that $\kappa/c$ approaches $126.45\,\text{S}$\cdot $cm^{2}/mol$ at infinite dilution and the cation transference number approaches 0.396 at $25^\circ\text{C}$. Estimate the diffusion coefficient of the salt at infinite dilution.

11.7 Dissolved oxygen at a concentration of $9.5 \times 10^{-4} M$ is reacted at the limiting current from a $5\,\text{M}$ KOH solution where the diffusion coefficient of oxygen is estimated to be $2.3 \times 10^{-5} cm^{2}/s$ and that of KOH is about $5 \times 10^{-5} cm^{2}/s$. The diffusion layer near the electrode can be treated as a stagnant region of thickness $50\,\text{\mum}$.

(a) Estimate the magnitude of the limiting current density.

(b) Obtain an expression for the concentration profile of potassium ions.

(c) Estimate a numerical value for the concentration of potassium ions adjacent to the surface (outside the diffuse part of the double layer).

(d) Obtain an expression for the concentration profile of hydroxide ions.

11.8 Consider a rotating-disk electrode $1\,\text{cm}$ in diameter and rotating at $2000\,\text{rpm}$. It is in a solution of $1.0\,\text{M}$ $FeCl_{2}$ and $1.0\,\text{M}$ NaCl. At $25^\circ\text{C}$, the viscosity of the solution is estimated to be 1.302 $mPa\cdot s$, and the density is estimated as $1.20\,\text{g/cm}^{3}$. The limiting ferrous ion diffusion coefficient at zero concentration is found to be $0.72 \times 10^{-5} cm^{2}/s$, where $\mu$ is 0.89 $mPa\cdot s$.

(a) Calculate the limiting current assuming that there is no hydrogen evolution.

(b) What is the value of the thickness of a Nernst stagnant diffusion layer that approximates the mass-transfer characteristics of the rotating disk?

(c) Calculate the value of the Debye length corresponding to the bulk solution.

11.9 Estimate the electrical conductivity of pure water.

11.10 Because Li reacts readily with water, the solvent in the cell of Problem 2.21 is propylene carbonate. The electrolyte is LiCl. Sketch the concentration profiles of the ions in the gap between the two electrodes, and discuss these profiles in terms of the net flux, the diffusive flux, and the migration flux. You may assume that a steady state exists within this gap.

11.11 When the current flow is interrupted in the cell of Problem 11.10, the concentration profile continues to exist for some time and may then relax over a period of some seconds to minutes.

To assess to what extent potential losses can be associated with different phenomena involved in the cell, a second, lithium reference electrode is used, and it is desired to estimate the potential of the following cell:

LiCl LiCl $0.5\,\text{mol/kg}$ transition $0.1\,\text{mol/kg}$ Li Li.

in propylene region in propylene carbonate carbonate Assume that the $Li^{+}$ ion is half as mobile as the chloride ion, and use the Debye-Hückel expression for the activity coefficient with an ion-size parameter of a $= 0.3\,\text{nm}$, a permittivity $\epsilon$ equal to $63\epsilon_{0}$, and $\rho_{0} = 1.203\,\text{g/cm}^{3}$.

11.12 Suppose that an electric charge distribution is established initially in a conducting medium.

Determine a time constant for the flow of this charge to the boundaries of the medium. Assume that Ohm’s law is obeyed with a constant conductivity $\kappa$. Obtain a numerical value for the time constant if $\kappa = 0.01\,\text{S/cm}$ and $\epsilon/\epsilon_{0} = 79$.

## NOTATION

- $a_{i}^{\theta}$ property expressing secondary reference state, $\text{liter/mol}$

- $c$ molar concentration of a single electrolyte, $mol/cm^{3}$

- $c_{i}$ concentration of species $i, mol/cm^{3}$

- $D$ diffusion coefficient of electrolyte, $cm^{2}/s$

- $D_{i}$ diffusion coefficient of species $i, cm^{2}/s$

- $f_{i}$ molar activity coefficient of species $i$

- $f_{i.n}$ molar activity coefficient of species $i$ relative to the ionic species $n$

- $F$ Faraday’s constant, 96,$487\,\text{C}$/mol

- $i$ current density, $A/cm^{2}$

- $L$ distance between electrodes, $\text{cm}$

- $N_{i}$ flux of species $i, mol/cm^{2}\cdot s$

- $R$ universal gas constant, $8.3143\,\text{J/mol}$\cdot $K$

- $R_{i}$ rate of homogeneous production of species $i, mol/cm^{3}\cdot s$

- $t$ time, $s$

- $t_{i}$ transference number of species $i$

- $T$ absolute temperature, $K$

- $u_{i}$ mobility of species $i, cm^{2}\cdot mol/J\cdot s$

- $v$ fluid velocity, $\text{cm/s}$

- $z_{i}$ charge number of species $i$

- $\epsilon$ permittivity, $\text{F/cm}$

- $\epsilon_{0}$ permittivity of free space, $8.8542 \times 10^{-14}$ F/cm

- $\kappa$ conductivity, $\text{S/cm}$

- $\lambda_{i}$ ionic equivalent conductance, $S\cdot cm^{2}/mol$

- $\Lambda$ equivalent conductance of binary electrolyte, $S\cdot cm^{2}/mol$

- $\mu$ viscosity, $mPa\cdot s$

- $\mu_{i}$ electrochemical potential of species $i$, $\text{J/mol}$

- $\nu_{+}, \nu_{-}$ numbers of cations and anions into which a molecule of electrolyte dissociates

- $\Phi$ electric potential, $V$

## REFERENCES

1. W. Nernst, “Zur Kinetik der in Lösung befindlichen Körper’” Zeitschrift für physikalische Chemie 2 (1888), 613-637.

2. $V$. Levich, “The Theory of Concentration Polarization,” Acta Physicochimica URSS, 17 (1942), 257-307.

3. John Newman, “The Polarized Diffuse Double Layer,” Transactions of the Faraday Society, 61 (1965), 2229-2237.

4. William $H$. Smyrl and John Newman, “Double Layer Structure at the Limiting Current,” Transactions of the Faraday Society, 63 (1967), 207-216.

5. William $H$. Smyrl and John Newman, “Potentials of Cells with Liquid Junctions,” Journal of Physical Chemistry, 72 (1968), 4660-4671.

6. John Newman and Limin Hsueh, “Currents Limited by Gas Solubility,” Industrial and Engineering Chemistry Fundamentals, 9 (1970), 677-679.
