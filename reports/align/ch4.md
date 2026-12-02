# ch4: EN/ZH aligned prose blocks. Key = ZH block index. "EN: (unaligned)" means no reliable EN match; review against the English chapter file.

## [0]
EN: # Chapter 4: Activity Coefficients
ZH: # 第 4 章：活度系数

## [1]
EN: ACTIVITY COEFFICIENTS Due to long-range coulombic interactions between ions, the activity coefficients of electrolytes in dilute solutions behave differently from those of nonelectrolytes, as explained by the electrostatic theory of Debye and Hückel. This theory forms the basis for the empirical correlation of activity coefficients over a range of concentration, including the activity coefficients of solutions of several electrolytes.
ZH: 由于离子之间存在长程库仑相互作用，稀溶液中电解质的活度系数与非电解质溶液不同，Debye 与 Hückel 的静电理论对此作了解释。该理论是在一定浓度范围内对活度系数进行经验关联的基础，其中也包括若干种电解质溶液的活度系数。

## [2]
EN: ## 4.1 IONIC DISTRIBUTIONS IN DILUTE SOLUTIONS
ZH: ## 4.1 稀溶液中的离子分布

## [3]
EN: When an electrolyte dissolves in a solvent, it dissociates into cations and anions; this is the source of the electrical conductivity of the solution. This dissociation also manifests itself in the thermodynamic properties of the solution, as discussed in Section 2.3. For example, it leads to the presence of the factor $v$ in equation 2.28, and it is responsible for the large freezing-point depression and vapor-pressure lowering of solutions of electrolytes.
ZH: 电解质溶于溶剂时会解离成阳离子和阴离子，这就是溶液导电性的来源。如第 2.3 节所述，这种解离也体现在溶液的热力学性质上。例如，它使方程 2.28 中出现因子 $v$，并造成电解质溶液的凝固点大幅下降和蒸气压显著降低。

## [4]
EN: The distribution of ions is not completely random even in dilute solutions because of the attractive and repulsive electrical forces between ions. Consequently, the thermodynamic properties show further departures from those of nonelectrolytic solutions. Debye and Hückel[1] used an electrostatic model to describe these ionic distributions quantitatively.
ZH: 由于离子之间存在电性的吸引与排斥作用，即使在稀溶液中，离子的分布也并非完全随机。因此，其热力学性质进一步偏离非电解质溶液的性质。Debye 与 Hückel[1] 采用静电模型定量描述了这些离子分布。

## [5]
EN: Suppose that an ion of valence $z_{c}$ is at the origin of coordinates. Ions of opposite charge to this central ion will be attracted toward the origin, and ions of like sign will be repelled. Random thermal motion of the ions and the solvent molecules tends to counteract this electric effect and promote a random distribution of ions. The balance of these competing effects can be expressed by a Boltzmann distribution of ionic concentrations:
ZH: 假设价数为 $z_{c}$ 的离子位于坐标原点。与该中心离子电荷相反的离子将被吸引向原点，同号离子则被排斥。离子与溶剂分子的随机热运动倾向于抵消这种电效应，促使离子呈随机分布。这两种相互竞争效应的平衡可用离子浓度的 Boltzmann 分布表示：

## [7]
EN: where $c_{i\infty}$ is the average concentration of species $i$ and $\Phi$ is the electrostatic potential established around the central ion. The electrical interaction energy per mole is expressed as $z_{i}F\Phi$, and other contributions to the interaction energy are ignored. Far from the central ion, the potential $\Phi$ approaches zero, and, consequently, $c_{i}$ approaches $c_{i\infty}$.
ZH: 其中 $c_{i\infty}$ 是物种 $i$ 的平均浓度， $\Phi$ 是围绕中心离子建立的静电位。每个摩尔的电相互作用能表示为 $z_{i}F\Phi$ ，其他对相互作用能的贡献被忽略。远离中心离子时，势 $\Phi$ 趋近于零，因此 $c_{i}$ 趋近于 $c_{i\infty}$ 。

## [8]
EN: The potential $\Phi$ results not only from the central ion but also from other ions that are attracted toward or repelled from the origin. Its distribution is governed by Poisson’s equation 3.8
ZH: 电位 $\Phi$ 不仅由中心离子产生，也由被吸引向原点或被原点排斥的其他离子产生。其分布服从 Poisson 方程 3.8。

## [10]
EN: In a solution at equilibrium, radial symmetry prevails. In spherical coordinates, with the central ion at the origin, equation 4.2 becomes
ZH: 在平衡态溶液中，径向对称性占主导地位。在球面坐标系下，以中心离子为原点，方程 4.2 变为

## [12]
EN: The centers of other ions are supposed to be precluded from approaching within a distance a of the central ion because of the short-range repulsive forces. Thus equation 4.1 and hence equation 4.3 applies only for $r >$ a. The boundary condition at $r =$ a can be found by applying Gauss’s law 3.10 to the region within $r =$ a:
ZH: 由于短程斥力的作用，其他离子的中心不可能进入距中心离子 a 以内的范围。因此，方程 4.1 以及由此导出的方程 4.3 仅适用于 $r >$ a。将 Gauss 定律 3.10 应用于 $r =$ a 以内的区域，即可得到 $r =$ a 处的边界条件：

## [14]
EN: This is equivalent to the statement that the charge distribution around the central ion exactly counterbalances the charge on that ion. Thus, integration of equation 4.3 from a to $\infty$ gives
ZH: 这相当于说中心离子周围的电荷分布恰好平衡了该离子上的电荷。因此，对方程 4.3 从 a 到 $\infty$ 的积分得到

## [17]
EN: On the left is the integral of the charge density $\rho_{e}$ over the volume outside $r =$ a, and this is equated to the negative of the charge $z_{c}e$ on the central ion.
ZH: 左边是电荷密度 $\rho_{e}$ 在 $r =$ a 以外体积上的积分，它等于中心离子上电荷 $z_{c}e$ 的负值。

## [18]
EN: Equation 4.3 now describes the potential distribution near the central ion in terms of the known average concentrations $c_{i\infty}$ and other known parameters. To effect a solution, Debye and Hückel approximated the exponential terms in equation 4.3 as though the exponents were small:
ZH: 此时方程 4.3 已用已知的平均浓度 $c_{i\infty}$ 和其他已知参数来描述中心离子附近的电位分布。为求解该方程，Debye 与 Hückel 假定指数很小，对方程 4.3 中的指数项作了近似：

## [20]
EN: Equation 4.3 becomes
ZH: 方程 4.3 变为

## [22]
EN: where $\lambda$ is the Debye length given by
ZH: 其中 $\lambda$ 为 Debye 长度，由下式给出

## [24]
EN: The term involving $\sum_{i} z_{i} c_{i\infty}$ is zero because the solution is electrically neutral on the average.
ZH: 含有 $\sum_{i} z_{i} c_{i\infty}$ 的项为零，因为溶液平均而言是电中性的。

## [25]
EN: The solution of equation 4.8 satisfying the boundary condition 4.4 and the condition that $\Phi$ approaches zero as $r$ approaches infinity is
ZH: 方程 4.8 满足边界条件 4.4 以及 $r$ 趋于无穷时 $\Phi$ 趋于零这一条件的解为

## [27]
EN: The potential due to the central ion alone would be $z_{c}e/4\pi\epsilon r$. Therefore, equation 4.10 reveals that the other ions attracted toward the origin, being of opposite sign to the central ion, lower the magnitude of the potential and cause it to vanish rapidly at large distances from the central ion. Thus, ions at some distance are shielded from the charge of the central ion by these other ions.
ZH: 若只有中心离子，其电位应为 $z_{c}e/4\pi\epsilon r$。因此，方程 4.10 表明，被吸引向原点的其他离子因与中心离子符号相反，使电位的大小降低，并使其在距中心离子较远处迅速消失。于是，一定距离处的离子被这些其他离子屏蔽，感受不到中心离子的电荷。

## [28]
EN: The Debye length $\lambda$ is an important parameter describing the potential distribution. It has the value $\lambda = 9.6 \times 10^{-8}$ cm $= 0.96\,\text{nm}$ in a $0.1\,\text{M}$ aqueous solution of a uni-univalent electrolyte at $25^\circ\text{C}$. It is inversely proportional to ionic charges and the square root of concentration and directly proportional to the square roots of the permittivity and the absolute temperature. Figure 4.1 shows the distribution of anions and cations near a central cation as calculated from equations 4.1 and 4.10 for a $0.1\,\text{M}$ aqueous solution of a uni-univalent electrolyte at $25^\circ\text{C}$. The shielding ions form an ion cloud around the central ion, with a thickness on the order of the Debye length $\lambda$.
ZH: Debye 长度 $\lambda$ 是描述电位分布的重要参数。对于 $25^\circ\text{C}$ 下 $0.1\,\text{M}$ 的 1-1 型电解质水溶液，其值为 $\lambda = 9.6 \times 10^{-8}$ cm $= 0.96\,\text{nm}$。它与离子电荷和浓度的平方根成反比，与介电常数和绝对温度的平方根成正比。图 4.1 给出了按方程 4.1 和 4.10 计算的 $25^\circ\text{C}$ 下 $0.1\,\text{M}$ 的 1-1 型电解质水溶液中中心阳离子附近的阴离子与阳离子分布。屏蔽离子在中心离子周围形成离子云，其厚度约为Debye 长度 $\lambda$ 的量级。

## [29]
EN: The parameter a is generally regarded as an average value of the sum of the radii of pairs of hydrated ions. For a solution containing only one kind of anion and one kind of cation, the sum of the radii of a cation and an anion dominates this average since the long-range repulsive forces tend to prevent ions of like sign from interacting at short distances.
ZH: 参数 a 通常取为各对水合离子半径之和的平均值。对于只含一种阴离子和一种阳离子的溶液，阳离子与阴离子半径之和在这一平均值中占主导，因为长程斥力往往使同号离子难以在短距离内相互作用。

## [31]
EN: ## 4.2 ELECTRICAL CONTRIBUTION TO THE FREE ENERGY
ZH: ## 4.2 自由能的电学贡献

## [32]
EN: For an ideal solution of dissociated ions, the activity coefficient of neutral combinations of ions would be equal to unity. Important departures from ideality result from the coulombic electrical forces between ions. This effect can be assessed by means of the following thought experiment. Start with a given volume of solvent and also a reservoir, which is a large volume of solution containing ions at high dilution. Now imagine that the charge can be removed from the ions, and let this involve an amount of work $w_{1}$. The discharged ions are now to be transferred reversibly at constant volume from the reservoir to the given volume of solvent. The work involved in this process is the ideal or nonelectrical contribution to the change in the Helmholtz free energy A. The average concentration of a solute species in the new solution is now $c_{i}$.
ZH: 对于由解离离子组成的理想溶液，离子的中性组合的活度系数应等于 1。离子间的库仑电作用力使体系明显偏离理想行为。这一效应可通过如下思想实验来评估。取一定体积的溶剂，另取一个储液器，它是一大体积、离子高度稀释的溶液。设想将电荷从离子上移去，此过程涉及一定量的功 $w_{1}$。然后，在恒容下将失去电荷的离子从储液器可逆地转移到上述体积的溶剂中。该过程所涉及的功即为亥姆霍兹自由能 A 变化的理想（非电学）贡献。此时，新溶液中某种溶质的平均浓度为 $c_{i}$。

## [33]
EN: Finally, the ions are to be recharged simultaneously to their appropriate charge levels, an amount of work $w_{2}$ being expended in this process. This work $w_{2}$ is different from $w_{1}$ because the ions are now at a high enough concentration that they shield each other, and the potential distribution around a central ion is given by equation 4.10. The electrical contribution to the Helmholtz free energy is taken to be the difference between these two work terms:
ZH: 最后，使离子同时重新充电至各自的电荷水平，此过程消耗的功为 $w_{2}$。该功 $w_{2}$ 与 $w_{1}$ 不同，因为此时离子的浓度已足够高，彼此间产生屏蔽，中心离子周围的电位分布由方程 4.10 给出。亥姆霍兹自由能的电学贡献即取为这两项功之差：

## [35]
EN: It now remains to express this quantitatively.
ZH: 剩下的问题是如何定量地表达这一结果。

## [36]
EN: The work required to bring an element of charge $dq$ from infinity to a distance $r =$ a from a central ion is $\Phi(r =$ a) $dq$. Since all the ions are to be charged simultaneously, it is expeditious to let $\xi$ denote the fraction of the final charge carried by any ion at any time during the charging process. Then, the charge on an ion is $z_{i}e\xi$, and $dq = z_{i}e d\xi$, and $\xi$ varies from 0 to 1 during the charging process. The quantity $a/\lambda$ in equation 4.10 should be expressed as $\xi a/\lambda$ since $\lambda$ is inversely proportional to the charge level.
ZH: 将电荷元 $dq$ 从无限远处移至距中心离子 $r =$ a 处所需的功为 $\Phi(r =$ a) $dq$。由于所有离子是同时充电的，令 $\xi$ 表示充电过程中任一时刻任一离子所带电荷占其最终电荷的份额，可使表述简便。于是，离子上的电荷为 $z_{i}e\xi$，且 $dq = z_{i}e d\xi$，$\xi$ 在充电过程中由 0 变到 1。方程 4.10 中的 $a/\lambda$ 应表示为 $\xi a/\lambda$，因为 $\lambda$ 与电荷水平成反比。

## [37]
EN: The contribution to $w_{2} - w_{1}$ from charging a central ion of valence $z_{j}$ is, therefore,
ZH: 因此，对一个价数为 $z_{j}$ 的中心离子充电，对 $w_{2} - w_{1}$ 的贡献为：

## [39]
EN: The term in brackets is the difference between the potential at $r =$ a for the charging processes corresponding to $w_{2}$ and $w_{1}$. The electrical contribution to the Helmholtz free energy is now the sum of the contributions from charging the individual ions:
ZH: 括号中的项是相应于 $w_{2}$ 与 $w_{1}$ 的两种充电过程在 $r =$ a 处的电位之差。亥姆霍兹自由能的电学贡献则为对各单个离子充电所得贡献之和：

## [41]
EN: where $n_{j}$ is the number of moles of species $j$ and $L$ is Avogadro’s number. Integration gives
ZH: 其中 $n_{j}$ 为物种 $j$ 的摩尔数，$L$ 为阿伏伽德罗常数。积分得

## [43]
EN: where
ZH: 其中

## [45]
EN: The chemical potential of a species can be obtained by suitable differentiation of the Helmholtz free energy (see equation 2.8):
ZH: 某物种的化学势可由亥姆霍兹自由能经适当求导得到（见方程 2.8）：

## [47]
EN: From equation 4.14,
ZH: 由方程 4.14 可得

## [49]
EN: The electrical contribution to the chemical potential, therefore, is
ZH: 因此，化学势的电学贡献为

## [51]
EN: The second term arises from the fact that $\lambda$ depends on $c_{i}$. It should also be borne in mind that only neutral combinations of these chemical potentials are independent of the electrical state of the phase. Carrying out the differentiation in equation 4.18, we obtain
ZH: 第二项来自 $\lambda$ 依赖于 $c_{i}$ 这一事实。还应注意，只有这些化学势的中性组合才与相的电状态无关。对方程 4.18 求导可得

## [53]
EN: The above method of obtaining the electrical effect on the thermodynamic properties is known as the Debye charging process. The electrical contribution to the chemical potential can be arrived at more directly by means of the so-called Güntelberg charging process. Equation 4.16 shows that the chemical potential of a species is equal to the reversible work of transferring, at constant temperature and volume, one mole of the species to a large volume of the solution. The electrical contribution to $\mu_{i}$ then comes from charging one ion or a mole of ions in a solution in which all the other ions are already charged. The Debye length $\lambda$ is consequently treated as a constant in this process, and we have
ZH: 上述求取电学效应对热力学性质影响的方法称为 Debye 充电过程。利用所谓的 Güntelberg 充电过程，可以更直接地得到化学势的电学贡献。方程 4.16 表明，某物种的化学势等于在恒温恒容下将该物种 1 mol 转移到大量溶液中的可逆功。因此，$\mu_{i}$ 的电学贡献来自在其余离子均已带电的溶液中为一个离子或 1 mol 离子充电的过程。于是，在此过程中Debye 长度 $\lambda$ 被当作常数，从而得到

## [55]
EN: This result agrees with equation 4.19.
ZH: 这个结果与方程 4.19 相符。

## [56]
EN: For dilute solutions, the activity coefficient can now be expressed as
ZH: 对于稀溶液，活度系数现在可以表示为

## [58]
EN: The activity coefficient depends on the composition of the solution through the Debye length $\lambda$. Consequently, it is convenient to introduce the molar ionic strength $I'$ of the solution:
ZH: 活度系数通过 Debye 长度 $\lambda$ 依赖于溶液的组成。因此，引入溶液的摩尔离子强度 $I'$ 较为方便：

## [60]
EN: Then, equation 4.21 becomes
ZH: 于是，方程 4.21 变为

## [62]
EN: where
ZH: 其中

## [65]
EN: In applications, molal concentrations are frequently employed, and the molal ionic strength is defined as
ZH: 实际应用中常采用质量摩尔浓度，质量摩尔离子强度定义为

## [67]
EN: In dilute solutions, $c_{0}M_{0}$ is approximately equal to $\rho_{0}$, the density of the pure solvent, and one writes $I' = \rho_{0}I$. Consequently, in terms of the molal ionic strength, the activity coefficients are given by
ZH: 在稀溶液中，$c_{0}M_{0}$ 近似等于纯溶剂的密度 $\rho_{0}$，故可写作 $I' = \rho_{0}I$。因此，用质量摩尔离子强度表示时，活度系数由下式给出

## [69]
EN: where
ZH: 其中

## [71]
EN: Values of these parameters for aqueous solutions are given in Table 4.1.
ZH: 表 4.1 给出了水溶液中这些参数的值。

## [72]
EN: The Debye-Hückel limiting law is the limiting form of equation 4.23 or 4.27 as the ionic strength goes to zero.
ZH: 当离子强度趋于零时，Debye-Hückel 极限定律是方程 4.23 或 4.27 的极限形式。

## [74]
EN: This form, which has been verified experimentally, shows that the logarithm of the activity coefficient is proportional to the square root of the ionic strength. This is a stronger concentration dependence than one encounters in solutions of nonelectrolytes. The limiting law is independent of the parameter a. All the quantities entering into $\alpha$ and $\alpha'$ can be measured independently. The nonelectrical contributions to the logarithm of the activity coefficient should be proportional to the concentration or the ionic strength to the first power in dilute solutions. Thus, the limiting law of Debye and Hückel is valid because the effect of long-range electrical forces is so much larger than the effects usually encountered. Other effects are not, however, included in the theory of Debye and Hückel, and its validity is therefore restricted to dilute solutions.
ZH: 这一形式已经实验验证，表明活度系数的对数与离子强度的平方根成正比。这比在非电解质溶液中所见到的浓度依赖关系更强。极限定律与参数 a 无关。出现在 $\alpha$ 和 $\alpha'$ 中的所有量均可独立测量。在稀溶液中，非电学因素对活度系数对数的贡献应与浓度或离子强度的一次方成正比。因此，Debye 与 Hückel 极限定律之所以成立，是因为长程电作用力的效应远大于通常遇到的效应。然而，Debye 与 Hückel 理论并未计入其他效应，故其适用范围仅限于稀溶液。

## [75]
EN: Equation 4.16 gives no direct information on the electrical contribution to the chemical potential of the solvent. However, the Gibbs-Duhem equation can be used for this purpose. For variations at constant temperature and pressure, it reads
ZH: 方程 4.16 并未直接给出关于溶剂化学势电学贡献的信息。但可为此使用 Gibbs-Duhem 方程。在恒温恒压下作微小变化时，该方程写作

## [79]
EN: or
ZH: 或

## [81]
EN: Substitution of equation 4.27 gives
ZH: 将方程 4.27 代入，得

## [83]
EN: Integration gives
ZH: 积分给出

## [85]
EN: where
ZH: 其中

## [87]
EN: Comparison with equation 2.34 shows that the osmotic coefficient $\phi$ is
ZH: 与方程 2.34 的比较表明，渗透系数 $\phi$ 为

## [89]
EN: Since $\sigma$ approaches one as the ionic strength approaches zero, $1 - \phi$ is proportional to the square root of the ionic strength in dilute solutions of electrolytes.
ZH: 由于当离子强度趋近于零时， $\sigma$ 趋近于 1，因此 $1 - \phi$ 与电解质稀溶液中离子强度的平方根成正比。

## [90]
EN: ## 4.3 SHORTCOMINGS OF THE DEBYE-HÜCKEL MODEL
ZH: ## 4.3 Debye-Hückel 模型的局限性

## [91]
EN: The expression of Debye and Hückel for the activity coefficients of ionic solutions is valid only in dilute solutions. This restricted range of validity can be discussed in terms of neglected factors that would be important even in solutions of nonelectrolytes, in terms of the mathematical approximation 4.7, and from the point of view of sound application of the principles of statistical mechanics.
ZH: Debye 与 Hückel 关于离子溶液活度系数的表达式仅在稀溶液中有效。这一有限的有效范围可从以下三方面讨论：即使在非电解质溶液中也十分重要却被忽略的因素、数学近似 4.7，以及统计力学原理的正确运用。

## [92]
EN: The theory of Debye and Hückel gives specific consideration of only the long-range electrical interactions between ions. Even here, physical properties, such as the dielectric constant, are given values appropriate to the pure solvent. At higher concentrations, ion-solvent interactions and short-range interactions between ions become important. Solvation and association should not be ignored. These effects give contributions to the logarithm of the activity coefficient which are proportional to the solute concentration even in solutions of nonelectrolytes. Consequently, at concentrations where such terms are comparable to the square-root term, the Debye-Hückel theory can no longer adequately describe the thermodynamic properties. Refinement of the electrical contributions is not very useful unless these noncoulombic interactions are also accounted for.
ZH: Debye 与 Hückel 理论只专门考虑了离子间的长程电相互作用。即便在这一范围内，介电常数等物理性质也取为纯溶剂的值。浓度较高时，离子-溶剂相互作用和离子间的短程相互作用变得重要，溶剂化与缔合不容忽视。即使在非电解质溶液中，这些效应对活度系数对数的贡献也与溶质浓度成正比。因此，当这些项与平方根项大小相当时，Debye-Hückel 理论便不能再充分描述热力学性质。若不同时考虑这些非库仑相互作用，单纯改进电学贡献并无多大用处。

## [93]
EN: The only significant mathematical approximation introduced by Debye and Hückel is that of equation 4.7. Its validity depends on the magnitude of $z_{i}F\Phi/RT$ being small compared to unity, and this means that $z_{i}z_{c}eF/4\pi\epsilon$ RTa should be small. However, this ratio is larger than unity for uni-univalent electrolytes in water, and the situation becomes worse for higher valence types and for solvents other than water. Furthermore, this ratio is independent of concentration, and it is not immediately clear that even the Debye-Hückel limiting law is free from error introduced by this approximation.
ZH: Debye 与 Hückel 引入的唯一重要的数学近似是方程 4.7。该近似的有效性取决于 $z_{i}F\Phi/RT$ 是否远小于 1，也就是说 $z_{i}z_{c}eF/4\pi\epsilon$ RTa 应当很小。然而，对水中的 1-1 型电解质，该比值已大于 1；对于更高价型以及水以外的溶剂，情况更糟。此外，该比值与浓度无关，因此还不能立即断定，即使 Debye-Hückel 极限定律也不受这一近似所引入误差的影响。

## [94]
EN: Fortunately, the Debye-Hückel limiting law can be substantiated by a singular-perturbation treatment of the problem. What enters into equation 4.12 or 4.20 is the potential at $r =$ a due to the ion cloud. For extremely dilute solutions, the Debye length becomes very large. This means that most of the ions comprising the ion cloud are at a considerable distance from the central ion, where the potential due to the central ion is greatly reduced and the approximation 4.7 is valid. Consequently, a valid approximation to the concentration distributions is obtained in the region where most of the counterbalancing charge is found; and this, in turn, yields a correct value for the potential at $r =$ a due to the ion cloud. This result is obtained even though there is always a region near the central ion where the approximation 4.7 is not valid.
ZH: 幸运的是，Debye-Hückel 极限定律可通过该问题的奇异摄动处理加以证实。方程 4.12 或 4.20 中涉及的是离子云在 $r =$ a 处产生的电位。对于极稀溶液，Debye 长度变得很大。这意味着组成离子云的大部分离子距中心离子相当远，在彼处由中心离子产生的电位已大大减弱，近似 4.7 成立。因此，在大部分反号电荷所在的区域可得到浓度分布的有效近似；这又给出了离子云在 $r =$ a 处产生的电位的正确值。尽管中心离子附近总存在近似 4.7 不成立的区域，仍能得到上述结果。

## [95]
EN: It is of interest to note that even though the parameter a does not appear in the Debye-Hückel limiting law, no solution of the nonlinearized problem will be found, except with the ion cloud concentrated at the origin, unless a nonzero value for a is assumed.
ZH: 值得注意的是，尽管参数 a 并不出现在 Debye-Hückel 极限定律中，但除非假定 a 取非零值，否则非线性化问题除离子云集中于原点这一情形外没有解。

## [96]
EN: Equation 4.3 is known as the Poisson-Boltzmann equation, and considerable effort has been devoted to its solution without approximation 4.7 of Debye and Hückel. Gronwall et al.[2] and La Mer et al.[3] obtained series expansions for small values of parameter $z_{i}z_{c}eF/4\pi\epsilon$ RTa. This is, of course, not the same as a series expansion for small values of the concentration. More recently, Guggenheim[4-7] has reported the results of computer solutions of the Poisson-Boltzmann equation. He concludes that Gronwall’s expansions do not give a significant improvement over Debye and Hückel’s solution for aqueous solutions of uni-univalent electrolytes and that the terms reported by Gronwall are not sufficient for higher valence types. Guggenheim gives some hope that accurate solutions of the Poisson-Boltzmann equation would give substantial improvement, for higher valence types, over the result of Debye and Hückel at low concentrations where noncoulombic effects are not yet considerable.
ZH: 方程 4.3 称为 Poisson-Boltzmann 方程，人们已投入大量精力求解不带 Debye 与 Hückel 近似 4.7 的该方程。Gronwall 等[2] 和 La Mer 等[3] 对小参数 $z_{i}z_{c}eF/4\pi\epsilon$ RTa 得到了级数展开。当然，这与对小浓度值所作的级数展开并不相同。最近，Guggenheim[4-7] 报道了 Poisson-Boltzmann 方程计算机求解的结果。他得出结论：对 1-1 型电解质水溶液，Gronwall 的展开相对 Debye 与 Hückel 的解并无显著改进；而对于更高价型，Gronwall 给出的项并不充分。Guggenheim 表示，对于更高价型，在非库仑效应尚不显著的低浓度下，Poisson-Boltzmann 方程的精确解有望比 Debye 与 Hückel 的结果有实质改进。

## [97]
EN: Finally, one should note that the theory of Debye and Hückel is not a straightforward application of the principles of statistical mechanics. One may even marvel that the charging process gives a correct electrical contribution to the Helmholtz free energy. The inconsistencies in the model of Debye and Hückel first showed up when refined calculations gave different results for $\mu_{i,el}$ according to the Debye and Güntelberg charging processes. These problems have been discussed clearly by Onsager.[8] The interaction energy which should enter into the Boltzmann factor in equation 4.1 is the potential of mean force, the integral of the average force associated with virtual displacements of an ion when all interactions with the solvent and other ions are considered. This is not necessarily equal to $z_{i}F\Phi$.
ZH: 最后应注意，Debye 与 Hückel 理论并不是统计力学原理的直接应用。人们甚至会感到惊奇：充电过程竟能对亥姆霍兹自由能给出正确的电学贡献。Debye 与 Hückel 模型中的不一致性，最先在按 Debye 与 Güntelberg 两种充电过程对 $\mu_{i,el}$ 作精细计算而得到不同结果时暴露出来。Onsager 已清楚地讨论了这些问题[8]。方程 4.1 中 Boltzmann 因子所应采用的相互作用能是平均力势，即在考虑与溶剂及其他离子的全部相互作用后，与离子虚位移相对应的平均力的积分。它不一定等于 $z_{i}F\Phi$。

## [98]
EN: An example due to Onsager illustrates this contradiction. Let the potential around a central ion of type $j$ be denoted by $\Phi_{j}$. The probability of finding an ion of type $j$ within a volume element at the origin is proportional to $c_{j\infty}$. The conditional probability of finding an ion of type $i$ within a volume element at a distance $r$, when it is known that an ion of type $j$ is at the origin, is, according to the model of Debye and Hückel, proportional to $c_{i\infty} exp(-z_{i}F\Phi_{j}/RT)$. Hence, the probability of finding an ion of type $j$ at a point and an ion of type $i$ at a point at a distance $r$ is proportional to $c_{j\infty}c_{i\infty} exp(-z_{i}F\Phi_{j}/RT)$. However, this probability must be the same, independent of which ion is regarded as the central ion. Thus, we must have
ZH: Onsager 曾用一个例子说明这一矛盾。设 $j$ 型中心离子周围的电位为 $\Phi_{j}$。在原点处的体积元中找到 $j$ 型离子的概率与 $c_{j\infty}$ 成正比。按照 Debye 和 Hückel 的模型，在已知原点处有一个 $j$ 型离子的条件下，在距离 $r$ 处的体积元中找到 $i$ 型离子的条件概率与 $c_{i\infty} exp(-z_{i}F\Phi_{j}/RT)$ 成正比。因此，在一点处找到 $j$ 型离子、并在与之相距 $r$ 的一点处找到 $i$ 型离子的概率与 $c_{j\infty}c_{i\infty} exp(-z_{i}F\Phi_{j}/RT)$ 成正比。然而，不论把哪一种离子视为中心离子，这个概率都必须相同。因此，必须有

## [100]
EN: where the term on the right is Debye and Hückel’s expression for this probability when the ion of type $i$ is regarded as the central ion. Equality of these expressions requires that
ZH: 其中右端项是当把 $i$ 型离子视为中心离子时该概率的 Debye 和 Hückel 表达式。这两式相等，就要求

## [102]
EN: To complete the demonstration, one needs to show that equation 4.37 is violated for some case where the potentials $\Phi_{j}(r)$ and $\Phi_{i}(r)$ are determined by the solution of the Poisson-Boltzmann equation. The simplest case is that of an unsymmetric electrolyte (see Problem 4.1). Equation 4.37 does not happen to be violated for symmetric electrolytes. However, this does not mean that the basic model is free from objection in this case. The Debye and Güntelberg charging processes still give different results for $\mu_{i,el}$.
ZH: 为使论证完整，还需证明：对于电位 $\Phi_{j}(r)$ 和 $\Phi_{i}(r)$ 由 Poisson-Boltzmann 方程的解所确定的某些情形，方程 4.37 确实不成立。最简单的情形是不对称电解质（见习题 4.1）。对于对称电解质，方程 4.37 恰好不会被违反。然而，这并不意味着在这些情形下基本模型就无可非议：对于 $\mu_{i,el}$，Debye 和 Güntelberg 的充电过程仍然给出不同的结果。

## [103]
EN: It is frequently stated erroneously that the model of Debye and Hückel is inconsistent because it violates the principle of superposition of electrostatics. This principle is embodied in Poisson’s equation 4.2; the potential due to a given charge distribution will be everywhere doubled if all the charges are doubled but remain in the same positions. Instead, the inconsistency arises from an improper statistical treatment of the problem.
ZH: 人们常错误地认为，Debye 和 Hückel 的模型之所以不自洽，是因为它违反了静电叠加原理。这一原理体现在 Poisson 方程 4.2 中：若所有电荷都加倍而位置不变，则由给定电荷分布产生的电位将处处加倍。其实，不自洽源于对该问题的统计处理不当。

## [104]
EN: The difficulty pinpointed by Onsager has been overcome by Mayer.[9] He has applied the principles of statistical mechanics to the physical model of Debye and Hückel, namely, hard-sphere ions of diameter a moving in a continuous dielectric fluid. The basic statistical methods, involving cluster integrals, found in Chapter 13 of Mayer and Mayer’s book[10] and in the article by McMillan and Mayer,[11] form the starting point for Mayer’s work on ionic solutions. Because of the long-range nature of coulombic forces, this extension is not easy, and the cluster method itself is far from simple.
ZH: Onsager 所指出的困难已由 Mayer 克服。[9] 他把统计力学的原理应用于 Debye 和 Hückel 的物理模型，即在连续介电流体中运动的、直径为 a 的硬球离子。Mayer 和 Mayer 著作的第 13 章 [10] 以及 McMillan 和 Mayer 的文章 [11] 中所述及集团积分的基本统计方法，构成了 Mayer 研究离子溶液的出发点。由于库仑力的长程性质，这一推广并不容易，而集团方法本身也远非简单。

## [105]
EN: Mayer is able to obtain the Debye-Hückel limiting law without invoking anything comparable to approximation 4.7. He also collects the expressions for the evaluation of the logarithm of the activity coefficient, accurate through terms of order $c^{3/2}$. He recommends evaluation of these terms without expansion for small values of $c$, although there is no rigorous justification for expecting better accuracy.
ZH: Mayer 能够得到 Debye-Hückel 极限定律，而无须引入任何类似于近似 4.7 的做法。他还汇集了用于计算活度系数对数的表达式，这些表达式在 $c^{3/2}$ 阶项的精度内是准确的。他建议不对小 $c$ 值作展开而直接计算这些项，尽管尚无严格依据可以指望由此获得更高的准确度。

## [106]
EN: For the reasons stated at the beginning of this section, higher order corrections to the activity coefficient cannot be obtained without consideration of noncoulombic effects, and the statistical methods will not be pursued further here. Résibois,[12] states “Disappointingly enough, it must be admitted that the rigorous justification of the D-H theory is the most important progress that has been made by the recent developments in the field of electrolyte theory.”
ZH: 由于本节开头所述的原因，若不考虑非库仑效应，就无法得到活度系数的高阶修正，因此这里不再进一步讨论统计方法。Résibois[12] 指出：“令人失望的是，必须承认 D-H 理论的严格论证是电解质理论领域近期进展中所取得的最重要成果。”

## [107]
EN: ## 4.4 BINARY SOLUTIONS
ZH: ## 4.4 二元溶液

## [108]
EN: In this section, we consider solutions of a single electrolyte that dissociates into $v_{+}$ cations of charge number $z_{+}$ and $v_{-}$ anions of charge number $z_{-}$. The thermodynamic properties of such solutions have been studied extensively; activity and osmotic coefficients are summarized by Lewis and Randall[13] and by Robinson and Stokes.[14]
ZH: 本节考虑单一电解质的溶液，该电解质解离为 $v_{+}$ 个电荷数为 $z_{+}$ 的阳离子和 $v_{-}$ 个电荷数为 $z_{-}$ 的阴离子。这类溶液的热力学性质已得到广泛研究；活度系数和渗透系数在 Lewis 和 Randall[13] 以及 Robinson 和 Stokes[14] 的著作中有总结。

## [109]
EN: Since individual ionic activity coefficients can depend on the electrical state of the phase, activity coefficients from equation 4.27 should be combined into the mean molal activity coefficient $\gamma_{+-}$:
ZH: 由于单个离子的活度系数可能取决于相的电状态，所以应把方程 4.27 给出的活度系数组合成平均质量摩尔活度系数 $\gamma_{+-}$：

## [111]
EN: From equation 4.35, the corresponding form of the osmotic coefficient is
ZH: 根据方程 4.35，渗透系数的对应形式为

## [113]
EN: To account for effects neglected in the theory of Debye and Hückel, additional terms can be added to these expressions:
ZH: 为了计入 Debye 和 Hückel 理论中所忽略的效应，可以在这些表达式中加入附加项：

## [116]
EN: where equation 4.41 has been derived from equation 4.40 by means of the Gibbs-Duhem equation 2.38. The values of the As can be determined empirically by fitting equation 4.40 to activity-coefficient data or equation 4.41 to osmotic-coefficient data. Enough terms are carried to ensure a good fit, but no special significance should be attached to the values of the As so obtained.
ZH: 其中方程 4.41 是由方程 4.40 借助 Gibbs-Duhem 方程 2.38 导出的。各 A 值可由方程 4.40 拟合活度系数数据、或由方程 4.41 拟合渗透系数数据而经验地确定。所取的项数足以保证良好的拟合，但不应赋予由此得到的各 A 值以特殊意义。

## [117]
EN: For many purposes, it is sufficient to drop the terms beyond that in $A_{2}m$. Guggenheim[15] then writes $A_{2}$ in the form
ZH: 在许多场合，只需舍弃高于 $A_{2}m$ 的项即可。Guggenheim[15] 于是将 $A_{2}$ 写成如下形式

## [119]
EN: It is further recommended that Ba be given the same value for all electrolytes (say, Ba $= 1 (kg/mol)^{1/2}$, which corresponds to a $= 0.304\,\text{nm}$ for aqueous solutions at $25^\circ\text{C}$). One advantage of this procedure is that for each electrolyte there is now only one adjustable parameter, which can be fit by linear regression.
ZH: 进一步建议对所有电解质取相同的 Ba 值（例如 Ba $= 1 (kg/mol)^{1/2}$，这相当于 $25^\circ\text{C}$ 的水溶液中 a $= 0.304\,\text{nm}$）。这一做法的优点是，现在每种电解质只有一个可调参数，可以用线性回归拟合。

## [120]
EN: Equation 4.38 shows that, with the Debye-Hückel expression, the activity coefficient would have the same value for all electrolytes of the same charge type. Departures from this rule must be associated with specific interactions of the ions with the solvent and with each other. The parameter $\beta$ can, thus, be considered to account for these specific interactions. According to Brønsted’s principle of specific interaction of ions,[16] ions of like charge will repel each other to such an extent that their interaction will be nonspecific. This is the basis of the treatment of multicomponent solutions in the next section, and $A_{2}$ is expressed by equation 4.42 with a view toward this goal. That treatment also requires that Ba be given the same value for all electrolytes.
ZH: 方程 4.38 表明，在 Debye-Hückel 表达式下，同一电荷类型的所有电解质其活度系数都相同。偏离这一规律必定与离子和溶剂之间以及离子彼此之间的特定相互作用有关。因此，参数 $\beta$ 可以看作是对这些特定相互作用的描述。按照 Brønsted 的离子特定相互作用原理，[16] 同号电荷的离子相互排斥到如此程度，以致它们之间的相互作用是非特定的。这是下一节处理多组分溶液的基础，而 $A_{2}$ 正是着眼于这一目标才用方程 4.42 表示的。该处理同样要求对所有电解质取相同的 Ba 值。

## [121]
EN: (unaligned)
ZH: 表 4.2 给出了 1-1 型电解质在 $25^\circ\text{C}$ 下的 $\beta$ 值，表 4.3 则给出 2-1 型与 1-2 型电解质的相应值。

## [122]
EN: Pitzer and Brewer[13] use one electrolyte as a reference and treat $ln (\gamma_{+-}/\gamma_{KCl})$ or $ln(\gamma_{+-}/\gamma_{CaCl_{2}}$ ). In these ratios, the electrical or coulombic effects should largely cancel; and the logarithm of the ratio should be proportional to $m$ in dilute solutions, if the reference electrolyte is of the same valence type as the electrolyte in question. Thus, Pitzer and Brewer use KCl as a reference for 1-1 electrolytes and $CaCl_{2}$ as a reference for 2-1 and 1-2 electrolytes. Earlier, Lewis and Randall[17] had used a similar comparison to aid in extrapolations to infinite dilution for electrolytes for which data at low concentrations were absent or unreliable. Pitzer and Brewer did not find suitable reference electrolytes of higher valence types for which concordant data were available.
ZH: Pitzer 和 Brewer[13] 以一种电解质作为参考，处理 $ln (\gamma_{+-}/\gamma_{KCl})$ 或 $ln(\gamma_{+-}/\gamma_{CaCl_{2}}$ 。在这些比值中，电的效应或库仑效应应大部分相消；若参考电解质与被研究的电解质属于同一价型，则在稀溶液中该比值的对数应与 $m$ 成正比。因此，Pitzer 和 Brewer 用 KCl 作为 1-1 电解质的参考，用 $CaCl_{2}$ 作为 2-1 和 1-2 电解质的参考。更早的时候，Lewis 和 Randall[17] 曾用类似的比较来帮助外推到无限稀释，所针对的是低浓度数据缺失或不可靠的电解质。Pitzer 和 Brewer 未能找到价型更高、且具有彼此一致数据的合适参考电解质。

## [123]
EN: To illustrate the behavior of activity coefficients of electrolytes, Figure 4.2 shows $\gamma_{+-}$ for HCl and $HNO_{3}$. The logarithm of $\gamma_{+-}$ shows a linear dependence on √m at low concentrations, as predicted by equation 4.38 or 4.40, and the values of $\gamma_{+-}$ for HCl and $HNO_{3}$ approach each other at low concentrations. Hence, the electrical effects tend to cancel in the ratio $\gamma_{HCl}/\gamma_{HNO_{3}}$ , and this ratio shows a linear dependence on $m$ at low concentrations, as indicated by Figure 4.3. The slope of this curve should be proportional to $\beta_{HCl} - \beta_{HNO_{3}}$ .
ZH: 为了说明电解质活度系数的行为，图 4.2 显示了 HCl 和 $HNO_{3}$ 的 $\gamma_{+-}$ 。 $\gamma_{+-}$ 的对数在低浓度下显示出对√m 的线性依赖性，正如方程 4.38 或 4.40 所预测的那样，而 HCl 和 $HNO_{3}$ 的 $\gamma_{+-}$ 值在低浓度下相互接近。因此，电效应在 $\gamma_{HCl}/\gamma_{HNO_{3}}$ 比值中趋于抵消，这个比值在低浓度下显示出对 $m$ 的线性依赖性，正如图 4.3 所示。该曲线的斜率应与 $\beta_{HCl} - \beta_{HNO_{3}}$ 成正比。

## [132]
EN: Robinson and Stokes[14] give a chemical model for hydration and arrive at a two-parameter equation that can be fit to activity-coefficient data.
ZH: Robinson 和 Stokes[14] 给出了水合作用的化学模型，并得到了一个可以拟合活度系数数据的双参数方程。

## [133]
EN: ## 4.5 MULTICOMPONENT SOLUTIONS
ZH: ## 4.5 多组分溶液

## [134]
EN: Equations 4.40 and 4.41 express the composition dependence of the activity and osmotic coefficients of a binary solution. The parameters $\alpha$, Ba, and the As are taken to be constant at a given temperature and pressure; that is, they are independent of the solute concentration. The activity and osmotic coefficients are not independent; equation 4.41 could be derived from equation 4.40 by applying the Gibbs-Duhem relation at constant temperature and pressure. Since the chemical potentials of the components of a mixture are not independent, inconsistencies are most easily avoided by deriving the chemical potentials from an expression for the total free energy. The Gibbs free energy is used instead of the Helmholtz free energy so that chemical potentials can be obtained by differentiation at constant pressure instead of constant volume (see equation 2.8), and the Gibbs-Duhem equation can be more easily applied if the parameters are constant at a given pressure.
ZH: 方程 4.40 和 4.41 表达了二元溶液的活度系数和渗透系数随组成的变化。在给定温度和压力下，参数 $\alpha$、Ba 和各 A 值均取为常数；也就是说，它们与溶质浓度无关。活度系数和渗透系数并非彼此独立；方程 4.41 可以借助 Gibbs-Duhem 关系从方程 4.40 导出。由于混合物各组分的化学势并不独立，要避免不一致，最简便的方法是由总自由能的表达式导出化学势。采用 Gibbs 自由能而不用 Helmholtz 自由能，是为了能在恒压下而非恒容下通过微分得到化学势（见方程 2.8）；而且若参数在给定压力下为常数，Gibbs-Duhem 方程也更易于应用。

## [135]
EN: For moderately dilute solutions containing several electrolytes, let us express the Gibbs free energy as[21,22]
ZH: 对于含几种电解质的中等稀溶液，我们将 Gibbs 自由能表示为 [21,22]

## [137]
EN: where $\mu_{0}^{0}$ is the chemical potential of the pure solvent at the same temperature and pressure.
ZH: 其中 $\mu_{0}^{0}$ 是相同温度和压力下纯溶剂的化学势。

## [138]
EN: The first two terms on the right in equation 4.43 can be regarded as an ideal contribution to the free energy, but it should be realized that this is only a manner of speaking. An ideal contribution should be expressed in terms of mole fractions, particle fractions, volume fractions, or concentrations since the molality approaches infinity as the concentration of the solvent approaches zero. Notice that the combination of $\lambda_{j}^{\theta}$ ’s in the second term is uniquely defined according to the principles of Section 2.3 since the solution as a whole is electrically neutral.
ZH: 方程 4.43 右边的前两项可以看作是对自由能的理想贡献，但应认识到这只是一种说法。理想贡献本应用摩尔分数、粒子分数、体积分数或浓度来表示，因为当溶剂浓度趋于零时，质量摩尔浓度趋于无穷大。请注意，由于整个溶液是电中性的，第二项中各 $\lambda_{j}^{\theta}$ 的组合按 2.3 节的原理是唯一确定的。

## [139]
EN: The third term on the right in equation 4.43 represents the electrical contribution expressed by equation 4.14, Ba√I approaching $a/\lambda$ as the ionic strength approaches zero. Recall that a represents an average value of the sum of the radii of pairs of hydrated ions and that only a single value of a can apply to a given solution.
ZH: 方程 4.43 右边的第三项代表方程 4.14 所表示的电的贡献，当离子强度趋于零时 Ba√I 趋近于 $a/\lambda$。还应记住，a 表示各水合离子对半径之和的平均值，而对给定溶液只能取一个 a 值。

## [140]
EN: The last term in equation 4.43 is a first approximation to the effect of specific interactions between pairs of ions, and we take $\beta_{i,j} = \beta_{j,i}$. (This is no loss in generality since $n_{i}m_{j} = n_{j}m_{i}.$) In accordance with Brønsted’s principle of specific interaction of ions, $\beta_{i,j}$ is set equal to zero if $z_{i}z_{j} > 0$; that is, for a pair of ions $i$ and $j$ with charges of the same sign.
ZH: 方程 4.43 中的最后一项是对离子对之间特定相互作用效应的首次近似，我们取 $\beta_{i,j} = \beta_{j,i}$。（这并不失一般性，因为 $n_{i}m_{j} = n_{j}m_{i}.$）按照 Brønsted 的离子特定相互作用原理，若 $z_{i}z_{j} > 0$，即对于一对同号电荷的离子 $i$ 和 $j$，则令 $\beta_{i,j}$ 为零。

## [141]
EN: Molalities and the molal ionic strength $I$ are employed in equation 4.43 because this simplifies the differentiation and facilitates the use of the Gibbs-Duhem equation. Furthermore, Scatchard[22] argues on a theoretical basis that the molal ionic strength is more appropriate for the electrical contribution to the free energy.
ZH: 方程 4.43 中采用质量摩尔浓度和质量摩尔离子强度 $I$，因为这样可简化微分，并便于使用 Gibbs-Duhem 方程。此外，Scatchard[22] 从理论基础上论证，质量摩尔离子强度更适合描述对自由能的电的贡献。

## [142]
EN: Differentiation of equation 4.43 according to equation 2.8 gives, for the chemical potential of the solute species,
ZH: 按方程 2.8 对方程 4.43 求微分，得到溶质组分的化学势：

## [144]
EN: and, for the chemical potential of the solvent,
ZH: 对于溶剂的化学势，

## [146]
EN: Hence, the solute activity coefficients are
ZH: 因此，溶质活度系数为

## [148]
EN: and the osmotic coefficient is
ZH: 渗透系数为

## [150]
EN: Although equations 4.44 and 4.46 apply to individual ions, the dependence on the electrical state of the phase has not been included. Consequently, these expressions should be used only for electrically neutral combinations of ions, as discussed in Section 2.3.
ZH: 虽然方程 4.44 和 4.46 适用于单个离子，但其中并未包含对相的电状态的依赖。因此，如 2.3 节所述，这些表达式只能用于离子的电中性组合。

## [151]
EN: As a consequence of Brønsted’s principle of specific interaction of ions, $\beta_{i,j} = 0$ for a pair of ions of like charge. This means that each $\beta$ that appears in these equations for multicomponent solutions corresponds to one cation and one anion and can be determined from activity-coefficient or osmotic-coefficient measurements in a binary solution of this electrolyte. Such values are given in Tables 4.2 and 4.3. However, the same value of Ba must be used in fitting the data for the binary solutions. For the systems in Table 4.3, an average value of Ba should be selected, and values of $\beta$ recomputed from the original data. The same value of Ba should then be used to compute $\beta$ values for the systems of Table 4.2. The tables of Pitzer and Brewer[13] would be helpful in these calculations, since they give activity coefficients relative to a reference electrolyte, KCl or $CaCl_{2}$.
ZH: 作为 Brønsted 离子特定相互作用原理的结果，对于同号电荷的一对离子有 $\beta_{i,j} = 0$。这意味着多组分溶液的这些方程中出现的每个 $\beta$ 都对应一个阳离子和一个阴离子，因而可以由该电解质二元溶液的活度系数或渗透系数测定来确定。表 4.2 和表 4.3 给出了这类数值。然而，拟合二元溶液数据时必须采用相同的 Ba 值。对于表 4.3 中的体系，应选取一个 Ba 的平均值，并由原始数据重新计算 $\beta$ 值；随后应当用同一 Ba 值计算表 4.2 中各体系的 $\beta$ 值。Pitzer 和 Brewer[13] 的表格对这些计算很有帮助，因为它们给出的是相对于参考电解质 KCl 或 $CaCl_{2}$ 的活度系数。

## [152]
EN: The theory presented above is valuable because it allows the thermodynamic properties of multicomponent solutions to be predicted from measurements on binary solutions. For a solution of two electrolytes, the logarithms of the activity coefficients of the electrolytes are predicted to vary linearly with the molality of one of the electrolytes when the ionic strength $I$ is maintained constant. Such behavior is commonly observed.
ZH: 上面介绍的理论之所以有价值，是因为它使我们能够由二元溶液的测量结果预测多组分溶液的热力学性质。对于两种电解质的溶液，当离子强度 $I$ 保持不变时，可以预测各电解质活度系数的对数随其中一种电解质的质量摩尔浓度线性变化。这种行为是常见的。

## [155]
EN: When the above treatment proves to be inadequate, more terms can be added to expression 4.43 for the free energy. For uni-univalent electrolytes, Guggenheim[7,23] relaxes Brønsted’s principle and allows $\beta_{i,j}$ to be different from zero for pairs of ions of like charge. ($\beta_{i,j}$ is still zero for $i = j.$) The new values of $\beta’s$ (see Table 4.4) are not applicable to binary solutions and are somewhat smaller than those for pairs of ions of unlike charge, in partial accord with Brønsted’s principle. The modification does not greatly affect the activity coefficients in mixed electrolytes and is perhaps more important in the correlation of enthalpies of mixing.
ZH: 当上述处理显得不够充分时，可以在自由能表达式 4.43 中加入更多的项。对于 1-1 价电解质，Guggenheim[7,23] 放松了 Brønsted 原理，允许同号电荷离子对的 $\beta_{i,j}$ 不为零。（对于 $i = j.$ 仍有 $\beta_{i,j}$ 为零。）$\beta’s$ 的新值（见表 4.4）不适用于二元溶液，而且略小于异号电荷离子对的相应值，这在一定程度上与 Brønsted 原理相符。这一修改对混合电解质中的活度系数影响不大，但在混合焓的关联中也许更为重要。

## [156]
EN: In addition to the terms in equation 4.43, Scatchard[22,24] generally carries terms of cubic and higher order in the molalities. Harned and Robinson[25] have reviewed the equilibrium properties of solutions of several electrolytes. They discuss the behavior of activity coefficients corresponding to several representations of the free energy, and they present literature references for those systems where measurements have been made.
ZH: 除方程 4.43 中的项外，Scatchard[22,24] 通常还保留质量摩尔浓度的三次及更高阶项。Harned 和 Robinson[25] 综述了含几种电解质的溶液的平衡性质。他们讨论了与自由能的几种表示形式相对应的活度系数的行为，并对已做过测量的体系给出了文献出处。

## [157]
EN: ## 4.6 MEASUREMENT OF ACTIVITY COEFFICIENTS
ZH: ## 4.6 活度系数的测定

## [158]
EN: The activity coefficients of electrolytic solutions can be determined by methods applicable to solutions of nonelectrolytes. We mention, in particular, freezing-point measurements, vapor-pressure measurements, and isopiestic methods. Other methods involve the measurement of the potentials of galvanic cells and are peculiar to electrolytic solutions. Robinson and Stokes[14] and Lewis and Randall[13] review these and other methods.
ZH: 电解质溶液的活度系数可以用适用于非电解质溶液的方法测定。这里特别提及凝固点测量、蒸气压测量和等压法。其他方法则涉及原电池电位的测量，是电解质溶液所特有的。Robinson 和 Stokes[14] 以及 Lewis 和 Randall[13] 对这些方法及其他方法作了综述。

## [159]
EN: Measurement of freezing-point depressions is useful if the solution can exist in equilibrium with the pure solid solvent. Then, at the freezing point of the solution,
ZH: 若溶液能与纯固体溶剂平衡共存，则凝固点降低的测量就很有用。此时，在溶液的凝固点处，

## [161]
EN: where $\mu_{0,s}$ denotes the chemical potential of the solid solvent. Next, it is necessary to correct the chemical potentials to a constant temperature (since the data are at the freezing points of the solutions), usually to the temperature $T_{f}$ of the freezing point of the pure solvent. This is done on the basis of the relation
ZH: 其中 $\mu_{0,s}$ 表示固体溶剂的化学势。其次，必须把化学势校正到同一温度（因为数据是在各溶液的凝固点下测得的），通常校正到纯溶剂凝固点的温度 $T_{f}$。这一校正依据下述关系式进行：

## [163]
EN: where $H_{i}$ is the partial molar enthalpy of component $i$ in the phase in question. Then
ZH: 其中 $H_{i}$ 是所讨论相中组分 $i$ 的偏摩尔焓。于是

## [165]
EN: and
ZH: 和

## [167]
EN: where we have noted that at $T_{f}$ the pure liquid solvent is in equilibrium with the solid solvent. Hence, we have
ZH: 这里我们已经注意到，在 $T_{f}$ 下纯液体溶剂与固体溶剂处于平衡。因此，我们有

## [169]
EN: The measurements give the freezing points of solutions of molality $m$. The above calculation then yields the osmotic coefficient for the solution of molality $m$ at the freezing point $T_{f}$ of the pure solvent. Finally, osmotic coefficients can be converted to activity coefficients by means of the Gibbs-Duhem equation 2.36. Measurements of the freezing-point depressions are an important source of accurate values of activity coefficients of electrolytic solutions, particularly dilute solutions. The calculation procedure was developed by Lewis and Randall[17] and is described in detail by Pitzer and Brewer,[13] including the treatment of the thermal properties of the solution.
ZH: 测量给出质量摩尔浓度为 $m$ 的溶液的凝固点。上述计算随即给出该 $m$ 溶液在纯溶剂凝固点 $T_{f}$ 下的渗透系数。最后，可以借助 Gibbs-Duhem 方程 2.36 将渗透系数换算为活度系数。凝固点降低的测量是获得电解质溶液（尤其是稀溶液）活度系数准确值的重要来源。该计算程序由 Lewis 和 Randall[17] 建立，并由 Pitzer 和 Brewer[13] 详细描述，其中包括对溶液热性质的处理。

## [170]
EN: Many electrolytes are nonvolatile, and measurement of the vapor pressure yields the chemical potential of the solvent in the solution. This gives directly the osmotic coefficient. Measurement of the absolute vapor pressure is necessary for only one system. Subsequently, only isopiestic measurements for other systems are needed. This amounts to the determination of the solution concentration which has the same vapor pressure as a given solution of the standard system for which the solvent activity is already known. The osmotic coefficients of solutions of many electrolytes have been determined by the isopiestic method, although the accuracy is not adequate below about $0.1\,\text{m}$.
ZH: 许多电解质不挥发，测量蒸气压即可得到溶液中溶剂的化学势，从而直接给出渗透系数。绝对蒸气压的测量只需对某一个体系进行；此后，对其他体系只需作等压测量。这相当于测定这样的溶液浓度：它与溶剂活度已知的标准体系的给定溶液具有相同的蒸气压。许多电解质溶液的渗透系数已用等压法测定，但在约 $0.1\,\text{m}$ 以下精度不足。

## [171]
EN: The open-circuit potentials of electrochemical cells are treated extensively in Chapter 2. These provide a means for determining the chemical potential of the solute. Consider cell 2.106:
ZH: 电化学电池的开路电位将在第 2 章中详细讨论。这些电位为确定溶质的化学势提供了一种方法。考虑电池 2.106:

## [173]
EN: If the difference in electrochemical potential of chloride ions between solutions $\beta$ and $\delta$ is ignored, the cell potential can be expressed as (see equation 2.107)
ZH: 如果忽略 $\beta$ 和 $\delta$ 溶液之间氯离子电化学势的差异，电池电位可以表示为 (见方程 2.107)

## [175]
EN: where
ZH: 其中

## [177]
EN: A system should be chosen such that the neglected term $\mu_{Cl^{-}}^{\beta} - \mu_{Cl^{-}}^{\delta}$ is as small as possible. For the present system, where the solubility of silver chloride is low, Table 2.1 shows that the error amounts to less than $0.23\,\text{mV}$ for HCl concentrations greater than $10^{-4} m$.
ZH: 应选择一个被忽略项 $\mu_{Cl^{-}}^{\beta} - \mu_{Cl^{-}}^{\delta}$ 尽可能小的系统。对于当前系统，氯化银的溶解度较低，表 2.1 显示，当 HCl 浓度大于 $10^{-4} m$ 时，误差小于 $0.23\,\text{mV}$ 。

## [178]
EN: Equation 4.54 can be used to calculate $\gamma_{HCl}$ directly from the measured cell potentials. However, this requires that the standard cell potential $U^{\theta}$ be known, and this is determined by definition 2.18 of the secondary reference state. To extrapolate most accurately to infinite dilution, one makes use of the fact that in dilute solutions the activity coefficient behaves like (see equations 4.40 and 4.42)
ZH: 方程 4.54 可以用来直接从测量的电池电位计算 $\gamma_{HCl}$ 。然而，这要求已知标准电池电位 $U^{\theta}$ ，而这是由二级参考态的定义 2.18 确定的。为了最准确地外推到无限稀释，可以利用这样一个事实：在稀溶液中，活度系数的行为如下 (见方程 4.40 和 4.42)

## [180]
EN: where $\alpha$ is the Debye-Hückel constant and is known (see equation 4.28). Consequently, one defines a secondary quantity $U'$ by
ZH: 其中 $\alpha$ 是已知的 Debye-Hückel 常数（见方程 4.28）。因此，可以定义一个二级量 $U'$：

## [182]
EN: where $m$ signifies $m_{HCl}^{\beta}$. Then, to the extent that equation 4.56 is applicable, $U'$ behaves in dilute solutions like
ZH: 其中 $m$ 表示 $m_{HCl}^{\beta}$。那么，在方程 4.56 适用的范围内，$U'$ 在稀溶液中的行为如下：

## [184]
EN: A plot of $U'$ versus $m$ should be linear near $m = 0$. The intercept of this straight line is then $U^{\theta}$ , and the slope is $-4RT\beta_{HCl}/F$. This procedure, which allows the most accurate extrapolation of cell data to infinite dilution, was apparently first used by Schumb et al.[26] Equation 4.54 can now be used to calculate values of $\gamma_{HCl}$, which correspond to the secondary reference state 2.18.
ZH: $U'$ 对 $m$ 作图，在 $m = 0$ 附近应为直线。该直线的截距为 $U^{\theta}$，斜率为 $-4RT\beta_{HCl}/F$。这一方法能把电池数据最准确地外推到无限稀释，看来最早由 Schumb 等人[26] 使用。现在可以用方程 4.54 计算 $\gamma_{HCl}$ 的值，这些值对应于二级参考态 2.18。

## [185]
EN: For some electrolytes, electrodes reversible to both ions may be impossible to find or difficult to work with. A cell with liquid junction, such as cell 2.91:
ZH: 对于某些电解质，可能找不到对两种离子都可逆的电极，或者这种电极难以操作。这时可以采用带液接的电池，例如电池 2.91：

## [186]
EN: $\alpha \beta \delta \epsilon \lambda \delta' \beta' \alpha'$
ZH: $\alpha \beta \delta \epsilon \lambda \delta' \beta' \alpha'$

## [188]
EN: may then be set up with only one type of electrode. The potential of this cell is given by
ZH: 这样便可用单一类型的电极构成电池。该电池的电位由下式给出：

## [190]
EN: If the transference number $t_{K^{+}}^{0}$ is known, measurements of the potential of this cell can be used to study the activity and osmotic coefficients of this electrolytic solution.
ZH: 若已知迁移数 $t_{K^{+}}^{0}$，则通过测量该电池的电位，可以研究这种电解质溶液的活度系数和渗透系数。

## [191]
EN: For thermodynamic measurements, cells with liquid junction are generally to be avoided. However, when the junction involves solutions of only one electrolyte, the cell potential is independent of the method of forming the junction and can be expressed unambiguously in terms of the thermodynamic and transport properties according to equation 4.60.
ZH: 对于热力学测量，一般应避免使用带液接的电池。不过，当液接只涉及单一电解质的溶液时，电池电位与液接的形成方式无关，并且可以按方程 4.60 用热力学性质和输运性质明确地表示。

## [192]
EN: ## 4.7 WEAK ELECTROLYTES
ZH: ## 4.7 弱电解质

## [193]
EN: Aqueous solutions of sulfuric acid involve the equilibrium between sulfate and bisulfate ions:
ZH: 硫酸的水溶液涉及硫酸根离子与硫酸氢根离子之间的平衡：

## [195]
EN: Because the equilibrium is rapid, there are only two independent components, which can be taken to be $H_{2}SO_{4}$ and $H_{2}O$. In treating the activity coefficient of the solute, one can consider the solution to be composed of one of the following sets of species:
ZH: 由于该平衡进行得很快，只有两个独立组分，可以取为 $H_{2}SO_{4}$ 和 $H_{2}O$ 。在处理溶质的活度系数时，可以把溶液看作由下列物种集合之一组成：

## [196]
EN: (a) $H_{2}SO_{4}$ and $H_{2}O$
ZH: (a) $H_{2}SO_{4}$ 和 $H_{2}O$

## [197]
EN: (b) $H^{+}, HSO_{4}^{-}$, and $H_{2}O$
ZH: (b) $H^{+}, HSO_{4}^{-}$ 和 $H_{2}O$

## [198]
EN: (c) $H^{+}, SO_{4}^{2-}$, and $H_{2}O$ In the last two cases, one deals with the mean activity coefficient of hydrogen and bisulfate ions or the mean activity coefficient of hydrogen and sulfate ions.
ZH: (c) $H^{+}, SO_{4}^{2-}$ 和 $H_{2}O$ 在后两种情形下，所处理的是氢离子与硫酸氢根离子的平均活度系数，或者是氢离子与硫酸根离子的平均活度系数。

## [199]
EN: In Section 2.3, we dealt with the difference between the treatments of the electrolyte as dissociated or without regard for its dissociation. Any one of the above three formulations provides a consistent basis for describing all the relevant thermodynamic properties of the system, although formulations (a) and (b) have the disadvantage that they do not take into account the state of aggregation of the solute at infinite dilution and thus preclude the application of equations 2.18 and 2.19 to define the secondary reference state.
ZH: 在第 2.3 节中，我们讨论了把电解质按解离处理与不考虑其解离这两种处理方式的区别。上述三种表述中的任何一种，都为描述该体系全部相关的热力学性质提供了一致的基础；不过表述 (a) 和 (b) 的缺点在于，它们没有考虑溶质在无限稀释时的聚集状态，因而无法应用方程 2.18 和 2.19 来定义二级参考态。

## [200]
EN: One can attempt to take into explicit account the equilibrium 4.61 by writing
ZH: 我们可以尝试把平衡 4.61 明确考虑在内，写作

## [202]
EN: and defining an equilibrium constant, for example,
ZH: 定义平衡常数，例如：

## [204]
EN: We have put asterisks on these quantities to denote the fact that they refer to a view of the solution as composed of water molecules and hydrogen, bisulfate, and sulfate ions. For example, the concentrations $c_{i}^{*}$ are not the stoichiometric concentrations of independent components that can be assessed by ordinary analytical means.
ZH: 我们在这些量上加注星号，以表明它们所依据的是把溶液看作由水分子以及氢离子、硫酸氢根离子和硫酸根离子组成的观点。例如， $c_{i}^{*}$ 并不是可以用常规分析方法测定的独立组分的化学计量浓度。

## [205]
EN: The thermodynamic constant $K$ is independent of concentration. In addition to this constant, we have introduced one extra concentration and one extra activity coefficient. In Problem 4.6, we show how to calculate $K, f_{H^{+}}^{*} f_{HSO_{4}^{-}}^{*}$ , and $(f_{H^{+}}^{*} )^{2}f_{SO_{4}^{2-}}^{*}$ , if a microscopic concentration, say $c_{HSO_{4}^{-}}^{*}$ , is known as a function of stoichiometric concentration. It should be emphasized, however, that such a procedure is outside the strict bounds of thermodynamics.
ZH: 热力学常数 $K$ 与浓度无关。除这个常数之外，我们还引入了一个额外的浓度和一个额外的活度系数。习题 4.6 表明，如果已知某个微观浓度（例如 $c_{HSO_{4}^{-}}^{*}$ ）随化学计量浓度变化的函数关系，如何计算 $K, f_{H^{+}}^{*} f_{HSO_{4}^{-}}^{*}$ 和 $(f_{H^{+}}^{*} )^{2}f_{SO_{4}^{2-}}^{*}$ 。然而应当强调，这种做法已超出热力学的严格范围。

## [206]
EN: In going beyond thermodynamic means to investigate the equilibrium of a weak electrolyte, one could adopt the microscopic model, assume that the activity coefficients of the microscopic species are given by some suitably simple theory (see Section 4.5), and fit the macroscopic thermodynamic quantities to determine the best values of $K$ and any other parameters of the microscopic model. Transport properties also can be used to help determine the values of these parameters.
ZH: 在用超出热力学方法范围的手段研究弱电解质的平衡时，人们可以采用微观模型，假定微观物种的活度系数由某种适当简化的理论给出（见第 4.5 节），再拟合宏观热力学量，以确定 $K$ 的最佳值以及微观模型的其他任何参数。输运性质也可以用来帮助确定这些参数的取值。

## [207]
EN: This approach can be valuable to predict the behavior of macroscopic quantities in the absence of complete data, for example, for the activities of phenolic compounds in water. For sulfuric acid, the data are quite complete, but this approach can give a guide to the correlation of the concentration dependence of the activity coefficient (compare Ref. [14], $p$. 213).
ZH: 在缺乏完整数据时，这种方法对于预测宏观量的行为可能很有价值，例如用于水中酚类化合物的活度。对于硫酸，数据已相当完整，但这种方法可以为关联活度系数的浓度依赖性提供指导（参考文献 [14]，$p$. 213）。

## [208]
EN: A second approach is to use, for example, Raman spectra to give independent evidence of the microscopic species concentrations. Then one can obtain a reliable value for $K$, determine values for the microscopic activity coefficients, and compare these with simple theoretical models, as outlined in Problem 4.6.
ZH: 第二种方法是使用拉曼光谱来提供关于微观物种浓度的独立证据。然后，我们可以获得 $K$ 的可靠值，确定微观活度系数的值，并将这些值与问题 4.6 中概述的简单理论模型进行比较。

## [209]
EN: The results of Raman spectra measurements are given for sulfuric acid solutions by Young et al.[27] From these results, we can calculate directly the value of
ZH: Young 等人给出了硫酸溶液的拉曼光谱测量结果 [27]。根据这些结果，我们可以直接计算

## [211]
EN: This quantity is useful for retrieving the values of the microscopic concentrations from the stoichiometric concentration. We see that $K'$ depends on concentration through the activity coefficients. From the development in the preceding sections, we might expect to be able to correlate $K'$ in terms of the microscopic or “true” ionic strength $I_{r}$:
ZH: 这个量可用于由化学计量浓度反求微观浓度的数值。可以看到， $K'$ 是通过活度系数而依赖于浓度的。由前几节的推导可以预期，能够用微观（即“真实”）离子强度 $I_{r}$ 来关联 $K'$ ：

## [213]
EN: Such a correlation of Young’s data is shown in Figure 4.4, where the experimental points are correlated by the equation
ZH: Young 数据的这种关联示于图 4.4，其中实验点由下述方程关联：

## [215]
EN: where, $I_{r}$ is expressed in mol/liter. The value of $K = 0.0104\,\text{mol}$/liter, from Ref. [14], $p$. 387, is also shown in Figure 4.4. The points on the figure extend to a stoichiometric concentration of sulfuric acid of $2.95\,\text{M}$.
ZH: 其中 $I_{r}$ 以 mol/L 表示。取自参考文献 [14]（$p$. 387）的 $K = 0.0104\,\text{mol}$/L 值也在图 4.4 中给出。图中的数据点延伸至硫酸化学计量浓度 $2.95\,\text{M}$ 。

## [216]
EN: Such a correlation can be of value in estimating the microscopic species concentrations in, for example, solutions of copper sulfate and sulfuric acid, where the data are far from complete. The interactions of weak acids and bases involve chemical reactions that can reduce considerably the volatility of the materials. This well known fact is elaborated upon by Edwards et al.[28]
ZH: 在数据很不完整的情况下，例如硫酸铜与硫酸的溶液，这种关联对于估计微观物种浓度可能很有价值。弱酸与弱碱的相互作用涉及化学反应，可以显著降低有关物质的挥发性。Edwards 等人 [28] 对这一众所周知的事实作了详细阐述。

## [218]
EN: ## PROBLEMS
ZH: ## 习题

## [219]
EN: 4.1 Set up the Poisson-Boltzmann equations for a solution containing cations of charge number $z_{+}$ and anions of charge number $z_{-}$. Let $x = r/\lambda$; for the cation as the central ion, let $\phi_{+} = z_{-}F\Phi/RT$, and for the anion as the central ion, let $\phi_{-} = z_{+}F\Phi/RT$. Show that $\phi_{+} - \phi_{-}$ satisfies the differential equation 1 $d d\phi_{+} - \phi_{-} z_{+}$ ($x^{2}$ ) $= (e^{-\phi_{-}} - e^{-z_{-}\phi_{-}/z_{+}}$ ) $x^{2} dx dx z_{+} - z_{-}$ $z_{-}$ $- (e^{-z_{+}\phi_{+}/z_{-}} - e^{-\phi_{+}}$ ) $z_{+} - z_{-}$ and the boundary conditions $d\phi_{+} - \phi_{-}$ $= 0$ at $x = a/\lambda$, $dx$ $\phi_{+} - \phi_{-} \rightarrow 0$ as $x \rightarrow \infty$.
ZH: 4.1 建立含电荷数 $z_{+}$ 的阳离子和电荷数 $z_{-}$ 的阴离子的溶液的 Poisson–Boltzmann 方程。令 $x = r/\lambda$ ；以阳离子为中心离子时，令 $\phi_{+} = z_{-}F\Phi/RT$ ；以阴离子为中心离子时，令 $\phi_{-} = z_{+}F\Phi/RT$ 。证明 $\phi_{+} - \phi_{-}$ 满足微分方程 1 $d d\phi_{+} - \phi_{-} z_{+}$ ( $x^{2}$ ) $= (e^{-\phi_{-}} - e^{-z_{-}\phi_{-}/z_{+}}$ ) $x^{2} dx dx z_{+} - z_{-}$ $z_{-}$ $- (e^{-z_{+}\phi_{+}/z_{-}} - e^{-\phi_{+}}$ ) $z_{+} - z_{-}$ ，并满足边界条件：在 $x = a/\lambda$ 处 $d\phi_{+} - \phi_{-}$ $dx$ $= 0$ ，且当 $x \rightarrow \infty$ 时 $\phi_{+} - \phi_{-} \rightarrow 0$ 。

## [220]
EN: The Onsager criterion requires that $\phi_{+}(x) = \phi_{-}(x)$ (see equation 4.37). Can this criterion be satisfied exactly when $z_{+}$ is not equal to $-z_{-}$, that is, for a nonsymmetric electrolyte?
ZH: Onsager 判据要求 $\phi_{+}(x) = \phi_{-}(x)$ （见方程 4.37）。当 $z_{+}$ 不等于 $-z_{-}$ ，即对于非对称电解质时，该判据能否被严格满足？

## [221]
EN: 4.2 Set up the Poisson-Boltzmann equations as in Problem 4.1. Let $\delta = a/\lambda$ and $S = - z_{+}z_{-}Fe/4\pi\epsilon$ RTa so that the boundary condition at $r =$ a becomes $d\phi_{+}$ $\delta = S$ at $x = \delta$.
ZH: 4.2 如习题 4.1 那样建立 Poisson–Boltzmann 方程。设 $\delta = a/\lambda$ 和 $S = - z_{+}z_{-}Fe/4\pi\epsilon$ RTa，使得 $r =$ a 处的边界条件变为在 $x = \delta$ 处 $d\phi_{+}$ $\delta = S$ 。

## [222]
EN: $dx$ To justify the Debye-Hückel limiting law, we wish to solve the problem for small values of $\delta$, that is, for small values of the concentration.
ZH: 为了论证 Debye–Hückel 极限定律，我们希望求解 $\delta$ 较小时的问题，即浓度较低时的情形。

## [223]
EN: (a) Seek a solution by singular-perturbation expansions, letting the inner variable be $x = x/\delta$ and the outer variable bẽ $x = x$. (See Ref. [29], for the application of singular-perturbation techniques to a problem of electrochemical interest.) In the inner region, the potential due to the ion cloud is negligible in the first approximation. In the outer region, the potential is small, and the exponential Boltzmann terms can be linearized.
ZH: (a) 用奇异扰动展开求其解，取内变量为 $x = x/\delta$ ，外变量为 $x = x$ 。（奇异扰动技术在电化学问题中的应用见参考文献 [29]。）在内区，离子云产生的电位在一级近似下可以忽略。在外区，电位很小，指数形式的 Boltzmann 项可以线性化。

## [224]
EN: (b) Use the result of part (a) and the Güntelberg charging process to substantiate the limiting law of Debye and Hückel. If possible, obtain the next term in an expansion for small $\delta$.
ZH: (b) 利用 (a) 的结果和 Güntelberg 充电过程来论证 Debye–Hückel 极限定律。如果可能，求出小 $\delta$ 展开中的下一项。

## [225]
EN: (c) Repeat part (b) with the Debye charging process.
ZH: (c) 使用 Debye 充电过程重复 (b) 部分。

## [226]
EN: 4.3 In Section 4.2, the Helmholtz free energy was used; in Section 4.5, the Gibbs free energy. For a $0.1\,\text{mol/kg}$ solution, calculate the difference between A and $G$ and compare with the electrical contribution to the free energy. Obtain an expression for the difference between the derivative of A with respect to $n_{i}$, when the differentiation is carried out at constant volume or constant pressure. Is the determination of the chemical potential of the solvent according to equation 4.31 completely legitimate? Is the derivation of equation 4.41 from equation 4.40 completely rigorous?
ZH: 4.3 第 4.2 节使用了亥姆霍兹自由能，第 4.5 节使用了吉布斯自由能。对于 $0.1\,\text{mol/kg}$ 的溶液，计算 A 与 $G$ 之差，并与自由能的电学贡献相比较。给出在恒容与恒压两种条件下求得的 A 对 $n_{i}$ 的偏导数之差的表达式。按方程 4.31 确定溶剂的化学势是否完全合理？由方程 4.40 推出方程 4.41 是否完全严格？

## [227]
EN: 4.4 (This is a very difficult problem.) Smyrl and Newman[30] express molar activity coefficients of solute species in essentially the following form (compare equation 4.46):
ZH: 4.4（这是一个非常困难的问题。）Smyrl 与 Newman[30] 将溶质物种的摩尔活度系数基本上表示为如下形式（比较方程 4.46）：

## [228]
EN: $z_{i} \alpha'z_{i}(z_{i} - z_{n})√I' z_{i}$ $ln f - ln f = - + 2 \sum (\beta' - \beta'$ ) $c$ , $^{i} z^{n}^{i.j} z^{n,j}^{j}$ $^{n} 1 + B'a√I'_{j\neq0}^{n}$ where the sum is over solute species, $\beta_{i,j}' = 0$ for a pair of ions of like charge, and $\beta_{i,j}' = \beta_{j,i}'$.
ZH: $z_{i} \alpha'z_{i}(z_{i} - z_{n})√I' z_{i}$ $ln f - ln f = - + 2 \sum (\beta' - \beta'$ ) $c$ ， $^{i} z^{n}^{i.j} z^{n,j}^{j}$ $^{n} 1 + B'a√I'_{j\neq0}^{n}$ ，其中求和遍及溶质物种，对于同号离子对 $\beta_{i,j}' = 0$ ，并且 $\beta_{i,j}' = \beta_{j,i}'$ 。

## [229]
EN: (a) Is this expression consistent with the thermodynamic requirement that $\partial\mu_{i}/\partial m_{j} = \partial\mu_{j}/\partial m_{i}?$.
ZH: (a) 这个表达式是否符合 $\partial\mu_{i}/\partial m_{j} = \partial\mu_{j}/\partial m_{i}?$ 的热力学要求。

## [230]
EN: (Hint: $f_{i} = 1$ is thermodynamically inconsistent if it is applied to all the species in a multicomponent system.)
ZH: (提示：如果将 $f_{i} = 1$ 应用于多组分系统中的所有物种，则在热力学上是不一致的。)

## [231]
EN: (b) Show that $z z c_{j}$ 2 $\sum (\beta' -^{i} \beta'$ ) $c = 2 \sum (\beta' -^{i} \beta$ ) $_{j\neq0}^{i,j} z_{n}^{n,j}^{j}_{j\neq0}^{i,j} z_{n}^{n,j} \rho_{0}$ $z_{i} c_{0}M_{0}$ $- (1 -$ ) ( $- 1) + O(c^{3/2}$) $z_{n} \rho_{0}$ if the expression of Smyrl and Newman is to be equivalent to the corresponding one for molal activity coefficients through terms of order $c$ in the solute concentrations. Here, $\rho_{0}$ is the density of the pure solvent.
ZH: (b) 证明：若 Smyrl 与 Newman 的表达式要与质量摩尔活度系数的相应表达式在溶质浓度的 $c$ 阶项以内等价，则 $z z c_{j}$ 2 $\sum (\beta' -^{i} \beta'$ ) $c = 2 \sum (\beta' -^{i} \beta$ ) $_{j\neq0}^{i,j} z_{n}^{n,j}^{j}_{j\neq0}^{i,j} z_{n}^{n,j} \rho_{0}$ $z_{i} c_{0}M_{0}$ $- (1 -$ )( $- 1) + O(c^{3/2}$ ) $z_{n} \rho_{0}$ 。这里， $\rho_{0}$ 是纯溶剂的密度。

## [232]
EN: (c) Show for a solution of a single electrolyte that $\beta_{+-} \nu V_{e}$ $\beta' = +$ , $^{+-} \rho_{0} 4\nu_{+}\nu_{-}$ where $V_{e}$ is the partial molar volume of the electrolyte in an infinitely dilute solution. For $V_{e} = 27\,\text{cm}^{3}$/mol, compare the value of the correction term with typical values of $\beta_{+-}/\rho_{0}$ for uni-univalent electrolytes from Table 4.2.
ZH: (c) 证明对于单一电解质的溶液， $\beta' = +$ $\beta_{+-} \nu V_{e}$ $^{+-} \rho_{0} 4\nu_{+}\nu_{-}$ ，其中 $V_{e}$ 是无限稀释溶液中电解质的偏摩尔体积。对于 $V_{e} = 27\,\text{cm}^{3}$/mol，将修正项的数值与表 4.2 中 1-1 型电解质的 $\beta_{+-}/\rho_{0}$ 典型值作比较。

## [233]
EN: 4.5 Assume that the Gibbs free energy for a solution of several electrolytes can be expressed as:
ZH: 4.5 假设几种电解质溶液的吉布斯自由能可以表示为：

## [234]
EN: $G n_{0}\mu^{0}$ $=^{0} + \sum n$ [ln(m $\lambda^{\theta}$ ) $- 1]$ $RT RT_{j\neq0}^{j}^{j}^{j}$ 2 1 $- \alpha√I\tau(Ba√I) \sum z^{2}n - \sum \sum \epsilon z z n m +$ · · · .
ZH: $G n_{0}\mu^{0}$ $=^{0} + \sum n$ [ln(m $\lambda^{\theta}$ ) $- 1]$ $RT RT_{j\neq0}^{j}^{j}^{j}$ 21 $- \alpha√I\tau(Ba√I) \sum z^{2}n - \sum \sum \epsilon z z n m +$ ...

## [235]
EN: $3_{j}^{j}^{j} 2_{i\neq0j\neq0}^{i,jij}^{i}^{j}$ Here the last terms, involving $\epsilon_{i,j}$ are supposed to account for short-range specific interactions between pairs of solute ions. The factor $z_{i}z_{j}$ is included solely for convenience.
ZH: $3_{j}^{j}^{j} 2_{i\neq0j\neq0}^{i,jij}^{i}^{j}$ 这里最后几项包含 $\epsilon_{i,j}$ ，用以反映溶质离子对之间的短程特异性相互作用。因子 $z_{i}z_{j}$ 完全是为了方便而引入的。

## [236]
EN: (a) Discuss why this expression is sufficiently general without including terms like $\epsilon_{i,0}$ for interaction of species $i$ with the solvent.
ZH: (a) 讨论：为什么即使不包含描述物种 $i$ 与溶剂相互作用的 $\epsilon_{i,0}$ 这类项，该表达式仍然足够普遍。

## [237]
EN: (b) Show that, with no loss of generality, we can require that $\epsilon_{i,j} = \epsilon_{j,i}$.
ZH: (b) 证明可以不失一般性地要求 $\epsilon_{i,j} = \epsilon_{j,i}$ 。

## [238]
EN: (c) The molalities of the ions are not independent since they satisfy the electroneutrality relation $\sum z_{i}m_{i} = 0$.
ZH: (c) 由于离子满足电中性关系 $\sum z_{i}m_{i} = 0$ ，各离子的质量摩尔浓度并非相互独立。

## [239]
EN: Therefore, since the $\epsilon_{i,j}’s$ cannot be determined separately, define $\beta = - z z (2\epsilon - \epsilon - \epsilon$ ), $^{i,j} 4^{ij}^{i,j}^{i,i}^{j,j}$ so that $\beta_{i,j} = \beta_{j,i}$ and $\beta_{i,i} = 0$. Show that $- \sum \sum \epsilon z z n m = \sum \sum \beta n m$ .
ZH: 因此，既然 $\epsilon_{i,j}’s$ 无法单独确定，可定义 $\beta = - z z (2\epsilon - \epsilon - \epsilon$ ， $^{i,j} 4^{ij}^{i,j}^{i,i}^{j,j}$ ，使 $\beta_{i,j} = \beta_{j,i}$ 且 $\beta_{i,i} = 0$ 。证明 $- \sum \sum \epsilon z z n m = \sum \sum \beta n m$ 。

## [240]
EN: $2_{i\neq0j\neq0}^{i,jij}^{i}^{j}_{i\neq0j\neq0}^{i,j}^{i}^{j}$ Do you think that the $\beta_{i,j}$ values are subject to experimental determination?
ZH: $2_{i\neq0j\neq0}^{i,jij}^{i}^{j}_{i\neq0j\neq0}^{i,j}^{i}^{j}$ 你认为 $\beta_{i,j}$ 值是否可以通过实验测定？

## [241]
EN: (d) Show that, for a solution of a single electrolyte, the expression for $G$ now reduces to $G n_{0}\mu^{0}$ $=^{0} + \sum n$ [ln(m $\lambda^{\theta}$ ) $- 1]$ $RT RT_{j\neq0}^{j}^{j}^{j}$ $- \alpha√I\tau(Ba√I) \sum z^{2}n + 2\beta M n m m$ .
ZH: (d) 证明对于单一电解质的溶液， $G$ 的表达式化为 $G n_{0}\mu^{0}$ $=^{0} + \sum n$ [ln(m $\lambda^{\theta}$ ) $- 1]$ $RT RT_{j\neq0}^{j}^{j}^{j}$ $- \alpha√I\tau(Ba√I) \sum z^{2}n + 2\beta M n m m$ 。

## [242]
EN: $3_{j}^{j}^{j}^{+-}^{0}^{0}^{+}^{-}$ Part (c) reveals why there is no $\beta_{++}$ or $\beta_{--}$ for solutions of a single electrolyte.
ZH: $3_{j}^{j}^{j}^{+-}^{0}^{0}^{+}^{-}$ 第 (c) 部分说明了为什么单一电解质溶液不存在 $\beta_{++}$ 或 $\beta_{--}$ 。

## [243]
EN: (e) For mixtures containing cations of the same charge number $z_{+}$ and anions of the same charge number $z_{-}$, Guggenheim[7] expresses the free energy relative to a reference electrolyte for which $\beta_{+-} = \beta_{+-}^{0}$. Assume that $G^{0}$, a reference free energy, denotes the expression in part (d) with $\beta_{+-}$ replaced by $\beta_{+-}^{0}$ and with $m_{+}$ and $m_{-}$ having the meaning $m_{+} = \sum m_{i} = \nu_{+}m$ and $m_{-} = \sum m_{i} = \nu_{-}m$, where, $m$ is the total molality of the solution. Show that the excess free energy is given by $G - G^{0}$ $= M n$ [ $\sum \sum \beta m m - 2\beta^{0} m m$ ] $= (\phi - \phi^{0})M n \nu m$ $RT^{0}^{0}_{i\neq0j\neq0}^{i,j}^{i}^{j}^{+-}^{+}^{-}^{0}^{0}$ and that the mean activity coefficient of a cation $k$ and an anion $l$ is $\gamma_{k,l}$ $\nu ln = 2\nu_{+}$ ( $\sum \beta_{k,i}m_{i} - \sum \beta_{+-}^{0}m_{i}$) $\gamma_{+-}^{0}_{i\neq0}_{i-}$ $+ 2\nu_{-}$ ( $\sum \beta_{l,i}m_{i} - \sum \beta_{+-}^{0}m_{i}$) , where $\phi^{0}$ is the osmotic coefficient and $\gamma_{+-}^{0}$ is the mean molal activity coefficient of the reference electrolyte, both at the molality $m$.
ZH: (e) 对于含同种电荷数 $z_{+}$ 的阳离子和同种电荷数 $z_{-}$ 的阴离子的混合物，Guggenheim[7] 以相对于参考电解质的形式表示自由能，该参考电解质的 $\beta_{+-} = \beta_{+-}^{0}$ 。设参考自由能 $G^{0}$ 表示 (d) 中的表达式，其中 $\beta_{+-}$ 用 $\beta_{+-}^{0}$ 替换，且 $m_{+}$ 与 $m_{-}$ 的含义为 $m_{+} = \sum m_{i} = \nu_{+}m$ 和 $m_{-} = \sum m_{i} = \nu_{-}m$ ，这里 $m$ 是溶液的总质量摩尔浓度。证明超额自由能由 $G - G^{0}$ $= M n$ [ $\sum \sum \beta m m - 2\beta^{0} m m$ ] $= (\phi - \phi^{0})M n \nu m$ $RT^{0}^{0}_{i\neq0j\neq0}^{i,j}^{i}^{j}^{+-}^{+}^{-}^{0}^{0}$ 给出，并证明阳离子 $k$ 与阴离子 $l$ 的平均质量摩尔活度系数为 $\gamma_{k,l}$ $\nu ln = 2\nu_{+}$ ( $\sum \beta_{k,i}m_{i} - \sum \beta_{+-}^{0}m_{i}$ ) $\gamma_{+-}^{0}_{i\neq0}_{i-}$ $+ 2\nu_{-}$ ( $\sum \beta_{l,i}m_{i} - \sum \beta_{+-}^{0}m_{i}$ )，其中 $\phi^{0}$ 是渗透系数， $\gamma_{+-}^{0}$ 是参考电解质的平均质量摩尔活度系数，二者均在质量摩尔浓度 $m$ 下取值。

## [244]
EN: (f) Let $\Delta_{i,j} = \beta_{i,j} - \beta_{+-}^{0}$ if $z_{i}z_{j} < 0$ $= \beta_{i,j}$ if $z_{i}z_{j} > 0$.
ZH: (f) 令 $\Delta_{i,j} = \beta_{i,j} - \beta_{+-}^{0}$ （当 $z_{i}z_{j} < 0$ 时），$= \beta_{i,j}$ （当 $z_{i}z_{j} > 0$ 时）。

## [245]
EN: Show that $G - G^{0}$ $= (\phi - \phi^{0})M n \nu m = M n \sum \sum \Delta m m$ $RT^{0}^{0}^{0}_{i\neq0j\neq0}^{0}^{i,j}^{i}^{j}$ and $\gamma_{k,l}$ $\nu ln = 2\nu_{+} \sum \Delta_{k,i}m_{i} + 2\nu_{-} \sum \Delta_{l,i}m_{i}$.
ZH: 证明 $G - G^{0}$ $= (\phi - \phi^{0})M n \nu m = M n \sum \sum \Delta m m$ $RT^{0}^{0}^{0}_{i\neq0j\neq0}^{0}^{i,j}^{i}^{j}$ 以及 $\gamma_{k,l}$ $\nu ln = 2\nu_{+} \sum \Delta_{k,i}m_{i} + 2\nu_{-} \sum \Delta_{l,i}m_{i}$ 。

## [246]
EN: $\gamma_{+-}^{0}_{i\neq0}_{i\neq0}$ Note that $\beta_{+-}^{0}$ provides a reference value for $\beta_{i,j}$ for ions with charges of opposite sign, whereas none is available for ions with the same charge.
ZH: 请注意， $\beta_{+-}^{0}$ 为带相反电荷的离子给出了 $\beta_{i,j}$ 的参考值，而对于带相同电荷的离子则没有这样的参考值。

## [247]
EN: These exercises indicate that the theory presented in Section 4.5, with $\beta_{i,j}$ not assumed to be zero for ions of opposite charge, is sufficient to account rigorously for the activity coefficients of mixtures of electrolytes through order $m$.
ZH: 上述各题表明，第 4.5 节所给出的理论（其中对于带相反电荷的离子并不假定 $\beta_{i,j}$ 为零）足以严格地说明电解质混合物活度系数直至 $m$ 阶的行为。

## [248]
EN: 4.6 For the sulfuric acid solutions considered in Section 4.7,
ZH: 4.6 对于第 4.7 节中考虑的硫酸溶液，

## [249]
EN: (a) Express the stoichiometric concentrations of hydrogen and sulfate ions in terms of the microscopic concentrations of hydrogen, bisulfate, and sulfate ions.
ZH: (a) 用氢离子、硫酸氢根离子和硫酸根离子的微观浓度，表示氢离子和硫酸根离子的化学计量浓度。

## [250]
EN: (b) Show that the Gibbs-Duhem equation applies to the model system:
ZH: (b) 证明吉布斯-杜亥姆方程适用于该模型体系：

## [251]
EN: $\sum c_{i}^{*}d\mu_{i} = 0$ at constant temperature and pressure.
ZH: 在恒定温度和压力下， $\sum c_{i}^{*}d\mu_{i} = 0$ 。

## [252]
EN: (c) Show from equation 4.63 that as the ionic strength approaches zero $c_{H^{+}} c_{SO_{4}^{2-}}$ $c^{*} \rightarrow c$ , $c^{*} \rightarrow c$ , $c^{*} \rightarrow$ , $^{H^{+}}^{H^{+}}_{SO_{4}^{2-}}^{SO_{4}^{2-}}^{HSO_{4}^{-}} K$ where $K$ is as yet undetermined. Assume that equation 2.19 applies to the model system.
ZH: (c) 由方程 4.63 证明：当离子强度趋于零时， $c_{H^{+}} c_{SO_{4}^{2-}}$ $c^{*} \rightarrow c$ 、 $c^{*} \rightarrow c$ 、 $c^{*} \rightarrow$ $^{H^{+}}^{H^{+}}_{SO_{4}^{2-}}^{SO_{4}^{2-}}^{HSO_{4}^{-}} K$ ，其中 $K$ 尚待确定。假设方程 2.19 适用于该模型体系。

## [253]
EN: (d) Apply equation 2.19 and the result of part (c) to show that $(a_{H^{+}}^{\theta} )^{2}a_{SO_{4}^{2-}}^{\theta} = (a_{H^{+}}^{*} )^{2}a_{SO_{4}^{2-}}^{*}$ .
ZH: (d) 应用方程 2.19 和第 (c) 部分的结果来证明 $(a_{H^{+}}^{\theta} )^{2}a_{SO_{4}^{2-}}^{\theta} = (a_{H^{+}}^{*} )^{2}a_{SO_{4}^{2-}}^{*}$ 。

## [254]
EN: (e) Show from parts (d) and (a) that $c_{H^{+}}^{2} c_{SO_{4}^{2-}}$ $(f^{*} )^{2}f^{*} = f^{3}$ $^{H^{+}}^{SO_{4}^{2-}} (c_{H^{+}}^{*} )^{2}c_{SO_{4}^{2-}}^{*}^{H^{+},SO_{4}^{2-}}$ $c_{H^{+}}^{2} c_{SO_{4}^{2-}} f_{H^{+},SO_{4}^{2-}}^{3}$ $=$ , ($c_{H^{+}} - c_{HSO_{4}^{-}}^{*} )^{2}(c_{SO_{4}^{2-}} - c_{HSO_{4}^{-}}^{*}$ ) where, $f_{H^{+},SO_{4}^{2-}}$ is the mean molar activity coefficient of hydrogen and sulfate ions and is measurable by thermodynamic means.
ZH: (e) 由 (d) 和 (a) 证明 $c_{H^{+}}^{2} c_{SO_{4}^{2-}}$ $(f^{*} )^{2}f^{*} = f^{3}$ $^{H^{+}}^{SO_{4}^{2-}} (c_{H^{+}}^{*} )^{2}c_{SO_{4}^{2-}}^{*}^{H^{+},SO_{4}^{2-}}$ $c_{H^{+}}^{2} c_{SO_{4}^{2-}} f_{H^{+},SO_{4}^{2-}}^{3}$ $=$ ，( $c_{H^{+}} - c_{HSO_{4}^{-}}^{*} )^{2}(c_{SO_{4}^{2-}} - c_{HSO_{4}^{-}}^{*}$ )，其中 $f_{H^{+},SO_{4}^{2-}}$ 是氢离子与硫酸根离子的平均摩尔活度系数，可以用热力学方法测定。

## [255]
EN: (f) If $c_{HSO_{4}^{-}}^{*}$ can measured at one stoichiometric concentration, then we know, from the above result, the value of $(f_{H^{+}}^{*} )^{2}f_{SO_{4}^{2-}}^{*}$ at the same concentration. Show that $c_{H^{2+}}^{2} c_{SO_{4}^{2-}} f_{H^{+},SO_{4}^{2-}}^{3}$ $Kf^{*} f^{*} =$ $^{H^{+}HSO_{4}^{-}} (c_{H^{+}} - c_{HSO_{4}^{-}}^{*} )c_{HSO_{4}^{-}}^{*}$ and discuss how to get $K$ and $f_{H^{+}}^{*} f_{HSO_{4}^{-}}^{*}$ separately if $c_{HSO_{4}^{-}}^{*}$ is known as a function of stoichiometric concentration.
ZH: (f) 若 $c_{HSO_{4}^{-}}^{*}$ 可以在一个化学计量浓度下测得，则由上述结果即可知道同一浓度下 $(f_{H^{+}}^{*} )^{2}f_{SO_{4}^{2-}}^{*}$ 的值。证明 $c_{H^{2+}}^{2} c_{SO_{4}^{2-}} f_{H^{+},SO_{4}^{2-}}^{3}$ $Kf^{*} f^{*} =$ $^{H^{+}HSO_{4}^{-}} (c_{H^{+}} - c_{HSO_{4}^{-}}^{*} )c_{HSO_{4}^{-}}^{*}$ ，并讨论：若已知 $c_{HSO_{4}^{-}}^{*}$ 随化学计量浓度变化的函数关系，如何分别求得 $K$ 和 $f_{H^{+}}^{*} f_{HSO_{4}^{-}}^{*}$ 。

## [256]
EN: Note that in this problem we have used only the activity coefficients of neutral combinations of ions, even for the model system.
ZH: 请注意，在本题中，即使对模型体系，我们也只使用了离子的中性组合的活度系数。

## [257]
EN: ## NOTATION
ZH: ## 符号说明

## [258]
EN: - a mean diameter of ions, $\text{cm}$
ZH: - a 离子的平均直径， $\text{cm}$

## [259]
EN: - $a_{i}^{*}$ property expressing secondary reference state, for microscopic point of view, $\text{liter/mol}$
ZH: - $a_{i}^{*}$ 从微观角度表示二级参考态的性质， $\text{liter/mol}$

## [260]
EN: - A Helmholtz free energy, $\text{J}$
ZH: - A 亥姆霍兹自由能， $\text{J}$

## [261]
EN: - $A_{n}$ coefficients in expression of thermodynamic properties of a solution of a single electrolyte
ZH: - $A_{n}$ 单个电解质溶液热力学性质表达式中的系数

## [262]
EN: - $B$ Debye-Hückel parameter, $(kg/mol)^{1/2}/nm$
ZH: - $B$ Debye-Hückel 参数， $(kg/mol)^{1/2}/nm$

## [263]
EN: - $B'$ Debye-Hückel parameter, $(liter/mol)^{1/2}/nm$
ZH: - $B'$ Debye-Hückel 参数， $(liter/mol)^{1/2}/nm$

## [264]
EN: - $c_{i}$ molar concentration of species $i$, $\text{mol/liter}$
ZH: - $c_{i}$ 物种 $i$ 的摩尔浓度， $\text{mol/liter}$

## [265]
EN: - $e$ electronic charge, $1.60210 \times 10^{-19}$ C
ZH: - $e$ 电子电荷， $1.60210 \times 10^{-19}$ C

## [266]
EN: - $f_{i}$ molar activity coefficient of species $i$
ZH: - $f_{i}$ 物种 $i$ 的摩尔活度系数

## [267]
EN: - $F$ Faraday’s constant, 96,$487\,\text{C}$/mol
ZH: - $F$ 法拉第常数，96,$487\,\text{C}$/mol

## [268]
EN: - $G$ Gibbs function, $\text{J}$
ZH: - $G$ Gibbs 函数， $\text{J}$

## [269]
EN: - $H_{i}$ partial molar enthalpy of species $i$, $\text{J/mol}$
ZH: - $H_{i}$ 物种 $i$ 的偏摩尔焓， $\text{J/mol}$

## [270]
EN: - $I$ molal ionic strength, $\text{mol/kg}$
ZH: - $I$ 质量摩尔离子强度， $\text{mol/kg}$

## [271]
EN: - $I'$ molar ionic strength, $\text{mol/liter}$
ZH: - $I'$ 摩尔离子强度， $\text{mol/liter}$

## [272]
EN: - $I_{r}$ “true” ionic strength, $\text{mol/liter}$
ZH: - $I_{r}$ “真”离子强度， $\text{mol/liter}$

## [273]
EN: - $K$ dissociation constant, $\text{mol/liter}$
ZH: - $K$ 解离常数， $\text{mol/liter}$

## [274]
EN: - $K'$ dissociation constant, $\text{mol/liter}$
ZH: - $K'$ 解离常数， $\text{mol/liter}$

## [275]
EN: - $L$ Avogadro’s number, $6.0225 \times 10^{23}/mol$
ZH: - $L$ 阿伏伽德罗数， $6.0225 \times 10^{23}/mol$

## [276]
EN: - $m$ molality of a single electrolyte, $\text{mol/kg}$
ZH: - $m$ 单个电解质的质量摩尔浓度， $\text{mol/kg}$

## [277]
EN: - $m_{i}$ molality of species $i$, $\text{mol/kg}$
ZH: - $m_{i}$ 物种 $i$ 的质量摩尔浓度， $\text{mol/kg}$

## [278]
EN: - $M_{i}$ molar mass of species $i$, $\text{g/mol}$
ZH: - $M_{i}$ 物种 $i$ 的摩尔质量， $\text{g/mol}$

## [279]
EN: - $n_{i}$ number of moles of species $i$, $\text{mol}$
ZH: - $n_{i}$ 物种 $i$ 的摩尔数， $\text{mol}$

## [280]
EN: - $p_{i}$ partial pressure or fugacity of species $i$, $\text{bar}$
ZH: - $p_{i}$ 物种 $i$ 的分压或逸度， $\text{bar}$

## [281]
EN: - $q$ charge, $\text{C}$
ZH: - $q$ 电荷， $\text{C}$

## [282]
EN: - $r$ radial position coordinate, $\text{cm}$
ZH: - $r$ 径向位置坐标， $\text{cm}$

## [283]
EN: - $R$ universal gas constant, $8.3143\,\text{J/mol}$\cdot $K$
ZH: - $R$ 通用气体常数， $8.3143\,\text{J/mol}$·$K$

## [284]
EN: - $t_{i}^{0}$ transference number of species $i$ with respect to the velocity of species 0
ZH: - $t_{i}^{0}$ 物种 $i$ 相对于物种 0 速度的迁移数

## [285]
EN: - $T$ absolute temperature, $K$
ZH: - $T$ 绝对温度， $K$

## [286]
EN: - $U$ open-circuit cell potential, $V$
ZH: - $U$ 开路电池电位， $V$

## [287]
EN: - $U^{\theta}$ standard cell potential, $V$
ZH: - $U^{\theta}$ 标准电池电位， $V$

## [288]
EN: - $U'$ modified open-circuit potential, $V$
ZH: - $U'$ 修正开路电位， $V$

## [289]
EN: - $V$ volume, $cm^{3}$
ZH: - $V$ 体积， $cm^{3}$

## [290]
EN: - $w_{1}, w_{2}$ reversible work of electrical charging, $\text{J}$
ZH: - $w_{1}, w_{2}$ 充电过程的可逆电功， $\text{J}$

## [291]
EN: - $z_{i}$ charge number of species $i$
ZH: - $z_{i}$ 物种 $i$ 的电荷数

## [292]
EN: - $\alpha$ Debye-Hückel constant, $(kg/mol)^{1/2}$
ZH: - $\alpha$ Debye-Hückel 常数， $(kg/mol)^{1/2}$

## [293]
EN: - $\alpha'$ Debye-Hückel constant, $(liter/mol)^{1/2}$
ZH: - $\alpha'$ Debye-Hückel 常数， $(liter/mol)^{1/2}$

## [294]
EN: - $\beta_{i,j}$ coefficient for ion-ion specific interactions, $\text{kg/mol}$
ZH: - $\beta_{i,j}$ 离子–离子特异性相互作用系数， $\text{kg/mol}$

## [295]
EN: - $\gamma_{i}$ molal activity coefficient of species $i$
ZH: - $\gamma_{i}$ 物种 $i$ 的质量摩尔活度系数

## [296]
EN: - $\gamma_{+-}$ mean molal activity coefficient of an electrolyte
ZH: - $\gamma_{+-}$ 电解质的平均质量摩尔活度系数

## [297]
EN: - $\epsilon$ permittivity, $\text{F/cm}$
ZH: - $\epsilon$ 介电常数， $\text{F/cm}$

## [298]
EN: - $\lambda$ Debye length, $\text{cm}$
ZH: - $\lambda$ Debye 长度， $\text{cm}$

## [299]
EN: - $\lambda_{i}$ absolute activity of species $i$
ZH: - $\lambda_{i}$ 物种 $i$ 的绝对活度

## [300]
EN: - $\lambda_{i}^{\theta}$ property expressing secondary reference state, $\text{kg/mol}$
ZH: - $\lambda_{i}^{\theta}$ 表示二级参考态的性质， $\text{kg/mol}$

## [301]
EN: - $\mu_{i}$ chemical or electrochemical potential of species $i$, $\text{J/mol}$
ZH: - $\mu_{i}$ 物种 $i$ 的化学势或电化学势， $\text{J/mol}$

## [302]
EN: - $v$ number of ions into which a molecule of electrolyte dissociates
ZH: - $v$ 一个电解质分子解离成的离子数

## [303]
EN: - $v_{+}, v_{-}$ numbers of cations and anions into which a molecule of electrolyte dissociates
ZH: - $v_{+}, v_{-}$ 一个电解质分子解离成的阳离子数和阴离子数

## [304]
EN: - $\xi$ fraction of charge
ZH: - $\xi$ 电荷分数

## [305]
EN: - $\rho_{e}$ electric charge density, $C/cm^{3}$
ZH: - $\rho_{e}$ 电荷密度， $C/cm^{3}$

## [306]
EN: - $\rho_{0}$ density of pure solvent, $g/cm^{3}$
ZH: - $\rho_{0}$ 纯溶剂密度， $g/cm^{3}$

## [307]
EN: - $\sigma$ see equation 4.34
ZH: - $\sigma$ 见方程 4.34

## [308]
EN: - $\tau$ see equation 4.15
ZH: - $\tau$ 见方程 4.15

## [309]
EN: - $\phi$ osmotic coefficient
ZH: - $\phi$ 渗透系数

## [310]
EN: - $\Phi$ electric potential, $V$
ZH: - $\Phi$ 电位， $V$

## [311]
EN: - Subscripts
ZH: - 下标

## [312]
EN: - el electrical
ZH: - el 电的

## [313]
EN: - 0 solvent
ZH: - 0 溶剂

## [314]
EN: - * from a microscopic point of view
ZH: - * 从微观角度看

## [315]
EN: - $\infty$ in the bulk solution
ZH: - $\infty$ 在本体溶液中

## [316]
EN: ## REFERENCES
ZH: ## 参考文献
