# ch3: EN/ZH aligned prose blocks. Key = ZH block index. "EN: (unaligned)" means no reliable EN match; review against the English chapter file.

## [0]
EN: # Chapter 3: The Electric Potential
ZH: # 第 3 章：电位（电位）

## [1]
EN: THE ELECTRIC POTENTIAL In Chapter 2, we discuss the thermodynamics of electrochemical cells without the introduction of electric potentials except the potential difference between two phases of identical composition, namely the terminals of the cell. Much of the electrochemical literature is written in terms of electrical potentials of various kinds, and it is necessary to set our minds straight on these matters and to investigate how potentials might be used in electrochemistry. Much of the confusion in electrochemistry arises from uncertainty in the use of these concepts.
ZH: 在第 2 章中，我们讨论了电化学电池的热力学，除组成相同的两相（即电池的两个端子）之间的电位差外，并未引入任何电位。大部分电化学文献都以各种电位来表述，因此有必要在这些问题上把认识理清，并考察电位在电化学中可能有哪些用途。电化学中的许多混乱都源于人们对这些概念用法的不确定。

## [2]
EN: ## 3.1 THE ELECTROSTATIC POTENTIAL
ZH: ## 3.1 静电电位

## [3]
EN: Electrostatic theory deals with purely electrical forces between bodies and not with any specific chemical forces such as exist between molecules. The systems treated are usually macroscopic bodies separated by a vacuum, and the specific forces are not important. For this reason, the concepts developed in electrostatic theory are not directly applicable to energetic relationships within condensed phases.
ZH: 静电理论处理的是物体之间纯粹的电性作用力，而不是分子之间存在的那种特定化学力。所处理的体系通常是被真空隔开的宏观物体，其中特定的力并不重要。因此，静电理论中发展起来的概念不能直接适用于凝聚相内的能量关系。

## [4]
EN: The electric force f between two bodies of charges $q_{1}$ and $q_{2}$, separated by a distance $r$, is given by
ZH: 电荷量分别为 $q_{1}$ 和 $q_{2}$ 的两个物体相距 $r$ 时，它们之间的电力 f 由下式给出

## [6]
EN: where $\epsilon$ is the permittivity of the medium surrounding the bodies. The force is directed along the line joining the bodies and is repulsive if the two charges are of the same sign and attractive if the charges are of opposite sign.
ZH: 其中 $\epsilon$ 是物体周围介质的介电常数。力的方向沿两物体的连线：若两个电荷同号，则为排斥力；若异号，则为吸引力。

## [7]
EN: The permittivity $\epsilon_{0}$ of a vacuum has the value $\epsilon_{0} = 8.8542 \times 10^{-14}\,\text{F/cm} = 8.8542 \times 10^{-14}\,\text{C/V}\cdot\text{cm}$. If the bodies are immersed in a dielectric medium composed of polarizable matter, the force between them will be different from that in a vacuum. The ratio $\epsilon/\epsilon_{0}$ is called the relative dielectric constant of the medium. For water, the value of this ratio is 78.303 at $25^\circ\text{C}$.
ZH: 真空中的介电常数 $\epsilon_{0}$ 的值为 $\epsilon_{0} = 8.8542 \times 10^{-14}\,\text{F/cm} = 8.8542 \times 10^{-14}\,\text{C/V}\cdot\text{cm}$ 。如果物体浸没在由可极化物质组成的介电介质中，它们之间的力将与真空中不同。 $\epsilon/\epsilon_{0}$ 的比值称为介质的相对介电常数。对于水，在 $25^\circ\text{C}$ 处，这个比值为 78.303。

## [8]
EN: The force on a body is the sum of the forces exerted on it by all the other bodies in the system. For the development of the theory, it is convenient to define the electric field E so that the electric force
ZH: 作用在一个物体上的力是系统中所有其他物体施加在该物体上的力的总和。为了方便理论的发展，我们可以定义电场 E，使得电力

## [10]
EN: The electric field is defined at all points in the medium by supposing that a test charge $q$ can be introduced to test the force, and hence the electric field E by means of equation 3.2, without disturbing the other charges comprising the system.
ZH: 设想引入一个试探电荷 $q$ 来检验该力，并由此借助方程 3.2 定义电场 E，即可确定介质中各点的电场，而不扰动构成系统的其他电荷。

## [11]
EN: In this manner, it is possible to obtain differential equations describing the variation of the electric field. For example, the curl of the electric field is $zero:^{*}$
ZH: 通过这种方式，可以得到描述电场变化的微分方程。例如，电场的旋度为零$^{*}$：

## [13]
EN: This allows us to introduce the electrostatic potential $\Phi$, so that the electric field can be expressed as the negative gradient of this scalar quantity:
ZH: 这使我们能够引入静电位 $\Phi$ ，因此电场可以表示为这个标量的负梯度：

## [15]
EN: This is permissible since the curl of the gradient of any scalar field is zero:
ZH: 这是允许的，因为任何标量场的梯度的旋度都为零：

## [17]
EN: The variation in the electric field is also related to the charge distribution in the system by Poisson’s
ZH: 电场的变化也通过泊松方程与系统中的电荷分布相联系。

## [19]
EN: where $\rho_{e}$ is the electric charge density per unit volume. For a medium of uniform dielectric constant, this is equivalent to the expression of the electrostatic potential in terms of the charges:
ZH: 其中 $\rho_{e}$ 是单位体积的电荷密度。对于介电常数均匀的介质，这等价于以电荷表示的静电位表达式：

## [21]
EN: where the sum includes all the charges in the system.
ZH: 其中求和遍及系统中的全部电荷。

## [22]
EN: Equation 3.6 provides a differential equation for the determination of the electrostatic potential in terms of the charge distribution. For a medium of uniform dielectric constant, this becomes
ZH: 方程 3.6 给出了一个由电荷分布确定静电位的微分方程。对于介电常数均匀的介质，该式成为

## [24]
EN: and in a medium with no free charges, it reduces to Laplace’s equation
ZH: 而在没有自由电荷的介质中，它简化为拉普拉斯方程

## [26]
EN: At the interface between two phases, the tangential component of the electric field is continuous. The relationship between the normal components of the electric field in the two phases can be obtained by applying equation 3.6 to a pill box enclosing a portion of the interface (see Figure 3.1). We include the possibility that the surface charge density at the interface is not zero. By means of the divergence theorem, equation 3.6 can be written in terms of integrals over the surface and the volume of an
ZH: 在两相之间的界面上，电场的切向分量是连续的。将方程 3.6 应用于包围部分界面的药盒（见图 3.1），即可得到两相中电场法向分量之间的关系。我们考虑了界面处表面电荷密度不为零的可能性。利用高斯散度定理，方程 3.6 可以写成对表面积和对体积的积分形式。

## [28]
EN: This is an expression of Gauss’s law, which says that the integral of the outward normal component of $\epsilon$ E over the surface of a closed region is equal to the charge enclosed. Application of this result to the interface in Figure 3.1 gives the relationship between the normal components of the electric field:
ZH: 这是高斯定律的表达式，它表明：$\epsilon$ E 在封闭区域表面上的外法向分量的积分等于该区域所包围的电荷。将这一结果应用于图 3.1 中的界面，即得到电场法向分量之间的关系：

## [30]
EN: where $\sigma$ is the charge per unit area at the interface.
ZH: 其中 $\sigma$ 是界面上每单位面积的电荷。

## [31]
EN: A considerable body of electrostatic theory has been $developed,^{[1-3]}$ concerned with the solution of equations 3.8 and 3.9 for a variety of geometries and boundary conditions. We have not discussed the magnetic effects that arise when the electric field varies in time and electric currents are present.
ZH: 围绕各种几何形状和边界条件下方程 3.8 和 3.9 的求解，静电理论已积累了相当丰富的内容$^{[1-3]}$。我们尚未讨论电场随时间变化且存在电流时所产生的磁效应。

## [32]
EN: We conclude this section with an example. Consider two metal spheres, each 1 cm in radius and with a distance of 10 cm between their centers (see Figure 3.2). We want to charge each sphere to an average of 10 $\mu$ $\text{C/cm}^{2}$ by transporting 125.7 $\mu$ C or 1.3 $\times 10^{-9}$ mol of electrons from one sphere to the other. The capacity of this system should be about 0.618 $\times 10^{-12} F$. Hence, we can estimate that the final potential difference between the spheres will be 2.04 $\times 10^{8} V$.
ZH: 我们用一个例子来结束这一节。考虑两个金属球，每个球的半径为 1 cm，两球中心相距 10 cm（见图 3.2）。我们希望从一个球向另一个球转移 125.7 $\mu$ C（或 1.3 $\times 10^{-9}$ mol）电子，使每个球充电至平均 10 $\mu$ $\text{C/cm}^{2}$。该系统的电容约为 0.618 $\times 10^{-12} F$。由此可以估计，两球之间最终的电位差为 2.04 $\times 10^{8} V$。

## [33]
EN: This example shows that large potentials are required to effect a modest separation of electrical charge.
ZH: 这个例子表明，要实现电荷的适度分离，就需要很大的电位。

## [36]
EN: ## 3.2 INTERMOLECULAR FORCES
ZH: ## 3.2 分子间作用力

## [37]
EN: The intermolecular potential energy relation for two ions is given an idealized representation in Figure 3.3. The corresponding intermolecular force is shown in Figure 3.4. The noteworthy feature of these interactions is how slowly they go to zero at large distances of separation.
ZH: 图 3.3 以理想化的方式表示了两个离子之间的分子间势能关系。相应的分子间作用力如图 3.4 所示。这些相互作用的一个显著特点是：在间距很大时，它们趋于零的过程非常缓慢。

## [39]
EN: Because they obey the Coulomb force law at large distances, they are called ions, to distinguish them from neutral nonpolar molecules or neutral polar molecules, for which the interaction energy is
ZH: 由于它们在大距离上遵循库仑力定律，因此被称为离子，以区别于中性非极性分子或中性极性分子。对于这些分子，相互作用能为

## [43]
EN: At close distances of approach, the interionic interaction depicted in Figures 3.3 and 3.4 departs from equations 3.12. Since the nature of this deviation at short distances depends on the specific nature of the ions, this deviation is sometimes referred to as the short-range specific interaction force. Of course, the decomposition of the single curves of Figures 3.3 and 3.4 into coulombic parts and specific-interaction parts is artificial. It is the intermolecular interaction itself that determines the behavior of ions.
ZH: 当接近到很短的距离时，图 3.3 和 3.4 所描述的离子间相互作用偏离方程 3.12。由于短距离下这种偏离的性质取决于离子的具体性质，这种偏离有时被称为短程特定相互作用力。当然，把图 3.3 和 3.4 中的单一曲线分解为库仑部分和特定相互作用部分是人为的。决定离子行为的正是分子间相互作用本身。

## [44]
EN: The asymptotic behavior expressed by equations 3.12 is sufficiently common and causes such difficulties as to warrant a special treatment. A large body of knowledge included in electrostatic and electromagnetic theory has been developed to deal with coulombic interactions. This involves, for example, the electrostatic potential given by equation 3.7.
ZH: 方程 3.12 所表达的渐近行为十分普遍，其造成的困难之大，值得专门处理。静电理论和电磁理论中已积累了大量的知识来处理库仑相互作用。例如，其中就涉及方程 3.7 所给出的静电位。

## [45]
EN: The results and methods of electrostatic theory can be applied most directly to dilute, ionized gases. The restriction to a dilute, ionized gas is useful for two reasons:
ZH: 静电理论的结果和方法可以最直接地应用于稀薄的电离气体。把讨论限于稀薄电离气体有两个好处：

## [46]
EN: 1. There is a large fraction of free space, and we can imagine inserting a probe among the ions without actually disturbing them. In a condensed phase, on the other hand, all space is occupied.
ZH: 1. 其中有很大一部分是自由空间，我们可以设想在离子之间插入一个探针而不真正扰动它们。相反，在凝聚相中，全部空间都被占据。

## [47]
EN: 2. All the ions are widely separated, so that an ion interacts at close range with no more than one other ion at a time. This close range interaction can be called a collision. A nonionized gas can be treated by consideration of binary interactions or binary collisions.[4] In an ionized gas where the inverse square law applies, an ion interacts at all times with all other ions in the system. Some progress can be made by introducing an electric potential that accounts for interactions between distant ions. A binary collision is then an interaction with another ion at small distances where the coulombic force law no longer holds, and this can be treated separately.
ZH: 2. 所有离子彼此相距很远，因此一个离子在近距离内一次至多只与一个其他离子相互作用。这种近距离相互作用可以称为碰撞。非电离气体可以通过考虑二元相互作用或二元碰撞来处理。[4] 在适用平方反比定律的电离气体中，一个离子始终与系统中的所有其他离子相互作用。通过引入一个计及远距离离子之间相互作用的电位，可以取得一些进展。于是，二元碰撞就是在库仑力定律不再成立的小距离上与另一个离子的相互作用，这种作用可以单独处理。

## [48]
EN: Even in this case, however, it remains a fact that the separation of the intermolecular force law into different parts, say, an electric part and a specific chemical part, is without any physical basis. The same difficulty arises in attempts to separate electrochemical potentials, used in Chapter 2, into chemical potentials and electric potentials.
ZH: 然而，即使在这种情况下，将分子间作用力定律分离成不同部分，例如电部分和特定的化学部分，仍然是没有任何物理基础的。在试图将第 2 章中使用的电化学势分离成化学势和电位时，也出现了同样的困难。

## [49]
EN: The electrostatic theory can be modified somewhat to handle condensed phases that involve a dilute dispersion of charged particles in an otherwise uniform, dielectric medium. In this case, the electric field due to the charged particles induces dipoles in the dielectric medium or causes a preferential orientation of permanent dipoles. The presence of all these charges induced in the medium can be accounted for by introducing an averaged electric field and an averaged electrostatic potential. The sum in equation 3.7 then extends over the permanently charged particles but not over the charges induced in the dielectric medium. The average of E and $\Phi$ is taken over spatial regions of at least molecular dimensions and accounts for the dipole charges not included in the sum by the use of the permittivity $\epsilon$ of the dielectric medium rather than the permittivity $\epsilon_{0}$ of free space.
ZH: 静电理论可以稍作修改，以处理这样的凝聚相：带电粒子稀薄地分散在其余部分均匀的介电介质中。此时，带电粒子产生的电场会在介电介质中诱导偶极子，或者使永久偶极子发生择优取向。介质中所有这些诱导电荷的存在，可以通过引入平均电场和平均静电位来计入。于是方程 3.7 中的求和遍及永久带电粒子，而不遍及介电介质中诱导的电荷。E 和 $\Phi$ 是在至少分子尺度的空间区域上取平均的，并通过采用介电介质的介电常数 $\epsilon$ 而非自由空间的介电常数 $\epsilon_{0}$ 来计入求和中未包括的偶极电荷。

## [50]
EN: This treatment of a condensed phase can be justified only when the charged particles are so far apart that the coulombic interaction applies, just as for a dilute, ionized gas. Also, there should be enough dielectric between charged particles to permit the averaging. Thus, both $\Phi$ and $\epsilon$ are macroscopic concepts, and it is not meaningful to discuss variations of $\Phi$ and $\epsilon$ over distances of molecular dimensions. The evaluation of the energy required to move a charged particle from one phase to another requires, in addition, consideration of the energy of interaction with the dielectric solvent and the nature of the charge distribution near the interface.
ZH: 只有当带电粒子彼此相距很远、以致库仑相互作用适用时，这种对凝聚相的处理才是合理的，正如对稀薄电离气体一样。此外，带电粒子之间还应有足够的介电介质，以便进行平均。因此，$\Phi$ 和 $\epsilon$ 都是宏观概念，讨论 $\Phi$ 和 $\epsilon$ 在分子尺度距离上的变化是没有意义的。计算把一个带电粒子从一个相移到另一个相所需的能量时，还需要考虑该粒子与介电溶剂相互作用的能量以及界面附近电荷分布的性质。

## [51]
EN: Although concentrated ionic solutions defy exact treatment on an electrostatic basis, the coulombic inverse square law has many important consequences. For example, the coulombic attraction between charges is so strong that large departures from electrical neutrality are precluded in electrolytic solutions. This conclusion remains valid even though the interionic forces depart from Coulomb’s law at small distances.
ZH: 尽管浓离子溶液无法在静电基础上严格处理，但库仑平方反比定律仍有许多重要的推论。例如，电荷之间的库仑吸引非常强，以致电解质溶液中不可能出现大幅偏离电中性的情况。即使离子间的作用力在小距离上偏离库仑定律，这一结论仍然成立。

## [52]
EN: The electrostatic model of a dilute dispersion of charged particles in a dielectric medium is applied fruitfully in the theory of Debye and Hückel for the activity coefficients of extremely dilute electrolytic solutions. Although the result and the model are applicable only in the limit of infinite dilution, the strong departures from ideal-solution behavior can be clearly attributed to the inverse square law governing the force between ions at large distances. The same model can be applied to determine the consequences of these long-range forces on other properties of the solution, notably the conductivity, at high dilutions.
ZH: 介质中带电粒子稀薄分散的静电模型，在 Debye 和 Hückel 关于极稀电解质溶液活度系数的理论中得到了富有成效的应用。尽管其结果和模型只适用于无限稀释的极限，但与理想溶液行为的显著偏离仍可明确归因于在大距离上支配离子间作用力的平方反比定律。同一模型还可用于确定这些长程力在高度稀释时对溶液其他性质（尤其是电导率）的影响。

## [53]
EN: Long-range forces are also important in electrode reactions. In a nonequilibrium double layer, there can be extremely large forces acting on an ion; and one is led to say that there is a very large gradient of potential in the double layer at an electrode surface even though the rigorous definition of this potential may be difficult.
ZH: 长程力在电极反应中也很重要。在非平衡双电层中，作用于离子的力可能极大；于是人们会说，电极表面的双电层中存在很大的电位梯度，尽管严格定义这一电位也许很困难。

## [54]
EN: ## 3.3 OUTER AND INNER POTENTIALS
ZH: ## 3.3 外电位与内电位

## [55]
EN: The outer potential, also called the cavity or Volta potential, is frequently used in electrochemistry. It is defined in terms of the energy required to move a charged particle from a point just outside one phase to a point just outside another phase:
ZH: 外电位也称空腔电位或 Volta 电位，在电化学中经常使用。它用把一个带电粒子从某一相外侧的一点移到另一相外侧的一点所需的能量来定义：

## [57]
EN: In order to avoid the influence of external fields, it is imagined that the charged particle is moved from a macroscopic cavity in one phase to a macroscopic cavity in the other phase (see Figure 3.5), and this is the origin of the term cavity potential.
ZH: 为了避免外场的影响，可以设想带电粒子是从一个相的宏观空腔移到另一个相的宏观空腔（见图 3.5），这就是“空腔电位”一词的由来。

## [58]
EN: By moving the particle only to a point outside each phase, only the long-range forces of charges in that phase are able to act on the test particle; the short-range, specific forces are not encountered. For this reason, the outer potential is independent of the ion type used for the test particle. Differences in outer potentials are measurable since they are differences in the potential of two points in a phase of uniform composition, namely the external medium. However, the accurate measurement of differences in outer potentials is a difficult experimental undertaking. Outer potentials can be used to characterize the electrical state of a phase, but they do not have any direct thermodynamic relevance and require difficult experimental measurements that are not necessary for any thermodynamic discussion.
ZH: 把粒子只移到各相外侧的一点，则该相中电荷的长程力才能作用于检验粒子，而不会遇到短程的特定作用力。因此，外电位与所用检验粒子的离子种类无关。外电位差是可以测量的，因为它们是组成均匀的同一相（即外部介质）中两点之间的电位差。然而，准确测量外电位差是一项困难的实验工作。外电位可用于表征某一相的电学状态，但它们与热力学没有直接关系，而且需要困难的实验测量，而这些测量对任何热力学讨论都是不必要的。

## [59]
EN: The inner potential, also called the Galvani potential, relates to the energy required to move an idealized charged particle to a point inside a phase. It is generally conceded that inner potentials are not measurable, and they do not need to occupy our attention further. The difference between the inner potential and the outer potential is called the surface potential, another unmeasurable quantity.
ZH: 内电位也称 Galvani 电位，它涉及把一个理想化的带电粒子移到相内某一点所需的能量。人们普遍承认内电位是不可测量的，因此无需再加关注。内电位与外电位之差称为表面电位，这是另一个不可测量的量。

## [61]
EN: ## 3.4 POTENTIALS OF REFERENCE ELECTRODES
ZH: ## 3.4 参比电极的电位

## [62]
EN: From a practical point of view, the potential that is measured in an electrochemical system in order to assess the electrical state of part of the system is that of a reference electrode. For our present discussion, we mean an electrode that can be inserted directly into the solution at any point. In particular, we exclude reference electrodes that are in a separate vessel and connected to the point in question by a capillary probe, unless the solution in the capillary probe and the auxiliary vessel is of the same composition as the solution at the point where we intend to insert the probe. This restriction is imposed in order to avoid the uncertainties associated with liquid junctions. In practical measurements, this restriction cannot always be observed. Reference electrodes are discussed in more detail in Chapter 5.
ZH: 从实用角度看，在电化学系统中为评估系统某一部分的电学状态而测量的电位，就是参比电极的电位。就目前的讨论而言，我们指的是可以直接插入溶液任意位置的电极。特别是，我们排除那些置于单独容器中、通过毛细管探针与被测点相连的参比电极，除非毛细管探针与辅助容器中的溶液同我们打算插入探针处溶液的组成相同。施加这一限制是为了避免与液接界有关的不确定性。在实际测量中，这一限制并不总能得到遵守。第 5 章将对参比电极作更详细的讨论。

## [63]
EN: A reference electrode should behave reversibly with respect to one of the ions in the solution. The material presented in Chapter 2 shows that the reference electrode will provide, in essence, a measure of the electrochemical potential of that ion. Figure 3.6 shows how Ag-AgCl electrodes might be used to measure the potential difference between two solutions. Equation 2.112 indicates that the measured potential difference is related to the difference in electrochemical potential of chloride ions between
ZH: 参比电极应当对溶液中的某一离子可逆。第 2 章的内容表明，参比电极实质上给出的是该离子电化学势的量度。图 3.6 展示了如何用 Ag-AgCl 电极测量两种溶液之间的电位差。方程 2.112 表明，所测得的电位差与氯离子的电化学势差有关。

## [65]
EN: In Figure 3.7, the two reference electrodes are placed in the same vessel. By moving electrode $\alpha$ in the solution, one can investigate the spatial variation of the electrochemical potential of chloride ions even though the concentration of electrolyte is not uniform and a current passes between the two working electrodes.
ZH: 如图 3.7 所示，将两个参比电极放置在同一容器中。通过在溶液中移动电极 $\alpha$ ，可以研究氯离子电化学势的空间变化，即使电解质浓度不均匀且两个工作电极之间有电流通过。

## [66]
EN: Reference electrodes provide the most convenient means for assessing the electrical state of an electrolytic solution.
ZH: 参比电极是评估电解质溶液电学状态最便捷的手段。

## [69]
EN: ## 3.5 THE ELECTRIC POTENTIAL IN THERMODYNAMICS
ZH: ## 3.5 热力学中的电位

## [70]
EN: The potential sought in thermodynamics is one related to the energy required for the reversible transfer of ions from one phase to another. This, of course, is the electrochemical potential of an ionic species. The electrostatic potential, aside from the problems involved in its definition in condensed phases, is not directly related to reversible work. Although the electrostatic potential can be avoided in thermodynamics, electrochemical potentials being used in its stead, there does remain a need to characterize the electrical state of a phase.
ZH: 热力学中所寻求的势与离子从一个相到另一个相的可逆转移所需的能量有关。当然，这是一种离子物种的电化学势。静电位除了在凝聚相中定义时涉及的问题外，与可逆功没有直接关系。虽然在热力学中可以避免静电位，取而代之的是电化学势，但仍然需要表征相的电气状态。

## [71]
EN: Frequently, the electrochemical potential of an ionic species is split into an electrical term and a
ZH: 通常，一个离子物种的电化学势被分解为一个电项和一个

## [73]
EN: where $\Phi$ is the “electrostatic” potential and $\Gamma_{i}$, is an activity coefficient that now is supposed to be independent of the electrical state of the phase. We should first note that this decomposition is not necessary, since the relevant formulas of thermodynamic significance have already been derived in Chapter 2.
ZH: 其中 $\Phi$ 是“静电”电位，$\Gamma_{i}$ 是一个活度系数，现假定它与相的电学状态无关。首先应当指出，这种分解并非必要，因为第 2 章已经推导出具有热力学意义的有关公式。

## [74]
EN: The electrostatic potential $\Phi$ could be defined so that it is measurable or unmeasurable. Depending upon how well defined $\Phi$ is, so $\Gamma_{i}$ is just as well or poorly defined. It is possible to proceed with only a vague concept of the electrostatic potential, as supplied by electrostatic theory, and never bother to define carefully just what is meant. If the analysis is consistent, physically meaningful results can be obtained by recombining poorly defined terms at the end of the analysis.
ZH: 静电位 $\Phi$ 可以定义为可测量的，也可以定义为不可测量的。$\Phi$ 的定义有多明确，$\Gamma_{i}$ 的定义也就同样明确或同样不明确。可以只凭静电理论所提供的模糊的静电位概念进行分析，而不必费力去仔细界定其确切含义。只要分析本身是前后一致的，在分析末尾把定义不明确的项重新组合，就能得到具有物理意义的结果。

## [75]
EN: Any definition of $\Phi$ that is chosen should satisfy one condition. It should reduce to the definition 2.9 used for the difference in electric potential between phases of identical composition. Thus, if $\alpha$ and $\beta$ are phases of identical composition, then
ZH: 所选定的 $\Phi$ 的任何定义都应满足一个条件：它应能归结为定义 2.9，即用于表示组成相同的两相之间电位差的定义。因此，若 $\alpha$ 和 $\beta$ 是组成相同的两相，则

## [77]
EN: The potential $\Phi$, thus, provides a quantitative measure of the electrical state of one phase relative to a second phase of identical composition. Several possible definitions of $\Phi$ satisfy this condition.
ZH: 因此，电位 $\Phi$ 为某一相相对于另一组成相同的相的电学状态提供了定量的量度。$\Phi$ 的几种可能定义都满足这一条件。

## [78]
EN: The outer potential, which is measurable in principle, can be used for $\Phi$. It has the disadvantages of difficulty of measurement and lack of relevance in thermodynamic calculations. It has the advantage of giving a definite meaning to $\Phi$, and, at the end of the analysis, its definition cancels out so that its value need never be actually measured.
ZH: 原则上可测量的外电位可以用作 $\Phi$。其缺点是测量困难，且在热力学计算中并无用处；其优点是赋予了 $\Phi$ 确定的意义，并且在分析结束时其定义会相互抵消，因此永远不必实际测量其数值。

## [79]
EN: A second possibility is to use the potential of a suitable reference electrode. Since the reference electrode is reversible to an ion in the solution, this is equivalent to using the electrochemical potential of an ion, or $\mu_{i}/z_{i}F$. The arbitrariness of this definition is apparent from the need to select a particular reference electrode or ionic species for the definition. This choice has the added disadvantage that $\mu_{i}$ is equal to minus infinity for a solution in which this ionic species is absent. Thus, it does not conform to our usual concept of an electrostatic potential; this is because $\mu_{i}$ relates to reversible work. This choice of the potential does have the advantage of being related to a measurement, with reference electrodes, commonly made in electrochemistry.
ZH: 第二种可能是采用适当参比电极的电位。由于参比电极对溶液中的某一离子可逆，这等价于采用该离子的电化学势，即 $\mu_{i}/z_{i}F$。这种定义的任意性从必须为定义选定某个特定的参比电极或离子物种这一点上就显而易见。这种选择还有一个缺点：对于不含该离子物种的溶液，$\mu_{i}$ 等于负无穷大。因此，它不符合我们通常的静电位概念；这是因为 $\mu_{i}$ 与可逆功有关。这一电位选择确实有一个优点：它与电化学中常用参比电极进行的测量相联系。

## [80]
EN: A third possibility should occupy our attention here. Select an ionic species $n$ and define the quasi-electrostatic potential $\Phi$ as follows:
ZH: 第三种可能值得在此关注：选定某一离子物种 $n$，并如下定义准静电电位 $\Phi$：

## [82]
EN: Then, the electrochemical potential of any other species can be expressed as
ZH: 那么，任何其他物种的电化学势可以表示为

## [84]
EN: One should recognize that the combinations of $f_{i}’s$ and $a_{i}^{\theta}$ ’s in parentheses are well defined and independent of the electrical state, according to the rules laid down in Section 2.3. At constant temperature, the gradient of the electrochemical potential is then
ZH: 应当认识到，括号中 $f_{i}’s$ 与 $a_{i}^{\theta}$ 的组合是明确定义的，并按第 2.3 节所规定的规则与电学状态无关。在恒定温度下，电化学势的梯度为

## [86]
EN: (In certain applications it will be more natural to use molalities or mole fractions ($c_{i}/c_{T}$; see Section 12.3) in the definition of the quasi-electrostatic potential.)
ZH: （在某些应用中，用质量摩尔浓度或摩尔分数（$c_{i}/c_{T}$；见第 12.3 节）来定义准静电电位更为自然。）

## [87]
EN: The arbitrariness of this definition of $\Phi$ is again apparent from the need to select a particular ionic species $n$. This definition of $\Phi$ has the advantage of being related unambiguously to the electrochemical potentials and it conforms to our usual concept of an electrostatic potential. It can be used in a solution of vanishing concentration of species $n$ because of the presence of the term RT ln $c_{n}$ in equation 3.18.
ZH: $\Phi$ 的这一定义的任意性再次显而易见，因为必须选定某一特定的离子物种 $n$。这一 $\Phi$ 定义的优点在于它与电化学势明确相关，并且符合我们通常的静电位概念。由于方程 3.18 中含有 RT ln $c_{n}$ 项，即使离子物种 $n$ 的浓度趋近于零，仍可在这样的溶液中使用该定义。

## [88]
EN: In the limit of infinitely dilute solutions, the activity-coefficient terms in equations 3.19 and 3.20 disappear due to the choice of the secondary reference state 2.19. In this limit, the definition of $\Phi$ becomes independent of the choice of the reference ion $n$. This forms the basis of what should be termed the dilute-solution theory of electrolytic solutions. At the same time, equations 3.19 and 3.20 show how to apply activity-coefficient corrections to dilute-solution theory without the utilization of the activity coefficients of individual ions. In infinitely dilute solutions, the lack of dependence on the ion type $n$ is related to the ability to measure differences in electric potential between phases of identical composition. Such solutions are of essentially the same composition in the sense that an ion in solution is subject only to interactions with the solvent, and even the long-range electrical interactions with other ions are not felt. This concept becomes practically useful in semiconductor electrodes (see Chapter 23).
ZH: 在无限稀释溶液的极限下，由于选取了二级参考态（方程 2.19），方程 3.19 和 3.20 中的活度系数项消失。在此极限下，$\Phi$ 的定义与参考离子 $n$ 的选择无关。这构成了通常所说的电解质溶液稀溶液理论的基础。同时，方程 3.19 和 3.20 还表明如何在不使用单个离子活度系数的情况下，把活度系数修正引入稀溶液理论。在无限稀释溶液中，与离子类型 $n$ 无关这一点，与能否测量组成相同的两相之间的电位差有关。就溶液中的离子仅与溶剂发生相互作用、甚至感受不到与其他离子的长程电相互作用而言，这类溶液本质上具有相同的组成。这一概念在半导体电极中具有实际用途（见第 23 章）。

## [89]
EN: The introduction of such an electric potential is useful in the calculation of transport processes in electrolytic solutions.[5] Smyrl and Newman use the term quasi-electrostatic potential for the potential so defined.
ZH: 引入这种电位有助于计算电解质溶液中的输运过程。[5] Smyrl 和 Newman 将如此定义的电位称为“准静电位”。

## [90]
EN: We have discussed here possible ways of using the electric potential in electrochemical thermodynamics. The use of the potential in transport theory is basically the same as its use in thermodynamics. By using electrochemical potentials, it is possible to avoid the electric potential, although its introduction may be useful or convenient. In the kinetics of electrode processes, it is possible to use a Gibbs energy change as a driving force for the reaction. This is equivalent to the use of the surface overpotential defined in Section 1.3.
ZH: 以上我们讨论了在电化学热力学中使用电位的几种可能方式。电位在输运理论中的用法与在热力学中基本相同。借助电化学势可以避开电位，尽管引入电位或许有用或方便。在电极过程动力学中，可以用吉布斯能的变化作为反应的驱动力，这相当于使用第 1.3 节所定义的表面过电位。

## [91]
EN: An electric potential also finds use in microscopic models, such as the Debye-Hückel theory alluded to earlier and developed in the next chapter. Such a potential cannot always be defined with rigor. A clear distinction should always be made between macroscopic theories—such as thermodynamics, transport phenomena, and fluid mechanics—and microscopic theories—such as statistical mechanics and the kinetic theory of gases and liquids. Microscopic theories explain the behavior of, predict the values of, and provide means to correlate macroscopic properties, such as activity coefficients and diffusion coefficients, on the basis of molecular or ionic properties. Quantitative success is seldom achieved without some additional empiricism. The macroscopic theories, on the other hand, provide both the framework for the economical measurement and tabulation of macroscopic properties and the means for using these results to predict the behavior of macroscopic systems.
ZH: 电位在微观模型中也有用处，例如前文提及、并将在下一章中展开的 Debye–Hückel 理论。这种电位并非总能严格地加以定义。应始终明确区分宏观理论（如热力学、输运现象和流体力学）与微观理论（如统计力学以及气体和液体的动理论）。微观理论以分子或离子的性质为基础，解释宏观性质（如活度系数和扩散系数）的行为、预测其数值，并提供关联这些性质的手段。若不辅以某些额外的经验性内容，很少能在定量上取得成功。另一方面，宏观理论既为宏观性质的简便测量与制表提供了框架，也为利用这些结果预测宏观系统的行为提供了手段。

## [92]
EN: NOTATION $\alpha_{i}^{\theta}$ property expressing secondary reference state, liter/mol B magnetic induction, $V\cdot s/cm^{2}$ $c_{i}$ concentration of species $i$, mol/liter $D$ electric displacement, $\text{C/cm}^{2}$ E electric field, V/cm f force, J/cm $f_{i}$ molar activity coefficient of species $i$ $F$ Faraday’s constant, 96,487 C/mol $H$ magnetic field strength, A/cm $m_{i}$ molality of species $i$, mol/kg $q$ electric charge, C $r$ distance or position, cm $R$ universal gas constant, 8.3143 $J/mol\cdot K$ $S$ surface area, $cm^{2}$ $T$ absolute temperature, $K$ $V$ volume, $cm^{3}$ $w$ work or interaction energy $z_{i}$ charge number of species $i$ $\Gamma_{i}$ activity coefficient $\epsilon$ permittivity, F/cm $\epsilon_{0}$ permittivity of free space, 8.8542 $\times 10^{-14}$ F/cm $\lambda_{i}^{\theta}$ property expressing secondary reference state, kg/mol $\mu$ magnetic permeability, $\Omega \cdot$ s/cm $\mu_{i}$ electrochemical potential of species $i$, J/mol $\rho_{e}$ electric charge density, $\text{C/cm}^{3}$ $\sigma$ surface charge density, $\text{C/cm}^{2}$ $\Phi$ electric potential, $V$
ZH: 符号说明：$\alpha_{i}^{\theta}$ 表示二级参考态的性质，单位 L/mol；B 为磁感应强度，单位 $V\cdot s/cm^{2}$；$c_{i}$ 为组分 $i$ 的浓度，单位 mol/L；$D$ 为电位移，单位 $\text{C/cm}^{2}$；E 为电场，单位 V/cm；f 为力，单位 J/cm；$f_{i}$ 为组分 $i$ 的摩尔活度系数；$F$ 为法拉第常数，96,487 C/mol；$H$ 为磁场强度，单位 A/cm；$m_{i}$ 为组分 $i$ 的质量摩尔浓度，单位 mol/kg；$q$ 为电荷，单位 C；$r$ 为距离或位置，单位 cm；$R$ 为通用气体常数，8.3143 $J/mol\cdot K$；$S$ 为表面积，单位 $cm^{2}$；$T$ 为绝对温度，单位 $K$；$V$ 为体积，单位 $cm^{3}$；$w$ 为功或相互作用能；$z_{i}$ 为组分 $i$ 的电荷数；$\Gamma_{i}$ 为活度系数；$\epsilon$ 为介电常数，单位 F/cm；$\epsilon_{0}$ 为真空介电常数，8.8542 $\times 10^{-14}$ F/cm；$\lambda_{i}^{\theta}$ 表示二级参考态的性质，单位 kg/mol；$\mu$ 为磁导率，单位 $\Omega \cdot$s/cm；$\mu_{i}$ 为组分 $i$ 的电化学势，单位 J/mol；$\rho_{e}$ 为电荷密度，单位 $\text{C/cm}^{3}$；$\sigma$ 为表面电荷密度，单位 $\text{C/cm}^{2}$；$\Phi$ 为电位，单位 $V$。

## [93]
EN: ## REFERENCES
ZH: ## 参考文献
