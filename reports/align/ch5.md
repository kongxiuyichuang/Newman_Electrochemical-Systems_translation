# ch5: EN/ZH aligned prose blocks. Key = ZH block index. "EN: (unaligned)" means no reliable EN match; review against the English chapter file.

## [0]
EN: # Chapter 5: Reference Electrodes
ZH: # 第 5 章：参比电极

## [1]
EN: REFERENCE ELECTRODES In many applications, the ability to assess the potential in the solution is important; this is the primary purpose of reference electrodes. The estimation of potentials across liquid junctions, treated in Chapter 6, is directly related to the use of reference electrodes.
ZH: 在许多应用中，能够测定溶液中的电位十分重要，这是参比电极的主要用途。第 6 章讨论的跨液接电位的估算，与参比电极的使用直接相关。

## [2]
EN: Since the absolute potential of a single electrode cannot be measured, all potential measurements in electrochemical systems are performed with a reference electrode. To obtain meaningful results, the reference electrode should be reversible, and its potential should remain constant during the measurement. Theoretically, any electrode in an equilibrium state can be used as a reference electrode if its thermodynamic properties are known. However, no real electrode is ideal or has a completely reversible equilibrium potential. Since some electrodes are more reversible and easier to reproduce than others, they are more suitable as reference electrodes.
ZH: 由于单个电极的绝对电位无法测量，因此电化学系统中的所有电位测量都必须借助参比电极来进行。为获得有意义的结果，参比电极应当是可逆的，且其电位在测量过程中应保持恒定。理论上，只要已知其热力学性质，任何处于平衡状态的电极都可以用作参比电极。然而，没有任何真实电极是理想的，也没有任何电极具有完全可逆的平衡电位。由于有些电极比其他电极更易保持可逆、也更容易重现，因此它们更适合用作参比电极。

## [3]
EN: The purpose of this chapter is to discuss how to select a suitable reference electrode. Some important factors that will cause the electrode potential to deviate from the equilibrium potential are discussed, and some reference electrodes that are commonly used in electrochemical measurements are introduced.
ZH: 本章的目的是讨论如何选择合适的参比电极。讨论了一些会导致电极电位偏离平衡电位的重要因素，并介绍了一些常用于电化学测量的参比电极。

## [4]
EN: The material here follows mainly from the book edited by Ives and Janz.[1] A review on reference electrodes in nonaqueous solvents has been compiled by Butler.[2]
ZH: 这里的材料主要来自 Ives 和 Janz 编辑的书。[1] Butler 编写了一篇关于非水溶剂中参比电极的综述 [2]。

## [5]
EN: ## 5.1 CRITERIA FOR REFERENCE ELECTRODES
ZH: ## 5.1 参比电极的判据

## [6]
EN: An ideal reference electrode should be reversible and reproducible. In other words, the species that can cross the phase boundary of the reference electrode should exist in equilibrium in both phases of the half-cell, and this equilibrium should not be disturbed during the measurement. Practically, this ideal case is impossible to obtain. One can only select a reference electrode for which the deviation from the ideal case is small enough to suit one’s experimental work. In this section, we discuss the causes of deviation of a reference electrode from the ideal case and how to test a reference electrode.
ZH: 理想的参比电极应当既可逆又可重现。换言之，能够穿过参比电极相界的物种应在半电池的两相中同时处于平衡，且这种平衡在测量过程中不应受到扰动。实际上，这种理想情况是无法达到的。人们只能选择一种与理想情况偏差足够小、能满足实验工作需要的参比电极。本节讨论参比电极偏离理想情况的原因，以及如何检验参比电极。

## [7]
EN: Even though a reference electrode is carefully selected so that there is no spontaneous reaction between the electrode and the solution, some irreversible reactions still occur during the measurement. Because all potential detection systems are operated by current, a certain amount of current, even though very small, must be passed through the cell. This current will cause an irreversible reaction to occur at the reference electrode and thus disturbs its equilibrium state. When a current is passed through an electrode, an overpotential representing the deviation from the equilibrium potential is set up and introduces an error in the desired measurement. If the current density is very small, the relation of current density $i$ to the overpotential $\eta_{s}$ can be represented by the equation (see equation 1.9 and Section 8.2)
ZH: 即使精心选择参比电极，使其与溶液之间不产生自发反应，在测量过程中仍然会发生一些不可逆反应。由于所有电位检测系统都是由电流驱动的，因此必须有一定量的电流通过电池，即使这种电流非常小。这种电流将导致参比电极发生不可逆反应，从而扰乱其平衡状态。当电流通过参比电极时，会产生一个表示偏离平衡电位的过电位，从而导致所需测量的误差。如果电流密度非常小，则电流密度 $i$ 与过电位 $\eta_{s}$ 之间的关系可以用方程表示 (见方程 1.9 和第 8.2 节)。

## [9]
EN: where $i_{0}$ is the exchange current density. This equation shows that, if a certain amount of current is passed through an electrode, the overpotential decreases as the exchange current density increases. In other words, electrodes with larger exchange current densities are more suitable for reference electrodes. The larger the surface area of a reference electrode, the smaller the current density for a given amount of current, and the smaller the overpotential will be.
ZH: 其中 $i_{0}$ 是交换电流密度。该方程表明，若有一定量的电流通过电极，则过电位随交换电流密度的增大而减小。换言之，交换电流密度越大的电极越适合用作参比电极。参比电极的表面积越大，在给定电流下电流密度就越小，过电位也越小。

## [10]
EN: A second source of error can arise from liquid junctions. If liquid junctions exist inside the cell, the measured potential will include the liquid-junction potentials. A cell without a liquid junction means that the solution inside the cell is homogeneous. An example is given in equation 2.45. Even in the hydrogen/silver-silver chloride cell 2.106, the solution is not completely homogeneous since the silver ions should not reach the hydrogen electrode. Normally, the liquid-junction potential in this cell can be neglected, although in dilute solutions it becomes appreciable (see Table 2.1).
ZH: 第二个误差来源是液接。如果电池内部存在液接，则测得的电位中会包含液接电位。没有液接的电池意味着电池内的溶液是均匀的，方程 2.45 给出了一个例子。即使在氢/银-氯化银电池 2.106 中，溶液也并非完全均匀，因为银离子不应到达氢电极。通常，该电池中的液接电位可以忽略，尽管在稀溶液中它会变得明显 (见表 2.1)。

## [11]
EN: Other types of cells are even less ideal in this regard. The liquid-junction potentials are established by the activity gradients of species across the cell and can be represented by the integral of equation 6.5. This equation shows that the liquid-junction potential decreases as the difference between the solutions across the junction decreases. Because of the low solubilities of the reactants, the liquid-junction potential of the cell containing the hydrogen electrode, or electrodes of the second kind with a sparingly soluble salt, is small. Therefore, they are more suitable for the purpose of reference electrodes.
ZH: 其他类型的电池在这方面更不理想。液接电位由电池内各物种的活度梯度决定，可用方程 6.5 的积分表示。该方程表明，液接电位随液接两侧溶液差别的减小而减小。由于反应物溶解度低，含氢电极的电池以及含难溶盐的第二类电极，其液接电位都很小。因此，它们更适合用作参比电极。

## [12]
EN: For convenience, some cells with liquid junctions are also used for electrochemical measurements. The estimation or minimization of these liquid-junction potentials is treated in Chapter 2 and in more detail in Chapter 6.
ZH: 为了方便起见，一些带液接的电池也用于电化学测量。这些液接电位的估算或最小化在第 2 章中已有讨论，第 6 章将作更详细的论述。

## [13]
EN: As a third source of error, the equilibrium potential of an electrode can be affected by impurities. The impurities inside the electrode can change the electrode activity, or react with the electrolyte, or react with the electrode. The impurities can affect the electrode potential in the following ways:
ZH: 作为第三个误差来源，电极的平衡电位可能受到杂质的影响。电极内部的杂质能改变电极的活度，或与电解质反应，或与电极本身反应。杂质可通过下列方式影响电极电位：

## [14]
EN: 1. They can react corrosively with the electrode, thus disturbing the equilibrium of the electrode and shifting the potential (see Section 8.7). This is a second reason why the exchange current density for the desired electrode reaction should be high, so that the open-circuit potential is determined by the desired reaction and not by chance impurities. To achieve this high exchange current density, the concentration of the reactant should be much larger than the concentration of impurities.
ZH: 1. 它们会与电极发生腐蚀反应，从而扰乱电极的平衡并使电位移动 (见第 8.7 节)。这也是希望电极反应具有高交换电流密度的第二个原因：只有这样，开路电位才由所期望的反应决定，而不是由偶然的杂质决定。为获得如此高的交换电流密度，反应物的浓度应远大于杂质的浓度。

## [15]
EN: Sometimes, the products of the reaction of impurities are insoluble in the solution and deposit on the electrode covering the electrode surface, thus changing the electrode properties. The most common impurity of this kind is oxygen dissolved in the solution. Some electrodes, such as amalgam electrodes, are extremely sensitive to a trace of oxygen dissolved in the solution.
ZH: 有时，杂质反应的产物不溶于溶液，会沉积在电极上并覆盖电极表面，从而改变电极的性质。这类杂质中最常见的是溶解在溶液中的氧。某些电极 (如汞齐电极) 对溶液中痕量溶解氧极为敏感。

## [16]
EN: Some electrodes, such as the hydrogen electrode, need the catalytic action of a metal surface to establish equilibrium. If this catalyst is poisoned by impurities, the equilibrium state of the electrode cannot be attained.
ZH: 某些电极，如氢电极，需要金属表面的催化作用才能建立平衡。如果这种催化剂被杂质毒害，则无法达到电极的平衡状态。

## [17]
EN: 2. The impurities in the solution may change the activity of the reacting species. Some impurities have a strong tendency to form complexes with the reacting species in the solution, thus changing the electrode potential. The electrode potential in nonaqueous solutions can be affected seriously by the presence of even a trace of water.
ZH: 2. 溶液中的杂质可能改变反应物种的活度。某些杂质极易与溶液中的反应物种形成配合物，从而改变电极电位。在非水溶液中，即使存在痕量水也会严重影响电极电位。

## [18]
EN: 3. Impurities can change the properties of the electrolyte. Some electrodes are very sensitive to the pH of the solution. Impurities, such as carbon dioxide, in the solution can change the pH of the solution considerably if the solution is near neutral and unbuffered.
ZH: 3. 杂质能改变电解质的性质。一些电极对溶液的 pH 值非常敏感。如果溶液接近中性且未缓冲，溶液中的杂质 (如二氧化碳) 可显著改变溶液的 pH 值。

## [19]
EN: ## 5.2 EXPERIMENTAL FACTORS AFFECTING SELECTION OF REFERENCE ELECTRODES
ZH: ## 5.2 影响参比电极选择的实验因素

## [20]
EN: We mentioned in Section 5.1 that, theoretically, an electrode of the second kind with a large exchange current density is suitable as a reference electrode. Experimentally, a good reference electrode should be reproducible, constant in time, and easy to prepare. The reproducibility and stability of an electrode depend on the purity and sometimes on the surface condition of the metal. Discussion of the purification of chemicals is beyond the scope of this book, but the purity of materials is an important consideration. The common methods of treating a metal surface before it is used as an electrode are:
ZH: 我们在 5.1 节中提到，理论上，交换电流密度大的第二类电极适合用作参比电极。在实验上，好的参比电极应当能够重现、电位随时间恒定且易于制备。电极的重现性和稳定性取决于金属的纯度，有时还取决于金属的表面状态。化学品的提纯超出本书的范围，但材料纯度是一个重要的考虑因素。金属表面在用作电极之前，常用的处理方法如下：

## [21]
EN: 1. Clean and smooth the metal surface mechanically, either by polishing with sandpaper or by scraping.
ZH: 1. 用机械方法清洁并整平金属表面，即用砂纸打磨或刮擦。

## [22]
EN: 2. Smooth the metal surface by electrochemical polishing.
ZH: 2. 通过电化学抛光使金属表面平整。

## [23]
EN: 3. Clean the electrode surface by prepolarization.
ZH: 3. 通过预极化清洁电极表面。

## [24]
EN: The last method is very effective in removing any oxide layer.
ZH: 最后一种方法在去除氧化层方面非常有效。

## [25]
EN: To eliminate all the impurities from the solution and make the metal surface completely reproducible would require a large amount of work. Electrodes that are much less sensitive to impurities and metal surface condition are easier to prepare to obtain the same degree of accuracy and should be chosen as reference electrodes.
ZH: 要除去溶液中的所有杂质并使金属表面完全可重现，工作量极大。对杂质和金属表面状态不太敏感的电极，更容易制备到相同的准确度，因此应选作参比电极。

## [26]
EN: There is no definite rule about the selection of reference electrodes. A literature search is the best way to find a suitable reference electrode that has been used in the system of interest. In the literature, usually the method of preparation of the reference electrode is given, as well as its reproducibility and stability. If no suitable reference electrode can be found in the literature, the only way to obtain a good reference electrode is by trial and error. Even if the method of preparation of a reference electrode is given in the literature, the reference electrode should be tested before use; the simplest method is to put several electrodes prepared by the same method into the same solution with a different kind of reference electrode. The potential difference between the identical electrodes is a test of reproducibility; the potential difference between them and the different reference electrode as a function of time is a test of stability. The dependence of the behavior of the electrode on the metal surface can be detected in this way by measuring the potential difference between electrodes prepared by different methods.
ZH: 关于参比电极的选择并没有一定之规。查阅文献是找到已在所关注的体系中用过的合适参比电极的最佳途径。文献中通常给出参比电极的制备方法，以及其重现性和稳定性。如果文献中找不到合适的参比电极，那么获得良好参比电极的唯一办法就是反复试错。即使文献中给出了参比电极的制备方法，使用前也应对其进行检验：最简单的做法是把按同一方法制备的几支电极与另一类参比电极一同放入同一溶液中。这些相同电极之间的电位差可用于检验重现性；它们与该参比电极之间的电位差随时间的变化则用于检验稳定性。通过测量按不同方法制备的电极之间的电位差，还可以检知电极行为对金属表面的依赖程度。

## [27]
EN: Generally, a reference electrode should be selected that is reversible to one of the ions in the solution to avoid liquid junctions. However, such an electrode may be difficult to prepare, or unreproducible, or may not exist. Or the solution in question may be of such complex composition that simultaneous reactions are unavoidable. In such a case, a well-behaved reference electrode in its own solution must be connected to the solution in question by means of a liquid junction. The estimation of the resulting liquid-junction potentials then introduces less uncertainty than the use of an unreliable reference electrode.
ZH: 一般来说，应选择对溶液中某一离子可逆的参比电极，以避免液接。然而，这样的电极可能难以制备，或者无法重现，或者根本不存在。或者所讨论的溶液组成过于复杂，以致同时发生的反应不可避免。在这种情况下，必须把在其自身溶液中行为良好的参比电极通过液接与所讨论的溶液相连。此时，估算由此产生的液接电位所引入的不确定度，要比使用不可靠参比电极所带来的不确定度小。

## [28]
EN: ## 5.3 THE HYDROGEN ELECTRODE
ZH: ## 5.3 氢电极

## [29]
EN: Some reference electrodes commonly used in electrochemistry are introduced in this and the following three sections. It is not the purpose of these sections to present a complete process for preparing a reference electrode. These commonly used reference electrodes are used only as examples to show what important factors should be considered in the selection and preparation of reference electrodes. Therefore, the methods of purification of the chemicals and the structure of the cells, which are very important in experimental work, are not included.
ZH: 本节和以下三节介绍了电化学中常用的一些参比电极。这些节的目的不是展示制备参比电极的完整过程。这些常用的参比电极仅用作例子，以说明在选择和制备参比电极时应考虑哪些重要因素。因此，在实验工作中非常重要的化学物质的净化方法和电池结构没有包括在内。

## [30]
EN: The hydrogen electrode is the best reference electrode in aqueous solutions, not only because its potential is universally adopted as the primary standard with which all other electrodes are compared, but also because it is easy to prepare and capable of the highest degree of reproducibility. Another advantage of the hydrogen electrode is that it has a broad field of application. It can be used over large ranges of temperature, pressure, and pH and in many nonaqueous or partly aqueous solutions. The disadvantage of the hydrogen electrode is that its equilibrium depends on the catalytic activity of the metal surface. Thus, its reproducibility and stability are affected by the condition and the aging effect of the metal surface.
ZH: 氢电极是水溶液中最好的参比电极，这不仅因为它的电位被普遍用作与其他所有电极相比较的一级标准，而且因为它易于制备，并能达到最高程度的重现性。氢电极的另一个优点是适用范围广：它可在很宽的温度、压力和 pH 范围内使用，也可用于许多非水溶液或部分水溶液。氢电极的缺点是其平衡取决于金属表面的催化活性，因此其重现性和稳定性受金属表面状态及老化效应的影响。

## [31]
EN: The reaction mechanism of the hydrogen electrode is still not clear and free from arguments. However, one can see that, before they can undergo the electrochemical reaction, the hydrogen molecules dissolved in the solution must first dissociate into hydrogen atoms:
ZH: 氢电极的反应机理仍不十分清楚，也尚无定论。然而可以看出，溶解在溶液中的氢分子必须先解离为氢原子，然后才能进行电化学反应：

## [33]
EN: Since the dissociation reaction of hydrogen molecules has a very high activation energy comparable to the heat of dissociation ($431.8\,\text{kJ/mol}$), the equilibrium can be established only with the aid of a catalyst. Therefore, the metal phase in the hydrogen electrode not only conducts electrons but also acts as a catalyst.
ZH: 由于氢分子的解离反应活化能非常高，与解离热 ( $431.8\,\text{kJ/mol}$ ) 相当，因此只有借助催化剂才能建立平衡。所以，氢电极中的金属相不仅传导电子，还起催化剂的作用。

## [34]
EN: The general requirements for a good metal for the hydrogen electrode are summarized as follows:
ZH: 氢电极所用金属应满足的一般要求可归纳如下：

## [35]
EN: 1. The metal must be noble and must not itself react or dissolve in the solution.
ZH: 1. 金属必须是贵金属，且自身不能在溶液中发生反应或溶解。

## [36]
EN: 2. The metal must be a good catalyst for the hydrogen dissociation reaction; that is, the metal can adsorb hydrogen atoms on the surface but will not react with them to form a stable hydride.
ZH: 2. 金属必须是氢解离反应的良好催化剂；也就是说，金属能在其表面吸附氢原子，但不会与氢原子反应生成稳定的氢化物。

## [37]
EN: 3. The metal should not absorb the hydrogen atoms into its crystal lattice, or the equilibrium of the hydrogen electrode will be disturbed.
ZH: 3. 金属不应将氢原子吸收入其晶格，否则氢电极的平衡将受到扰动。

## [38]
EN: 4. The metal surface should be made by finely divided deposits. Because the catalytic activity of the metal surface is associated with crystal imperfections, the metal surface made by finely divided deposits increases not only the real surface area but also the active catalytic sites.
ZH: 4. 金属表面应由细分散的沉积物制得。由于金属表面的催化活性与晶体缺陷有关，由细分散沉积物制得的表面不仅增大了真实表面积，也增多了活性催化位点。

## [39]
EN: 5. In nonaqueous or partly aqueous solutions, the metal must not promote undesired nonelectrochemical hydrogenation reactions.
ZH: 5. 在非水或部分水溶液中，金属不得促进非期望的非电化学加氢反应。

## [40]
EN: Palladium is the best catalyst for the hydrogen dissociation reaction but is not suitable for the hydrogen electrode because a large amount of hydrogen atoms can penetrate into the metal phase; these hydrogen atoms then become inaccessible to the liquid phase, with which they are required to remain in equilibrium. A thin layer of palladium deposited on gold or platinum is satisfactory. Platinized platinum, because of its large surface area, although slightly permeable to hydrogen atoms, is the best metal for the hydrogen electrode. In those cases in which the presence of platinized platinum in the solution will promote some undesirable hydrogenation reactions in nonaqueous or partly aqueous solutions, bright platinum or gold can be used. The surface of bright platinum or gold should be activated by anodic treatment or by chemical treatment with strong oxidizing reagents, such as chromic acid or aqua regia. Transition metals are also suitable as catalysts for the hydrogen dissociation reaction because of their incompletely filled $d$ orbitals.
ZH: 钯是氢解离反应的最佳催化剂，但不适合用于氢电极，因为大量氢原子会渗入金属相，这些氢原子随后便无法再与液相接触，而它们本应与液相保持平衡。在金或铂上沉积一薄层钯即可满足要求。镀铂铂由于表面积大，虽然对氢原子略有渗透性，仍是用于氢电极的最佳金属。在溶液中存在镀铂铂会促使非水或部分水溶液中的某些不良氢化反应发生的场合，可改用亮铂或金。亮铂或金的表面应经阳极处理，或用强氧化剂 (如铬酸或王水) 进行化学处理而活化。过渡金属由于其 $d$ 轨道未完全充满，也适合作为氢解离反应的催化剂。

## [41]
EN: Some impurities carried by the hydrogen gas are undesirable and should be eliminated. Oxygen will participate in a corrosion reaction on the metal surface. This oxide reacts with the dissolved hydrogen and decreases the concentration of the dissolved hydrogen gas in the neighborhood of the electrode, thus making the potential of the hydrogen electrode shift to the positive side. However, oxygen can activate the catalytic activity of the metal and prolong the life of the electrode. Therefore, a trace of dissolved oxygen in the solution is desirable when a bright platinum or gold electrode is used. Carbon dioxide dissolved in the solution can change the pH of the solution. Other impurities, such as arsenic and sulfur compounds, can act as catalyst poisons and shorten the life of the electrode.
ZH: 氢气夹带的一些杂质是不希望的，应予以除去。氧会参与金属表面的腐蚀反应。生成的氧化物与溶解的氢反应，降低电极附近溶解氢的浓度，从而使氢电极的电位向正方向移动。然而，氧可以活化金属的催化活性，延长电极的寿命。因此，使用亮铂或金电极时，溶液中存在痕量溶解氧是有利的。溶解在溶液中的二氧化碳会改变溶液的 pH 值。其他杂质 (如砷和硫化合物) 会毒化催化剂，缩短电极的寿命。

## [42]
EN: Hydrogen gas directly generated by the electrolytic process is very pure but is unsuitable for hydrogen electrodes because it carries some solution and is not free of oxygen. Pure commercial hydrogen after deoxygenation and passing through a dust trap containing potassium hydroxide, which also serves as a carbon dioxide absorbent, is satisfactory. The most common deoxygenation process is to pass the hydrogen gas through a commercial deoxygenating cartridge containing platinum catalysts that are active at room temperature. The other method of deoxygenation is to pass the hydrogen gas through a clean vitreous silica tube containing hot reduced copper (450 to $700^\circ\text{C}$) or hot palladized or platinum asbestos ($200^\circ\text{C}$).
ZH: 由电解过程直接产生的氢气非常纯净，但不适合用于氢电极，因为它夹带部分溶液，且并非不含氧。纯的市售氢气经脱氧并通过装有氢氧化钾 (同时用作二氧化碳吸收剂) 的除尘阱后，即可满足要求。最常见的脱氧方法是让氢气通过装有在室温下即有活性的铂催化剂的市售脱氧筒。另一种脱氧方法是让氢气通过洁净的石英玻璃管，管内装有热的还原铜 (450 至 $700^\circ\text{C}$ ) 或热的载钯石棉或铂石棉 ( $200^\circ\text{C}$ )。

## [43]
EN: If rubber tubing is used for the connection, it should be pretreated by boiling in caustic soda solution, thoroughly washed, and then aged for 24 hours in hydrogen gas because sulfur compounds may come from the rubber tubing.
ZH: 如果使用橡胶管进行连接，应先在苛性钠溶液中煮沸，彻底清洗，然后在氢气中陈化 24 小时，因为硫化合物可能来自橡胶管。

## [44]
EN: To maintain a constant concentration of the electrolyte, the hydrogen gas should be presaturated with the solvent at the same vapor pressure as that of the electrolytic solution at the same temperature before it enters the cell.
ZH: 为保持电解质浓度恒定，氢气进入电池之前，应在与电解液相同温度下、以相同的蒸气压被溶剂预饱和。

## [45]
EN: The stability of hydrogen electrodes can be affected by the presence of impurities in three additional ways:
ZH: 杂质的存在可以通过三种额外方式影响氢电极的稳定性：

## [46]
EN: 1. The impurities themselves can be reduced by the dissolved hydrogen gas to form soluble products. This will seriously deplete the concentration of the molecular hydrogen in the solution, and the potential of the hydrogen electrode will be displaced positively. Dissolved oxygen gas, $CrO_{4}^{2-}$, and $Fe^{3+}$ all fall into this category.
ZH: 1. 杂质本身可以被溶解的氢气还原形成可溶性产物。这将严重耗尽溶液中分子氢的浓度，氢电极的电位将发生正向位移。溶解的氧气、 $CrO_{4}^{2-}$ 和 $Fe^{3+}$ 都属于这一类。

## [47]
EN: 2. Some cations of metals-such as silver, mercury, copper, and lead-can be reduced and deposit as solids, covering the electrode surface and changing the properties of the electrode.
ZH: 2. 某些金属的阳离子 (如银、汞、铜和铅) 可被还原并以固体形式沉积，覆盖电极表面并改变电极的性质。

## [48]
EN: 3. Impurities-such as arsenic and sulfur compounds and some organic compounds-can be adsorbed on the active centers of the metal surface and can poison the catalytic activity.
ZH: 3. 杂质——例如砷和硫化合物以及某些有机化合物——会吸附在金属表面的活性中心上，使催化活性中毒。

## [49]
EN: Even in the absence of impurities, the catalytic activity of the metal surface can be destroyed by the hydrogen poison, which means that the active centers on the metal surface are burned out by the combination reaction of the hydrogen atoms. Since the catalytic activity of the metal surface is associated with crystal imperfections, the active sites are in a higher energy state than the perfect crystal surface. With the help of a large amount of energy delivered by the combination reaction of hydrogen atoms, the active centers can return to the lower energy state (perfect crystal surface) and lose their catalytic activity. An aged or fatigued hydrogen electrode should be reactivated or replatinized before being used again.
ZH: 即使不存在杂质，金属表面的催化活性也可能因氢毒化而丧失，即金属表面的活性中心被氢原子的复合反应烧毁。由于金属表面的催化活性与晶体缺陷有关，活性位点处于比理想晶体表面更高的能量状态。借助氢原子复合反应释放的大量能量，活性中心可以回到较低的能量状态 (理想晶体表面)，从而失去催化活性。老化或疲劳的氢电极在再次使用之前应重新活化或重新镀铂。

## [50]
EN: In aqueous solutions, the hydrogen electrode can be used in a wide range of pH. It has been used in alkali hydroxide solutions up to a molality of $4\,\text{mol/kg}$ and in sulfuric acid solutions up to a molality of $17.5\,\text{mol/kg}$. However, it fails in neutral solutions in the absence of buffers. The hydrogen electrode potential is very sensitive to the pH. In neutral solutions with even a trace of current passed through the cell, the pH of the solution in the neighborhood of the electrode will change considerably.
ZH: 在水溶液中，氢电极可在很宽的 pH 范围内使用。它已用于质量摩尔浓度高达 $4\,\text{mol/kg}$ 的碱金属氢氧化物溶液和高达 $17.5\,\text{mol/kg}$ 的硫酸溶液中。然而，在没有缓冲物质的中性溶液中它会失效。氢电极电位对 pH 十分敏感。在中性溶液中，即使只有微量电流通过电池，电极附近溶液的 pH 也会发生显著变化。

## [51]
EN: The pressure of the hydrogen gas can be measured accurately with a barometer. However, in most cell designs, hydrogen gas is bubbled through the solution. Therefore, the effective pressure of the hydrogen gas should be used in potential calculations. For aqueous solutions, the effective pressure can be calculated from the empirical equation:
ZH: 氢气的压力可用气压计精确测量。然而，在大多数电池设计中，氢气是鼓泡通过溶液的。因此，在电位计算中应使用氢气的有效压力。对于水溶液，有效压力可由以下经验方程计算：

## [53]
EN: where $p_{bar}$ is the barometric pressure (mmHg), $p_{soln}$ is the vapor pressure of the solution (mmHg), and $h$ is the depth of immersion of the bubbler (mm). Recall that fugacities are to be used in potential calculations (see Problem 2.14).
ZH: 其中 $p_{bar}$ 是大气压力 (mmHg)，$p_{soln}$ 是溶液的蒸气压 (mmHg)，$h$ 是鼓泡器的浸没深度 (mm)。注意，电位计算中应使用逸度 (见习题 2.14)。

## [54]
EN: The hydrogen electrode can also be used in many nonaqueous and partly aqueous solutions, especially alcoholic solutions.
ZH: 氢电极也可用于许多非水溶液和部分水溶液，特别是醇类溶液。

## [55]
EN: ## 5.4 THE CALOMEL ELECTRODE AND OTHER MERCURY-MERCUROUS SALT ELECTRODES
ZH: ## 5.4 甘汞电极及其他汞-亚汞盐电极

## [56]
EN: Mercury is a noble liquid metal, easy to purify, with a completely reproducible surface. Therefore, it is considered to be the best electrode metal. Many mercurous salts have a very low solubility in water and are suitable for the preparation of an electrode of the second kind. However, these advantages of mercury-mercurous salt electrodes are offset by the fact that mercury has two valence states, and all mercurous salts can disproportionate. The calomel electrode ($Hg/Hg_{2}Cl_{2}$) is the most common of all the mercury-mercurous salt electrodes and is used as an example for the discussion in this section.
ZH: 汞是一种液态贵金属，易于提纯，其表面可以完全重现。因此，汞被认为是最好的电极金属。许多亚汞盐在水中的溶解度很低，适合用于制备第二类电极。然而，汞-亚汞盐电极的这些优点被以下事实所抵消：汞有两种价态，且所有亚汞盐都可能发生歧化。甘汞电极 ( $Hg/Hg_{2}Cl_{2}$ ) 是所有汞-亚汞盐电极中最常见的一种，本节即以它为例进行讨论。

## [57]
EN: The calomel electrode was first introduced by Ostwald in 1890. However, no reproducible potential could be obtained, except in saturated KCl solution, and it was rejected for a period of 20 years. In later studies, it was found that many precautions must be taken to obtain a reproducible calomel electrode, as summarized below.
ZH: 甘汞电极最早由 Ostwald 于 1890 年提出。然而，除在饱和 KCl 溶液中以外，当时无法获得可重现的电位，因此它在 20 年间被弃用。后来的研究发现，要获得可重现的甘汞电极必须采取许多预防措施，现归纳如下。

## [58]
EN: 1. Interaction between the calomel and the mercury surface. If calomel is added to mercury already covered by solution, no satisfactory reversibility can be obtained. If very finely divided calomel contacts the mercury surface in the dry state, it spreads rapidly, almost violently, over the whole surface and forms a pearly skin. This pearly skin is preserved after solution is added and gives a reproducible electrode. It is suggested that a calomel electrode prepared in this way has a monolayer of calomel molecules covering the mercury surface, with their chlorine atoms covalently bonded to the mercury surface. The calomel molecules act as a two-dimensional gas, free to move along the mercury surface and able to sustain fast exchange equilibria.
ZH: 1. 甘汞与汞表面之间的相互作用。若将甘汞加入已被溶液覆盖的汞中，则得不到令人满意的可逆性。若极细的甘汞在干燥状态下与汞表面接触，它会迅速、几乎猛烈地铺展到整个表面，形成一层珠光状薄膜。加入溶液后，这层珠光膜仍能保留，从而得到可重现的电极。据认为，以这种方式制备的甘汞电极，其汞表面覆盖着一层甘汞分子单层，分子的氯原子以共价键与汞表面结合。这些甘汞分子如同二维气体，可沿汞表面自由移动，并能维持快速的交换平衡。

## [59]
EN: To prepare a reproducible calomel electrode, the very finely divided calomel should first be mixed with mercury to form calomel-mercury paste; then this paste is added to the mercury surface in small amounts until the whole surface is covered with pearly calomel skin.
ZH: 为制备可重现的甘汞电极，应先将极细的甘汞与汞混合制成甘汞-汞糊，然后分批将此糊加入汞表面，直至整个表面覆盖上一层珠光状甘汞膜。

## [60]
EN: Excess calomel on the mercury surface segregates the solution on the mercury surface from the bulk of the solution. This magnifies the results of any residual nonequilibrium in the system and makes an untidy electrode. The potential is sensitive to movement and is generally unreproducible. A very thin layer of calomel covering the mercury surface is all that is required for a good calomel electrode.
ZH: 汞表面过量的甘汞会把汞表面的溶液与本体溶液隔离开。这会放大体系中任何残余非平衡的影响，并使电极变得不规整。其电位对移动敏感，通常难以重现。良好的甘汞电极只需要覆盖汞表面的一薄层甘汞。

## [61]
EN: It was found that the coarse size of calomel particles is not suitable for the calomel electrode.
ZH: 研究发现，颗粒粗大的甘汞不适合用于甘汞电极。

## [62]
EN: It causes a positive deviation of potential, slow to decay, and leads to erratic behavior. Very finely divided (0.1 to $0.5\,\text{\mum}$) calomel particles prepared by the chemical precipitation method are satisfactory. The calomel should be stored in a dark place with exclusion of moisture and air before use.
ZH: 它会使电位产生正偏差，且衰减缓慢，并导致行为不稳定。用化学沉淀法制得的细分散 (0.1 至 $0.5\,\text{\mum}$ ) 甘汞颗粒则令人满意。使用前，甘汞应储存在避光、隔绝水分和空气的地方。

## [63]
EN: 2. Wedge effect. Aqueous solutions can penetrate into the space between the mercury and the glass wall by capillary action, called the wedge effect. This will create a large area of thin liquid film contacting the mercury. The properties of this liquid film may not be the same as those in the bulk of the solution. Because of the large area, this thin liquid film can affect the behavior of the electrode seriously.
ZH: 2. 楔形效应。水溶液可借毛细作用渗入汞与玻璃壁之间的空隙，这一现象称为楔形效应。这会形成大面积的、与汞接触的薄液膜。该液膜的性质可能与本体溶液中的性质不同。由于面积很大，这种薄液膜会严重影响电极的行为。

## [64]
EN: The wedge effect can be eliminated by rendering the electrode vessel hydrophobic by treatment with a silicone preparation. Any platinum-glass seal should be avoided. The electric connection is formed by filling a capillary tube with mercury and making electric contact with a removable platinum wire in the remote end.
ZH: 用硅酮制剂处理使电极容器疏水，即可消除楔形效应。应避免采用任何铂-玻璃封接。电连接的做法是：在毛细管中充入汞，并与远端可拆卸的铂丝形成电接触。

## [65]
EN: 3. Dissolved oxygen. If the solution contains dissolved oxygen, a corrosion reaction will occur:
ZH: 3. 溶解氧。如果溶液中含有溶解氧，则会发生腐蚀反应：

## [67]
EN: shifting the potential positively toward that of the oxygen electrode. In addition, the reaction will result in a gradual change in the properties of the electrolytic solution in the neighborhood of the electrode. This reaction had been known for a long time, but it was thought to be of significant effect only in low concentrations of HCl. Later it was found that this reaction can affect the electrode potential seriously, not only in a high concentration of HCl solution but also in KCl solution.
ZH: 使电位向正方向移动，趋近氧电极的电位。此外，该反应还会使电极附近电解液的性质逐渐发生变化。这一反应早已为人所知，但过去认为它只在 HCl 浓度较低时才有显著影响。后来发现，该反应不仅在高浓度 HCl 溶液中，而且在 KCl 溶液中都会严重影响电极电位。

## [68]
EN: 4. Disproportionation reaction. Because of the two valency states of mercury, mercuric ions are produced by a disproportionation reaction. Mercuric ions have a tendency to form complexes.
ZH: 4. 歧化反应。由于汞具有两种价态，歧化反应会生成汞离子。汞离子倾向于形成络合物。

## [69]
EN: Consequently, two distinct potentials tend to result for the calomel electrode. When a half-cell ($Hg/Hg_{2}Cl_{2}/HCl$) is freshly set up, thermal and other equilibria (diffusion, adsorption, etc.) will be established at a normal rate; and the potential of the cell will level off to a value that is constant within 10 $\mu V$ over several hours. This is the potential corresponding to the metastable calomel electrode. In this case, the solution of the cell is still free from mercuric ions.
ZH: 因此，甘汞电极往往会出现两个不同的电位。当半电池 ( $Hg/Hg_{2}Cl_{2}/HCl$ ) 刚刚装配好时，热平衡及其他平衡 (扩散、吸附等) 会以正常速率建立；电池电位将趋于平稳，并在数小时内保持在 10 $\mu V$ 以内不变。这就是亚稳态甘汞电极所对应的电位。在这种情况下，电池中的溶液仍不含汞离子。

## [70]
EN: The potential of the metastable calomel electrode is not constant. It will increase to a higher value, corresponding to the potential of the stable calomel electrode, in which a complete equilibrium among mercury, calomel, and mercuric entities in the solution is established. The difference of the potential between these two calomel electrodes is as much as $0.24\,\text{mV}$ at $25^\circ\text{C}$.
ZH: 亚稳态甘汞电极的电位并不是恒定的。它会逐渐升高到较大的数值，即稳定甘汞电极的电位；此时溶液中的汞、甘汞与各种二价汞物种之间已建立完全平衡。这两种甘汞电极之间的电位差在 $25^\circ\text{C}$ 时高达 $0.24\,\text{mV}$。

## [71]
EN: The calomel electrode is best used in acid solution (HCl). The standard potential has been determined over a range of temperatures by a number of workers. Since nearly all potential measurements performed before 1922 were affected by dissolved oxygen, the standard potential of the calomel electrode is not determined without argument because of the limited amount of reliable experimental data.
ZH: 甘汞电极最宜用于酸性溶液 (HCl)。已有多位研究者在一定的温度范围内测定了其标准电位。由于 1922 年以前进行的电位测量几乎都受到溶解氧的影响，可靠的实验数据有限，因此甘汞电极的标准电位尚未有定论。

## [72]
EN: Due to the disproportionation reaction, two types of calomel electrodes have been distinguished. The metastable calomel electrode is satisfactory for isothermal measurements not extending over a long interval of time, applied to the low ranges of concentration and temperature ($c \leq$ $0.1\,\text{N}$; $t \leq$ $25^\circ\text{C}$). The stable calomel electrode is a very sluggish electrode, but its use is obligatory in the higher ranges of concentration and temperature in which, however, its useful life is limited.
ZH: 由于歧化反应，人们区分了两种甘汞电极。亚稳态甘汞电极适用于时间间隔不长的等温测量，并用于较低的浓度和温度范围 ( $c \leq$ $0.1\,\text{N}$ ; $t \leq$ $25^\circ\text{C}$ )。稳定甘汞电极的响应非常迟缓，但在较高的浓度和温度范围内必须使用它，不过此时其使用寿命有限。

## [73]
EN: The calomel electrode is also commonly used as a standard half-cell of fixed potential. In this case, concentrated neutral KCl solution is used rather than dilute HCl because it is very seldom that the fixed-potential half-cells are required to show a reproducibility better than $0.1\,\text{mV}$ and because the disproportionation reaction of the calomel and the oxidation reaction are much slower in concentrated neutral KCl solution.
ZH: 甘汞电极也常用作电位固定的标准半电池。此时使用浓的中性 KCl 溶液而非稀 HCl，因为固定电位的半电池很少要求其重复性优于 $0.1\,\text{mV}$，而且在浓中性 KCl 溶液中，甘汞的歧化反应和氧化反应都慢得多。

## [74]
EN: Among the mercurous salt electrodes, the mercury-mercurous sulfate electrode is second in popularity to the calomel electrode. It is, of course, reversible to sulfate ions. Because mercurous fluoride can be rapidly and completely hydrolyzed in aqueous solution, it is very seldom used as a reference electrode in aqueous solution. However, it has been used in some nonaqueous solvents, such as liquid hydrogen fluoride.
ZH: 在亚汞盐电极中，汞-硫酸亚汞电极的常用程度仅次于甘汞电极。当然，它对硫酸根离子是可逆的。由于氟化亚汞在水溶液中能迅速且完全水解，它很少用作水溶液中的参比电极。然而，它已被用于某些非水溶剂，如液态氟化氢。

## [75]
EN: The behavior of the mercury-mercurous bromide and iodide electrodes is similar to that of the calomel electrode. However, they have two disadvantages compared to the calomel electrode: They are more photosensitive, especially to ultraviolet light; and, while the solubility products decrease markedly in the order from chloride to bromide to iodide, the formation constants of the corresponding complex mercuric halides increase rapidly in the same order and progressively restrict the range of halide concentration in which potential measurements can usefully be made. Therefore, they are used only in special cases. Mercurous phosphate, iodate, and acetate have also been used as the bases of reference electrodes.
ZH: 汞-溴化亚汞电极和汞-碘化亚汞电极的行为与甘汞电极相似。然而，与甘汞电极相比它们有两个缺点：它们对光更敏感，尤其对紫外光；而且，虽然溶度积按氯化物、溴化物、碘化物的顺序显著降低，但相应络合卤化汞的形成常数却按同一顺序迅速增大，从而逐步限制了能够有效进行电位测量的卤化物浓度范围。因此，它们只在特殊情况下使用。磷酸亚汞、碘酸亚汞和乙酸亚汞也曾被用作参比电极的基底。

## [76]
EN: ## 5.5 THE MERCURY-MERCURIC OXIDE ELECTRODE
ZH: ## 5.5 汞-氧化汞电极

## [77]
EN: As the calomel electrode is commonly used in acid solutions, so the mercury-mercuric oxide electrode ($Hg/HgO/OH^{-}$) is commonly used in alkaline solutions. Since mercurous oxide does not exist, there is no disturbing effect due to a variable valence of the mercuric oxide. The formal acidic and basic dissociation constants of mercuric oxide have been estimated to be very small. It is more basic than acidic. Therefore, the usefulness of the mercury-mercuric oxide electrode is confined to alkaline solutions.
ZH: 正如甘汞电极通常用于酸性溶液，汞-氧化汞电极 ( $Hg/HgO/OH^{-}$ ) 通常用于碱性溶液。由于氧化亚汞并不存在，因此不存在由氧化汞变价引起的干扰效应。据估计，氧化汞的形式酸性解离常数和碱性解离常数都非常小，其碱性比酸性更强。因此，汞-氧化汞电极只适用于碱性溶液。

## [78]
EN: The mercury-mercuric oxide electrode has a relatively long life, is stable for several days, and is reproducible to better than \pm0.$1\,\text{mV}$. It is easy to prepare; no special precaution is needed if the chemicals are reasonably pure.
ZH: 汞-氧化汞电极的使用寿命相对较长，可在数天内保持稳定，且重复性优于 $\pm0.1\,\text{mV}$。它易于制备；只要所用试剂纯度尚可，就无需采取特别的预防措施。

## [79]
EN: The standard potential of the mercury-mercuric oxide electrode has been investigated intensively by many authors. All data agree within $0.4\,\text{mV}$, which indicates that the mercury-mercuric oxide electrode is well behaved.
ZH: 许多研究者对汞-氧化汞电极的标准电位进行了深入研究。所有数据在 $0.4\,\text{mV}$ 以内相互一致，表明汞-氧化汞电极的性能良好。

## [80]
EN: ## 5.6 SILVER-SILVER HALIDE ELECTRODES
ZH: ## 5.6 银-卤化银电极

## [81]
EN: Due to the low solubility of silver halides, silver-silver halide electrodes are electrodes of the second kind. Among them, the most common is the silver-silver chloride electrode $[Ag/AgCl(s)/Cl^{-}]$, which is reversible to the chloride ion. The relationship of its standard electrode potential to that of the silver electrode and the solubility product of silver chloride was treated in Problem 2.13.
ZH: 由于卤化银的溶解度很低，银-卤化银电极属于第二类电极。其中最常见的是银-氯化银电极 $[Ag/AgCl(s)/Cl^{-}]$ ，它对氯离子可逆。其标准电极电位与银电极的标准电极电位及氯化银溶度积之间的关系已在问题 2.13 中讨论。

## [82]
EN: The advantages of the silver-silver chloride electrodes are that they are small and compact, can be used in any orientation, and usually do not significantly contaminate any medium into which they are immersed. The disadvantage is that their thermodynamic properties depend on the physical properties of the solid phases, such as mechanical strain and crystal structure, and thus depend on the method of preparation.
ZH: 银-氯化银电极的优点是体积小、结构紧凑，可在任意方向使用，而且通常不会明显污染其所浸入的介质。其缺点是热力学性质取决于固相的物理性质，如机械应变和晶体结构，因而取决于制备方法。

## [83]
EN: There is still no method to prepare a perfect silver-silver halide electrode. Three methods are commonly used in experimental work:
ZH: 目前尚无法制备完美的银-卤化银电极。实验工作中常用三种方法：

## [84]
EN: 1. Electrolytic. Platinum metal is generally used as the electrode base on which a layer of silver is electrodeposited from a solution of $KAg(CN)_{2}$. After thorough washing, the silver-plated electrode is halidized anodically; in $0.1\,\text{N}$ HCl solution for a silver chloride electrode and, for silver bromide and silver iodide electrodes, in $0.1\,\text{N}$ KBr or KI solutions, sometimes made weakly acidic by adding the appropriate acid. About 10% of the silver is halidized. The reproducibility of silver-silver halide electrodes prepared by this method should be within \pm0.$02\,\text{mV}$.
ZH: 1. 电解法。通常以铂作电极基底，在其上从 $KAg(CN)_{2}$ 溶液中电沉积一层银。彻底清洗后，将镀银电极进行阳极卤化：对银-氯化银电极，在 $0.1\,\text{N}$ HCl 溶液中进行；对溴化银和碘化银电极，在 $0.1\,\text{N}$ KBr 或 KI 溶液中进行，有时加入相应的酸使溶液呈弱酸性。约 10% 的银被卤化。用这种方法制备的银-卤化银电极，其重复性应在 $\pm0.02\,\text{mV}$ 以内。

## [85]
EN: 2. Thermal. The thermal electrodes are prepared by the decomposition of a mixture of silver oxide and silver chlorate, bromate, or iodate, the proportion being approximately 90% silver oxide by weight. Conductance water is added to the mixture to form a smooth paste. A platinum wire spiral is covered with the paste, heated to the decomposition temperature of $650^\circ\text{C}$, and then slowly cooled to room temperature.
ZH: 2. 热分解法。热电极通过分解氧化银与氯酸银、溴酸银或碘酸银的混合物制得，其中氧化银的质量分数约为 90%。向混合物中加入电导水，调成均匀的糊状物。将糊状物涂覆在铂丝螺旋上，加热至 $650^\circ\text{C}$ 的分解温度，然后缓慢冷却至室温。

## [86]
EN: Silver iodide is sometimes used in the preparation of the silver-silver iodide electrodes (and heated with $Ag_{2}O$ to $450^\circ\text{C}$ for 10 to 15 minutes), and a mixture of silver oxide and silver perchlorate has also been used in the preparation of silver chloride electrodes.
ZH: 制备银-碘化银电极时有时使用碘化银 (并与 $Ag_{2}O$ 一起加热至 $450^\circ\text{C}$，保持 10 至 15 分钟)；氧化银与高氯酸银的混合物也曾用于制备氯化银电极。

## [87]
EN: The thermal silver-silver halide electrodes are less reliable than the electrolytic or thermal-electrolytic electrodes, probably because the surface condition of the latter types is more reproducible.
ZH: 热分解法制备的银-卤化银电极不如电解法或热电解法制备的电极可靠，可能是因为后两类电极的表面状态更易于重现。

## [88]
EN: 3. Thermal-electrolytic. By this method, silver is first prepared by decomposing silver oxide and then halidizing by the electrolytic process. The reproducibility of the silver-silver chloride electrode prepared by this method should be within $0.04\,\text{mV}$.
ZH: 3. 热电解法。此法先通过分解氧化银制得银，再用电解法进行卤化。用这种方法制备的银-氯化银电极，其重复性应在 $0.04\,\text{mV}$ 以内。

## [89]
EN: Several less common methods, which we shall not consider here, have also been used in the preparation of silver-silver halide electrodes.
ZH: 此外还有一些不太常用的方法用于制备银-卤化银电极，本文不予讨论。

## [90]
EN: The standard potential of the silver-silver chloride electrode has been thoroughly investigated from the cell
ZH: 银-氯化银电极的标准电位已用下述电池进行了详尽研究：

## [92]
EN: In the temperature range from 0 to $95^\circ\text{C}$, the results can be expressed as
ZH: 在 0 到 $95^\circ\text{C}$ 的温度范围内，结果可以表示为：

## [94]
EN: where $t$ is temperature ($^\circ$ C). The standard potentials of the silver bromide and silver iodide electrodes have also been investigated over a range of temperature, although that of the AgI electrode has been more difficult to establish by direct measurement because of experimental difficulties, such as the oxidation of the HI solution.
ZH: 其中 $t$ 为温度 ( $^\circ$ C)。溴化银和碘化银电极的标准电位也在一定温度范围内进行了研究，尽管 AgI 电极的标准电位由于实验困难 (如 HI 溶液的氧化) 而难以通过直接测量来确定。

## [95]
EN: Certain impurities, such as iodide and sulfide, can form silver salts with solubilities lower than that of silver chloride or silver bromide and can deposit on the electrode surface, thus changing the electrode potential. Even a trace of bromide in the solution will shift the potential of the silver-silver chloride electrode to the positive side. Oxygen dissolved in the electrolytic solutions can affect the behavior of the silver chloride and bromide electrodes if HCl or HBr is used as the electrolyte by means of the slow oxidation reaction:
ZH: 某些杂质，如碘化物和硫化物，能形成溶解度低于氯化银或溴化银的银盐，并沉积在电极表面，从而改变电极电位。即使溶液中只有痕量溴化物，也会使银-氯化银电极的电位向正方向移动。若以 HCl 或 HBr 作电解质，溶解于电解液中的氧会通过缓慢的氧化反应影响氯化银和溴化银电极的行为：

## [97]
EN: For the silver iodide electrode, a marked oxygen effect is noted in both neutral and acidic solutions.
ZH: 对于碘化银电极，在中性和酸性溶液中都观察到了显著的氧效应。

## [98]
EN: All silver-silver halide electrodes are subject to the aging effect. The potentials of the older electrodes are slightly positive relative to the new electrodes. This effect is always in the same direction and of the same order of magnitude, about $0.05\,\text{mV}$. The potential of a freshly prepared silver-silver halide electrode increases slowly and will reach a stable value. The period of the aging effect varies from a few minutes to 1 to 20 days. This effect has been attributed to a concentration polarization associated with the electrolytic halidization or the initial immersion of the electrode in the solution being investigated.
ZH: 所有银-卤化银电极都存在老化效应。较旧电极的电位相对于新电极略偏正。这种效应的方向始终相同，大小也相当，约为 $0.05\,\text{mV}$。新制备的银-卤化银电极的电位会缓慢升高，最终达到稳定值。老化期从几分钟到 1～20 天不等。这种效应被归因于与电解卤化过程或电极最初浸入所研究溶液有关的浓差极化。

## [99]
EN: Silver-silver halide electrodes are widely used in electrochemical measurements because they are compact and easy to set up. The most important application of the silver-silver chloride electrode is in the investigation of the thermodynamic properties of electrolytes, such as the standard electrode potential and the activity coefficients. Silver-silver halide electrodes can also be applied in nonaqueous solutions. However, this application is limited by the strong tendency for complex formation of the silver ion, which will greatly increase the solubility of the silver halides. Silver chloride electrodes have important applications in the investigation of the behavior of biological membranes.
ZH: 银-卤化银电极因结构紧凑、易于装配而广泛用于电化学测量。银-氯化银电极最重要的应用是研究电解质的热力学性质，如标准电极电位和活度系数。银-卤化银电极也可用于非水溶液，但这种应用受限于银离子强烈的络合倾向，因为络合会大大增大卤化银的溶解度。氯化银电极在生物膜行为的研究中有重要应用。

## [100]
EN: ## 5.7 POTENTIALS RELATIVE TO A GIVEN REFERENCE ELECTRODE
ZH: ## 5.7 相对于给定参比电极的电位

## [101]
EN: Not infrequently one encounters in the literature a set of potentials of various electrodes, in various solutions, referred to a given reference electrode, for example, to a normal calomel electrode in KCl. It is usually noted that these potentials are corrected for liquid-junction potentials, whatever that might mean. Let us inquire into what quantity is tabulated, and why such a tabulation might be useful.
ZH: 在文献中，我们常常会遇到各种电极在各种溶液中相对于某一给定参比电极的一组电位，例如相对于 KCl 中的当量甘汞电极。文献中通常会注明这些电位已对液接电位作过修正，不管这句话究竟指什么。我们不妨考察一下表中列出的究竟是哪一个量，以及这样的列表为何可能有用。

## [102]
EN: Let $U'$ be “the potential of a given electrode relative to a normal calomel electrode in KCl, corrected for liquid-junction potentials.” The half-cell of interest is
ZH: 设 $U'$ 为 “给定电极相对于 KCl 中当量甘汞电极的电位，经液接电位校正”。感兴趣的半电池是

## [104]
EN: If $U'$ is to be a thermodynamic quantity of interest, it must assess the electrical state of electrode $\beta$ relative to solution $\delta$ since these are the only relevant phases.
ZH: 若 $U'$ 要成为人们所关注的热力学量，它就必须表征电极 $\beta$ 相对于溶液 $\delta$ 的电学状态，因为只有这两个相是相关的。

## [105]
EN: We should want $U'$ to be a thermodynamic quantity since we should have measured the potential $U$ relative to a well-defined electrode appropriate to the system; for example,
ZH: 我们希望 $U'$ 是一个热力学量，因为 $U$ 本应是相对于一个适用于该体系的、定义明确的电极测得的；例如，

## [107]
EN: and the introduction of any liquid-junction potential in the conversion to $U'$ would obviate such a useful measurement. The note, corrected for liquid-junction potentials, is a further hint that a thermodynamic quantity is intended, although it may also give the erroneous impression that a liquid junction was involved in the measurement.
ZH: 而在转换为 $U'$ 时引入任何液接电位，都会使这种有用的测量失去意义。“经液接电位校正”这一注释进一步暗示所要给出的是一个热力学量，尽管它也可能使人误以为测量中涉及了液接。

## [108]
EN: By these arguments we are led to the conclusion that $U'$ is given by
ZH: 通过这些论证，我们得出结论， $U'$ 由

## [110]
EN: where $\Phi$ is the quasi-electrostatic potential relative to some ionic species $n$. (The outer potential $\Phi$ might have been intended, but then $U'$ would be a nonthermodynamic quantity.) It seems logical that ion $n$ should be either $Cl^{-}$ or $K^{+}$ since these ions are in the statement of the reference electrode (normal calomel electrode in KCl). The chloride ion is the more likely candidate since the calomel electrode responds to this ion.
ZH: 其中 $\Phi$ 是相对于某种离子 $n$ 的准静电位。(也许本意是指外电位 $\Phi$，但那样 $U'$ 就会成为非热力学量。) 由于这两种离子都出现在参比电极 (KCl 中的当量甘汞电极) 的表述中，因此 $n$ 取 $Cl^{-}$ 或 $K^{+}$ 似乎是合理的。氯离子是更可能的选择，因为甘汞电极对该离子有响应。

## [111]
EN: In seeking the value of the constant in equation 5.10, we are led next to conclude that $U'$ is the potential of the system
ZH: 为求方程 5.10 中该常数的值，我们进一步得出结论： $U'$ 是下述系统的电位

## [113]
EN: The dashed line does not denote a junction region. Instead, we make the (perhaps imaginary) requirement that the electrical states of solutions $\lambda$ and $\delta$ are related by
ZH: 虚线并不表示接界区域。相反，我们提出一个 (可能只是想象中的) 要求，即溶液 $\lambda$ 与 $\delta$ 的电学状态满足下述关系：

## [115]
EN: The potential of this system is thus given by
ZH: 因此，该系统的电位由

## [117]
EN: Since phases $\phi$ and $\epsilon$ are pure phases, we thus determine that the constant in equation 5.10 is
ZH: 由于相 $\phi$ 和 $\epsilon$ 是纯相，因此我们确定方程 5.10 中的常数为

## [119]
EN: where $c_{Cl^{-}}^{\lambda} = 1\,\text{mol}$/liter.
ZH: 其中 $c_{Cl^{-}}^{\lambda} = 1\,\text{mol}$ /L。

## [120]
EN: Note that the electrode $\beta$ could be a reversible electrode at equilibrium, an ideally polarizable electrode (see Section 7.1), an irreversible electrode, or an electrode undergoing one or more electrode reactions without affecting the above arguments. Similarly, the solution $\delta$ could be of any composition.
ZH: 请注意，电极 $\beta$ 可以是平衡状态下的可逆电极、理想极化电极 (见第 7.1 节)、不可逆电极，或者经历一个或多个电极反应而不影响上述论点的电极。类似地，溶液 $\delta$ 可以具有任何组成。

## [121]
EN: Now consider explicitly system 5.9, for which the potential $U$ is given by
ZH: 现在具体考虑系统 5.9，其电位 $U$ 由

## [123]
EN: Hence, the difference is
ZH: 因此，两者之差为

## [125]
EN: The conversion from the measured value of $U$ to the desired value of $U'$ is, thus, very simple in this case.
ZH: 因此，在这种情况下，由测量值 $U$ 换算为所需的 $U'$ 非常简单。

## [126]
EN: Now let us take solution $\delta$ to be $0.1\,\text{N}$ $Na_{2}SO_{4}$ and let us suppose that $U$ is measured relative to a lead-lead sulfate electrode; that is, $U$ is now the potential of the system
ZH: 现在取溶液 $\delta$ 为 $0.1\,\text{N}$ $Na_{2}SO_{4}$ ，并设 $U$ 是相对于铅-硫酸铅电极测得的；也就是说， $U$ 现在是下述系统的电位：

## [128]
EN: that is,
ZH: 也就是，

## [130]
EN: The difference between $U$ and $U'$ is now given by
ZH: 此时 $U$ 与 $U'$ 之差由

## [132]
EN: Substitution of equation 3.19 for $\mu_{SO_{4}^{2-}}^{\delta}$ gives
ZH: 将方程 3.19 代入 $\mu_{SO_{4}^{2-}}^{\delta}$ ，得到

## [134]
EN: For standard electrode potentials referred to the hydrogen electrode, we have for the lead sulfate electrode (Table 2.2)
ZH: 对于以氢电极为参比的标准电极电位，硫酸铅电极的数值为 (表 2.2)

## [137]
EN: and for the calomel electrode (Table 2.3)
ZH: 对于甘汞电极 (表 2.3)

## [140]
EN: Since (see equation 2.20)
ZH: 因为 (见方程 2.20)

## [142]
EN: equation 5.20 becomes
ZH: 方程 5.20 变成

## [144]
EN: Because of the conventions that have been adopted in establishing Tables 2.2 and 2.3, $\rho_{0}$, the density of the pure solvent, should be expressed in $g/cm^{3}$ and the concentrations $c_{i}$, should be expressed in mol/liter.
ZH: 由于建立表 2.2 和表 2.3 时所采用的惯例，纯溶剂的密度 $\rho_{0}$ 应以 $g/cm^{3}$ 表示，浓度 $c_{i}$ 应以 mol/l 表示。

## [145]
EN: We now need the activity coefficient of sulfate ions relative to chloride ions in the $0.1\,\text{N}$ $Na_{2}SO_{4}$ solution $\delta$. It should be emphasized that this is a thermodynamic quantity despite the fact that no chloride ions exist in this solution. Let us use Guggenheim’s expression for multicomponent solutions (see Section 4.5) as written on a concentration scale (see Problem 4.4):
ZH: 我们现在需要 $0.1\,\text{N}$ $Na_{2}SO_{4}$ 溶液 $\delta$ 中硫酸根离子相对于氯离子的活度系数。需要强调的是，尽管该溶液中并不存在氯离子，这个量仍然是热力学量。我们采用 Guggenheim 给出的多组分溶液表达式，该式以浓度标度写出 (见第 4.5 节；另见问题 4.4)：

## [147]
EN: where $I'$ is given by equation 4.22 and $\alpha'$ is given by equation 4.25 or Table 4.1. See Problem 4.4 for the relationship of $\beta'$ to $\beta$. Then
ZH: 其中 $I'$ 由方程 4.22 给出， $\alpha'$ 由方程 4.25 或表 4.1 给出。关于 $\beta'$ 与 $\beta$ 的关系，请参见问题 4.4。然后

## [149]
EN: The calculation of the potential $U'$ from the measured potential $U$ is somewhat complicated in this case, but it introduces no nonthermodynamic concepts.
ZH: 在这种情况下，从实测电位 $U$ 计算电位 $U'$ 有些复杂，但它没有引入非热力学概念。

## [150]
EN: Finally, suppose that the potential $U^{''}$ of the cell with liquid junction
ZH: 最后，假设具有液接的电池的电位 $U^{''}$

## [152]
EN: has been measured. How should we obtain U'? The potential $U^{''}$ is given by
ZH: 已经测量了。我们应如何得到 U'？电位 $U^{''}$ 由

## [154]
EN: Hence,
ZH: 因此，

## [156]
EN: Thus, we must obtain an estimate of the liquid-junction potential $\Phi^{\delta} - \Phi^{\kappa}$ between solutions $\delta$ and $\kappa$, which is beyond the scope of the present chapter. For the last term, $c_{Cl^{-}}^{\kappa} = 0.1\,\text{N}$ and $c_{Cl^{-}}^{\lambda} = 1\,\text{N}$.
ZH: 因此，我们必须获得 $\delta$ 和 $\kappa$ 溶液之间液接电位 $\Phi^{\delta} - \Phi^{\kappa}$ 的估计值，这超出了本章的范围。对于最后一项， $c_{Cl^{-}}^{\kappa} = 0.1\,\text{N}$ 和 $c_{Cl^{-}}^{\lambda} = 1\,\text{N}$ 。

## [157]
EN: If solution $\kappa$ had been a $1\,\text{N}$ KCl solution, that is, the left electrode in cell 5.29 were a normal calomel electrode in KCl, then the last term in equation 5.31 would be zero, but we would instead have to estimate $\Phi^{\delta} - \Phi^{\kappa}$ for the junction between $1\,\text{N}$ KCl and 0.l $N$ NaCl.
ZH: 如果 $\kappa$ 溶液是 $1\,\text{N}$ KCl 溶液，也就是说，电池 5.29 中的左电极是 KCl 中的当量甘汞电极，那么方程 5.31 中的最后一项将为零，但我们必须估计 $1\,\text{N}$ KCl 与 0.l $N$ NaCl 之间的液接电位 $\Phi^{\delta} - \Phi^{\kappa}$。

## [158]
EN: The result in equation 5.31 can be applied to the case where solution $\delta$ is different, say $0.1\,\text{N}$ $Na_{2}SO_{4}$. One still has to estimate the liquid-junction potential $\Phi^{\delta} - \Phi^{\kappa}$ , referred to the chloride ion.
ZH: 方程 5.31 中的结果可以应用于溶液 $\delta$ 不同的情况，例如 $0.1\,\text{N}$ $Na_{2}SO_{4}$ 。我们仍然需要估计以氯离子为基准的液接电位 $\Phi^{\delta} - \Phi^{\kappa}$ 。

## [159]
EN: These examples make it clear that $U'$ represents a thermodynamic quantity. A correction for liquid-junction potentials is necessary only if a measurement was made on a cell with liquid junction; and the correction concerns the junction in that cell, which may not involve normal KCl at all. The examples also show that the definition of $U'$ could involve a normal calomel electrode in NaCl without changing the numerical values.
ZH: 这些例子清楚地表明， $U'$ 代表一个热力学量。只有在具有液接的电池上进行测量时，才需要对液接电位进行校正；而且校正所涉及的是该电池中的液接界，其中可能完全不涉及当量 KCl。这些例子还表明， $U'$ 的定义可以涉及 NaCl 中的当量甘汞电极，而不改变数值。

## [160]
EN: One may well ask why he or she should use potentials relative to a normal calomel electrode in KCl. Why not use a mercury-mercuric oxide electrode for solutions of KOH, a lead-lead sulfate electrode for solutions of $Na_{2}SO_{4}$, and a calomel electrode in NaCl for solutions of NaCl, always letting the electrolyte concentration in the reference electrode be the same as in the solution of interest? In at least two cases, some insight into the physical situation is afforded by the use of one given reference electrode. First, electrocapillary curves coincide on the negative branch plotted against $U'$ (see Figure 7.12), indicating that cations are not specifically adsorbed at a mercury-solution interface. Second, anodic current densities in a metal dissolution reaction are relatively independent of solution composition when plotted against $U'$ but not when plotted against, say, the surface overpotential $\eta_{s}$, which involves a shift of the equilibrium potential with the reactant concentration.
ZH: 人们不禁要问：为什么要使用相对于 KCl 中当量甘汞电极的电位呢？为什么不使用汞-氧化汞电极测量 KOH 溶液、使用铅-硫酸铅电极测量 $Na_{2}SO_{4}$ 溶液、使用 NaCl 中的甘汞电极测量 NaCl 溶液，并始终使参比电极中的电解质浓度与被测溶液中的相同呢？至少在两种情况下，使用同一种给定的参比电极有助于加深对物理情况的认识。第一，以 $U'$ 为横坐标绘制时，电毛细曲线在负分支上重合（见图 7.12），表明阳离子在汞-溶液界面上未发生特性吸附。第二，以 $U'$ 为横坐标绘制时，金属溶解反应的阳极电流密度相对独立于溶液组成；而以表面过电位 $\eta_{s}$ 为横坐标绘制时则并非如此，因为后者涉及平衡电位随反应物浓度的移动。

## [161]
EN: ## NOTATION
ZH: ## 符号说明

## [162]
EN: - a mean diameter of ions, $\text{cm}$
ZH: - a 离子的平均直径， $\text{cm}$

## [163]
EN: - $a_{i}^{\theta}$ property expressing secondary reference state, $\text{liter/mol}$
ZH: - $a_{i}^{\theta}$ 表示二级参考态的性质， $\text{liter/mol}$

## [164]
EN: - $B'$ Debye-Hückel parameter, $(liter/mol)^{1/2}/nm$
ZH: - $B'$ Debye-Hückel 参数， $(liter/mol)^{1/2}/nm$

## [165]
EN: - $c_{i}$ molar concentration of species $i$, $\text{mol/liter}$
ZH: - $c_{i}$ 物种 $i$ 的摩尔浓度， $\text{mol/liter}$

## [166]
EN: - $f_{i}$ molar activity coefficient of species $i$
ZH: - $f_{i}$ 物种 $i$ 的摩尔活度系数

## [167]
EN: - $F$ Faraday’s constant, 96,$487\,\text{C}$/mol
ZH: - $F$ 法拉第常数，96, $487\,\text{C}$/mol

## [168]
EN: - $h$ depth of immersion of bubbler, $\text{mm}$
ZH: - $h$ 起泡器的浸入深度， $\text{mm}$

## [169]
EN: - $i$ current density, $A/cm^{2}$
ZH: - $i$ 电流密度， $A/cm^{2}$

## [170]
EN: - $i_{0}$ exchange current density, $A/cm^{2}$
ZH: - $i_{0}$ 交换电流密度， $A/cm^{2}$

## [171]
EN: - $I'$ molar ionic strength, $\text{mol/liter}$
ZH: - $I'$ 摩尔离子强度， $\text{mol/liter}$

## [172]
EN: - $p$ pressure, $\text{mmHg}$
ZH: - $p$ 压力， $\text{mmHg}$

## [173]
EN: - $p_{i}$ partial pressure or fugacity of species $i$, $\text{mmHg}$
ZH: - $p_{i}$ 物种 $i$ 的分压或逸度， $\text{mmHg}$

## [174]
EN: - $R$ universal gas constant, $8.3143\,\text{J/mol}$\cdot $K$
ZH: - $R$ 通用气体常数， $8.3143\,\text{J/mol}$ \cdot $K$

## [175]
EN: - $T$ absolute temperature, $K$
ZH: - $T$ 绝对温度， $K$

## [176]
EN: - $U$ open-circuit cell potential, $V$
ZH: - $U$ 开路电池电位， $V$

## [177]
EN: - $U'$ electrode potential relative to a given reference electrode, $V$
ZH: - $U'$ 相对于给定参比电极的电极电位， $V$

## [178]
EN: - $U^{''}$ electrode potential measured with a liquid junction present, $V$
ZH: - $U^{''}$ 有液接存在时测得的电极电位， $V$

## [179]
EN: - $U^{\theta}$ standard electrode potential, $V$
ZH: - $U^{\theta}$ 标准电极电位， $V$

## [180]
EN: - $z_{i}$ charge number of species $i$
ZH: - $z_{i}$ 物种 $i$ 的电荷数

## [181]
EN: - $\alpha_{a}, \alpha_{c}$ transfer coefficients
ZH: - $\alpha_{a}, \alpha_{c}$ 传递系数

## [182]
EN: - $\alpha'$ Debye-Hückel constant, $(liter/mol)^{1/2}$
ZH: - $\alpha'$ Debye-Hückel 常数， $(liter/mol)^{1/2}$

## [183]
EN: - $\beta_{i,j}'$ coefficient for ion-ion specific interactions, $\text{liter/mol}$
ZH: - $\beta_{i,j}'$ 离子-离子特定相互作用的系数， $\text{liter/mol}$

## [184]
EN: - $\eta_{s}$ surface overpotential, $V$
ZH: - $\eta_{s}$ 表面过电位， $V$

## [185]
EN: - $\lambda_{i}^{\theta}$ property expressing secondary reference state, $\text{kg/mol}$
ZH: - $\lambda_{i}^{\theta}$ 表示二级参考态的性质， $\text{kg/mol}$

## [186]
EN: - $\mu_{i}$ chemical or electrochemical potential of species $i$, $\text{J/mol}$
ZH: - $\mu_{i}$ 物种 $i$ 的化学势或电化学势， $\text{J/mol}$

## [187]
EN: - $\rho_{o}$ density of pure solvent, $g/cm^{3}$
ZH: - $\rho_{o}$ 纯溶剂密度， $g/cm^{3}$

## [188]
EN: - $\Phi$ electric potential, $V$
ZH: - $\Phi$ 电位， $V$

## [189]
EN: ## REFERENCES
ZH: ## 参考文献
