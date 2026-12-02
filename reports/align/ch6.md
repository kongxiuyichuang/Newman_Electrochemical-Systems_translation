# ch6: EN/ZH aligned prose blocks. Key = ZH block index. "EN: (unaligned)" means no reliable EN match; review against the English chapter file.

## [0]
EN: # Chapter 6: Potentials of Cells with Junctions
ZH: # 第 6 章：含液接界的电池电位

## [1]
EN: POTENTIALS OF CELLS WITH JUNCTIONS In this chapter, we build on the material developed in Chapter 2, on thermodynamics in terms of electrochemical potentials. Numerical values of cell potentials can now be calculated from standard electrode potentials, ionic concentrations, and methods for estimating activity coefficients and liquid-junction potentials.
ZH: 本章以第 2 章中按电化学势表述的热力学内容为基础展开。现在可以根据标准电极电位、离子浓度以及估算活度系数和液接电位的方法计算电池电位的数值。

## [2]
EN: Taylor[1] showed clearly that the problems of measuring liquid-junction potentials and individual ionic activity coefficients are inexorably tied up with each other. Also of interest here is the work of MacInnes,[2] Wagner,[3] and Smyrl and Newman.[4]
ZH: Taylor[1] 明确指出，测量液接电位与测定单个离子的活度系数这两个问题密不可分。此外，MacInnes[2]、Wagner[3] 以及 Smyrl 和 Newman[4] 的工作也值得关注。

## [3]
EN: ## 6.1 NERNST EQUATION
ZH: ## 6.1 Nernst 方程

## [4]
EN: The Nernst equation was defined at the end of Section 2.7. We can state here a more definite procedure for arriving at the appropriate form of the Nernst equation for a particular cell. We use cell 2.114 as an example.
ZH: Nernst 方程已在第 2.7 节末尾定义。这里可以给出一个更明确的方法，以得到特定电池所适用的 Nernst 方程形式。我们以电池 2.114 为例。

## [5]
EN: 1. Write down the expression for the cell potential using chemical potentials and electrochemical potentials as indicated in Chapter 2. For cell 2.114, this is given by equation 2.115:
ZH: 1. 按第 2 章所述，用化学势和电化学势写出电池电位的表达式。对于电池 2.114，该式由方程 2.115 给出：

## [7]
EN: 2. Use equation 3.19 to express the electrochemical potentials of ions in solution. For gaseous components, use the fugacity as outlined in Problem 2.14. For the chemical potentials of pure phases, replace the superscript with 0. For alloys, use the expression for the activity, for example, equation 2.43. For equation 2.115, we now have
ZH: 2. 用方程 3.19 表示溶液中离子的电化学势。对于气态组分，采用习题 2.14 中所述的逸度。对于纯相的化学势，将其上标换为 0。对于合金，采用活度的表达式，例如方程 2.43。对于方程 2.115，现在有

## [9]
EN: where the chloride ion has been chosen as species $n$ in using equation 3.19.
ZH: 其中在使用方程 3.19 时，氯离子被选作物种 $n$。

## [10]
EN: 3. Identify the standard cell potential, using equation 2.20 where necessary. Equation 6.2 becomes
ZH: 3. 必要时用方程 2.20 确定标准电池电位。方程 6.2 变为

## [12]
EN: where $FU^{\theta}$ corresponds to entry 7 in Table 2.2.
ZH: 其中 $FU^{\theta}$ 对应于表 2.2 中的条目 7。

## [13]
EN: 4. Set all ionic activity coefficients equal to 1, and neglect any difference in quasi-electrostatic potential between points in the solution. Equation 6.3 becomes
ZH: 4. 令所有离子的活度系数均为 1，并忽略溶液中各点之间准静电位的差异。方程 6.3 变为

## [15]
EN: The potential difference $\Phi^{\delta} - \Phi^{\beta}$ in equations 6.2 and 6.3 can be called a liquid-junction potential. These quasi-electrostatic potentials are referred to the chloride ion. The ionic activity coefficients always appear in the equation in a manner that compensates for the arbitrary choice of species $n$. In writing the Nernst equation, both the liquid-junction potential and the ionic activity coefficients are discarded. It would be somewhat inconsistent to retain one but not the other in view of their dependence upon the choice of species $n$.
ZH: 方程 6.2 和 6.3 中的电位差 $\Phi^{\delta} - \Phi^{\beta}$ 可称为液接电位。这些准静电位以氯离子为参考。离子活度系数在方程中出现的方式，总能补偿物种 $n$ 的任意选取。在写出 Nernst 方程时，液接电位和离子活度系数都被舍弃。鉴于二者都依赖于物种 $n$ 的选择，只保留其中一个而不保留另一个，未免不够自洽。

## [16]
EN: The rest of this chapter provides a basis for assessing the error involved in the Nernst equation. We can assert at the outset that we should rather seek other approximations for the cells of Section 2.6, involving a single electrolyte of varying concentration.
ZH: 本章其余部分为评估 Nernst 方程所涉及的误差提供依据。一开始就可以断言：对于第 2.6 节中浓度变化的单一电解质电池，更应当另寻其他近似处理。

## [17]
EN: ## 6.2 TYPES OF LIQUID JUNCTIONS
ZH: ## 6.2 液接界的类型

## [18]
EN: The potentials of cells with liquid junctions are assessed, using equation 2.68 to evaluate the variation of the electrochemical potential of an ion in the junction region. As already noted in Chapter 2, the integration of this equation requires a knowledge of the concentration profiles except in the simple case of a two-component solution, an electrolyte and a solvent or two electrolytes with a common ion in a fused salt. Consequently, we discuss first the popular models of liquid junctions.
ZH: 含液接界的电池电位，是通过用方程 2.68 求结区中某一离子电化学势的变化来评估的。正如第 2 章已经指出的，除两组分溶液（一种电解质和一种溶剂）、或熔盐中具有共同离子的两种电解质这类简单情形外，对该方程积分都需要知道浓度分布。因此，我们先讨论几种常用的液接界模型。

## [19]
EN: 1. Free-diffusion junction. At time zero, the two solutions are brought into contact to form an initially sharp boundary in a long, vertical tube. The solutions are then allowed to diffuse into each other, and the thickness of the region of varying concentration increases with the square root of time. Even if the transport properties are concentration dependent and the activity coefficients are not unity, the potential of a cell containing such a junction should be independent of time.
ZH: 1. 自由扩散结。在零时刻使两种溶液接触，在长的垂直管中形成初始的陡峭边界。随后两种溶液相互扩散，浓度变化区的厚度随时间的平方根增大。即使输运性质随浓度变化、活度系数不为 1，含这种结的电池的电位仍应与时间无关。

## [20]
EN: 2. Restricted-diffusion junction. The concentration profiles are allowed to reach a steady state by one-dimensional diffusion in the region between $x = 0$ and $x = L$, in the absence of convection.
ZH: 2. 受限扩散结。在无对流的情况下，使浓度分布在 $x = 0$ 与 $x = L$ 之间的区域内通过一维扩散达到稳态。

## [21]
EN: The composition at $x = 0$ is that of one solution and, at $x = L$, that of the other solution. The potential of a cell containing such a junction is independent of $L$ (as well as time). The condition of no convection is usually not specified (i.e., zero solvent velocity or zero mass-average velocity, etc.).
ZH: $x = 0$ 处的组成是一种溶液的组成，$x = L$ 处的组成则是另一种溶液的组成。含这种结的电池的电位与 $L$（以及时间）无关。通常并不具体指明无对流的条件（即溶剂速度为零或质量平均速度为零等）。

## [22]
EN: 3. Continuous-mixture junction. At all points in the junction, the concentrations (excluding, we suppose, that of the solvent) are assumed to be linear combinations of those of the solutions at the ends of the junction. This assumption obviates the problem of calculating the concentration profiles by the laws of diffusion.
ZH: 3. 连续混合结。假定结内各点的浓度（我们设想不包括溶剂的浓度）是结两端溶液相应浓度的线性组合。这一假设免去了用扩散定律计算浓度分布的麻烦。

## [23]
EN: 4. Flowing junction. In some experiments, the solutions are brought together and allowed to flow side by side for some distance. It is sometimes supposed that observed potentials should approximate those given by a free-diffusion boundary.
ZH: 4. 流动结。在某些实验中，将两种溶液汇合，使其并排流动一段距离。有时认为，测得的电位应接近自由扩散边界给出的电位。

## [24]
EN: 5. Electrode of the second kind. To these we add the region of varying composition produced when a sparingly soluble salt is brought into contact with a solution containing a common ion. We might use a model similar to the free-diffusion junction if we imagine the salt to be introduced at the bottom of a vertical tube containing the solution. The sparingly soluble salt will then diffuse up the tube, and the concentration at the bottom will be governed by the solubility product.
ZH: 5. 第二类电极。此外还要考虑难溶盐与含共同离子的溶液接触时形成的组成变化区。如果设想把盐置于盛有该溶液的垂直管底部，就可以采用类似于自由扩散结的模型。于是难溶盐将沿管向上扩散，底部的浓度由溶度积决定。

## [25]
EN: ## 6.3 FORMULAS FOR LIQUID-JUNCTION POTENTIALS
ZH: ## 6.3 液接电位的计算公式

## [26]
EN: Substitution of equation 3.19 into equation 2.66 yields (see equation 12.49)
ZH: 将方程 3.19 代入方程 2.66，得到（见方程 12.49）

## [28]
EN: where $\Phi$ is the quasi-electrostatic potential referred to species $n$. Integration of this equation across the junction region in the absence of current is the basis of the calculation of liquid-junction potentials.
ZH: 其中 $\Phi$ 是以物种 $n$ 为参考的准静电位。在无电流的情况下，将该方程沿结区积分，是计算液接电位的基础。

## [29]
EN: For solutions so dilute that the activity coefficients can be ignored, it becomes immaterial which species is chosen for species $n$. In these dilute solutions, we can use equation 11.9 to express the transference numbers, with the result that
ZH: 对于稀到可以忽略活度系数的溶液，选哪一种离子作物种 $n$ 已无关紧要。在这类稀溶液中，可用方程 11.9 表示迁移数，结果得到

## [31]
EN: where $u_{i}$ is the mobility of species $i$.
ZH: 其中 $u_{i}$ 是物种 $i$ 的迁移率。

## [32]
EN: It is now a relatively simple matter to perform the integration for the continuous-mixture junction, where the concentrations are given by
ZH: 对于连续混合结，积分现已相当简单，其中浓度由下式给出

## [34]
EN: and where $\xi$ varies from 0 in solution II to 1 in solution $I$. Equation 6.6, in the absence of current, becomes
ZH: 其中 $\xi$ 在溶液 II 中为 0，在溶液 $I$ 中为 1。在无电流的情况下，方程 6.6 变为

## [36]
EN: where
ZH: 式中

## [38]
EN: Integration gives
ZH: 积分给出

## [40]
EN: This is the Henderson formula[5,6] for the junction potential of a continuous-mixture junction, valid under the conditions cited in its derivation. Because of its simplicity, it is useful for estimating liquid-junction potentials. The ionic mobilities $u_{i}$ in A and $B$ can be replaced by the ionic diffusion coefficients $D_{i}$ (see Table 11.1).
ZH: 这就是连续混合结液接电位的 Henderson 公式 [5,6]，在其推导所引用的条件下成立。由于其形式简单，该式可用于估算液接电位。A 和 $B$ 中的离子迁移率 $u_{i}$ 可用离子扩散系数 $D_{i}$ 代替（见表 11.1）。

## [41]
EN: Planck[7,8] has obtained an implicit expression for the liquid-junction potential for the restricted-diffusion junction for univalent ions where activity coefficients can be ignored. MacInnes[2] has reproduced the derivation of Planck’s formula.
ZH: Planck[7,8] 得到了活度系数可以忽略时单价离子在受限扩散结中液接电位的隐式表达式。MacInnes[2] 复现了 Planck 公式的推导。

## [42]
EN: The Goldman[9] constant-field equation for liquid-junction potentials is popular among biologists. Although its basis has been justifiably criticized,[10] it predicts values that are in reasonable accord with those obtained by other methods.
ZH: Goldman[9] 关于液接电位的恒定场方程在生物学家中颇受欢迎。尽管其基础受到了有理由的批评 [10]，但其预测值与其他方法所得的值仍相当吻合。

## [43]
EN: ## 6.4 DETERMINATION OF CONCENTRATION PROFILES
ZH: ## 6.4 浓度分布的确定

## [44]
EN: The concentration profiles in the junction region are governed by the laws of diffusion in cases 1, 2, and 5 of Section 6.2, the free-diffusion and restricted-diffusion junctions and the electrode of the second kind. The transport laws are developed in Section 11.1 for dilute solutions and in Section 12.1 for concentrated solutions. We treat solutions so dilute that we can neglect the interaction of the diffusing species with the other components except the solvent. The appropriate form of the diffusion law is developed in Section 11.9 (see also Section 12.5 and Ref. [4]). However, the activity coefficients are not assumed to be unity. Instead, Guggenheim’s expression for dilute solutions of several electrolytes is used (see Section 4.5 and Problem 4.4).
ZH: 对于第 6.2 节的情形 1、2 和 5（即自由扩散结、受限扩散结和第二类电极），液接界区的浓度分布由扩散定律决定。输运定律在第 11.1 节（稀溶液）和第 12.1 节（浓溶液）中导出。我们处理的溶液足够稀，可以忽略扩散组分与除溶剂以外其他组分的相互作用。扩散定律的适当形式在第 11.9 节中导出（另见第 12.5 节和文献 [4]）。不过，这里并不假定活度系数为 1，而是采用 Guggenheim 关于含多种电解质的稀溶液的表达式（见第 4.5 节和习题 4.4）。

## [45]
EN: To determine the concentration profiles in liquid junctions, then, involves solving the diffusion equation 11.72 or 12.29 in conjunction with the first equation of Problem 4.4 and with the material-balance equation 11.3, the electroneutrality equation 11.4, and the condition of zero current.
ZH: 因此，要确定液接界中的浓度分布，需要求解扩散方程 11.72 或 12.29，并结合习题 4.4 的第一个方程以及物料衡算方程 11.3、电中性方程 11.4 和零电流条件。

## [46]
EN: This problem can be solved numerically for the various models of liquid junction. In the case of restricted diffusion, the equations are already ordinary differential equations. For free diffusion and for an electrode of the second kind, the similarity transformation Y $=$ y/√t reduces the problem to ordinary differential equations. These coupled, nonlinear, ordinary differential equations can be solved readily by the method outlined in Appendix C. The equations can be linearized about a trial solution, producing a series of coupled, linear differential equations. In finite-difference form, these give coupled, tridiagonal matrices that can be solved on a digital computer. The nonlinear problem can then be solved by iteration.
ZH: 对于液接界的各种模型，这一问题都可用数值方法求解。就受限扩散而言，方程本身已是常微分方程。对于自由扩散和第二类电极，相似变换 Y $=$ y/√t 可把问题化为常微分方程。这些耦合的非线性常微分方程，可用附录 C 所述方法方便地求解：先把方程围绕某一试探解线性化，得到一系列耦合的线性微分方程；写成有限差分形式后，这些方程给出可在数字计算机上求解的耦合三对角矩阵，然后再通过迭代求解该非线性问题。

## [47]
EN: ## 6.5 NUMERICAL RESULTS
ZH: ## 6.5 数值计算结果

## [48]
EN: We present here calculated[4] values of the liquid-junction potential $\Delta\Phi$ for the several models (Section 6.2) for the junctions between solutions of various compositions. No detailed concentration profiles will be given since the potentials of cells with liquid junctions can be calculated directly from the tabulated values of $\Delta\Phi$, without further reference to the concentration profiles, as indicated in the next section. The tabulation of the values of $\Delta\Phi$, rather than the potentials of complete cells, is convenient because these values relate to the junction itself, whereas more than one combination of electrodes is possible for a given junction. In addition to $\Delta\Phi$, only thermodynamic data are needed to calculate potentials of complete cells, as the entire effect of the transport phenomena is included in $\Delta\Phi$.
ZH: 下面给出几种模型（第 6.2 节）下不同组成溶液之间液接界的液接电位 $\Delta\Phi$ 的计算值 [4]。这里不列出详细的浓度分布，因为如下一节所述，含液接界的电池电位可直接由 $\Delta\Phi$ 的表列值算出，无需再涉及浓度分布。将 $\Delta\Phi$ 的值（而不是整电池的电位）列成表更为方便，因为这些值只与液接界本身有关，而对同一液接界可以有多种电极组合。除 $\Delta\Phi$ 外，计算整电池的电位只需热力学数据，因为输运现象的全部影响已包含在 $\Delta\Phi$ 中。

## [49]
EN: The value of $\Delta\Phi$ depends on the choice of the reference ion $n$. In each case, this is the last ion for a given junction in the tables. For infinitely dilute solutions, $\Delta\Phi$ becomes independent of this choice and, furthermore, depends only on the ratios of concentrations of the ions in the end solutions. Solutions of zero ionic strength ($f_{i} = 1$) are indicated by an asterisk, but the concentrations are given nonzero values so that these ratios will be clear. These junctions also provide a basis for comparison with more concentrated solutions, to indicate the effect of the activity coefficients.
ZH: $\Delta\Phi$ 的值取决于参考离子 $n$ 的选择。在表中，每种情形下它都是给定结的最后一个离子。对于无限稀释的溶液，$\Delta\Phi$ 与该选择无关，而且只取决于两端溶液中离子的浓度比。零离子强度的溶液（$f_{i} = 1$）用星号标出，但所列浓度取非零值，以便清楚地显示这些浓度比。这些结也为与更浓溶液的比较提供了基准，可显示活度系数的影响。

## [50]
EN: (unaligned)
ZH: 表 6.1 给出了连续混合接界、受限扩散接界与自由扩散接界的 $\Delta\Phi$ 值。表 6.2 给出了第二类电极的 $\Delta\Phi$ 值：其中 AgCl 的溶度积为 $10^{-10}(mol/liter)^{2}$，它向各种浓度的盐酸溶液中扩散。对于离子强度为零的溶液，连续混合接界与受限扩散接界的 $\Delta\Phi$ 值……

## [59]
EN: junctions agree with the values calculated from the formulas of Henderson and Planck, respectively (see Section 6.3). In Figure 6.1 are presented the results of more extensive calculations on the HCl-KCl junction. Some of the results in Table 6.2 have already been presented in Table 2.1 and discussed in connection with the errors in an electrode of the second kind in very dilute solutions. Table 6.2 shows that only a small part of the error is a “liquid-junction potential.”
ZH: 对于零离子强度的溶液，连续混合结与受限扩散结的值分别与 Henderson 公式和 Planck 公式算出的结果相符（见第 6.3 节）。图 6.1 给出了对 HCl-KCl 结所作更广泛计算的结果。表 6.2 中的部分结果已见于表 2.1，并曾在讨论第二类电极在极稀溶液中的误差时涉及。表 6.2 表明，该误差中只有一小部分属于“液接电位”。

## [61]
EN: The only junction for which our calculations can be compared with other calculations and with experimental results is the $0.1\,\text{M}$ HCl-$0.1\,\text{M}$ KCl junction. MacInnes and Longsworth[16] have made calculations for this junction of the free-diffusion type and reported a value of $28.19\,\text{mV}$ to compare with $27.31\,\text{mV}$ of the present study. Spiro[17] has discussed cells with liquid junctions, including salt bridges, for junctions of constant ionic strength across the junction and of the continuous-mixture type and has included activity-coefficient corrections. For this HCl-KCl junction, Spiro calculated $29.07\,\text{mV}$, and we calculate $27.47\,\text{mV}$. The experimental results are given in Table 6.1. For further discussion of these comparisons, see Ref. [4].
ZH: 我们的计算能够与其他计算及实验结果相比较的液接界只有一个，即 $0.1\,\text{M}$ HCl-$0.1\,\text{M}$ KCl 结。MacInnes 和 Longsworth[16] 对自由扩散型的该结作了计算，报告值为 $28.19\,\text{mV}$，可与本研究的 $27.31\,\text{mV}$ 相比。Spiro[17] 讨论了含液接界的电池（包括盐桥），所针对的是跨结离子强度恒定的结与连续混合型结，并计入了活度系数校正。对于该 HCl-KCl 结，Spiro 算得 $29.07\,\text{mV}$，我们算得 $27.47\,\text{mV}$。实验结果列于表 6.1。关于这些比较的进一步讨论，见文献 [4]。

## [62]
EN: ## 6.6 CELLS WITH LIQUID JUNCTION
ZH: ## 6.6 含液接界的电池

## [63]
EN: Once the concentration profiles are known for a liquid-junction region, it is then possible to calculate the effect of the nonuniform composition on the cell potential. The procedure involves first the treatment of electrode equilibria. This allows the expression of the cell potential in terms of a difference in the electrochemical potential of ions in the solutions adjacent to the two electrodes (see Chapter 2). The evaluation of this difference involves the integration of equation 2.68 across the junction region. Alternatively, one can proceed as in Section 6.1 to obtain an expression involving the liquid-junction potential, which has been evaluated in the course of determining the concentration profiles.
ZH: 一旦知道了液接界的浓度分布，就可以计算组成不均匀对电池电位的影响。该过程首先处理电极平衡，由此可用两电极相邻溶液中离子电化学势之差表示电池电位（见第 2 章）。求此差值需在液接界区对方程 2.68 积分。也可以按第 6.1 节的做法，得到含液接电位的表达式，而该液接电位已在确定浓度分布的过程中求出。

## [64]
EN: For the cells of Section 2.6, involving a single electrolyte of varying concentration, one should proceed directly with the evaluation of the integral since transference numbers and activity coefficients are usually known accurately for solutions of a single electrolyte and the cell potential does not depend on the method of forming the junction.
ZH: 对于第 2.6 节中涉及浓度变化的单一电解质的电池，应直接计算该积分，因为单一电解质溶液的迁移数和活度系数通常已知得相当准确，而且电池电位与液接界的形成方式无关。

## [65]
EN: For cell 2.114, involving a junction between perchloric acid and a sodium chloride solution, the cell potential was expressed in Section 6.1 as
ZH: 对于电池 2.114，它涉及高氯酸溶液与氯化钠溶液之间的液接界，其电池电位在第 6.1 节中表示为

## [67]
EN: where $FU^{\theta}$ corresponds to entry 7 in Table 2.2 and $\Phi$ is referred to the chloride ion. In this case, it is particularly convenient to use the quasi-electrostatic potential since it is no longer necessary to select an intermediate solution in the junction (see equation 2.116). Evaluation of the terms in equation 6.11 for $c_{HClO_{4}}^{\beta} = 0.05\,\text{M}$ and $c_{NaCl}^{\delta} = 0.1\,\text{M}$ and a fugacity of hydrogen of $1\,\text{bar}$ gives
ZH: 其中 $FU^{\theta}$ 对应于表 2.2 中的条目 7，$\Phi$ 以氯离子为参考。此时使用准静电位尤为方便，因为无须在结内选取中间溶液（见方程 2.116）。取 $c_{HClO_{4}}^{\beta} = 0.05\,\text{M}$、$c_{NaCl}^{\delta} = 0.1\,\text{M}$，并取氢逸度为 $1\,\text{bar}$，对方程 6.11 中各项求值，得到

## [69]
EN: where the term 0.0281 corresponds to the continuous-mixture junction in Table 6.1.
ZH: 其中 0.0281 一项对应于表 6.1 中的连续混合结。

## [70]
EN: A salt bridge is often used to separate two electrolytic solutions, and sometimes the stated purpose is “to eliminate liquid-junction potentials.” We should now be in a position to evaluate whether this purpose is achieved, if we could define the liquid-junction potential that is supposed to be eliminated. (Recall that the definition in Section 6.1 depends on the choice of the reference species $n.$) Such a salt bridge might be
ZH: 盐桥常用于隔开两种电解质溶液，有时给出的目的是“消除液接电位”。如果能够界定所要消除的液接电位，现在就有条件判断这一目的是否达到。（回想一下，第 6.1 节中的定义取决于参考物种 $n.$ 的选取。）这样的盐桥可以是

## [72]
EN: It seems clear that the salt bridge does not make the value of $\mu_{Cl^{-}}$ equal in the two hydrochloric acid solutions. The value of $\Delta\Phi$ (referred to the chloride ion) for this combination of junctions is $5.78\,\text{mV}$ if the junctions are of the continuous-mixture type. This can be compared with the value $\Delta\Phi = 10.31\,\text{mV}$ for a single, direct junction between 0.1 and $0.2\,\text{M}$ HCl solutions.
ZH: 显然，盐桥并不能使两种盐酸溶液中 $\mu_{Cl^{-}}$ 的值相等。若各结均为连续混合型，则这一结组合的 $\Delta\Phi$（以氯离子为参考）为 $5.78\,\text{mV}$；这可以与 0.1 和 $0.2\,\text{M}$ HCl 溶液之间单一直接液接界的值 $\Delta\Phi = 10.31\,\text{mV}$ 相比较。

## [73]
EN: If the transference numbers of KCl were equal to 0.5 and if departures of activity coefficients from unity could be ignored, the liquid-junction potential of the combination of two junctions of the salt bridge should decrease as the concentration of KCl increases. If one insists on using salt bridges, one might consider as an alternative the series of junctions
ZH: 如果 KCl 的迁移数等于 0.5，且可以忽略活度系数对 1 的偏离，则盐桥两个结组合的液接电位应随 KCl 浓度增大而减小。如果一定要使用盐桥，也可以考虑改用下列一组结

## [75]
EN: for which $\Delta\Phi = 1.24\,\text{mV}$ and for which the value of $\Delta\Phi$ would approach zero as all the concentrations were reduced in proportion if the transference numbers of KCl were 0.5.
ZH: 对于这一组结，$\Delta\Phi = 1.24\,\text{mV}$；并且，若 KCl 的迁移数为 0.5，则当所有浓度按比例降低时，$\Delta\Phi$ 的值将趋近于零。

## [76]
EN: ## 6.7 ERROR IN THE NERNST EQUATION
ZH: ## 6.7 Nernst 方程的误差

## [77]
EN: The approximations made in the Nernst equation are to ignore liquid-junction potentials and to ignore the activity coefficients of ionic species in solution. Table 6.1 gives an idea of the range of magnitude of liquid-junction potentials. In the example treated in equation 6.11, the activity-coefficient term amounts to $10\,\text{mV}$, and the liquid-junction potential amounts to $28\,\text{mV}$.
ZH: Nernst 方程所作的近似，是忽略液接电位、并忽略溶液中离子的活度系数。表 6.1 可以大致反映液接电位的量级范围。在方程 6.11 所处理的例子中，活度系数项达 $10\,\text{mV}$，液接电位达 $28\,\text{mV}$。

## [78]
EN: Before one can decide whether it is more serious to neglect activity coefficients or liquid-junction potentials, one should inquire into the effect of using different species for the reference species $n$. The effect, of course, cancels if both activity coefficients and liquid-junction potentials are retained. For the junction between solutions $\delta$ and $\epsilon$, this difference can be expressed as
ZH: 在判断忽略活度系数与忽略液接电位哪一个更严重之前，应当先考察选用不同物种作为参考物种 $n$ 的影响。当然，如果活度系数和液接电位都保留，这一影响就会抵消。对于溶液 $\delta$ 与 $\epsilon$ 之间的液接界，此差值可表示为

## [80]
EN: where the species chosen for $n$ is denoted by a subscript on the quasi-electrostatic potential. The activity coefficients can be evaluated by the formalism of Problem 4.4.
ZH: 其中所选作 $n$ 的物种由准静电位的下标标出。活度系数可用习题 4.4 的形式体系计算。

## [81]
EN: For the junction $\epsilon \delta$ $0.1\,\text{N}$ KCl $0.1\,\text{N}$ HCl, we have
ZH: 对于结 $\epsilon \delta$ $0.1\,\text{N}$ KCl $0.1\,\text{N}$ HCl，我们有

## [83]
EN: and
ZH: 和

## [85]
EN: For the junction $\epsilon \delta$ $0.2\,\text{N}$ KCl $0.1\,\text{N}$ HCl, we have
ZH: 对于结 $\epsilon \delta$ $0.2\,\text{N}$ KCl $0.1\,\text{N}$ HCl，我们有

## [87]
EN: and
ZH: 和

## [89]
EN: For the junction $\epsilon \delta$ $0.1\,\text{N}$ KCl $0.05\,\text{N}$ $KNO_{3}$, $0.05\,\text{N}$ KCl, we have
ZH: 对于结 $\epsilon \delta$ $0.1\,\text{N}$ KCl、$0.05\,\text{N}$ $KNO_{3}$、$0.05\,\text{N}$ KCl，我们有

## [91]
EN: and
ZH: 和

## [93]
EN: These examples show that liquid-junction potentials can be uncertain by several millivolts, depending on which species is selected for ion $n$, and this uncertainty can be as large as the magnitude of $\Delta\Phi$ itself in some cases.
ZH: 这些例子表明，液接电位可能有几 mV 的不确定度，取决于为离子 $n$ 选取的是哪种物种；在某些情况下，这一不确定度甚至可与 $\Delta\Phi$ 本身的大小相当。

## [94]
EN: Next, let us analyze the cell $\alpha \beta \delta$ transition $\epsilon \chi \alpha'$
ZH: 下面分析电池 $\alpha \beta \delta$ 过渡区 $\epsilon \chi \alpha'$。

## [96]
EN: in which $KNO_{3}$ is present throughout the cell at the same concentration. The transition region contains concentration gradients of both $LiNO_{3}$ and $AgNO_{3}$. (Compare with cell 2.108.) The cell potential can be expressed as
ZH: 其中 $KNO_{3}$ 以同一浓度存在于整个电池中。过渡区含有 $LiNO_{3}$ 和 $AgNO_{3}$ 的浓度梯度。（可与电池 2.108 比较。）电池电位可表示为

## [98]
EN: or
ZH: 或者

## [100]
EN: where $\Phi$ is referred to the potassium ion and
ZH: 其中 $\Phi$ 以钾离子为参考，且

## [102]
EN: and
ZH: 和

## [104]
EN: The activity-coefficient term in equation 6.24 can be expressed as
ZH: 方程 6.24 中的活度系数项可表示为

## [106]
EN: Evaluation for $c_{KNO_{3}} = 0.1\,\text{M}$, $c_{AgNO_{3}}^{\epsilon} = 0.01\,\text{M}$, and $c_{LiNO_{3}}^{\delta} = 0.01\,\text{M}$ gives a contribution to $U$ of -$2.0\,\text{mV}$ from the activity-coefficient term and a contribution of -$0.47\,\text{mV}$ from the liquid-junction potential. In this case, the Nernst equation is seen to be fairly accurate, the error from the activity coefficients being somewhat larger than the error from the liquid-junction potential.
ZH: 对 $c_{KNO_{3}} = 0.1\,\text{M}$ 、 $c_{AgNO_{3}}^{\epsilon} = 0.01\,\text{M}$ 和 $c_{LiNO_{3}}^{\delta} = 0.01\,\text{M}$ 进行计算，得到活度系数项对 $U$ 的贡献为 -$2.0\,\text{mV}$ ，液接电位的贡献为 -$0.47\,\text{mV}$ 。可见此时 Nernst 方程相当准确，只是由活度系数引起的误差略大于由液接电位引起的误差。

## [107]
EN: If we adopt the condition
ZH: 若取如下条件

## [109]
EN: then the expression for the cell potential becomes
ZH: 则电池电位的表达式变为

## [111]
EN: Thus, the measured cell potential should be a linear function of $c_{NO_{3}^{-}}$ . As $c_{NO_{3}^{-}} \rightarrow 0$, the standard cell potential can be determined from the intercept. It would not be necessary to extrapolate to the low concentrations necessary for cells without transference. Thus, a cell with a supporting electrolyte throughout, although it is not useful for determining activity coefficients, can be useful for determining standard cell potentials.
ZH: 因此，测得的电池电位应是 $c_{NO_{3}^{-}}$ 的线性函数。当 $c_{NO_{3}^{-}} \rightarrow 0$ 时，由截距即可确定标准电池电位。也就不必外推到无迁移电池所必需的低浓度。所以，全程含有支持电解质的电池虽然无助于测定活度系数，却可用于测定标准电池电位。

## [112]
EN: ## 6.8 POTENTIALS ACROSS MEMBRANES
ZH: ## 6.8 跨膜电位

## [113]
EN: In many cells of interest, a membrane forms all or part of the junction region. Equation 2.66 can still be used to assess variations of electrochemical potentials across the membrane, although there may be some uncertainty about the values of the transference numbers in the region where the chemical potentials vary.
ZH: 在许多实际关注的电池中，膜构成接界区的全部或一部分。方程 2.66 仍可用于评估跨膜的电化学势变化，尽管在化学势发生变化的区域，迁移数的数值可能存在一定的不确定性。

## [114]
EN: Membranes can belong to four classes. Some are relatively inert, electrically, such as cellulose acetate membranes used to desalt water by reverse osmosis. A porous glass disk could be in this class. Ion-exchange membranes have charged groups bonded to the membrane matrix.[18] Consequently, they tend to exclude co-ion of the same charge as the bound charge. Thus, the transference numbers of anions are small in a cation-exchange resin. Such membranes are used to desalt water by electrodialysis. The third class includes glass, ceramics, and solid electrolytes.[19,20] A glass membrane in which the transference number for hydrogen ions is one in the region where the chemical potentials vary is used to form an electrode that is, in essence, reversible to the hydrogen ion just like the hydrogen electrode. Such electrodes are used in the measurement of pH since they are more convenient than hydrogen electrodes. Biological membranes[21,22] constitute an interesting class that has been the subject of extensive investigation to determine how living cells transport material and operate to create nerve impulses.
ZH: 膜可分为四类。有些膜在电学上相对惰性，例如用于反渗透脱盐的醋酸纤维素膜，多孔玻璃圆盘也可归入这一类。离子交换膜的带电基团键合在膜基质上。[18] 因此，它们倾向于排斥与固定电荷同号的同离子。所以，在阳离子交换树脂中，阴离子的迁移数很小。这类膜用于电渗析脱盐。第三类包括玻璃、陶瓷和固体电解质。[19,20] 在化学势变化的区域氢离子迁移数为 1 的玻璃膜，可用来构成一种电极，该电极实质上与氢电极一样对氢离子可逆。由于比氢电极方便，这类电极被用于 pH 的测量。生物膜[21,22] 构成有趣的一类，人们已对其进行了广泛研究，以弄清活细胞如何输运物质、又如何工作而产生神经冲动。

## [115]
EN: ## 6.9 CHARGED MEMBRANES IMMERSED IN AN ELECTROLYTIC SOLUTION
ZH: ## 6.9 浸没于电解质溶液中的荷电膜

## [116]
EN: Ion-exchange and fuel cell membranes are often polymeric in nature with ions of fixed charge covalently bound to the polymer chains. The simplest manifestation is a physically or chemically crosslinked polymer; the crosslinks prevent the membrane from dissolving when it is immersed in an electrolyte. Such a membrane immersed in an electrolytic solution is shown in Figure 6.2. At equilibrium, thermodynamics dictates the extent to which the membrane (the polymer could be of any shape, e.g., beads) soaks up the solvent and the ions. The electrolytic solution is labeled $s$, and the polymeric membrane phase is labeled $m$. For concreteness, we assume that the bound ions are negatively charged with charge number $z_{-}^{b}$, and the concentration of the bound ions in the equilibrated membrane is $c_{-}^{b}$. The membrane is electrically neutral, and it contains positively charged counterions with charge number $z_{+}$. The electrolytic solution contains positively charged ions that are identical to those in the membrane. If this were not the case, and if the electrolyte is in large excess, ion exchange will occur, and the majority of the ions in both phases will be the same. The negatively charged ions in the solution have a charge number, $z_{-}$.
ZH: 离子交换膜和燃料电池膜通常本质上是聚合物，其固定电荷的离子与聚合物链共价结合。最简单的形式是物理或化学交联的聚合物；交联可防止膜浸入电解质时溶解。图 6.2 示出了浸入电解质溶液中的这种膜。平衡时，热力学决定膜吸收溶剂和离子的程度（聚合物可以是任意形状，例如珠粒）。电解质溶液记为 $s$ ，聚合物膜相记为 $m$ 。为明确起见，我们设固定离子带负电，其电荷数为 $z_{-}^{b}$ ，平衡膜中固定离子的浓度为 $c_{-}^{b}$ 。膜是电中性的，其中含有带正电的反离子，其电荷数为 $z_{+}$ 。电解质溶液中带正电的离子与膜中的相同。若情况并非如此，且电解质大量过量，则会发生离子交换，两相中的大部分离子将相同。溶液中带负电的离子，其电荷数为 $z_{-}$ 。

## [118]
EN: At equilibrium, the chemical potential of each mobile species in the two phases is equal.
ZH: 在平衡状态下，两个相中每种移动物种的化学势是相等的。

## [120]
EN: where $i$ refers to the species (solvent [e.g., water] and the mobile positive and negative ions). For simplicity, we ignore the solvent, and examine only the consequences of ionic equilibria. This is often referred to as the Donnan equilibrium. We take the positive ion to define the quasi-electrostatic potential, $\Phi^{m}$ and $\Phi^{s}$ of both phases. From equation 3.18
ZH: 其中 $i$ 指物种（溶剂［例如水］以及可移动的正、负离子）。为简单起见，忽略溶剂，只考察离子平衡的后果。这通常称为唐南平衡。我们以正离子为参考来定义两相的准静电位 $\Phi^{m}$ 和 $\Phi^{s}$ 。由方程 3.18

## [122]
EN: and
ZH: 和

## [124]
EN: where $c_{+}$ is the concentration of positive ions in the solution. For simplicity, the symbols without superscript refer to the solution. Then the electrochemical potential of the mobile negative ion, which is the same ion in both phases, is given by equation 3.19,
ZH: 其中 $c_{+}$ 是溶液中正离子的浓度。为简单起见，不带上下标的符号均指溶液相。可移动的负离子在两相中是同一种离子，其电化学势由方程 3.19 给出，

## [126]
EN: and
ZH: 和

## [128]
EN: where the superscript $\theta$ implies the secondary reference state. We use the same secondary reference states to define the chemical potential in both phases.
ZH: 其中上标 $\theta$ 表示二级参考态。我们使用相同的二级参考态来定义两相的化学势。

## [129]
EN: Equations 6.31 and 6.32 give
ZH: 方程 6.31 和 6.32 给出

## [131]
EN: The same secondary reference state eliminates the terms involving them when equations 6.33 and 6.34 are substituted into equation 6.30. Equations 6.30, 6.33, and 6.34 then give
ZH: 将方程 6.33 和 6.34 代入方程 6.30 时，正是由于采用了相同的二级参考态，涉及它们的各项才被消去。于是方程 6.30、6.33 和 6.34 给出

## [133]
EN: Elimination of the potential difference between equations 6.35 and 6.36 gives
ZH: 消去方程 6.35 和 6.36 之间的电位差，得到

## [135]
EN: where
ZH: 其中

## [137]
EN: is an electrically neutral combination of activity coefficients in the two phases.
ZH: 是两相活度系数的电中性组合。

## [138]
EN: Electroneutrality of the two phases can be expressed as,
ZH: 两相的电中性可表示为

## [140]
EN: and
ZH: 和

## [142]
EN: The ionic species in the solution phase is represented by $(M^{z_{+}} )_{\nu_{+}} (X^{z_{-}} )_{\nu_{-}}$ , where
ZH: 溶液相中的离子物种由 $(M^{z_{+}} )_{\nu_{+}} (X^{z_{-}} )_{\nu_{-}}$ 表示，其中

## [144]
EN: Combination of equations 6.37 and 6.39 through 6.41 yields
ZH: 联立方程 6.37 及 6.39 至 6.41，可得

## [146]
EN: where $f_{m}$ is the mean molar activity coefficient of the ions in the membrane divided by that in the solution phase,
ZH: 其中 $f_{m}$ 是膜中离子的平均摩尔活度系数与溶液相中该系数之比，

## [148]
EN: W is the ratio of the coion concentration in the membrane and in the electrolytic solution,
ZH: W 是同离子在膜中与在电解质溶液中的浓度之比，

## [150]
EN: and $Q$ is the ratio of charge densities in the membrane and in the electrolytic solution concentration.
ZH: 而 $Q$ 是膜中电荷密度与电解质溶液中电荷密度之比。

## [152]
EN: Equation 6.42 is our main result. It enables calculation of the concentration of the coions in the membrane as a function of the charge on the membrane and concentration of the external electrolytic solution. It is interesting that the solution to the problem is given by a relatively simple relationship between three dimensionless quantities. $Q$ is negative, reflecting the fact that our membrane is negatively charged. If we assume $f_{m} = 1$, that is, the activity coefficients in the membrane and the electrolytic solution are identical (they need not be unity), then one can assume a value for W and calculate the corresponding $Q$. Results for the $cases_{\nu_{+}}^{\nu_{-}} =_{2}^{1}$ , 1, and 2 are plotted in Figure 6.3. The concentration of the counterion in the membrane is readily obtained using equation 6.40.
ZH: 方程 6.42 是我们的主要结果。由此可将膜中同离子的浓度表示为膜上电荷与外部电解质溶液浓度的函数。有趣的是，该问题的解只是三个无量纲量之间的一个相当简单的关系式。 $Q$ 为负值，这正反映了我们的膜带负电这一事实。若假设 $f_{m} = 1$ ，即膜中与电解质溶液中的活度系数相同（它们不必等于 1），则可设定 W 的值并算出相应的 $Q$ 。对 $\nu_{-}/\nu_{+} = 1/2$ 、1 和 2 三种情形，结果绘于图 6.3。膜中反离子的浓度可由方程 6.40 直接求得。

## [153]
EN: In our discussion thus far, the charge density in the membrane is equal to $Fz_{-}^{b}c_{-}^{b}$. This is obtained if the membrane is completely ionized. The extent of ionization in polymers is, however, affected by coulombic repulsion along the polymer backbone. In highly charged systems, this repulsion results in partial ionization, that is, a significant number of counterions stay in close proximity to the bound ions. This phenomenon is sometimes called counterion condensation.[23] In this case, $c_{-}^{b}$ must be interpreted as the effective charge concentration within the membrane. The dilute charged membrane is similar to semiconducting solids discussed in Chapter 23, where it is assumed that the charged moieties are ionized.
ZH: 在上面讨论中，膜中的电荷密度等于 $Fz_{-}^{b}c_{-}^{b}$ 。这一数值是在膜完全电离时得到的。然而，聚合物中的电离程度受沿聚合物主链的库仑斥力影响。在荷电程度高的体系中，这种斥力导致部分电离，即相当多的反离子仍紧邻固定离子。这种现象有时称为反离子凝聚。[23] 此时，必须将 $c_{-}^{b}$ 解释为膜内的有效电荷浓度。这种荷电很稀的膜类似于第 23 章讨论的半导体固体，后者假定带电基团是电离的。

## [154]
EN: If $c_{-}^{b}$ is determined independently, measurement of $c_{+}^{m}$ as a function of $c_{+}$ (e.g., by titration of the coions in the membrane) yields the activity coefficient in the equilibrated membrane relative to the external solution. Equation 6.42 can be used with experimentally determined values of W as a function of $Q$ to yield $f_{m}$. The mean molal activity coefficient of the electrolyte can be calculated if it has been characterized (e.g., Tables 4.1 to 4.3, and Figures 4.2 and 4.3) or measured using the approach described in Section 4.6. It is useful to recall that the secondary reference state for the activity coefficients is generally taken to be an infinitely dilute electrolytic solution.
ZH: 如果 $c_{-}^{b}$ 可独立确定，那么测定 $c_{+}^{m}$ 随 $c_{+}$ 的变化（例如滴定膜中的同离子），即可得到平衡膜中相对于外部溶液的活度系数。用实验测得的 W 随 $Q$ 变化的数值代入方程 6.42，即可得到 $f_{m}$ 。若该电解质的平均质量摩尔活度系数已有表征（例如表 4.1 至 4.3 以及图 4.2 和 4.3），或已按第 4.6 节所述方法测定，便可算出该系数。值得注意的是，活度系数的二级参考态通常取为无限稀释的电解质溶液。

## [156]
EN: The potential difference measured between the two equilibrated phases with a reference electrode reversible to one of the mobile ions is zero. It is thus unrelated to the quasi-electrostatic potential difference between the phases, ($\Phi^{s} - \Phi^{m}$), which is clearly nonzero. Measurement of the coion concentration in the membrane in conjunction with equation 6.35 enables measurement of ($\Phi^{s} - \Phi^{m}$).
ZH: 以对其中一种可移动离子可逆的参比电极测得的两个平衡相之间的电位差为零。因此，该电位差与两相间的准静电位差（ $\Phi^{s} - \Phi^{m}$ ）无关，而后者显然不为零。结合方程 6.35，测定膜中同离子的浓度即可测出（ $\Phi^{s} - \Phi^{m}$ ）。

## [157]
EN: Finally, membranes with positive bound charges can be treated analogously; the coions will now be positive, and excluded as in Figure 6.3, and the counterions will be negative.
ZH: 最后，带有正固定电荷的膜也可类似处理；此时同离子为正离子，并按图 6.3 那样被排斥，反离子则为负离子。

## [158]
EN: ## PROBLEMS
ZH: ## 习题

## [159]
EN: 6.1 Treat the potential of the cell $\alpha \beta \delta \epsilon \alpha'$ Pt(s), HCl in transition $KNO_{3}$ K(Hg) Pt(s).
ZH: 6.1 处理电池 $\alpha \beta \delta \epsilon \alpha'$ 的电位（Pt(s)、HCl｜过渡区｜$KNO_{3}$、K(Hg)、Pt(s)）。

## [160]
EN: $H_{2}(g) H_{2}O$ region in $H_{2}O$
ZH: $H_{2}O$ 中的 $H_{2}(g) H_{2}O$ 区域

## [161]
EN: (a) Express the cell potential in terms of chemical potentials and electrochemical potentials of species (except electrons) in the various phases, by means of an equilibrium relationship for each electrode and definitions of chemical potentials of neutral components.
ZH: (a) 借助每个电极的平衡关系以及中性组分化学势的定义，用各相中（电子除外）各物种的化学势和电化学势表示电池电位。

## [162]
EN: (b) Discuss briefly how to treat the junction region by means of equation 2.66 or 2.68.
ZH: (b) 简要讨论如何利用方程 2.66 或 2.68 处理接界区。

## [163]
EN: (c) What is the expression for the standard cell potential, and what is its value?
ZH: (c) 标准电池电位的表达式是什么，它的值是多少？

## [164]
EN: (d) Re-express the result of part (a), using the quasi-electrostatic potential. Be sure to specify the reference ion in defining the quasi-electrostatic potential.
ZH: (d) 用准静电位重新表示 (a) 的结果，并务必在定义准静电位时指明参考离子。

## [165]
EN: (e) State the Nernst equation for this cell.
ZH: (e) 写出该电池的 Nernst 方程。

## [166]
EN: (f) Solutions $\beta$ and $\delta$ each have $0.1\,\text{mol/kg}$ electrolyte concentrations. Obtain a numerical estimate of any activity coefficient combination appearing in the result for part (d). State separately the contribution due to the Debye-Hückel term and that due to terms beyond the Debye-Hückel term.
ZH: (f) $\beta$ 和 $\delta$ 两溶液的电解质浓度均为 $0.1\,\text{mol/kg}$ 。试对 (d) 的结果中出现的任一活度系数组合给出数值估计，并分别说明 Debye-Hückel 项的贡献与 Debye-Hückel 项以外各项的贡献。

## [167]
EN: (g) Would you expect the magnitude of the liquid-junction potential appearing in the result of part (d) to be (choose one): (i) about $2\,\text{mV}$, (ii) about $10\,\text{mV}$, or (iii) about $30\,\text{mV}$?
ZH: (g) 你预期 (d) 的结果中出现的液接电位大小约为（选择一项）：(i) $2\,\text{mV}$ ，(ii) $10\,\text{mV}$ ，还是 (iii) $30\,\text{mV}$ ？

## [168]
EN: 6.2 Deposition of copper on an electrode of extended surface area is used to remove cupric ions from dilute aqueous waste solutions containing sodium sulfate and sulfuric acid as supporting electrolytes. If the electrode at the stream exit can be maintained at -$0.25\,\text{V}$ relative to a normal calomel electrode without excessive hydrogen evolution, what is the minimum concentration of copper to which the exit stream can be reduced? Express your answer also in mg/liter. (The molar mass of copper is $63.5\,\text{g/mol}$.) You can use Nernst equations and neglect liquid-junction potentials and activity-coefficient corrections.
ZH: 6.2 利用在大表面积电极上沉积铜的方法，可从含硫酸钠和硫酸（作为支持电解质）的稀水废液中除去铜离子。若出水口处的电极相对于当量甘汞电极可维持在 -$0.25\,\text{V}$ 而不致析氢过甚，则出水中铜的浓度最低可降至多少？请同时以 mg/L 表示答案。（铜的摩尔质量为 $63.5\,\text{g/mol}$ 。）可应用 Nernst 方程，并忽略液接电位与活度系数修正。

## [169]
EN: 6.3 Estimate as accurately as possible the potential of the cell $2\,\text{M}$ $FeCl_{3}$ Fe $2\,\text{M}$ $FeCl_{2}$ Membrane $0.5\,\text{M}$ $FeCl_{2}$ Inert in $H_{2}O$ in $H_{2}O$ graphite.
ZH: 6.3 尽可能准确地估计电池的电位：$2\,\text{M}$ $FeCl_{3}$ （$H_{2}O$ 溶液）｜Fe｜$2\,\text{M}$ $FeCl_{2}$ （$H_{2}O$ 溶液）｜膜｜$0.5\,\text{M}$ $FeCl_{2}$ 溶液｜惰性电极｜石墨。

## [170]
EN: Show all terms you can symbolically. Some parameters may be hard to estimate, but the terms in which they appear may be small. Make the best effort you can to estimate the total cell potential numerically without spending too much time getting accurate parameter values.
ZH: 尽可能用符号表示所有各项。有些参数可能难以估计，但含有这些参数的项可能很小。请尽最大努力对总电池电位作出数值估计，而不必花过多时间去获取准确的参数值。

## [171]
EN: 6.4 For the cell $\alpha \beta \delta \epsilon \lambda \phi \alpha'$ Pt(s) Hg(l) $Hg_{2}Cl_{2}(s)$ KCl saturated transition Hg ions in Hg(l) Pt(s), in $H_{2}O$ region $4\,\text{M}$ NaCl soln Reaction $FU^{\theta} U^{\theta}$ (V)
ZH: 6.4 对于电池 $\alpha \beta \delta \epsilon \lambda \phi \alpha'$ ：Pt(s)｜Hg(l)｜$Hg_{2}Cl_{2}(s)$｜KCl（饱和）｜过渡区｜$4\,\text{M}$ NaCl 溶液（$H_{2}O$）｜含 Hg 离子的 Hg(l)｜Pt(s)，其反应、 $FU^{\theta}$ 与 $U^{\theta}$ (V) 列于下表。

## [172]
EN: 1. $Hg_{2}^{2+} \rightarrow 2Hg^{2+} + 2e^{-}_{2}^{1} \mu_{H_{2}}^{*} -_{2}^{1} RT ln \lambda_{Hg_{2}^{2+}}^{\theta} + RT ln \lambda_{Hg^{2+}}^{\theta} /\lambda_{H^{+}}^{\theta}$ 0.920
ZH: 1. $Hg_{2}^{2+} \rightarrow 2Hg^{2+} + 2e^{-}_{2}^{1} \mu_{H_{2}}^{*} -_{2}^{1} RT ln \lambda_{Hg_{2}^{2+}}^{\theta} + RT ln \lambda_{Hg^{2+}}^{\theta} /\lambda_{H^{+}}^{\theta}$ 0.920

## [173]
EN: 2. Hg $\rightarrow Hg^{2+} + 2e^{-}_{2}^{1} \mu_{H_{2}}^{*} -_{2}^{1} \mu_{Hg}^{0} +_{2}^{1} RT ln \lambda_{Hg^{2+}}^{\theta} /(\lambda_{H^{+}}^{\theta} )^{2}$ 0.8545 3. 2Hg $\rightarrow Hg_{2}^{2+} + 2e^{-}_{2}^{1} \mu_{H_{2}}^{*} - \mu_{Hg}^{0} +_{2}^{1} RT ln \lambda_{Hg_{2}^{2+}}^{\theta} /(\lambda_{H^{+}}^{\theta} )^{2}$ 0.789
ZH: 2. Hg $\rightarrow Hg^{2+} + 2e^{-}_{2}^{1} \mu_{H_{2}}^{*} -_{2}^{1} \mu_{Hg}^{0} +_{2}^{1} RT ln \lambda_{Hg^{2+}}^{\theta} /(\lambda_{H^{+}}^{\theta} )^{2}$ 0.8545 3. 2Hg $\rightarrow Hg_{2}^{2+} + 2e^{-}_{2}^{1} \mu_{H_{2}}^{*} - \mu_{Hg}^{0} +_{2}^{1} RT ln \lambda_{Hg_{2}^{2+}}^{\theta} /(\lambda_{H^{+}}^{\theta} )^{2}$ 0.789

## [174]
EN: 4. Hg $+ 2Cl^{-} \rightarrow HgCl_{2} + 2e^{-}_{2}^{1} \mu_{H_{2}}^{*} -_{2}^{1} \mu_{Hg}^{0} - RT ln \lambda_{Cl^{-}}^{\theta} +_{2}^{1} RT ln \lambda_{HgCl_{2}}^{\theta} /(\lambda_{H^{+}}^{\theta} )^{2}$ 0.4768
ZH: 4. Hg $+ 2Cl^{-} \rightarrow HgCl_{2} + 2e^{-}_{2}^{1} \mu_{H_{2}}^{*} -_{2}^{1} \mu_{Hg}^{0} - RT ln \lambda_{Cl^{-}}^{\theta} +_{2}^{1} RT ln \lambda_{HgCl_{2}}^{\theta} /(\lambda_{H^{+}}^{\theta} )^{2}$ 0.4768

## [175]
EN: 5. Hg $+ 3Cl^{-} \rightarrow HgCl_{3}^{-} + 2e^{-}_{2}^{1} \mu_{H_{2}}^{*} -_{2}^{1} \mu_{Hg}^{0} -_{2}^{3} RT ln \lambda_{Cl^{-}}^{\theta} +_{2}^{1} RT ln \lambda_{HgCl_{3}^{2-}}^{\theta} /(\lambda_{H^{+}}^{\theta} )^{2}$ 0.4434
ZH: 5. Hg $+ 3Cl^{-} \rightarrow HgCl_{3}^{-} + 2e^{-}_{2}^{1} \mu_{H_{2}}^{*} -_{2}^{1} \mu_{Hg}^{0} -_{2}^{3} RT ln \lambda_{Cl^{-}}^{\theta} +_{2}^{1} RT ln \lambda_{HgCl_{3}^{2-}}^{\theta} /(\lambda_{H^{+}}^{\theta} )^{2}$ 0.4434

## [176]
EN: 6. Hg $+ 4Cl^{-} \rightarrow HgCl_{4}^{2-} + 2e^{-}_{2}^{1} \mu_{H_{2}}^{*} -_{2}^{1} \mu_{Hg}^{0} -$ 2RT $ln \lambda_{Cl^{-}}^{\theta} +_{2}^{1} RT ln \lambda_{HgCl_{4}^{2-}}^{\theta} /(\lambda_{H^{+}}^{\theta} )^{2}$ 0.4138
ZH: 6. Hg $+ 4Cl^{-} \rightarrow HgCl_{4}^{2-} + 2e^{-}_{2}^{1} \mu_{H_{2}}^{*} -_{2}^{1} \mu_{Hg}^{0} -$ 2RT $ln \lambda_{Cl^{-}}^{\theta} +_{2}^{1} RT ln \lambda_{HgCl_{4}^{2-}}^{\theta} /(\lambda_{H^{+}}^{\theta} )^{2}$ 0.4138

## [177]
EN: 7. $Hg_{2}^{2+} + 6Cl^{-} \rightarrow 2HgCl_{3}^{-} + 2e^{-}_{2}^{1} \mu_{H_{2}}^{*} -_{2}^{1} RT ln \lambda_{Hg_{2}^{2+}}^{\theta} (\lambda_{H^{+}}^{\theta} )^{2} - RT ln (\lambda_{Cl^{-}}^{\theta} )^{3}/\lambda_{HgCl_{3}^{-}}^{\theta}$ 0.09787
ZH: 7. $Hg_{2}^{2+} + 6Cl^{-} \rightarrow 2HgCl_{3}^{-} + 2e^{-}_{2}^{1} \mu_{H_{2}}^{*} -_{2}^{1} RT ln \lambda_{Hg_{2}^{2+}}^{\theta} (\lambda_{H^{+}}^{\theta} )^{2} - RT ln (\lambda_{Cl^{-}}^{\theta} )^{3}/\lambda_{HgCl_{3}^{-}}^{\theta}$ 0.09787

## [178]
EN: 8. $Hg_{2}^{2+} + 8Cl^{-} \rightarrow 2HgCl_{4}^{2-} + 2e^{-}_{2}^{1} \mu_{H_{2}}^{*} -_{2}^{1} RT ln \lambda_{Hg_{2}^{2+}}^{\theta} (\lambda_{H^{+}}^{\theta} )^{2} - RT ln (\lambda_{Cl^{-}}^{\theta} )^{4}/\lambda_{HgCl_{4}^{2-}}^{\theta}$ 0.03852 the potential of the right electrode is maintained at -$0.1\,\text{V}$ relative to the left electrode. Estimate numerical values for the total mercury concentration and its distribution among the principal mercury species present if the system is essentially at equilibrium and the standard electrode potentials for a number of mercury species in chloride solution are given in the preceding table. The saturated KCl solution can be taken to be $4.17\,\text{M}$. Ignore activity-coefficient and liquid-junction-potential corrections in your calculations.
ZH: 8. $Hg_{2}^{2+} + 8Cl^{-} \rightarrow 2HgCl_{4}^{2-} + 2e^{-}_{2}^{1} \mu_{H_{2}}^{*} -_{2}^{1} RT ln \lambda_{Hg_{2}^{2+}}^{\theta} (\lambda_{H^{+}}^{\theta} )^{2} - RT ln (\lambda_{Cl^{-}}^{\theta} )^{4}/\lambda_{HgCl_{4}^{2-}}^{\theta}$ 0.03852 使右电极的电位相对于左电极维持在 -$0.1\,\text{V}$ 。在体系基本处于平衡、且上表已给出氯化物溶液中若干汞物种的标准电极电位的条件下，试估算总汞浓度及其在主要汞物种之间的分布。饱和 KCl 溶液可取为 $4.17\,\text{M}$ 。计算中忽略活度系数与液接电位的修正。

## [179]
EN: 6.5 For the cell of Problem 6.4, obtain a numerical estimate of the liquid-junction potential. Again, you may take all activity coefficients to be unity.
ZH: 6.5 对于问题 6.4 中的电池，试对液接电位作数值估算。同样，你可以将所有活度系数均取为 1。

## [180]
EN: $6.6\,\text{A}$ cell for the production of $Cl_{2}$ and NaOH could be represented as follows:
ZH: 6.6 用于生产 $Cl_{2}$ 和 NaOH 的电池可以表示如下：

## [181]
EN: $\alpha \beta \delta \alpha'$ Pt(s) NaOH in transition NaCl in Pt(s) .
ZH: $\alpha \beta \delta \alpha'$ 即 Pt(s)│NaOH 溶液│过渡区│NaCl 溶液│Pt(s)。

## [182]
EN: $H_{2}(g) H_{2}O$ region $H_{2}O Cl_{2}(g)$ $2.8\,\text{mol/kg}$ $3.2\,\text{mol/kg}$ Obtain an expression for the open-circuit cell potential in terms of chemical potentials and electrochemical potentials of specified species in specified phases. Identify an expression for the standard cell potential, and obtain a numerical value for this quantity.
ZH: （图示各列依次为 $H_{2}(g)$ │ $H_{2}O$ 区域 │ $H_{2}O$ │ $Cl_{2}(g)$ ，两种溶液的浓度分别为 $2.8\,\text{mol/kg}$ 和 $3.2\,\text{mol/kg}$ ）试用指定相中指定物种的化学势和电化学势，写出开路电池电位的表达式；给出标准电池电位的表达式，并求出该量的数值。

## [183]
EN: 6.7 For the cell of Problem 6.6, obtain the Nernst equation for the open-circuit potential of the cell.
ZH: 6.7 对于问题 6.6 中的电池，得到电池开路电位的 Nernst 方程。

## [184]
EN: 6.8 For the cell of Problem 6.6, estimate a numerical value for the liquid-junction potential. Make sure that your method and assumptions are clear.
ZH: 6.8 对于问题 6.6 中的电池，估计液接电位的数值。确保你的方法和假设清晰。

## [185]
EN: 6.9 At a point in the transition region of the cell of Problem 6.6, the NaOH molality is $2.5\,\text{mol/kg}$, and the NaCl molality is $0.2\,\text{mol/kg}$. Explain, with formulas, how you would evaluate the relevant activity coefficients of the solutes and the osmotic coefficient of the solvent. Record numerical values for substantially all the parameters you would use in the evaluation. However, you need not actually perform the calculations.
ZH: 6.9 在问题 6.6 电池过渡区的某点，NaOH 的质量摩尔浓度为 $2.5\,\text{mol/kg}$ ，NaCl 的质量摩尔浓度为 $0.2\,\text{mol/kg}$ 。试用公式说明你将如何求算溶质的相关活度系数和溶剂的渗透系数。列出你在计算中将要用到的几乎所有参数的数值，但不必真正进行计算。

## [186]
EN: 6.10 What would be good reference electrodes to use (not gas electrodes such as $Cl_{2}$ or $H_{2}$) to probe the potential in the solution on each side of the cell in Problem 6.6?
ZH: 6.10 在问题 6.6 中，用什么样的参比电极 (而不是像 $Cl_{2}$ 或 $H_{2}$ 这样的气体电极) 来探测电池两侧溶液中的电位？

## [187]
EN: $6.11\,\text{A}$ $0.1\,\text{mol/kg}$ KOH solution is used to absorb carbon dioxide from an air stream in a packed column. Before the fluid leaves the bottom of the column, essentially all of the KOH is converted to $KHCO_{3}$. Estimate the electrostatic potential of the liquid at the top of the column relative to the liquid at the bottom. Where did the $H$ come from in the $KHCO_{3}?$ Assume dilute solutions and the absence of current flow. The temperature is $25^\circ\text{C}$.
ZH: $6.11\,\text{A}$ $0.1\,\text{mol/kg}$ KOH 溶液用于在填充柱中吸收空气流中的二氧化碳。在流体离开柱底之前，KOH 几乎全部转化为 $KHCO_{3}$ 。试估算柱顶液体相对于柱底液体的静电位。$KHCO_{3}?$ 中的 $H$ 从何而来？假设为稀溶液且无电流通过。温度为 $25^\circ\text{C}$ 。

## [188]
EN: 6.12 One region of an electrochemical cell contains $0.2\,\text{mol/kg}$ HCl in $H_{2}O$. A second region contains $0.1\,\text{mol/kg}$ HCl in $H_{2}O$. The less dense solution is placed above the more dense solution in a vertical tube, and the two solutions are allowed to diffuse into each other. Each solution has immersed within it a silver-silver chloride electrode and a hydrogen electrode-a total of four electrodes (see Figure 6.4). Calculate, to the best of your ability, the activity coefficient $\gamma_{\pm}$ of HCl in each solution. Show your work.
ZH: 6.12 某电化学电池的一个区域含有 $0.2\,\text{mol/kg}$ HCl 的 $H_{2}O$ 溶液，第二个区域含有 $0.1\,\text{mol/kg}$ HCl 的 $H_{2}O$ 溶液。将密度较小的溶液置于竖直管中密度较大的溶液之上，使两种溶液相互扩散。每种溶液中都浸入一支银-氯化银电极和一支氢电极——共四支电极（见图 6.4）。请尽你所能计算各溶液中 HCl 的活度系数 $\gamma_{\pm}$ ，并写出计算过程。

## [189]
EN: 6.13 Treat the potential difference of the two cells each comprised of one hydrogen electrode and one Ag-AgCl electrode in a solution of essentially uniform composition. That is, with reference to Figure 6.4, calculate numerical values for $U_{4} - U_{2}$ and also $U_{3} - U_{1}$.
ZH: 6.13 在本质上组成均匀的溶液中，处理由一个氢电极和一个 Ag-AgCl 电极组成的两个电池的电位差。也就是说，参考图 6.4，计算 $U_{4} - U_{2}$ 和 $U_{3} - U_{1}$ 的数值。

## [190]
EN: 6.14 Consider the junction between the two solutions (see Figure 6.4).
ZH: 6.14 考虑两种溶液之间的液接界（见图 6.4）。

## [191]
EN: (a) Would you expect the electrostatic potential to be more positive in the $0.1\,\text{mol/kg}$ solution or in the $0.2\,\text{mol/kg}$ solution?
ZH: (a) 你认为 $0.1\,\text{mol/kg}$ 溶液还是 $0.2\,\text{mol/kg}$ 溶液中的静电位更高？

## [192]
EN: (b) Describe qualitatively the mechanism by which this electrostatic difference between the two solutions is established.
ZH: (b) 定性描述两种溶液之间这种静电位差得以建立的机制。

## [193]
EN: (c) Would a different numerical value result for this potential difference if the junction were formed by steady-state diffusion across a porous glass plug instead of by transient diffusion in an unrestricted manner? Explain.
ZH: (c) 如果该液接界由稳态扩散穿过多孔玻璃塞形成，而不是以不受限制的方式进行瞬态扩散形成，那么这个电位差是否会得出不同的数值？请解释。

## [195]
EN: 6.15 Treat the potential difference $U_{2} - U_{1}$ between the two hydrogen electrodes in the cell of Problem 6.12. Obtain a numerical value. Summarize the potentials of the four electrodes by giving numerical values for electrodes 2, 3, and 4, all referred to electrode 1. (The result of Problem 6.13 is also needed for this summary.)
ZH: 6.15 试处理问题 6.12 电池中两个氢电极之间的电位差 $U_{2} - U_{1}$ ，并求出其数值。请以电极 1 为参考，给出电极 2、3 和 4 的电位数值，从而概括四支电极的电位。（这一概括还需要问题 6.13 的结果。）

## [196]
EN: 6.16 What equation would you try to solve for the concentration profile in the junction region in the cell of Problem 6.12? What numerical value(s) might be appropriate for any physical properties appearing in this equation? (You may need to study Chapter 11 or 17 for this part of the problem.)
ZH: 6.16 为得到问题 6.12 电池中结区的浓度分布，你会尝试求解哪个方程？对于方程中出现的各项物性参数，宜取怎样的数值？（本题的这一部分可能需要参阅第 11 章或第 17 章。）

## [197]
EN: After having determined the concentration profile, what equation would you try to solve for the profile of the electrostatic potential in the junction region? What numerical value(s) would you use for any physical properties appearing in this equation? How might you go about determining a distribution of electric charge within the junction region, after having determined both the concentration and potential profile?
ZH: 在确定浓度分布之后，为得到结区中静电位的分布，你会尝试求解哪个方程？对于该方程中出现的物性参数，你会取用怎样的数值？在同时确定了浓度分布与电位分布之后，你又将如何着手确定结区内的电荷分布？

## [198]
EN: ## NOTATION
ZH: ## 符号说明

## [199]
EN: - $a_{i}$ relative activity of species $i$
ZH: - $a_{i}$ 物种 $i$ 的相对活度

## [200]
EN: - $a_{i}^{\theta}$ property expressing secondary reference state, $\text{liter/mol}$
ZH: - $a_{i}^{\theta}$ 表示二级参考态的量， $\text{liter/mol}$

## [201]
EN: - $c_{i}$ molar concentration of species $i$, $\text{mol/liter}$
ZH: - $c_{i}$ 物种 $i$ 的摩尔浓度， $\text{mol/liter}$

## [202]
EN: - $D_{i}$ diffusion coefficient of species $i, cm^{2}/s$
ZH: - $D_{i}$ 物种 $i$ 的扩散系数， $cm^{2}/s$

## [203]
EN: - $f_{i}$ molar activity coefficient of species $i$
ZH: - $f_{i}$ 物种 $i$ 的摩尔活度系数

## [204]
EN: - $F$ Faraday’s constant, 96,$487\,\text{C}$/mol
ZH: - $F$ 法拉第常数，96, $487\,\text{C}$ /mol

## [205]
EN: - $i$ current density, $A/cm^{2}$
ZH: - $i$ 电流密度， $A/cm^{2}$

## [206]
EN: - $L$ thickness of restricted-diffusion junction, $\text{cm}$
ZH: - $L$ 限制扩散结的厚度， $\text{cm}$

## [207]
EN: - $p_{i}$ partial pressure or fugacity of species $i$, $\text{bar}$
ZH: - $p_{i}$ 物种 $i$ 的分压或逸度， $\text{bar}$

## [208]
EN: - $R$ universal gas constant, $8.3143\,\text{J/mol}$\cdot $K$
ZH: - $R$ 通用气体常数， $8.3143\,\text{J/mol}$ \cdot $K$

## [209]
EN: - $t_{i}^{0}$ transference number of species $i$ with respect to the velocity of species 0
ZH: - $t_{i}^{0}$ 物种 $i$ 相对于物种 0 速度的迁移数

## [210]
EN: - $T$ absolute temperature, $K$
ZH: - $T$ 绝对温度， $K$

## [211]
EN: - $u_{i}$ mobility of species $i, cm^{2}\cdot mol/J\cdot s$
ZH: - $u_{i}$ 物种 $i$ 的淌度， $cm^{2}\cdot mol/J\cdot s$

## [212]
EN: - $U$ open-circuit cell potential, $V$
ZH: - $U$ 开路电池电位， $V$

## [213]
EN: - $U^{\theta}$ standard cell potential, $V$
ZH: - $U^{\theta}$ 标准电池电位， $V$

## [214]
EN: - $x$ distance, $\text{cm}$
ZH: - $x$ 距离， $\text{cm}$

## [215]
EN: - $z_{i}$ charge number of species $i$
ZH: - $z_{i}$ 物种 $i$ 的电荷数

## [216]
EN: - $\kappa$ conductivity, $\text{S/cm}$
ZH: - $\kappa$ 电导率， $\text{S/cm}$

## [217]
EN: - $\lambda_{i}$ absolute activity of species $i$
ZH: - $\lambda_{i}$ 物种 $i$ 的绝对活度

## [218]
EN: - $\lambda_{i}^{\theta}$ property expressing secondary reference state, $\text{kg/mol}$
ZH: - $\lambda_{i}^{\theta}$ 表示二级参考态的量， $\text{kg/mol}$

## [219]
EN: - $\mu_{i}$ electrochemical potential of species $i$, $\text{J/mol}$
ZH: - $\mu_{i}$ 物种 $i$ 的电化学势， $\text{J/mol}$

## [220]
EN: - $\rho_{0}$ density of pure solvent, $g/cm^{3}$
ZH: - $\rho_{0}$ 纯溶剂密度， $g/cm^{3}$

## [221]
EN: - $\Phi$ electric potential, $V$
ZH: - $\Phi$ 电位， $V$

## [222]
EN: ## REFERENCES
ZH: ## 参考文献

## [246]
EN: ## PART B
ZH: ## 第二部分：电极动力学与界面现象

## [247]
EN: ELECTRODE KINETICS AND OTHER INTERFACIAL PHENOMENA The second major area of fundamental electrochemistry necessary in the analysis of electrochemical systems is a knowledge of what goes on at the interface. This part deals with various aspects of this area of electrochemistry, in particular, with models of the structure of the double layer and with the kinetics of electrode processes. Finally, it deals with electrokinetic and electrocapillary phenomena; although these frequently can be ignored in the analysis of electrochemical systems, they are fundamental parts of electrochemistry and colloid chemistry.
ZH: 分析电化学系统所需的第二个基础电化学领域，是了解界面上发生的过程。本部分论述电化学这一领域的各个方面，特别是双电层结构模型与电极过程动力学。最后，还讨论电动现象与电毛细现象；这些现象在分析电化学系统时虽然常常可以忽略，但它们是电化学与胶体化学的基本组成部分。
