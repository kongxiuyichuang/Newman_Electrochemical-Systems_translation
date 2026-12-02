# ch1: EN/ZH aligned prose blocks. Key = ZH block index. "EN: (unaligned)" means no reliable EN match; review against the English chapter file.

## [0]
EN: # Chapter 1: Introduction
ZH: # 第 1 章：绪论

## [1]
EN: INTRODUCTION Electrochemical techniques are used for the production of aluminum and chlorine, the conversion of energy in batteries and fuel cells, sensors, electroplating, and the protection of metal structures against corrosion, to name just a few prominent applications. While applications such as fuel cells and electroplating may seem quite disparate, in this book we show that a few basic principles form the foundation for the design of all electrochemical processes.
ZH: 引言：电化学技术用于制取铝和氯，用于电池和燃料电池中的能量转换，还用于传感器、电镀以及保护金属结构免受腐蚀，这里只举出几个突出的应用。尽管燃料电池和电镀这类应用看似相差甚远，但本书将说明，少数几条基本原理构成了所有电化学过程设计的基础。

## [2]
EN: The first practical electrochemical system was the Volta pile, invented by Alexander Volta in 1800. Volta’s pile is still used today in batteries for a variety of industrial, medical, and military applications. Volta found that when he made a sandwich of a layer of zinc metal, paper soaked in salt water, and tarnished silver and then connected a wire from the zinc to the silver, he could obtain electricity (see Figure 1.1). What is happening when the wire is connected? Electrons have a chemical preference to be in the silver rather than the zinc, and this chemical preference is manifest as a voltage difference that drives the current. At each electrode, an electrochemical reaction is occurring: zinc reacts with hydroxide ions in solution to form free electrons, zinc oxide, and water, while silver oxide (tarnished silver) reacts with water and electrons to form silver and hydroxide ions. Hydroxide ions travel through the salt solution (the electrolyte) from the silver to the zinc, while electrons travel through the external wire from the zinc to the silver.
ZH: 第一个实用的电化学系统是伏打电堆，由亚历山大·伏打于 1800 年发明。伏打电堆至今仍用于各种工业、医疗和军事用途的电池中。伏打发现，当他用一层锌、一张浸过盐水的纸和一片失去光泽的银叠成夹层，再用一根导线把锌与银连接起来时，就能产生电流（见图 1.1）。导线接通后究竟发生了什么？电子在化学上更倾向于处在银中而非锌中，这种化学偏好表现为驱动电流的电压差。每个电极上都发生着电化学反应：锌与溶液中的氢氧根离子反应，生成自由电子、氧化锌和水；氧化银（失去光泽的银）则与水和电子反应，生成银和氢氧根离子。氢氧根离子经盐溶液（电解质）由银侧迁移到锌侧，而电子则经外部导线由锌流向银。

## [3]
EN: We see from this example that many phenomena interact in electrochemical systems. Driving forces for reaction are determined by the thermodynamic properties of the electrodes and electrolyte. The rate of the reaction at the interface in response to this driving force depends on kinetic rate parameters. Finally, mass must be transported through the electrolyte to bring reactants to the interface, and electrons must travel through the electrodes. The total resistance is therefore a combination of the effects of reaction kinetics and mass and electron transfer. Each of these phenomena—thermodynamics, kinetics, and transport—is addressed separately in subsequent chapters. This chapter defines basic terminology and gives an overview of the principal concepts that are derived in subsequent chapters.
ZH: 从这个例子可以看出，电化学系统中有许多现象相互耦合。反应的驱动力由电极和电解质的热力学性质决定。界面上响应这一驱动力的反应速率取决于动力学速率参数。最后，必须通过电解质输运物质才能把反应物带到界面，电子也必须在电极中传输。因此，总电阻是反应动力学、传质与电子转移三方面效应的综合。这些现象——热力学、动力学和输运——将在后续各章中分别讨论。本章界定基本术语，并概述后续各章将要推导的主要概念。

## [5]
EN: ## 1.1 DEFINITIONS
ZH: ## 1.1 定义

## [6]
EN: Every electrochemical system must contain two electrodes separated by an electrolyte and connected via an external electronic conductor. Ions flow through the electrolyte from one electrode to the other, and the circuit is completed by electrons flowing through the external conductor.
ZH: 每个电化学系统都必须包含两个电极，这两个电极由电解质分开，并通过外部电导体连接。离子通过电解质从一个电极流向另一个电极，而电子则通过外部导体流动，完成整个电路。

## [7]
EN: An electrode is a material in which electrons are the mobile species and therefore can be used to sense (or control) the potential of electrons. It may be a metal or other electronic conductor such as carbon, an alloy or intermetallic compound, one of many transition-metal chalcogenides, or a semiconductor. In particular, in electrochemistry an electrode is considered to be an electronic conductor that carries out an electrochemical reaction or some similar interaction with an adjacent phase. Electronic conductivity generally decreases slightly with increasing temperature and is of the order $10^{2}$ to $10^{4}$ S/cm, where a siemens $(S)$ is an inverse ohm.
ZH: 电极是一种材料，其中电子是可移动的物种，因此可用它来感知（或控制）电子的电位。电极可以是金属，也可以是其他电子导体，如碳、合金或金属间化合物、众多过渡金属硫属化合物之一，或半导体。特别地，在电化学中，电极被视为一种电子导体，它进行电化学反应或与相邻相发生某种类似的相互作用。电子电导率一般随温度升高而略有下降，其数量级为 $10^{2}$ 至 $10^{4}$ S/cm，其中西门子 $(S)$ 是欧姆的倒数。

## [8]
EN: An electrolyte is a material in which the mobile species are ions and free movement of electrons is blocked. Ionic conductors include molten salts, dissociated salts in solution, and some ionic solids. In an ionic conductor, neutral salts are found to be dissociated into their component ions. The term species refers to ions as well as neutral molecular components that do not dissociate. Ionic conductivity generally increases with increasing temperature and is of the order $10^{-4}$ to $10^{-1}$ S/cm, although it can be substantially lower.
ZH: 电解质是一种材料，其中可移动的物种是离子，电子的自由运动被阻断。离子导体包括熔盐、溶液中的解离盐以及某些离子固体。在离子导体中，中性盐会解离成其组分离子。术语“物种”既指离子，也指不解离的中性分子组分。离子电导率一般随温度升高而增大，其数量级为 $10^{-4}$ 至 $10^{-1}$ S/cm，尽管它也可能低得多。

## [9]
EN: In addition to these two classes of materials, some materials are mixed conductors, in which charge can be transported by both electrons and ions. Mixed conductors are occasionally used in electrodes, for example, in solid-oxide fuel cells.
ZH: 除了这两类材料外，还有一些材料是混合导体，其中电荷可以通过电子和离子传输。混合导体有时用于电极，例如固体氧化物燃料电池。

## [10]
EN: Thus the key feature of an electrochemical cell is that it contains two electrodes that allow transport of electrons, separated by an electrolyte that allows movement of ions but blocks movement of electrons. To get from one electrode to the other, electrons must travel through an external conducting circuit, doing work or requiring work in the process.
ZH: 因此，电化学电池的关键特征在于：它含有两个允许电子输运的电极，两电极之间由一种电解质隔开，该电解质允许离子移动而阻碍电子移动。电子要从一个电极到达另一个电极，必须经过外部导电回路，并在此过程中对外做功或需要外界做功。

## [11]
EN: The primary distinction between an electrochemical reaction and a chemical redox reaction is that, in an electrochemical reaction, reduction occurs at one electrode and oxidation occurs at the other, while in a chemical reaction, both reduction and oxidation occur in the same place. This distinction has several implications. In an electrochemical reaction, oxidation is spatially separated from reduction. Thus, the complete redox reaction is broken into two half-cells. The rate of these reactions can be controlled by externally applying a potential difference between the electrodes, for example, with an external power supply, a feature absent from the design of chemical reactors. Finally, electrochemical reactions are always heterogeneous; that is, they always occur at the interface between the electrolyte and an electrode (and possibly a third phase such as a gaseous or insulating reactant).
ZH: 电化学反应与化学氧化还原反应的主要区别在于：在电化学反应中，还原发生在一个电极上，氧化发生在另一个电极上；而在化学反应中，还原与氧化在同一位置发生。这一区别有几点含义。在电化学反应中，氧化与还原在空间上是分离的，因此完整的氧化还原反应被分成两个半电池。这类反应的速率可通过在电极之间外施电位差来控制，例如使用外部电源，而化学反应器的设计中并不具备这一特征。最后，电化学反应总是非均相的；也就是说，它们总是发生在电解质与电极的界面处（可能还存在第三相，如气态或绝缘的反应物）。

## [12]
EN: Even though the half-cell reactions occur at different electrodes, the rates of reaction are coupled by the principles of conservation of charge and electroneutrality. As we demonstrate in Section 3.1, a very large force is required to bring about a spatial separation of charge. Therefore, the flow of current is continuous: all of the current that leaves one electrode must enter the other. At the interface between the electrode and the electrolyte, the flow of current is still continuous, but the identity of the charge-carrying species changes from being an electron to being an ion. This change is brought about by a charge-transfer (i.e., electrochemical) reaction. In the electrolyte, electroneutrality requires that there be the same number of equivalents of cations as anions:
ZH: 尽管半电池反应发生在不同的电极上，但电荷守恒与电中性原理使两个反应的速率相互耦合。正如第 3.1 节将要说明的，要实现电荷的空间分离需要极大的力。因此，电流是连续流动的：离开一个电极的全部电流必须进入另一个电极。在电极与电解质的界面上，电流仍然连续流动，但载流物种由电子变成了离子。这一变化由电荷转移（即电化学）反应实现。在电解质中，电中性要求阳离子的当量数与阴离子相等：

## [14]
EN: where the sum is over all species $i$ in solution, and $c_{i}$ and $z_{i}$ are the concentration and the charge number of species $i$, respectively. For example, $z_{Zn2+}$ is +2, $z_{OH-}$ is -1, and $z_{H2O}$ is 0.
ZH: 其中求和遍及溶液中的所有物种 $i$，$c_{i}$ 和 $z_{i}$ 分别是物种 $i$ 的浓度和电荷数。例如，$z_{Zn2+}$ 为 +2，$z_{OH-}$ 为 -1，$z_{H2O}$ 为 0。

## [15]
EN: Faraday’s law relates the rate of reaction to the current. It states that the rate of production of a species is proportional to the current, and the total mass produced is proportional to the amount of charge passed multiplied by the equivalent weight of the species:
ZH: 法拉第定律涉及反应速率与电流的关系。它指出，一个物种的产生速率与电流成正比，产生的总质量与通过的电荷量乘以该物种的等效重量成正比：

## [17]
EN: where $m_{i}$ is the mass of species $i$ produced by a reaction in which its stoichiometric coefficient is $s_{i}$ and $n$ electrons are transferred, $M_{i}$ is the molar mass, $F$ is Faraday’s constant, equal to 96,487 C/mol, and the total amount of charge passed is equal to the current $I$ multiplied by time $t$. The sign of the stoichiometric coefficient is determined by the convention of writing an electrochemical reaction in
ZH: 其中 $m_{i}$ 是反应生成的物种 $i$ 的质量，该反应的化学计量系数为 $s_{i}$，并有 $n$ 个电子转移；$M_{i}$ 是摩尔质量，$F$ 是法拉第常数，等于 96,487 C/mol，通过的总电荷量等于电流 $I$ 乘以时间 $t$。化学计量系数的符号由书写电化学反应式的惯例决定：

## [19]
EN: where $M$ is the symbol for the chemical formula of species $i$. For example, for the reaction
ZH: 其中 $M$ 是物种 $i$ 的化学式的符号。例如，对于反应

## [21]
EN: $s_{ZnO}$ is -1, $s_{OH-}$ is 2, and $n$ is 2.
ZH: $s_{ZnO}$ 为-1,$s_{OH-}$ 为 2,$n$ 为 2。

## [22]
EN: Following historical convention, current is defined as the flow of positive charge. Thus, electrons move in the direction opposite to that of the convention for current flow. Current density is the flux of charge, that is, the rate of flow of positive charge per unit area perpendicular to the direction of flow. The behavior of electrochemical systems is determined more by the current density than by the total current, which is the product of the current density and the cross-sectional area. In this text, the symbol $i$ refers to current density unless otherwise specified.
ZH: 按照历史惯例，电流被定义为正电荷的流动。因此，电子的运动方向与电流流动的惯例方向相反。电流密度是电荷的通量，即垂直于流动方向的单位面积上正电荷的流动速率。电化学系统的行为更多地取决于电流密度而非总电流，后者是电流密度与截面积的乘积。本书中，除非另有说明，符号 $i$ 均指电流密度。

## [23]
EN: Owing to the historical development of the field of electrochemistry, several terms are in common use. Polarization refers to the departure of the potential from equilibrium conditions caused by the passage of current. Overpotential refers to the magnitude of this potential drop caused by resistance to the passage of current. Later, we discuss different types of resistances that cause overpotential.
ZH: 由于电化学领域的历史发展，几个术语被广泛使用。极化是指由于电流通过而导致的电位偏离平衡条件。过电位是指由于电流通过而产生的电位下降的幅度。稍后，我们将讨论导致过电位的不同类型的电阻。

## [24]
EN: ## 1.2 THERMODYNAMICS AND POTENTIAL
ZH: ## 1.2 热力学与电位

## [25]
EN: If one places a piece of tarnished silver in a basin of salt water and connects the silver to a piece of zinc, the silver spontaneously will become shiny, and the zinc will dissolve. Why? An electrochemical reaction is occurring in which silver oxide is reduced to silver metal while zinc metal is oxidized. It is the thermodynamic properties of silver, silver oxide, zinc, and zinc oxide that determine that silver oxide is reduced spontaneously at the expense of zinc (as opposed to reducing zinc oxide at the expense of the silver). These thermodynamic properties are the electrochemical potentials. Let us arbitrarily call one half-cell the right electrode and the other the left electrode. The energy change for the reaction is given by the change in Gibbs free energy for each half-cell reaction:
ZH: 如果将一块失去光泽的银放入一盆盐水中，再把银与一块锌连接起来，银会自发地恢复光亮，而锌会溶解。为什么呢？此时发生的是一个电化学反应：氧化银被还原为银，锌被氧化。正是银、氧化银、锌和氧化锌的热力学性质决定了氧化银会自发还原而消耗锌（而不是消耗银来还原氧化锌）。这些热力学性质就是电化学势。我们不妨任意地把其中一个半电池称为右电极，另一个称为左电极。反应的能量变化由各半电池反应的吉布斯自由能变化给出：

## [27]
EN: where $G$ is the Gibbs free energy, $\mu_{i}$ is the electrochemical potential of species $i$, and $s_{i}$ is the stoichiometric coefficient of species $i$, as defined by equation 1.3. If $\Delta G$ for the reaction with our arbitrary choice of right and left electrodes is negative, then the electrons will want to flow spontaneously from the left electrode to the right electrode. The right electrode is then the more positive electrode, which is the electrode in which the electrons have a lower electrochemical potential. This is equivalent to saying that $\Delta G$ is equal to the free energy of the products minus the free energy of the reactants.
ZH: 其中 $G$ 是吉布斯自由能，$\mu_{i}$ 是物种 $i$ 的电化学势，$s_{i}$ 是物种 $i$ 的化学计量系数，如方程 1.3 所定义。若按我们任意选定的左、右电极，反应的 $\Delta G$ 为负，则电子将自发地从左电极流向右电极。于是右电极是电位较正的电极，也就是电子在其中电化学势较低的电极。这相当于说，$\Delta G$ 等于产物的自由能减去反应物的自由能。

## [28]
EN: Now imagine that instead of connecting the silver directly to the zinc, we connect them via a high-impedance potentiostat, and we adjust the potential across the potentiostat until no current is flowing between the silver and the zinc. (A potentiostat is a device that can apply a potential, while a galvanostat is a device that can control the applied current. If the potentiostat has a high internal impedance (resistance), then it draws little current in measuring the potential.) The potential at which no current flows is called the equilibrium or open-circuit potential, denoted by the symbol $U$. This equilibrium potential is related to the Gibbs free energy by
ZH: 现在设想，我们不是把银直接与锌相连，而是通过一台高阻抗恒电位仪把它们连接起来，并调节恒电位仪上的电位，直到银与锌之间没有电流流过。（恒电位仪是一种可以施加电位的装置，恒电流仪则是一种可以控制所施加电流的装置。如果恒电位仪的内部阻抗（电阻）很高，那么它在测量电位时取用的电流很小。）没有电流流过时的电位称为平衡电位或开路电位，用符号 $U$ 表示。该平衡电位与吉布斯自由能的关系为

## [30]
EN: The equilibrium potential is thus a function of the intrinsic nature of the species present, as well as their concentrations and, to a lesser extent, temperature.
ZH: 因此，平衡电位是所存在物种的本征性质及其浓度的函数，并在较小程度上与温度有关。

## [31]
EN: While no net current is flowing at equilibrium, random thermal collisions among reactant and product species still cause reaction to occur, sometimes in the forward direction and sometimes in the backward direction. At equilibrium, the rate of the forward reaction is equal to the rate of the backward reaction. The potential of the electrode at equilibrium is a measure of the electrochemical potential (i.e., energy) of electrons in equilibrium with the reactant and product species. Electrochemical potential is defined in more detail in Chapter 2. In brief, the electrochemical potential can be related to the molality
ZH: 在平衡状态下虽然没有净电流流过，但反应物与产物物种之间的无规热碰撞仍会引起反应，时而正向进行，时而反向进行。平衡时，正向反应的速率等于反向反应的速率。平衡时电极的电位，是与反应物和产物物种处于平衡的电子其电化学势（即能量）的一个量度。第 2 章将对电化学势作更详细的定义。简而言之，电化学势可与质量摩尔浓度相关联：

## [33]
EN: where $\mu^{\theta}$ is independent of concentration, $R$ is the universal gas constant (8.3143 $J/mol\cdot K$), and $T$ is temperature in kelvin. If one assumes that all activity coefficients are equal to 1, then equation 1.5 reduces to the Nernst equation
ZH: 其中 $\mu^{\theta}$ 与浓度无关， $R$ 是通用气体常数 (8.3143 $J/mol\cdot K$ ), $T$ 是热力学温度 (K)。如果假设所有活度系数都等于 1，那么方程 1.5 可简化为 Nernst 方程。

## [35]
EN: which relates the equilibrium potential to the concentrations of reactants and products. In many texts, one sees equation 1.8 without the “left” term. It is then implied that one is measuring the potential of the right electrode with respect to some unspecified left electrode.
ZH: 该式将平衡电位与反应物和产物的浓度联系起来。在许多教材中，方程 1.8 写作不含“左”项的形式，这实际上意味着所测量的是右电极相对于某个未指定的左电极的电位。

## [36]
EN: By connecting an electrode to an external power supply, one can electrically control the electrochemical potential of electrons in the electrode, thereby perturbing the equilibrium and driving a reaction. Applying a negative potential to an electrode increases the energy of electrons. Increasing the electrons’ energy above the lowest unoccupied molecular orbital of a species in the adjacent electrolyte will cause reduction of that species (see Figure 1.2). This reduction current (flow of electrons into the electrode and from there into the reactant) is also called a cathodic current, and the electrode at which it occurs is called the cathode. Conversely, applying a positive potential to an electrode decreases the energy of electrons, causing electrons to be transferred from the reactants to the electrode. The electrode where such an oxidation reaction is occurring is called the anode. Thus, applying a positive potential relative to the equilibrium potential of the electrode will drive the reaction in the anodic direction; that is, electrons will be removed from the reactants. Applying a negative potential relative to the equilibrium potential will drive the reaction in the cathodic direction. Anodic currents are defined as positive (flow of positive charges into the solution from the electrode) while cathodic currents are negative. Common examples of cathodic reactions include deposition of a metal from its salt and evolution of $H_{2}$ gas, whereas common anodic reactions include corrosion of a metal and evolution of $O_{2}$ or $Cl_{2}$.
ZH: 通过把电极连接到外部电源，可以用电学方法控制电极中电子的电化学势，从而扰动平衡并驱动反应。对电极施加负电位会提高电子的能量。当电子的能量升高到相邻电解质中某物种的最低未占分子轨道之上时，该物种就会被还原（见图 1.2）。这种还原电流（电子流入电极，再由电极进入反应物）也称为阴极电流，发生该电流的电极称为阴极。相反，对电极施加正电位会降低电子的能量，使电子由反应物转移到电极。发生这种氧化反应的电极称为阳极。因此，相对于电极的平衡电位施加正电位，将驱动反应向阳极方向进行；也就是说，电子将从反应物中被夺走。相对于平衡电位施加负电位，则驱动反应向阴极方向进行。阳极电流规定为正（正电荷由电极流入溶液），阴极电流为负。阴极反应的常见例子包括金属从其盐中沉积以及 $H_{2}$ 气体的析出，而常见的阳极反应包括金属的腐蚀以及 $O_{2}$ 或 $Cl_{2}$ 的析出。

## [37]
EN: Note that one cannot control the potential of an electrode by itself. Potential must always be controlled relative to another electrode. Similarly, potentials can be measured only relative to some reference state. While it is common in the physics literature to use the potential of an electron in a vacuum as the reference state (see Chapter 3), electrochemists generally use a reference electrode, an electrode designed so that its potential is well-defined and reproducible. A potential is well-defined if both reactant and product species are present and the kinetics of the reaction is sufficiently fast that the species are present in their equilibrium concentrations. Since potential is measured with a high-impedance voltmeter, negligible current passes through a reference electrode. Chapter 5 discusses commonly used reference electrodes.
ZH: 注意，单个电极的电位本身是无法控制的，电位总是相对于另一电极来控制。同样，电位也只能相对于某个参考态来测量。物理学文献中常用真空中电子的电位作为参考态（见第 3 章），而电化学家一般使用参比电极，即一种经过设计、使其电位确定且可重现的电极。若反应物和产物物种同时存在，且反应动力学足够快，使这些物种处于其平衡浓度，则该电位是确定的。由于电位是用高阻抗电压表测量的，通过参比电极的电流可忽略不计。第 5 章讨论常用的参比电极。

## [38]
EN: Electrochemical cells can be divided into two categories: galvanic cells, which spontaneously produce work, and electrolytic cells, which require an input of work to drive the reaction. Galvanic applications include discharge of batteries and fuel cells. Electrolytic applications include charging batteries, electroplating, electrowinning, and electrosynthesis. In a galvanic cell, connecting the positive and negative electrodes causes a driving force for charge transfer that decreases the potential of the positive electrode, driving its reaction in the cathodic direction, and increases the potential of the negative electrode, driving its reaction in the anodic direction. Conversely, in an electrolytic cell, a positive potential (positive with respect to the equilibrium potential of the positive electrode) is applied to the positive electrode to force the reaction in the anodic direction, whereas a negative potential is applied to the negative electrode to drive its reaction in the cathodic direction. Thus, the positive electrode is the anode in an electrolytic cell while it is the cathode in a galvanic cell, and the negative electrode is the cathode in an electrolytic cell and the anode in a galvanic cell.
ZH: 电化学电池可分为两类：自发产生功的原电池，以及需要输入功才能驱动反应的电解池。原电池的应用包括电池和燃料电池的放电；电解池的应用包括电池充电、电镀、电解提取和电合成。在原电池中，把正、负电极连接起来会产生驱动电荷转移的推动力，使正电极的电位降低、其反应向阴极方向进行，同时使负电极的电位升高、其反应向阳极方向进行。相反，在电解池中，对正电极施加正电位（相对于该正电极的平衡电位为正），以迫使反应向阳极方向进行；对负电极施加负电位，以驱动其反应向阴极方向进行。因此，正电极在电解池中是阳极，在原电池中则是阴极；负电极在电解池中是阴极，在原电池中则是阳极。

## [40]
EN: ## 1.3 KINETICS AND RATES OF REACTION
ZH: ## 1.3 动力学与反应速率

## [41]
EN: Imagine that we have a system with three electrodes: a zinc negative electrode, a silver positive electrode, and another zinc electrode, all immersed in a beaker of aqueous KOH (see Figure 1.1). We pass current between the negative and positive electrodes. For the moment, let us just focus on one electrode, such as the zinc negative electrode. Since it is our electrode of interest, we call it the working electrode, and the other electrode through which current passes is termed the counterelectrode. The second zinc electrode will be placed in solution and connected to the working electrode through a high-impedance voltmeter. This second zinc electrode is in equilibrium with the electrolyte since no current is passing through it. We can therefore use this electrode as a reference electrode to probe changes in the potential in the electrolyte relative to the potential of the working electrode.
ZH: 设想我们有一个包含三个电极的系统：一个锌负电极、一个银正电极和另一个锌电极，三者都浸在一杯 KOH 水溶液中（见图 1.1）。我们在负电极与正电极之间通以电流。暂且只关注其中一个电极，例如锌负电极。由于它是我们感兴趣的电极，我们称之为工作电极，而另一个通电流的电极称为对电极。第二个锌电极将置于溶液中，并通过高阻抗电压表与工作电极相连。由于没有电流通过，这第二个锌电极与电解质处于平衡。因此，我们可以把它用作参比电极，以探测电解质中电位相对于工作电极电位的变化。

## [42]
EN: As mentioned above, a driving force is required to force an electrochemical reaction to occur. Imagine that we place our reference electrode in the solution adjacent to the working electrode. Recall that our working and reference electrodes are of the same material composition. Since no current is flowing at the reference electrode, and a potential has been applied to the working electrode to force current to flow, the difference in potential between the two electrodes must be the driving force for reaction. This driving force is termed the surface overpotential and is given the symbol $\eta_{s}$. The rate of reaction often can be related to the surface overpotential by the Butler-Volmer equation, which has the
ZH: 如上所述，需要一个驱动力来迫使电化学反应发生。想象我们将参比电极放在工作电极旁边的溶液中。回想一下，我们的工作电极和参比电极的材料成分是相同的。由于参比电极上没有电流流动，而工作电极上已经施加了一个电位来迫使电流流动，因此两个电极之间的电位差必定是反应的驱动力。这个驱动力被称为表面过电位，符号为 $\eta_{s}$ 。反应速率通常可以通过 Butler-Volmer 方程与表面过电位相关联，该方程具有

## [44]
EN: A positive $\eta_{s}$ produces a positive (anodic) current. The derivation and application of the Butler-Volmer equation, and its limitations, are discussed in Chapter 8. As mentioned above, random thermal collisions cause reactions to occur in both the forward and backward directions. The first term in equation 1.9 is the rate of the anodic direction, while the second term is the rate of the cathodic direction. The difference between these rates gives the net rate of reaction. The parameter $i_{0}$ is called the exchange current density and is analogous to the rate constant used in chemical kinetics. In a reaction with a high exchange current density, both the forward and backward reactions occur rapidly. The net direction of reaction depends on the sign of the surface overpotential. The exchange current density depends on the concentrations of reactants and products, temperature, and also the nature of the electrode-electrolyte interface and impurities that may contaminate the surface. Each of these factors can change the value of $i_{0}$ by several orders of magnitude. $i_{0}$ can range from over 1 $\text{mA/cm}^{2}$ to less than $10^{-7}$ $\text{mA/cm}^{2}$. The parameters $\alpha_{a}$ and $\alpha_{c}$, called apparent transfer coefficients, are additional kinetic parameters that relate how an applied potential favors one direction of reaction over the other. They usually have values between 0.2 and 2.
ZH: 正的 $\eta_{s}$ 产生正（阳极）电流。Butler-Volmer 方程的推导、应用及其适用范围将在第 8 章讨论。如上所述，无规热碰撞使反应在正向和反向两个方向上发生。方程 1.9 中的第一项是阳极方向的速率，第二项是阴极方向的速率，两者之差给出反应的净速率。参数 $i_{0}$ 称为交换电流密度，类似于化学动力学中使用的速率常数。在交换电流密度很高的反应中，正向和反向反应都进行得很快。反应的净方向取决于表面过电位的符号。交换电流密度取决于反应物和产物的浓度、温度，以及电极-电解质界面的性质和可能污染表面的杂质。上述每个因素都可能使 $i_{0}$ 的数值改变几个数量级。$i_{0}$ 的数值范围可从大于 1 $\text{mA/cm}^{2}$ 到小于 $10^{-7}$ $\text{mA/cm}^{2}$。被称为表观传递系数的参数 $\alpha_{a}$ 和 $\alpha_{c}$ 是另外的动力学参数，它们描述所施加的电位如何使反应偏向其中一个方向。其数值通常在 0.2 与 2 之间。

## [45]
EN: A reaction with a large value of $i_{0}$ is often called fast or reversible. For a large value of $i_{0}$, a large current density can be obtained with a small surface overpotential.
ZH: $i_{0}$ 值较大的反应通常被称为快速反应或可逆反应。对于较大值的 $i_{0}$，可以通过较小的表面过电位获得较大的电流密度。

## [46]
EN: The relationship between current density and surface overpotential is graphed in Figures 1.3 and 1.4. In Figure 1.3, we see that the current density varies linearly with $\eta_{s}$ for small values of $\eta_{s}$, and from the semilog graph given in Figure 1.4 we see that the current density varies exponentially with $\eta_{s}$ for large values of $\eta_{s}$. The latter observation was made by Tafel in 1905, and Figure 1.4 is termed a Tafel plot. For large values of the surface overpotential, one of the terms in equation 1.9 is negligible, and the overall rate is given by either
ZH: 电流密度与表面过电位的关系如图 1.3 和图 1.4 所示。由图 1.3 可见，当 $\eta_{s}$ 较小时，电流密度与 $\eta_{s}$ 呈线性关系；而由图 1.4 给出的半对数图可见，当 $\eta_{s}$ 较大时，电流密度与 $\eta_{s}$ 呈指数关系。后一规律是 Tafel 于 1905 年发现的，图 1.4 即称为 Tafel 图。当表面过电位较大时，方程 1.9 中的一项可以忽略，总反应速率由以下两式之一给出

## [51]
EN: The Tafel slope, either $2.303RT/\alpha_{a}F$ or $2.303RT/\alpha_{c}F$, thus depends on the apparent transfer coefficient.
ZH: 因此，Tafel 斜率，即 $2.303RT/\alpha_{a}F$ 或 $2.303RT/\alpha_{c}F$，取决于表观传递系数。

## [52]
EN: ## 1.4 TRANSPORT
ZH: ## 1.4 输运

## [53]
EN: The previous section describes how applying a potential to an electrode creates a driving force for reaction. In addition, the imposition of a potential difference across an electronic conductor creates a driving force for the flow of electrons. The driving force is the electric field E, related to the gradient
ZH: 上一节描述了如何将电位施加到电极上，从而产生反应的驱动力。此外，通过电子导体施加电位差会产生电子流动的驱动力。驱动力是电场 E，与梯度有关。

## [55]
EN: Ohm’s law relates the current density to the gradient in potential by
ZH: 欧姆定律将电流密度与电位梯度联系起来：

## [57]
EN: where $\sigma$ is the electronic conductivity, equal to the inverse of the resistivity.
ZH: 其中 $\sigma$ 是电子电导率，等于电阻率的倒数。

## [58]
EN: Similarly, applying an electric field across a solution of ions creates a driving force for ionic current. Current in solution is the net flux of charged species:
ZH: 类似地，在离子溶液中施加电场会产生离子电流的驱动力。溶液中的电流是带电物种的净通量：

## [60]
EN: where $N_{i}$ is the flux density of species $i$.
ZH: 其中 $N_{i}$ 是物种 $i$ 的通量密度。

## [61]
EN: While electrons in a conductor flow only in response to an electric field, ions in an electrolyte move in response to an electric field (a process called migration) and also in response to concentration gradients (diffusion) and bulk fluid motion (convection). The net flux of an ion is therefore the sum of the migration, diffusion, and convection terms. In the following pages we look at each term individually. To simplify our discussion, let us consider a solution that contains a single salt in a single solvent, $CuSO_{4}$ in $H_{2}O$. An electrolyte that contains only one solvent and one salt is called a binary electrolyte.
ZH: 导体中的电子只响应电场而流动，而电解质中的离子则既响应电场（这一过程称为电迁移），也响应浓度梯度（扩散）和本体流体运动（对流）。因此，离子的净通量是电迁移、扩散和对流三项之和。下面我们逐项讨论。为简化讨论，考虑在单一溶剂中含单一盐的溶液，即 $H_{2}O$ 中的 $CuSO_{4}$。只含一种溶剂和一种盐的电解质称为二元电解质。

## [62]
EN: To give the reader a quantitative sense of the effect of different transport processes on the performance of an electrochemical system, we give calculations in the following sections for the specific system shown in Figure 1.5. This example consists of two concentric copper cylinders, of inner radius $r_{i}$, outer radius $r_{o}$, and height $H$, and with the annulus between filled with electrolyte. Since both cylinders are copper, at rest the open-circuit potential is zero. If we apply a potential between the inner and outer cylinders, copper will dissolve at the positive electrode to form $Cu^{2+}$, which will be deposited as Cu metal at the negative electrode. This type of process is widely used in industry for the electroplating and electrorefining of metals. While the annulus between concentric cylinders is not a practical geometry for many industrial applications, it is convenient for illustrating the concepts.
ZH: 为使读者对不同输运过程如何影响电化学系统的性能有定量的认识，以下几节我们针对图 1.5 所示的特定系统给出计算。该例由两个同心铜圆柱构成，内半径 $r_{i}$、外半径 $r_{o}$、高 $H$，两圆柱之间的环隙充满电解质。由于两个圆柱都是铜，静止时开路电位为零。若在内、外圆柱之间施加电位，铜将在正电极溶解生成 $Cu^{2+}$，并在负电极以 Cu 金属的形式沉积。这类工艺在工业上广泛用于金属的电镀与电解精炼。虽然同心圆柱之间的环隙对许多工业应用而言并不是实用的几何构型，但它便于说明相关概念。

## [64]
EN: Migration Imagine that we place electrodes in the solution and apply an electric field between the electrodes. For the moment, let us imagine that the solution remains at a uniform concentration. We discuss the influence of concentration gradients in the next section. The electric field creates a driving force for the motion of charged species. It drives cations toward the cathode and anions toward the anode, that is, cations move in the direction opposite to the gradient in potential. The velocity of the ion in response to an electric field is its migration velocity, given by
ZH: 电迁移：设想我们把电极放入溶液，并在两电极之间施加电场。暂且设想溶液保持均匀浓度，浓度梯度的影响将在下一节讨论。电场为带电物种的运动提供了驱动力，它驱动阳离子向阴极移动、阴离子向阳极移动，也就是说，阳离子沿与电位梯度相反的方向运动。离子响应电场而产生的速度即其迁移速度，由下式给出

## [66]
EN: where $\Phi$ is the potential in the solution (a concept that is discussed in detail in Chapters 2, 3, and 6) and $u_{i}$, called the mobility, is a proportionality factor that relates how fast the ion moves in response to an electric field. It has units of $\text{cm}^{2}\cdot\text{mol/J}\cdot\text{s}$.
ZH: 其中 $\Phi$ 是溶液中的电位（这一概念将在第 2、3 和 6 章中详细讨论），而 $u_{i}$ 称为迁移率，是一个比例因子，描述离子响应电场而运动的快慢。它的单位为 $\text{cm}^{2}\cdot\text{mol/J}\cdot\text{s}$。

## [67]
EN: The flux density of a species is equal to its velocity multiplied by its concentration. Thus, the migrational flux density is given by
ZH: 一个物种的通量密度等于其速度乘以其浓度。因此，迁移通量密度由

## [69]
EN: Summing the migrational fluxes according to equation 1.14 for a binary electrolyte, we see that the current density due to migration is given by
ZH: 按方程 1.14 对二元电解质的迁移通量求和，可知由电迁移产生的电流密度为

## [71]
EN: The ionic conductivity $\kappa$ is defined as
ZH: 离子电导率 $\kappa$ 定义为

## [73]
EN: Thus, the movement of charged species in a uniform solution under the influence of an electric field
ZH: 因此，在电场影响下，带电物种在均匀溶液中的运动

## [75]
EN: We use $\kappa$ instead of $\sigma$ to indicate that the mobile charge carriers in electrolytes are ions, as opposed to electrons as in metals.
ZH: 我们使用 $\kappa$ 而不是 $\sigma$ 来表示电解质中的移动电荷载流子是离子，与金属中的电子相反。

## [76]
EN: One can use this expression to obtain the potential profile and total ionic resistance for a cell of a given geometry, for example, our system of concentric cylinders. If the ends are insulators perpendicular to the cylinders, then the current flows only in the radial direction and is uniform in the angular and axial directions. The gradient in equation 1.19 is then simply given by
ZH: 可以用这个表达式求得给定几何形状的电解池的电位分布和总离子电阻，例如我们的同心圆柱体系。若两端是垂直于圆柱的绝缘体，则电流只沿径向流动，并在角向和轴向上均匀。于是方程 1.19 中的梯度简单地由下式给出

## [78]
EN: If a total current $I$ is applied between the two cylinders, then the current density $i$ in solution will
ZH: 如果在两个圆柱体之间施加总电流 $I$ ，那么溶液中的电流密度 $i$ 将

## [80]
EN: where $H$ is the height of the cylinder. Substitution of equation 1.21 into equation 1.20 followed by integration gives the potential distribution in solution,
ZH: 其中 $H$ 是圆柱的高度。将方程 1.21 代入方程 1.20 后积分，可得溶液中的电位分布，

## [82]
EN: and the total potential drop between the electrodes is
ZH: 两个电极之间的总电位降为

## [84]
EN: The potential profile in solution is sketched in Figure 1.6. The potential changes more steeply closer to the smaller electrode, and the potential in solution at any given point is easily calculated from equation 1.22. As mentioned above, the current distribution on each electrode is uniform (although it is different on the two electrodes, being larger on the smaller electrode). Infinite parallel plates and concentric spheres are two other geometries that have uniform current distributions.
ZH: 溶液中的电位分布如图 1.6 所示。电位在靠近较小电极处变化更为陡峭，根据方程 1.22 可以轻松计算出溶液中任何给定点的电位。如上所述，每个电极上的电流分布都是均匀的 (尽管两个电极上的电流分布不同，较小电极上的电流分布更大)。无限平行板和同心球是另外两种具有均匀电流分布的几何形状。

## [85]
EN: The reader may be familiar with the integrated form of Ohm’s law commonly used in the field of
ZH: 读者可能熟悉欧姆定律的积分形式，它在

## [87]
EN: where $R$ is the total electrical resistance of the system in ohms. For our concentric cylinders we see that
ZH: 其中 $R$ 是系统的总电阻，单位为欧姆。对于我们的同心圆柱体，有

## [89]
EN: For 0.1 $M CuSO_{4}$ in water, $\kappa =$ 0.00872 S/cm. For $H =$ 10 cm, $r_{o} =$ 3 cm, and $r_{i} =$ 2 cm, equation 1.25 gives the ohmic resistance of the system to be 0.74 $\Omega$.
ZH: 对于水中的 0.1 $M CuSO_{4}$，$\kappa =$ 0.00872 S/cm。当 $H =$ 10 cm、$r_{o} =$ 3 cm、$r_{i} =$ 2 cm 时，方程 1.25 给出该系统的欧姆电阻为 0.74 $\Omega$。

## [90]
EN: This analysis of the total resistance of the solution applies only in the absence of concentration gradients.
ZH: 对溶液总电阻的这种分析仅适用于不存在浓度梯度的情况。

## [91]
EN: Diffusion The application of an electric field creates a driving force for the motion of all ions in solution by migration. Thus for our system of aqueous copper sulfate, the current is caused by fluxes of both $Cu^{2+}$ and $SO_{4}^{2-}$ , with the cation migrating in the direction opposite to the anion. The transference number of an ion is defined as the fraction of the current that is carried by that ion in a solution of uniform
ZH: 电场的存在通过电迁移作用为溶液中所有离子的运动提供了驱动力。因此，对于本文的硫酸铜水溶液体系，电流由 $Cu^{2+}$ 和 $SO_{4}^{2-}$ 两者的通量共同引起，其中阳离子的迁移方向与阴离子相反。离子的迁移数定义为浓度均匀的溶液中该离子所携带的电流占电流总量的分数。

## [94]
EN: For example, for 0.1 $M CuSO_{4}$ in water at $25^\circ\text{C}$, $t_{Cu2+} =$ 0.363 and $t_{SO2-} =$ 0.637. However, in our system of copper electrodes, only the $Cu^{2+}$ is reacting at the electrodes. Movement of sulfate ions toward the anode will therefore cause changes in concentration across the solution. In general, if the transference number of the reacting ion is less than unity, then there will be fluxes of the other ions in solution that will cause concentration gradients to form. These concentration gradients drive mass transport by the process of diffusion, which occurs in addition to the process of migration described above. The component of the flux density of a species due to diffusion is
ZH: 例如，对于 $25^\circ\text{C}$ 下 0.1 $M CuSO_{4}$ 的水溶液，$t_{Cu2+} =$ 0.363，$t_{SO2-} =$ 0.637。然而，在本文的铜电极体系中，只有 $Cu^{2+}$ 在电极上发生反应。因此，硫酸根离子向阳极的迁移将导致溶液各处浓度发生变化。一般来说，如果反应离子的迁移数小于 1，则溶液中会出现其他离子的通量，进而形成浓度梯度。这些浓度梯度通过扩散过程驱动传质，而扩散与上述电迁移过程同时发生。物种由扩散引起的通量密度分量为

## [96]
EN: where $D_{i}$ is the diffusion coefficient of species $i$. In aqueous systems at room temperature, diffusion coefficients are generally of order $10^{-5} cm^{2}/s$.
ZH: 其中 $D_{i}$ 是物种 $i$ 的扩散系数。在室温下的水溶液体系中，扩散系数通常为 $10^{-5} cm^{2}/s$ 量级。

## [97]
EN: If the sulfate ion is not reacting electrochemically, how does it carry current? At steady state, of course, it does not. The flux of sulfate in one direction by migration, proportional to its transference number, must be counterbalanced by the flux of sulfate in the opposite direction by diffusion. Thus, concentration gradients will develop until diffusion of sulfate exactly counterbalances migration of sulfate. At steady state,
ZH: 如果硫酸根离子不发生电化学反应，它又是如何携带电流的呢？当然，在稳态下它并不携带电流。硫酸根沿某一方向、与其迁移数成正比的迁移通量，必定被沿相反方向的扩散通量所抵消。因此，浓度梯度将不断发展，直至硫酸根的扩散恰好抵消其电迁移。在稳态下，

## [99]
EN: Before the concentration gradients have reached their steady-state magnitudes, the sulfate ion is effectively carrying current because salt accumulates at the anode side of the cell and decreases at the cathode side of the cell. While migration and diffusion of the sulfate ions oppose each other, migration and diffusion act in the same direction for the cupric ion, which carries all of the current at steady state.
ZH: 在浓度梯度达到稳态大小之前，硫酸盐离子能够有效地携带电流，因为盐在电池的阳极侧积累，而在电池的阴极侧减少。虽然硫酸盐离子的迁移和扩散相互对立，但铜离子的迁移和扩散方向相同，它在稳态下携带所有电流。

## [100]
EN: A low transference number means that little of the current is carried by migration of that ion. If the ion is the reacting species, then more diffusion is needed to transport the ion for a lower $t_{i}$, and therefore a larger concentration gradient forms.
ZH: 迁移数低意味着该离子通过电迁移所携带的电流份额很小。如果该离子正是反应物种，那么 $t_{i}$ 越低，输运该离子所需的扩散就越多，因而形成的浓度梯度也越大。

## [101]
EN: The magnitude of these concentration gradients is given by a combination of both the transference number and the salt diffusion coefficient, as discussed in Chapters 11 and 12. The salt diffusion coefficient $D$ for a binary electrolyte is an average of the individual ionic diffusivities:
ZH: 这些浓度梯度的大小由迁移数与盐扩散系数共同决定，如第 11 章和第 12 章所述。二元电解质的盐扩散系数 $D$ 是各单个离子扩散系数的平均值：

## [103]
EN: For a binary electrolyte, the transference number is related to the mobilities by
ZH: 对于二元电解质，迁移数与迁移率之间的关系为

## [105]
EN: The treatment of transport in electrolytic solutions is thus more complicated than the treatment of solutions of neutral molecules. In a solution with a single neutral solute, the magnitude of the concentration gradient depends on only one transport property, the diffusion coefficient. In contrast, transport in a solution of a dissociated salt is determined by a total of three transport properties. The magnitude of the concentration gradient is determined by $D$ and $t_{+}$, while $\kappa$ determines the ohmic resistance.
ZH: 因此，电解质溶液中输运的处理比中性分子溶液复杂。在只含一种中性溶质的溶液中，浓度梯度的大小仅取决于一种输运性质，即扩散系数。相比之下，解离盐溶液的输运由总共三种输运性质决定：浓度梯度的大小由 $D$ 和 $t_{+}$ 决定，而 $\kappa$ 决定欧姆电阻。

## [106]
EN: Convection Convection is the bulk movement of a fluid. The equations describing fluid velocity and convection are detailed in Chapter 15. The flux density of a species by convection is given by
ZH: 对流是流体的整体运动。描述流体速度与对流的方程在第 15 章中详细给出。物种通过对流产生的通量密度为

## [108]
EN: where v is the velocity of the bulk fluid. Convection includes natural convection (caused by density gradients) and forced convection (caused by mechanical stirring or a pressure gradient). Convection can be laminar, meaning that the fluid flows in a smooth fashion, or turbulent, in which the motion is chaotic.
ZH: 其中 v 是本体流体的速度。对流包括自然对流（由密度梯度引起）和强制对流（由机械搅拌或压力梯度引起）。对流可以是层流，即流体以平稳的方式流动；也可以是湍流，此时运动是混沌的。

## [109]
EN: Substitution into equation 1.14 for the current gives
ZH: 将其代入方程 1.14，便可得到电流的表达式：

## [111]
EN: By electroneutrality, $\sum_{i}z_{i}c_{i} =$ 0. Therefore, in an electrically neutral solution, bulk convection alone does not cause a net current. However, convection can cause mixing of the solution, and while it alone cannot cause a current, fluid motion can affect concentration profiles and serve as an effective means to bring reactants to the electrode surface.
ZH: 根据电中性条件，$\sum_{i}z_{i}c_{i} =$ 0。因此，在电中性溶液中，仅靠本体对流不会产生净电流。然而，对流能使溶液混合；虽然它本身不产生电流，但流体运动可以改变浓度分布，是使反应物到达电极表面的有效手段。

## [112]
EN: The net flux density of an ion is given by the combination of equations 1.16, 1.27, and 1.31:
ZH: 离子的净通量密度由方程 1.16、1.27 和 1.31 的组合给出：

## [115]
EN: To understand how the different components interact, consider Figure 1.7, which shows the concentration profile between the two copper cylinders at steady state for two cases. The dashed curve shows the case in which there is no convection. The slope of this curve is determined by the transference number, salt diffusion coefficient, and the current density, as mentioned previously. The cation migrates toward the negative electrode (here the outer electrode), and the concentration profile shows that this migration is augmented by diffusion down the concentration gradient. Conversely, migration of the unreacting sulfate ion toward the anode is counterbalanced by diffusion acting in the opposite direction.
ZH: 为了解各组分之间如何相互作用，可考察图 1.7，该图给出两种情形下稳态时两个铜圆柱之间的浓度分布。虚线表示不存在对流的情形。如前所述，该曲线的斜率由迁移数、盐扩散系数和电流密度决定。阳离子向负电极（此处为外电极）迁移，浓度分布表明这种迁移因沿浓度梯度向下的扩散而增强。反之，不参与反应的硫酸根离子向阳极的迁移则被沿相反方向作用的扩散所抵消。

## [116]
EN: If one increases the current density, the slope of the dashed curve in Figure 1.7 increases. At some current density, the concentration of cupric ion at the cathode will reach zero. Experimentally, one observes a large increase in the cell voltage if one tries to increase the current density beyond this value. This current is called the limiting current and is the highest current that can be carried by the cupric ion in this solution and geometry. A higher current can be passed only if another reaction, such as hydrogen evolution, starts occurring to carry the extra current.
ZH: 若增大电流密度，图 1.7 中虚线曲线的斜率随之增大。在某一电流密度下，阴极处铜离子的浓度将降为零。实验上，若试图把电流密度提高到超过该值，就会观察到电池电压大幅上升。这一电流称为极限电流，是在该溶液和几何构型下铜离子所能承载的最大电流。只有当另一种反应（如析氢）开始发生以承载额外电流时，才能通过更高的电流。

## [117]
EN: The concentration profile in solution can be modified by convection. For example, one could flow electrolyte axially through the annulus, causing the concentration to vary with both radial position and distance from the inlet. Conversely, laminar angular flow of the solution in the annulus, such as would be caused by slow rotation of one of the cylinders, would have no impact on the concentration profile since the fluid velocity would be always perpendicular to the concentration gradients.
ZH: 溶液中的浓度分布可因对流而改变。例如，可使电解质沿轴向流过环隙，此时浓度既随径向位置变化，也随距入口的距离变化。反之，环隙中溶液的角向层流（例如由其中一个圆柱缓慢旋转引起的流动）不会影响浓度分布，因为流体速度始终垂直于浓度梯度。

## [118]
EN: The solid curve in Figure 1.7 shows the concentration profile for the case when the inner cylinder is rotated at a high speed, causing turbulent convection in the bulk of the solution. At the solid-solution interface, the “no-slip” condition applies, which damps the fluid velocity. Diffusion and migration therefore dominate convection immediately adjacent to the electrodes. The mixing causes the solution to be more or less uniform in all regions except narrow boundary layers adjacent to the electrode surfaces. These boundary regions are called diffusion layers. They become thinner as the rate of mixing increases. Because the mixing evens out the concentration in the bulk of the electrolyte, the concentration gradients can now be steeper in these boundary regions, leading to much higher rates of mass transport than would be possible without the stirring. Thus, stirring increases the limiting current. For example, for the system shown in Figure 1.5 with $r_{o} =$ 3 cm, $r_{i} =$ 2 cm, and 0.1 $M$ aqueous $CuSO_{4}$, the limiting current given by diffusion and migration in the absence of convection is 0.37 $\text{mA/cm}^{2}$. If one rotates the inner cylinder at 900 rpm to cause turbulent mixing, the system can carry a much higher limiting current of 79 $\text{mA/cm}^{2}$.
ZH: 图 1.7 中的实线给出内圆柱高速旋转、从而在本体溶液中造成湍流对流时的浓度分布。在固-液界面上适用“无滑移”条件，这使流体速度受到抑制。因此在紧邻电极处，扩散和迁移的作用超过对流。混合使溶液除电极表面附近的狭窄边界层外，各处浓度都大致均匀。这些边界区域称为扩散层，并随混合速率的增大而变薄。由于混合使本体电解质中的浓度趋于均匀，这些边界区域内的浓度梯度可以变得更陡，从而使传质速率远高于无搅拌时的水平。因此，搅拌提高了极限电流。例如，对于图 1.5 所示的体系，$r_{o} =$ 3 cm、$r_{i} =$ 2 cm，$CuSO_{4}$ 水溶液浓度为 0.1 $M$，无对流时由扩散和迁移给出的极限电流为 0.37 $\text{mA/cm}^{2}$；若使内圆柱以 900 rpm 旋转以造成湍流混合，该体系可承载高达 79 $\text{mA/cm}^{2}$ 的极限电流。

## [119]
EN: Convection can occur even in the absence of mechanical stirring. At the cathode, cupric ions are consumed, and the concentration of salt in solution decreases. Conversely, the concentration of salt increases at the anode. Since the density of the electrolyte changes appreciably with salt concentration, these concentration gradients cause density gradients that lead to natural convection. The less dense fluid near the cathode will flow up, and the denser fluid near the anode will flow down. The resulting pattern of streamlines is shown in Figure 1.8. A limiting current, corresponding to a zero concentration of cupric ions along the cathode surface, still can develop in this system. The corresponding current distribution on the cathode now will be nonuniform, tending to be higher near the bottom and decreasing farther up the cathode as the solution becomes depleted while flowing along the electrode surface. The stirring caused by this natural convection increases the limiting current, from a calculated value of 0.37 $\text{mA/cm}^{2}$ in the case of no convection to 9.1 $\text{mA/cm}^{2}$ with natural convection.
ZH: 即使没有机械搅拌，也可能发生对流。在阴极处铜离子被消耗，溶液中的盐浓度降低；而在阳极处盐浓度升高。由于电解质密度随盐浓度明显变化，这些浓度梯度引起密度梯度，进而导致自然对流。阴极附近密度较小的流体向上流动，阳极附近密度较大的流体向下流动。由此形成的流线如图 1.8 所示。该体系中仍可能形成极限电流，它对应于阴极表面铜离子浓度为零的状态。此时阴极上的电流分布将不均匀，在底部附近趋于较高，而随溶液沿电极表面流动逐渐耗尽，在阴极上部逐渐降低。这种自然对流引起的搅拌使极限电流提高：无对流时计算值为 0.37 $\text{mA/cm}^{2}$，有自然对流时为 9.1 $\text{mA/cm}^{2}$。

## [120]
EN: In the field of electrochemical engineering, we are often concerned with trying to figure out the distribution of the current over the surface of an electrode, how this distribution changes with changes in the size, shape, and material properties of a system, and how changes in the current distribution affect the performance of the system. Often, the engineer seeks to construct the geometry and system parameters in such a way as to ensure a uniform current distribution. For example, one way to avoid the natural convection mentioned above is to use a horizontal, planar cell configuration with the anode on the bottom.
ZH: 在电化学工程领域，我们常常需要确定电流在电极表面的分布、该分布如何随体系尺寸、形状和材料性质的变化而变化，以及电流分布的改变如何影响体系性能。工程师往往希望通过构造几何形状和选取体系参数来确保电流分布均匀。例如，避免上述自然对流的一种方法是采用水平平板式电解池构型，并将阳极置于底部。

## [121]
EN: In many applications, such as metal electrodeposition and some instances of analytical electrochemistry, it is common to add a supporting electrolyte, which is a salt, acid, or base that increases the conductivity of the solution without participating in any electrode reactions. For example, one might add sulfuric acid to the solution of copper sulfate. Adding sulfuric acid as supporting electrolyte has several interrelated effects on the behavior of the system. First, the conductivity $\kappa$ is increased, thereby reducing the electric field in solution for a given applied current density. In addition, the transference number of the cupric ion is reduced. These two effects mean that the role of migration in the transport of cupric ion is greatly reduced. The effect of adding supporting electrolyte is thus to reduce the ohmic potential drop in solution and to increase the importance of diffusion in the transport of the reacting ion. Since migration is reduced, a supporting electrolyte has the effect of decreasing the limiting current. For example, adding 1.53 $M H_{2}SO_{4}$ to our 0.1 $M$ solution of $CuSO_{4}$ will increase the ionic conductivity from 0.00872 to 0.548 S/cm, thus substantially decreasing the ohmic resistance of the system. The resultant decrease in the electric field for a given applied current and lowering of $t_{Cu2+}$ cause a decrease in the limiting current from 79 $\text{mA/cm}^{2}$ with no supporting electrolyte to 48 $\text{mA/cm}^{2}$ with supporting electrolyte (with turbulent mixing).
ZH: 在许多应用中，例如金属电沉积和某些分析电化学场合，常常加入支持电解质，即一种不参与任何电极反应却能提高溶液电导率的盐、酸或碱。例如，可在硫酸铜溶液中加入硫酸。以硫酸作支持电解质会对体系行为产生若干相互关联的影响。首先，电导率 $\kappa$ 增大，从而在给定外加电流密度下降低溶液中的电场。此外，铜离子的迁移数减小。这两种效应意味着电迁移在铜离子输运中的作用大为减弱。因此，加入支持电解质的效果是降低溶液中的欧姆电位降，同时提高扩散在反应离子输运中的重要性。由于电迁移被削弱，支持电解质会降低极限电流。例如，向 0.1 $M$ 的 $CuSO_{4}$ 溶液中加入 1.53 $M H_{2}SO_{4}$，可使离子电导率由 0.00872 S/cm 增至 0.548 S/cm，从而显著降低体系的欧姆电阻。在给定外加电流下电场减小以及 $t_{Cu2+}$ 降低，使极限电流从无支持电解质时的 79 $\text{mA/cm}^{2}$ 降至有支持电解质时（湍流混合条件下）的 48 $\text{mA/cm}^{2}$。

## [123]
EN: The conductivity of the solution could also have been increased by adding more cupric sulfate. However, in refining a precious metal, it is desirable to maintain the inventory in the system at a low level. Furthermore, the solubility of cupric sulfate is only 1.4 $M$. To avoid supersaturation at the anode, we might set an upper limit of 0.7 $M$, at which concentration the conductivity is still only 0.037 S/cm. An excess of supporting electrolyte is usually used in electroanalytical chemistry and in studies of electrode kinetics or of mass transfer, not only because the potential variations in the solution are kept small but also because activity coefficients, transport properties, and even the properties of the interface change little with small changes of the reactant concentration.
ZH: 溶液的电导率也可以通过加入更多硫酸铜来提高。然而，在精炼贵金属时，总希望把体系中的物料存量维持在较低水平。此外，硫酸铜的溶解度仅为 1.4 $M$。为避免阳极处过饱和，可以把浓度上限设为 0.7 $M$，而在该浓度下电导率仍只有 0.037 S/cm。在电分析化学以及电极动力学或传质研究中，通常使用过量的支持电解质，这不仅是因为溶液中的电位变化可以保持很小，还因为反应物浓度的微小变化对活度系数、输运性质乃至界面性质的改变都很小。

## [124]
EN: The above discussion describes transport under a framework called dilute-solution theory in which migration is considered independently from diffusion. Chapter 12 describes how to unify the treatment of migration and diffusion under the framework of concentrated-solution theory.
ZH: 上述讨论在稀溶液理论的框架下描述了输运，其中电迁移与扩散被分别独立处理。第 12 章介绍如何在浓溶液理论框架下把电迁移与扩散的处理统一起来。

## [125]
EN: ## 1.5 CONCENTRATION OVERPOTENTIAL AND THE DIFFUSION POTENTIAL
ZH: ## 1.5 浓差过电位与扩散电位

## [126]
EN: Already we have described two sources of resistance: the surface overpotential, which represents the resistance to electrochemical reaction, and the ohmic resistance, which is the resistance to ionic or electronic current. In this section, we discuss how the presence of concentration gradients creates another source of overpotential.
ZH: 前面已经描述了两种电阻来源：代表电化学反应阻力的表面过电位，以及代表离子电流或电子电流阻力的欧姆电阻。本节讨论浓度梯度的存在如何构成另一种过电位来源。

## [127]
EN: Consider the following scenario shown in Figure 1.9. A solution of 0.1 $M CuSO_{4}$ is connected to a solution of 0.05 $M CuSO_{4}$ via a porous glass disk. The disk prevents rapid mixing between the solutions, but it does allow the flow of current and slow diffusion between the solutions. Into each solution we dip an identical copper electrode.
ZH: 考察图 1.9 所示的情形。0.1 $M CuSO_{4}$ 的溶液经一块多孔玻璃圆盘与 0.05 $M CuSO_{4}$ 的溶液相连。该圆盘阻止两溶液快速混合，但允许电流通过，也允许两溶液之间发生缓慢扩散。我们在每种溶液中各插入一支相同的铜电极。

## [129]
EN: In Section 1.2, we discuss the dependence of the open-circuit potential on concentration. Thus, from equation 1.8, we can predict that there will be a potential difference between the two electrodes placed in solutions of differing reactant concentrations. Because of the concentration differences, there is a tendency for cupric ions to plate out from the 0.1 $M$ solution and for copper to dissolve into the 0.05 $M$ solution. This manifests itself in a potential difference between the electrodes to prevent the flow of current, the electrode in the more concentrated solution being positive relative to the other electrode. If these electrodes were connected through an external resistor, current would flow through the resistor from the positive to the negative electrode and through the solution from the negative to the positive.
ZH: 第 1.2 节讨论了开路电位对浓度的依赖关系。因此，由方程 1.8 可以预期，置于不同反应物浓度溶液中的两个电极之间存在电位差。由于浓度差异，铜离子有从 0.1 $M$ 溶液中沉积析出的趋势，铜则有溶解进入 0.05 $M$ 溶液的趋势。这表现为两电极之间出现一个阻止电流流动的电位差，其中较浓溶液中的电极相对于另一电极为正。若将这两个电极通过外电阻连接，电流将经外电阻从正极流向负极，并在溶液中从负极流向正极。

## [130]
EN: Even if a potential is applied to prevent the flow of current between the electrodes, the situation depicted in Figure 1.9 is not at equilibrium. Diffusion may be restricted by the glass disk, but it will still occur until eventually the two sides of the cell reach the equilibrium condition of equal concentrations. Therefore, the potential difference between the electrodes includes transport properties as well as thermodynamic properties. The meaning of potential in a solution of nonuniform concentration and the calculation of potential differences across nonuniform solutions are treated in detail in Chapters 2 and 12. For the particular case given by Figure 1.9, the potential of the cell is given approximately by
ZH: 即使外加电位以阻止电极之间电流的流动，图 1.9 所示的情形也并不处于平衡。扩散虽可能受玻璃圆盘限制，但仍会进行，直至电池两侧最终达到浓度相等的平衡状态。因此，两电极之间的电位差既包含热力学性质，也包含输运性质。非均匀浓度溶液中电位的含义以及跨越非均匀溶液的电位差的计算，将在第 2 章和第 12 章中详细讨论。对于图 1.9 给出的特定情形，电池的电位近似为

## [132]
EN: Notice the difference between this equation and equation 1.8. Equation 1.8 describes how the open-circuit potential depends on the concentrations of reactants and products at equilibrium whereas equation 1.34 includes in addition the diffusion potential caused by the presence of concentration gradients.
ZH: 请注意这个方程与方程 1.8 之间的差异。方程 1.8 描述了开路电位如何依赖于平衡态下反应物和产物的浓度，而方程 1.34 还额外包括了由浓度梯度的存在引起的扩散电位。

## [133]
EN: If we have a solution with a concentration gradient across it, instead of two solutions separated by a porous disk, the potential between any two points in solution still depends on the concentration differences in a manner described by equation 1.34. This potential difference caused by a concentration gradient can be referred to as a concentration overpotential.
ZH: 若溶液本身存在浓度梯度（而不是由多孔圆盘分隔的两种溶液），则溶液中任意两点之间的电位仍按方程 1.34 所述的方式取决于浓度差。这种由浓度梯度引起的电位差可称为浓差过电位。

## [134]
EN: Let us consider the concentration overpotentials in our system of concentric copper cylinders. We rotate one cylinder to create turbulent mixing, so that the concentration profile is uniform in the middle of the annulus (see Figure 1.7). This arrangement allows us to isolate the concentration overpotentials at each electrode.
ZH: 下面考察同心铜圆柱体系中的浓差过电位。使其中一个圆柱旋转以造成湍流混合，从而使环隙中部的浓度分布均匀（见图 1.7）。这种安排使我们能够把两个电极上的浓差过电位分离开来。

## [135]
EN: We place three copper reference electrodes in the solution as shown in Figure 1.10. Reference electrode 1 is adjacent to the anode, reference 2 is adjacent to the cathode, and reference 3 is in the middle of the cell where the concentration is uniform. These reference electrodes can sense the potential in a solution carrying current, even though they themselves carry no current. One tries to situate the reference electrodes in such a position that they do not alter conditions significantly from those prevailing in their absence. We can do that here by using very small copper wires.
ZH: 我们在溶液中放置三支铜参比电极，如图 1.10 所示。参比电极 1 邻近阳极，参比电极 2 邻近阴极，参比电极 3 位于电池中部浓度均匀处。这些参比电极本身不通过电流，却能感测载流溶液中的电位。放置参比电极时，应使其不至于显著改变无电极存在时体系所处的状态；在这里，采用极细的铜丝即可做到这一点。

## [136]
EN: $\Phi_{1} -\Phi_{2}$ is the potential difference in the solution. It consists of two components, the ohmic potential drop and a concentration overpotential:
ZH: $\Phi_{1} -\Phi_{2}$ 是溶液中的电位差，它由欧姆电位降和浓差过电位两部分组成：

## [138]
EN: where we have included $\kappa$ inside the integral because it may vary with concentration and $U_{conc}$ is given approximately by equation 1.34 (the term concentration overpotential is redefined in equation 1.36).
ZH: 其中，我们将 $\kappa$ 包含在积分中，因为它可能随浓度变化，$U_{conc}$ 大致由方程 1.34 给出 (“浓差过电位” 一词在方程 1.36 中重新定义)。

## [140]
EN: The ohmic portion is proportional to the current and will disappear immediately if the current is interrupted. This provides a means for distinguishing between the two. The total potential difference between the two reference electrodes is measured with the current flowing. The contribution of concentration variations is that value measured just after the current is interrupted but before the concentration distribution can change by diffusion or convection. The difference between these two measurements is the ohmic contribution. (It should be pointed out that—in many geometries—internal current redistribution may occur after the external current is turned off. In these cases, ohmic resistance is still present for some time after the current is interrupted.)
ZH: 欧姆部分与电流成正比，电流一旦中断便立即消失，据此可将两者区分开来。两参比电极之间的总电位差在电流通过时测量；浓度变化的贡献则是在电流中断之后、浓度分布尚未来得及因扩散或对流而改变之前测得的数值。两者之差即为欧姆贡献。（应当指出，在许多几何构型中，外部电流切断后内部电流可能发生重新分布；此时在电流中断后的一段时间内仍存在欧姆电阻。）

## [141]
EN: We can use the third reference electrode to separate the concentration overpotential into contributions from the anode and cathode. The concentration overpotential at the anode is then $\Phi_{1} -\Phi_{3}$, and the cathodic concentration overpotential is $\Phi_{2} -\Phi_{3}$, just after the current is interrupted. This decomposition of the concentration overpotential depends on the concept of thin diffusion layers near the electrodes and the existence of a bulk solution where the concentration does not vary significantly. Then the anodic and cathodic concentration overpotentials are independent of the precise location of the third reference electrode, since it is in a region of uniform concentration and there is no current flow.
ZH: 利用第三支参比电极，可以把浓差过电位分解为阳极和阴极的贡献。在电流中断后，阳极的浓差过电位为 $\Phi_{1} -\Phi_{3}$，阴极的浓差过电位为 $\Phi_{2} -\Phi_{3}$。这种分解依赖于电极附近薄扩散层的概念，以及存在一个浓度无明显变化的本体溶液。此时，阳极和阴极浓差过电位与第三支参比电极的具体位置无关，因为它处于浓度均匀的区域，且该处没有电流通过。

## [142]
EN: Alternatively, we can define the concentration overpotential by
ZH: 或者，我们可以将浓差过电位定义为

## [144]
EN: where $y$ is the distance from the electrode and bulk represents the solution properties in the uniform region of the annulus. Then $\Phi_{1} -\Phi_{2} = \eta_{c} + \Delta\Phi_{ohm}$, where $\Delta\Phi_{ohm}$ is the potential difference that would be measured in the hypothetical scenario of the same current distribution but with no concentration gradients. $\Delta\Phi_{ohm}$ can be calculated using the procedure given in Section 1.4 with constant conductivity. This definition of concentration overpotential means that $\eta_{c}$ accounts for all potential changes induced by concentration effects. Figure 1.11 shows how the cathodic overpotential depends on current density for current densities up to the limiting current.
ZH: 其中 $y$ 是到电极的距离，bulk 表示环隙中浓度均匀区域的溶液性质。于是 $\Phi_{1} -\Phi_{2} = \eta_{c} + \Delta\Phi_{ohm}$，其中 $\Delta\Phi_{ohm}$ 是在电流分布相同但无浓度梯度的假想情形下会测得的电位差。$\Delta\Phi_{ohm}$ 可用第 1.4 节给出的方法按电导率恒定算出。浓差过电位的这一定义意味着 $\eta_{c}$ 计入了浓度效应引起的全部电位变化。图 1.11 给出了在直至极限电流的范围内阴极过电位随电流密度的变化。

## [146]
EN: ## 1.6 OVERALL CELL POTENTIAL
ZH: ## 1.6 电池总电位

## [147]
EN: The potential difference across a cell will depend on all four components described above: the open-circuit potential $U$, the surface overpotential, the ohmic potential drop, and the concentration overpotential. These potential drops are interrelated, making the calculation of the total potential of the cell more complicated than that given by the ohmic potential drop alone. It is these interrelationships that make electrochemical engineering both a challenging and an interesting field.
ZH: 电池的电位差取决于上述四个组成部分：开路电位 $U$ 、表面过电位、欧姆电位降和浓差过电位。这些电位降相互关联，使得电池总电位的计算比仅考虑欧姆电位降时更为复杂。正是这些相互关系，使电化学工程既富有挑战性又引人入胜。

## [148]
EN: The open-circuit potential $U$ represents the maximum work that can be obtained from the system. We use the symbol $V$ to denote the cell potential, which is often called the cell voltage. The cell potential $V$ may differ from the open-circuit potential $U$, both during and shortly after the passage of current, because the passage of current has induced overpotentials. All of the overpotentials represent dissipative losses. Thus, for a galvanic cell, the actual cell potential during passage of current will always be less than $U$ (the rate of work output of the cell, IV, is less than IU), while for an electrolytic cell the actual cell potential will be greater (the work that one must put into the cell is greater than the reversible work). The cell potential will approach the reversible potential as the current becomes infinitesimally small.
ZH: 开路电位 $U$ 代表体系能够输出的最大功。我们用符号 $V$ 表示电池电位，它常被称为电池电压。在电流通过期间及通过后短时间内，电池电位 $V$ 可能不同于开路电位 $U$，因为电流的通过引入了过电位。所有过电位都代表耗散损失。因此，对于原电池，电流通过时的实际电池电位总是小于 $U$（电池的功率输出速率 IV 小于 IU）；而对于电解池，实际电池电位则更大（必须向电解池输入的功大于可逆功）。当电流趋于无限小时，电池电位趋近于可逆电位。

## [149]
EN: As described in Section 1.3, the potential drop due to kinetic resistance at the anode is $\eta_{s,anode} =$ $\Phi_{anode} -\Phi_{1}$, where $\Phi_{anode}$ and $\Phi_{1}$ are measured by electrodes made of the same compounds, and likewise the surface overpotential at the cathode is $\eta_{s,cathode} = \Phi_{cathode} -\Phi_{2}$, where $\Phi_{cathode}$ and $\Phi_{2}$ are measured by electrodes made of the same compounds. $\eta_{s},_{anode}$ is positive while $\eta_{s,cathode}$ is negative.
ZH: 如第 1.3 节所述，阳极处由动力学阻力引起的电位降为 $\eta_{s,anode} =$ $\Phi_{anode} -\Phi_{1}$，其中 $\Phi_{anode}$ 和 $\Phi_{1}$ 均由相同材料制成的电极测得；同样，阴极的表面过电位为 $\eta_{s,cathode} = \Phi_{cathode} -\Phi_{2}$，其中 $\Phi_{cathode}$ 和 $\Phi_{2}$ 也由相同材料制成的电极测得。 $\eta_{s},_{anode}$ 为正，而 $\eta_{s,cathode}$ 为负。

## [150]
EN: The cell potential is given by
ZH: 电池电位由下式给出

## [152]
EN: where each $\eta_{s}$ is obtained from an equation of the form of equation 1.9, $\Delta\Phi_{ohm}$ is given by equation 1.23, calculated using a constant conductivity, and $\eta_{c}$ is obtained from equation 1.36, which includes the variation of conductivity with concentration as well as the diffusion potential. For generality, we have included the possibility that the cathode and anode may be made of different metals, such as zinc and silver, respectively. Then we would use a silver electrode for reference 1 and a zinc electrode for reference 2 to measure the surface overpotentials. To isolate the concentration overpotentials, we could use two reference electrodes, for example, a silver and a zinc, placed side by side at position 3. Call $\Phi_{3,a}$ the potential measured by the reference electrode of the same kind as the anode and $\Phi_{3,c}$ that measured by the reference electrode of the same kind as the cathode. $\Phi_{3,a} -\Phi_{3,c}$ is then $U$, the equilibrium potential difference between the anode and cathode electrodes in a region of uniform concentration. For the case in which all of the electrodes are the same, for example, all copper metal, $U$ is zero. The terms $\eta_{c}$ and $\eta_{s}$ for the cathode enter with negative signs because of the conventions that have been adopted. Since they are negative, they make a positive contribution to the cell potential of this electrolytic cell. Thus, all of the overpotentials represent resistive losses.
ZH: 其中每个 $\eta_{s}$ 都由与方程 1.9 同形的方程给出，$\Delta\Phi_{ohm}$ 由方程 1.23 在电导率恒定的条件下算得，$\eta_{c}$ 则由方程 1.36 得到，该式同时计入电导率随浓度的变化和扩散电位。为了一般性，我们允许阴极和阳极由不同金属制成，例如分别为锌和银。此时应以银电极作参比电极 1、锌电极作参比电极 2 来测量表面过电位。为分离出浓差过电位，可在位置 3 处并排放置两支参比电极，例如一支银电极和一支锌电极。令 $\Phi_{3,a}$ 为与阳极同类的那支参比电极测得的电位，$\Phi_{3,c}$ 为与阴极同类的那支参比电极测得的电位。于是 $\Phi_{3,a} -\Phi_{3,c}$ 即为 $U$，也就是均匀浓度区域内阳极与阴极之间的平衡电位差。若所有电极材料相同，例如均为铜，则 $U$ 为零。按所采用的惯例，阴极的 $\eta_{c}$ 和 $\eta_{s}$ 项带负号；由于它们为负值，故对该电解池的电池电位作出正贡献。由此可见，所有过电位都代表电阻性损耗。

## [153]
EN: Figure 1.12 indicates what we should expect for the response of the current $I$ to the applied potential $V$. At low currents, most of the applied potential is consumed by ohmic losses, which increase linearly with the applied current. At low currents the surface overpotential increases linearly with current, and changes with the logarithm of current at moderate currents. As the concentration of reactants at the cathode is depleted near the limiting current, the exchange current density becomes very small and the surface overpotential increases substantially. The concentration polarization at the cathode increases dramatically as the limiting current is approached. At sufficiently large voltages, a second reaction such as hydrogen evolution may occur at the cathode, as indicated by the dashed line on the figure. $\eta_{s,anode}$ and $\eta_{c,anode}$ are not shown on the figure because, for this particular cell, they are small. $\eta_{s,anode}$ is less than $\eta_{s,cathode}$ because a different value of the apparent transfer coefficient was used (see Figure 1.3). $\eta_{c,anode}$ is smaller than $\eta_{c,cathode}$ because the order of magnitude of increase in the logarithm of the concentration of $Cu^{2+}$ at the anode is much less than the order of magnitude of decrease in the logarithm of the concentration at the cathode, where the concentration is driven to zero.
ZH: 图 1.12 给出了电流 $I$ 随外加电位 $V$ 变化的预期响应。在低电流下，外加电位的大部分消耗于欧姆损失，而欧姆损失随外加电流线性增大。低电流下表面过电位随电流线性增大，中等电流下则随电流的对数变化。当极限电流附近阴极处反应物浓度耗尽时，交换电流密度变得很小，表面过电位大幅上升。接近极限电流时，阴极处的浓差极化急剧增大。在足够大的电压下，阴极处可能发生第二个反应，例如析氢，如图中虚线所示。图中未画出 $\eta_{s,anode}$ 和 $\eta_{c,anode}$，因为对该电池而言它们很小。$\eta_{s,anode}$ 小于 $\eta_{s,cathode}$，这是由于采用了不同的表观传递系数值（见图 1.3）。$\eta_{c,anode}$ 小于 $\eta_{c,cathode}$，因为在阳极 $Cu^{2+}$ 浓度对数值增大的数量级远小于在阴极（浓度被驱至零）对数值减小的数量级。

## [156]
EN: Figure 1.13 shows how the current-potential relationships change when sulfuric acid is added as supporting electrolyte. The ohmic potential drop is reduced relative to Figure 1.12, and the concentration and surface overpotentials now constitute a larger fraction of the applied potential. The magnitude of the limiting current is also reduced.
ZH: 图 1.13 显示了当加入硫酸作为支持电解质时，电流 - 电位关系如何变化。欧姆电位降相对于图 1.12 减小，浓度和表面过电位现在占施加电位的更大比例。极限电流的大小也减小了。

## [157]
EN: The energy efficiency for a galvanic cell is given by the net work out ($\int IV dt$) divided by the reversible work ($\int IU dt$), that is, the work that could be obtained if the cell potential were always equal to its equilibrium potential. For an electrolytic cell, the energy efficiency is the reversible work divided by work input required to drive the reaction. One can also speak in terms of current efficiency for cells in which multiple reactions may occur in the same potential range. For example, if a metal’s reduction potential is close to that of hydrogen evolution, then one may evolve hydrogen while trying to electrodeposit the metal. Current efficiency is the ratio of the charge consumed by the desired reaction to the total charge passed in the cell.
ZH: 原电池的能量效率为净输出功（ $\int IV dt$ ）除以可逆功（ $\int IU dt$ ），即电池电位始终等于其平衡电位时所能获得的功。对于电解池，能量效率是可逆功除以驱动反应所需的输入功。对于在同一电位范围内可能发生多个反应的电池，也可以用电流效率来讨论。例如，若某金属的还原电位接近析氢电位，则在尝试电沉积该金属的同时可能析出氢气。电流效率是目标反应所消耗的电荷与电池中通过的总电荷之比。

## [158]
EN: In conclusion, kinetics, thermodynamics, and transport are closely interrelated in electrochemical systems. In Parts A, B, and C, we describe the fundamentals of each in turn. However, it is impossible to discuss each aspect in complete isolation since all three phenomena are interdependent. In Part $D$, we describe applications that illustrate how to treat the coupled phenomena, and we discuss when simplifying assumptions may be used to reduce the complexity of the analysis of electrochemical systems.
ZH: 总之，在电化学体系中，动力学、热力学与输运三者密切相关。第 A、B、C 部分依次介绍各个方面的基本原理。然而，由于这三种现象相互依赖，不可能把任一方面完全孤立地讨论。第 $D$ 部分介绍一些应用，用以说明如何处理这些耦合现象，并讨论在什么情况下可以采用简化假设来降低电化学体系分析的复杂性。

## [159]
EN: ## PROBLEMS
ZH: ## 习题

## [160]
EN: **1.1** Starting with equation 1.36, derive the following equation for the concentration overpotential in a binary salt solution:
ZH: **1.1** 从方程 1.36 出发，推导二元盐溶液中浓差过电位的如下表达式：

## [162]
EN: Assume that the concentration profile is linear within the diffusion layer and uniform outside this layer, which can be taken to be of finite thickness. In addition to the relationships expressed in this chapter, it is necessary to use the Nernst–Einstein relation between the mobility and the diffusion coefficient of species $i$:
ZH: 假设扩散层内浓度分布为线性，层外浓度均匀，且该层可视为具有有限厚度。除本章给出的关系式外，还需用到物种 $i$ 的迁移率与扩散系数之间的 Nernst–Einstein 关系式：

## [164]
EN: Use equation 1.18 for the variation of conductivity with concentration. $c_{o}$ is the concentration at the electrode surface, and $c_{b}$ is the concentration outside the diffusion layer (see Section 20.2).
ZH: 使用方程 1.18 描述电导率随浓度的变化。其中 $c_{o}$ 为电极表面处的浓度，$c_{b}$ 为扩散层外的本体浓度（见第 20.2 节）。

## [165]
EN: ## NOTATION
ZH: ## 符号说明

## [166]
EN: - $c_{i}$ : concentration of species $i$, $\text{mol/cm}^{3}$
- $c_{b}$ : concentration in bulk solution, $\text{mol/cm}^{3}$
- $c_{o}$ : concentration at electrode surface, $\text{mol/cm}^{3}$
- $D$ : diffusion coefficient of electrolyte, $\text{cm}^{2}\text{/s}$
- $D_{i}$ : diffusion coefficient of species $i$, $\text{cm}^{2}\text{/s}$
- $F$ : Faraday's constant, $96,487\text{ C/mol}$
- $G$ : Gibbs free energy, $\text{J/mol}$
- $H$ : depth of solution, $\text{cm}$
- $i$ : current density, $\text{A/cm}^{2}$
- $i_{n}$ : normal component of the current density, $\text{A/cm}^{2}$
- $i_{0}$ : exchange current density, $\text{A/cm}^{2}$
- $I$ : total current, $\text{A}$
- $\ell$ : distance, $\text{cm}$
- $m$ : molality of species $i$, $\text{mol/kg}$
- $n$ : number of electrons involved in electrode reaction
- $\mathbf{N}_{i}$ : flux density of species $i$, $\text{mol/cm}^{2}\cdot\text{s}$
- $r$ : radial position, $\text{cm}$
- $r_{i}$ : radius of inner electrode, $\text{cm}$
- $r_{o}$ : radius of outer electrode, $\text{cm}$
- $R$ : resistance, $\Omega$
- $R$ : universal gas constant, $8.3143\text{ J/mol}\cdot\text{K}$
- $s_{i}$ : stoichiometric coefficient of species $i$
- $t_{+}$ : cation transference number
- $T$ : absolute temperature, $\text{K}$
- $u_{i}$ : mobility of species $i$, $\text{cm}^{2}\cdot\text{mol/J}\cdot\text{s}$
- $U$ : cell potential at open circuit, $\text{V}$
- $\mathbf{v}$ : fluid velocity, $\text{cm/s}$
- $\mathbf{v}_{i}$ : average velocity of species $i$, $\text{cm/s}$
- $V$ : cell potential, $\text{V}$
- $y$ : distance from electrode, $\text{cm}$
- $z_{i}$ : charge number of species $i$
- $\alpha_{a}, \alpha_{c}$ : anodic and cathodic transfer coefficients
- $\eta_{c}$ : concentration overpotential, $\text{V}$
- $\eta_{s}$ : surface overpotential, $\text{V}$
- $\kappa$ : ionic conductivity, $\text{S/cm}$
- $\mu_{i}$ : electrochemical potential of species $i$, $\text{J/mol}$
- $\sigma$ : electrical conductivity, $\text{S/cm}$
- $\Phi$ : electric potential, $\text{V}$
- $\Delta\Phi_{\text{ohm}}$ : ohmic potential drop, $\text{V}$
- $\Omega$ : rotation speed, $\text{rad/s}$
ZH: - $c_{i}$ ：物种 $i$ 的浓度，$\text{mol/cm}^{3}$
- $c_{b}$ ：本体溶液中的浓度，$\text{mol/cm}^{3}$
- $c_{o}$ ：电极表面处的浓度，$\text{mol/cm}^{3}$
- $D$ ：电解质的扩散系数，$\text{cm}^{2}\text{/s}$
- $D_{i}$ ：物种 $i$ 的扩散系数，$\text{cm}^{2}\text{/s}$
- $F$ ：法拉第常数，$96,487\text{ C/mol}$
- $G$ ：吉布斯自由能，$\text{J/mol}$
- $H$ ：溶液深度，$\text{cm}$
- $i$ ：电流密度，$\text{A/cm}^{2}$
- $i_{n}$ ：电流密度的法向分量，$\text{A/cm}^{2}$
- $i_{0}$ ：交换电流密度，$\text{A/cm}^{2}$
- $I$ ：总电流，$\text{A}$
- $\ell$ ：距离，$\text{cm}$
- $m$ ：物种 $i$ 的质量摩尔浓度，$\text{mol/kg}$
- $n$ ：电极反应中转移的电子数
- $\mathbf{N}_{i}$ ：物种 $i$ 的通量密度，$\text{mol/cm}^{2}\cdot\text{s}$
- $r$ ：径向位置，$\text{cm}$
- $r_{i}$ ：内电极半径，$\text{cm}$
- $r_{o}$ ：外电极半径，$\text{cm}$
- $R$ ：电阻，$\Omega$
- $R$ ：通用气体常数，$8.3143\text{ J/mol}\cdot\text{K}$
- $s_{i}$ ：物种 $i$ 的化学计量系数
- $t_{+}$ ：阳离子迁移数
- $T$ ：绝对温度，$\text{K}$
- $u_{i}$ ：物种 $i$ 的迁移率，$\text{cm}^{2}\cdot\text{mol/J}\cdot\text{s}$
- $U$ ：开路电池电位，$\text{V}$
- $\mathbf{v}$ ：流体速度，$\text{cm/s}$
- $\mathbf{v}_{i}$ ：物种 $i$ 的平均速度，$\text{cm/s}$
- $V$ ：电池电位，$\text{V}$
- $y$ ：距电极的距离，$\text{cm}$
- $z_{i}$ ：物种 $i$ 的电荷数
- $\alpha_{a}, \alpha_{c}$ ：阳极与阴极传递系数
- $\eta_{c}$ ：浓差过电位，$\text{V}$
- $\eta_{s}$ ：表面过电位，$\text{V}$
- $\kappa$ ：离子电导率，$\text{S/cm}$
- $\mu_{i}$ ：物种 $i$ 的电化学势，$\text{J/mol}$
- $\sigma$ ：电导率，$\text{S/cm}$
- $\Phi$ ：电位，$\text{V}$
- $\Delta\Phi_{\text{ohm}}$ ：欧姆电位降，$\text{V}$
- $\Omega$ ：旋转角速度，$\text{rad/s}$

## [167]
EN: ## PART A
ZH: ## 第一部分：热力学与电极电位

## [168]
EN: THERMODYNAMICS OF ELECTROCHEMICAL CELLS For a discussion of the thermodynamics of electrochemical cells, we first need to introduce free energies, chemical potentials, and activity coefficients. If we restrict ourselves to electrodes in equilibrium with the solution adjacent to them, then the cell potential can be obtained by expressing these phase equilibria in terms of the electrochemical potentials of species present in the electrodes and in the solutions. The condition of phase equilibrium precludes the passage of anything but an infinitesimal current; it also precludes the possibility of the occurrence of spontaneous reactions that require no net current. Under certain conditions it is possible, however, to have more than one reaction simultaneously in equilibrium.
ZH: 为了讨论电化学电池的热力学，我们首先需要引入自由能、化学势和活度系数。若只考虑与相邻溶液处于平衡的电极，则可用电极中和溶液中各物种的电化学势表述这些相平衡，从而得到电池电位。相平衡条件意味着除无限小电流外不允许任何电流通过，同时也排除了发生不要求净电流的自发反应的可能性。不过，在某些条件下，也可以有多个反应同时处于平衡。

## [169]
EN: In all but the simplest cells, the expression of the phase equilibria does not lead to an immediately useful result. The solutions adjacent to the two electrodes of a cell usually have different compositions, and in order to preclude spontaneous reactions at the electrodes, it is necessary to prevent the reactants for one electrode from reaching the other. Thus, somewhere between the electrodes there must be a region of nonuniform composition; and in this region, which is referred to as a liquid junction, spontaneous diffusion occurs. To treat the potentials of any but the simplest cells, therefore, requires some consideration of the irreversible process of diffusion. The necessary results are carried over from Part C on transport processes in electrolytic solutions.
ZH: 除最简单的电池外，直接表述相平衡通常并不能立即得到有用的结果。电池两电极旁的溶液通常组成不同，而为了防止电极上发生自发反应，必须阻止一个电极的反应物到达另一电极。因此，两电极之间的某处必定存在组成不均匀的区域；这一区域称为液接界，其中会发生自发扩散。所以，要处理除最简单电池以外的电池电位，就必须考虑扩散这一不可逆过程。所需结果可从第 C 部分关于电解质溶液中输运过程的讨论中引用。

## [170]
EN: The treatment of cell potentials follows a certain pattern. The description of phase equilibria allows the cell potential to be expressed in terms of the electrochemical potentials of species in the solutions adjacent to the electrodes. To obtain useful results, these electrochemical potentials must be related to each other, usually by a consideration of the transport process in the junction region.
ZH: 电池电位的处理遵循一定的模式。相平衡的描述使电池电位可以用相邻于电极的溶液中各物种的电化学势表示。为得到有用的结果，这些电化学势之间必须相互关联，通常通过考虑液接区的输运过程来实现。

## [171]
EN: The concept of the potential is important in electrochemistry, but an understanding of the concept is made difficult by the background that most of us acquire in classical electrostatics. A discussion of the potential and its use in electrochemistry is therefore in order. Many equations in common use can be clarified by this study, and, at the same time, the assumptions inherent in their derivation can be exposed.
ZH: 电位概念在电化学中十分重要，但大多数人从经典静电学中获得的背景知识反而使这一概念难以理解。因此，有必要讨论电位及其在电化学中的应用。这一讨论可以澄清许多常用方程，同时揭示其推导过程中隐含的假设。

## [172]
EN: The remainder of this part deals with practical and theoretical aspects of electrochemical thermodynamics—in particular, with activity coefficients and reference electrodes.
ZH: 本部分其余内容讨论电化学热力学的实际与理论方面，尤其是活度系数和参比电极。
