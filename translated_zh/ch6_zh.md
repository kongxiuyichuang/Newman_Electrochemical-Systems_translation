# 第 6 章：含液接界的电池电位

本章以第 2 章中按电化学势表述的热力学内容为基础展开。现在可以根据标准电极电位、离子浓度以及估算活度系数和液接电位的方法计算电池电位的数值。

Taylor[1] 明确指出，测量液接电位与测定单个离子的活度系数这两个问题密不可分。此外，MacInnes[2]、Wagner[3] 以及 Smyrl 和 Newman[4] 的工作也值得关注。

## 6.1 Nernst 方程

Nernst 方程已在第 2.7 节末尾定义。这里可以给出一个更明确的方法，以得到特定电池所适用的 Nernst 方程形式。我们以电池 2.114 为例。

1. 按第 2 章所述，用化学势和电化学势写出电池电位的表达式。对于电池 2.114，该式由方程 2.115 给出：

$$
F U = \frac{1}{2} \mu_{H_{2}}^{\alpha} - \mu_{Ag}^{\lambda} + \mu_{AgCl}^{\epsilon} - \mu_{H^{+}}^{\beta} - \mu_{Cl^{-}}^{\delta}. \tag{6.1}
$$

2. 用方程 3.19 表示溶液中离子的电化学势。对于气态组分，采用习题 2.14 中所述的逸度。对于纯相的化学势，将其上标换为 0。对于合金，采用活度的表达式，例如方程 2.43。对于方程 2.115，现在有

$$
\begin{aligned}
F U &= \frac{1}{2} \mu_{H_{2}}^{*} - \mu_{Ag}^{0} + \mu_{AgCl}^{0} - R T \ln (a_{H^{+}}^{\theta}a_{Cl^{-}}^{\theta}) + \frac{1}{2} R T \ln p_{H_{2}}^{\alpha} \\
&\quad - R T \ln (c_{H^{+}}^{\beta}c_{Cl-}^{\delta}) - R T \ln (f_{H^{+}}^{\beta}f_{Cl^{-}}^{\beta}) + F(\Phi^{\delta} - \Phi^{\beta}),
\end{aligned} \tag{6.2}
$$

其中在使用方程 3.19 时，氯离子被选作物种 $n$。

3. 必要时用方程 2.20 确定标准电池电位。方程 6.2 变为

$$
\begin{aligned}
F U &= F U^{\theta} + \frac{1}{2} R T \ln p_{H_{2}}^{\alpha} - R T \ln \frac{c_{H^{+}}^{\beta}c_{Cl^{-}}^{\delta}}{\rho_{0}^{2}} \\
&\quad - R T \ln (f_{H^{+}}^{\beta} f_{Cl^{-}}^{\beta}) + F(\Phi^{\delta} - \Phi^{\beta}),
\end{aligned} \tag{6.3}
$$

其中 $F U^{\theta}$ 对应于表 2.2 中的条目 7。

4. 令所有离子的活度系数均为 1，并忽略溶液中各点之间准静电位的差异。方程 6.3 变为

$$
F U = F U^{\theta} + \frac{1}{2} R T \ln p_{H_{2}}^{\alpha} - R T \ln \frac{c_{H^{+}}^{\beta}c_{Cl^{-}}^{\delta}}{\rho_{0}^{2}} . \tag{6.4}
$$

方程 6.2 和 6.3 中的电位差 $\Phi^{\delta} - \Phi^{\beta}$ 可称为液接电位。这些准静电位以氯离子为参考。离子活度系数在方程中出现的方式，总能补偿物种 $n$ 的任意选取。在写出 Nernst 方程时，液接电位和离子活度系数都被舍弃。鉴于二者都依赖于物种 $n$ 的选择，只保留其中一个而不保留另一个，未免不够自洽。

本章其余部分为评估 Nernst 方程所涉及的误差提供依据。一开始就可以断言：对于第 2.6 节中浓度变化的单一电解质电池，更应当另寻其他近似处理。

## 6.2 液接界的类型

含液接界的电池电位，是通过用方程 2.68 求结区中某一离子电化学势的变化来评估的。正如第 2 章已经指出的，除两组分溶液（一种电解质和一种溶剂）、或熔盐中具有共同离子的两种电解质这类简单情形外，对该方程积分都需要知道浓度分布。因此，我们先讨论几种常用的液接界模型。

1. 自由扩散结。在零时刻使两种溶液接触，在长的垂直管中形成初始的陡峭边界。随后两种溶液相互扩散，浓度变化区的厚度随时间的平方根增大。即使输运性质随浓度变化、活度系数不为 1，含这种结的电池的电位仍应与时间无关。

2. 受限扩散结。在无对流的情况下，使浓度分布在 $x = 0$ 与 $x = L$ 之间的区域内通过一维扩散达到稳态。

$x = 0$ 处的组成是一种溶液的组成，$x = L$ 处的组成则是另一种溶液的组成。含这种结的电池的电位与 $L$（以及时间）无关。通常并不具体指明无对流的条件（即溶剂速度为零或质量平均速度为零等）。

3. 连续混合结。假定结内各点的浓度（我们设想不包括溶剂的浓度）是结两端溶液相应浓度的线性组合。这一假设免去了用扩散定律计算浓度分布的麻烦。

4. 流动结。在某些实验中，将两种溶液汇合，使其并排流动一段距离。有时认为，测得的电位应接近自由扩散边界给出的电位。

5. 第二类电极。此外还要考虑难溶盐与含共同离子的溶液接触时形成的组成变化区。如果设想把盐置于盛有该溶液的垂直管底部，就可以采用类似于自由扩散结的模型。于是难溶盐将沿管向上扩散，底部的浓度由溶度积决定。

## 6.3 液接电位的计算公式

将方程 3.19 代入方程 2.66，得到（见方程 12.49）

$$
F\nabla\Phi = - \frac{F}{\kappa} \mathbf{i} - R T \sum_{i} \frac{t_{i}^{0}}{z_{i}} \nabla \ln c_{i} - R T \sum_{i} \frac{t_{i}^{0}}{z_{i}} \nabla(\ln f_{i} - \frac{z_{i}}{z_{n}} \ln f_{n}), \tag{6.5}
$$

其中 $\Phi$ 是以物种 $n$ 为参考的准静电位。在无电流的情况下，将该方程沿结区积分，是计算液接电位的基础。

对于稀到可以忽略活度系数的溶液，选哪一种离子作物种 $n$ 已无关紧要。在这类稀溶液中，可用方程 11.9 表示迁移数，结果得到

$$
F\nabla\Phi = - \frac{F}{\kappa} \mathbf{i} - R T \frac{\sum_{i} z_{i}u_{i}\nabla c_{i}}{\sum_{j} z_{j}^{2}u_{j} c_{j}} , \tag{6.6}
$$

其中 $u_{i}$ 是物种 $i$ 的迁移率。

对于连续混合结，积分现已相当简单，其中浓度由下式给出

$$
c_{i} = c_{i}^{II} + \xi(c_{i}^{I} - c_{i}^{II}) \tag{6.7}
$$

其中 $\xi$ 在溶液 II 中为 0，在溶液 $I$ 中为 1。在无电流的情况下，方程 6.6 变为

$$
F\nabla\Phi = -R T \frac{A\nabla\xi}{B^{II} + (B^{I} - B^{II})\xi} , \tag{6.8}
$$

式中

$$
A = \sum_{i}z_{i}u_{i}(c_{i}^{I} - c_{i}^{II}), B^{I} = \sum_{i}z_{i}^{2}u_{i}c_{i}^{I}, B^{II} = \sum_{i}z_{i}^{2}u_{i}c_{i}^{II}. \tag{6.9}
$$

积分给出

$$
\Phi^{I} - \Phi^{II} = - \frac{R T}{F} A \frac{\ln (B^{I}/B^{II})}{B^{I} - B^{II}} . \tag{6.10}
$$

这就是连续混合结液接电位的 Henderson 公式 [5,6]，在其推导所引用的条件下成立。由于其形式简单，该式可用于估算液接电位。A 和 $B$ 中的离子迁移率 $u_{i}$ 可用离子扩散系数 $D_{i}$ 代替（见表 11.1）。

Planck[7,8] 得到了活度系数可以忽略时单价离子在受限扩散结中液接电位的隐式表达式。MacInnes[2] 复现了 Planck 公式的推导。

Goldman[9] 关于液接电位的恒定场方程在生物学家中颇受欢迎。尽管其基础受到了有理由的批评 [10]，但其预测值与其他方法所得的值仍相当吻合。

## 6.4 浓度分布的确定

对于第 6.2 节的情形 1、2 和 5（即自由扩散结、受限扩散结和第二类电极），液接界区的浓度分布由扩散定律决定。输运定律在第 11.1 节（稀溶液）和第 12.1 节（浓溶液）中导出。我们处理的溶液足够稀，可以忽略扩散组分与除溶剂以外其他组分的相互作用。扩散定律的适当形式在第 11.9 节中导出（另见第 12.5 节和文献 [4]）。不过，这里并不假定活度系数为 1，而是采用 Guggenheim 关于含多种电解质的稀溶液的表达式（见第 4.5 节和习题 4.4）。

因此，要确定液接界中的浓度分布，需要求解扩散方程 11.72 或 12.29，并结合习题 4.4 的第一个方程以及物料衡算方程 11.3、电中性方程 11.4 和零电流条件。

对于液接界的各种模型，这一问题都可用数值方法求解。就受限扩散而言，方程本身已是常微分方程。对于自由扩散和第二类电极，相似变换 $Y = y/\sqrt{t}$ 可把问题化为常微分方程。这些耦合的非线性常微分方程，可用附录 C 所述方法方便地求解：先把方程围绕某一试探解线性化，得到一系列耦合的线性微分方程；写成有限差分形式后，这些方程给出可在数字计算机上求解的耦合三对角矩阵，然后再通过迭代求解该非线性问题。

## 6.5 数值计算结果

下面给出几种模型（第 6.2 节）下不同组成溶液之间液接界的液接电位 $\Delta\Phi$ 的计算值 [4]。这里不列出详细的浓度分布，因为如下一节所述，含液接界的电池电位可直接由 $\Delta\Phi$ 的表列值算出，无需再涉及浓度分布。将 $\Delta\Phi$ 的值（而不是整电池的电位）列成表更为方便，因为这些值只与液接界本身有关，而对同一液接界可以有多种电极组合。除 $\Delta\Phi$ 外，计算整电池的电位只需热力学数据，因为输运现象的全部影响已包含在 $\Delta\Phi$ 中。

$\Delta\Phi$ 的值取决于参考离子 $n$ 的选择。在表中，每种情形下它都是给定结的最后一个离子。对于无限稀释的溶液，$\Delta\Phi$ 与该选择无关，而且只取决于两端溶液中离子的浓度比。零离子强度的溶液（$f_{i} = 1$）用星号标出，但所列浓度取非零值，以便清楚地显示这些浓度比。这些结也为与更浓溶液的比较提供了基准，可显示活度系数的影响。

表 6.1 给出了连续混合结、受限扩散结与自由扩散结的 $\Delta\Phi$ 值。表 6.2 给出了第二类电极的 $\Delta\Phi$ 值：其中 AgCl 的溶度积为 $10^{-10}(mol/L)^{2}$，它向各种浓度的盐酸溶液中扩散。

Table 6.1 Values of $\Delta\Phi$ for various junctions and various models at $25^\circ C^{a}$

| Ion | Solution 1 (mol/L) | Solution 2 (mol/L) | Free diffusion | Restricted diffusion | Continuous mixture |
| :---: | :---: | :---: | :---: | :---: | :---: |
| $\mathrm{H^{+}}$ | 0.2 | 0.1 | — | — | $-10.31$ |
| $\mathrm{Cl^{-}}$ | 0.2 | 0.1 | — | — | $-11.43^{*}$ |
| $\mathrm{K^{+}}$ | 0.2 | 0.1 | — | — | $1.861\,(2.05)^{b}$ |
| $\mathrm{Cl^{-}}$ | 0.2 | 0.1 | — | — | $0.335^{*}$ |
| $\mathrm{K^{+}}$ | 0 | 0.01 | $-33.50$ | $-32.65$ | $-33.75$ |
| $\mathrm{H^{+}}$ | 0.02 | 0 | $-34.67^{*}$ | $-33.80^{*}$ | $-34.95^{*}$ |
| $\mathrm{Cl^{-}}$ | 0.02 | 0.01 |  |  |  |
| $\mathrm{K^{+}}$ | 0 | 0.1 | $-27.31\,(-27.08)^{c}$ | $-27.45$ | $-27.47$ |
| $\mathrm{H^{+}}$ | 0.1 | 0 | $(28.25,\ 18^\circ)^{d}$ | $-26.85^{*}$ | $(28.10,\ 18^\circ)^{d}$ |
| $\mathrm{Cl^{-}}$ | 0.1 | 0.1 | $(-28.3)^{e}\,-26.69^{*}$ | $-26.85^{*}$ |  |
| $\mathrm{K^{+}}$ | 0 | 0.2 | $-27.92$ | $-28.04$ | $-28.09$ |
| $\mathrm{H^{+}}$ | 0.2 | 0 | $-26.69^{*}$ | $-26.85^{*}$ | $-26.85^{*}$ |
| $\mathrm{Cl^{-}}$ | 0.2 | 0.2 |  |  |  |
| $\mathrm{K^{+}}$ | 0 | 0.2 | $-22.58$ | $-23.03$ | $-22.31$ |
| $\mathrm{H^{+}}$ | 0.1 | 0 | $-20.24^{*}$ | $-20.74^{*}$ | $-19.96^{*}$ |
| $\mathrm{Cl^{-}}$ | 0.1 | 0.2 |  |  |  |
| $\mathrm{K^{+}}$ | 0 | 0.05 | $-20.70$ | $-21.09$ | $-20.23$ |
| $\mathrm{H^{+}}$ | 0.02 | 0 | $-18.50^{*}$ | $-18.97^{*}$ | $-18.02^{*}$ |
| $\mathrm{Cl^{-}}$ | 0.02 | 0.05 |  |  |  |
| $\mathrm{K^{+}}$ | 0 | 0.1 | $-18.02$ | $-17.89$ | $-16.84$ |
| $\mathrm{H^{+}}$ | 0.02 | 0 | $-14.05^{*}$ | $-14.12^{*}$ | $-12.90^{*}$ |
| $\mathrm{Cl^{-}}$ | 0.02 | 0.1 |  |  |  |
| $\mathrm{K^{+}}$ | 0 | 0.1 | $-15.91$ | $-14.99$ | $-14.04$ |
| $\mathrm{H^{+}}$ | 0.01 | 0 | $-10.85^{*}$ | $-10.30^{*}$ | $-9.09^{*}$ |
| $\mathrm{Cl^{-}}$ | 0.01 | 0.1 |  |  |  |
| $\mathrm{K^{+}}$ | 0 | 0.1 | $-27.24$ | $-27.38$ | $-27.40$ |
| $\mathrm{H^{+}}$ | 0.09917 | 0 | $(-27.98)^{f}$ | $-26.77^{*}$ | $-26.76^{*}$ |
| $\mathrm{Cl^{-}}$ | 0.09917 | 0.1 | $-26.60^{*}$ |  |  |
| $\mathrm{K^{+}}$ | 0 | 0.1 |  |  |  |
| $\mathrm{H^{+}}$ | 0.09917 | 0 | $-27.39$ | $-27.48$ | $-27.55$ |
| $\mathrm{NO_{3}^{-}}$ | 0 | 0.05 | $-26.53^{*}$ | $-26.62^{*}$ | $-26.70^{*}$ |
| $\mathrm{Cl^{-}}$ | 0.09917 | 0.05 |  |  |  |
| $\mathrm{K^{+}}$ | 0.1 | 0.1 | $-0.157$ | $-0.157$ | $-0.157$ |
| $\mathrm{NO_{3}^{-}}$ | 0.05 | 0 | $-0.423^{*}$ | $-0.423^{*}$ | $-0.423^{*}$ |
| $\mathrm{Cl^{-}}$ | 0.05 | 0.1 |  |  |  |

$^{*}$ The solubility product actually is $1.77 \times 10^{-10}\,(\text{mol/kg})^{2}$ (see Problem 2.13).

Table 6.1 (Continued) Values of $\Delta\Phi$ for various junctions and various models at $25^\circ C^{a}$

| Ion | Solution 1 (mol/L) | Solution 2 (mol/L) | Free diffusion | Restricted diffusion | Continuous mixture |
| :---: | :---: | :---: | :---: | :---: | :---: |
| $\mathrm{Na^{+}}$ | 0.1 | 0 |  |  |  |
| $\mathrm{H^{+}}$ | 0 | 0.05 | $28.58$ | $29.64$ | $28.10$ |
| $\mathrm{ClO_{4}^{-}}$ | 0 | 0.05 | $26.72^{*}$ | $27.90^{*}$ | $26.22^{*}$ |
| $\mathrm{Cl^{-}}$ | 0.1 | 0 |  |  |  |
| $\mathrm{Na^{+}}$ | 0.1 | 0 |  |  |  |
| $\mathrm{H^{+}}$ | 0 | 0.1 | $32.83$ | $33.50$ | $33.50$ |
| $\mathrm{ClO_{4}^{-}}$ | 0 | 0.1 | $32.35^{*}$ | $33.11^{*}$ | $32.57^{*}$ |
| $\mathrm{Cl^{-}}$ | 0.1 | 0 |  |  |  |
| $\mathrm{Na^{+}}$ | 0.2 | 0 |  |  |  |
| $\mathrm{H^{+}}$ | 0 | 0.2 | $33.29$ | $33.88$ | $33.53$ |
| $\mathrm{ClO_{4}^{-}}$ | 0 | 0.2 | $32.35^{*}$ | $33.11^{*}$ | $32.57^{*}$ |
| $\mathrm{Cl^{-}}$ | 0.2 | 0 |  |  |  |
| $\mathrm{Na^{+}}$ | 0.05 | 0 |  |  |  |
| $\mathrm{H^{+}}$ | 0 | 0.1 | $38.77$ | $38.31$ | $39.26$ |
| $\mathrm{ClO_{4}^{-}}$ | 0 | 0.1 | $39.96^{*}$ | $39.58^{*}$ | $40.48^{*}$ |
| $\mathrm{Cl^{-}}$ | 0.05 | 0 |  |  |  |
| $\mathrm{Cu^{2+}}$ | 0 | 0.1 |  |  |  |
| $\mathrm{Ag^{+}}$ | 0.2 | 0 | $-6.22^{*}$ | $-6.22^{*}$ | $-6.22^{*}$ |
| $\mathrm{NO_{3}^{-}}$ | 0.2 | 0 |  |  |  |
| $\mathrm{ClO_{4}^{-}}$ | 0 | 0.2 |  |  |  |

$^{a}$ Values for $f_{i} = 1$ are indicated by an asterisk. The last ion is the reference ion. Experimental values are given in parentheses.

$^{b}$ Shedlovsky and MacInnes.[11]

$^{c}$ Chloupek et al.[12]

$^{d}$ Guggenheim and Unmack.[13]

$^{e}$ Grahame and Cummings.[14]

$^{f}$ Finkelstein and Verdier.[15]

Table 6.2 Values of $\Delta\Phi$ for a Ag-AgCl electrode in HCl solutions at $25^\circ C^{a}$

| HCl, bulk (mol/L) | $\Phi_{0}-\Phi_{\infty}$ (mV) | $c_{Cl^{-}}^{0}/c_{Cl^{-}}^{\infty}$ | $(\mu_{Cl^{-}}^{\infty} -\mu_{Cl^{-}}^{0})/F(mV)$ |
| :---: | :---: | :---: | :---: |
| $10^{-4}$ | 0.0198 | 1.00961 | -0.226 |
| $5\times10^{-5}$ | 0.0737 | 1.0392 | -0.914 |
| $2\times10^{-5}$ | 0.359 | 1.200 | -4.32 |
| $10^{-5}$ | 0.915 | 1.604 | -11.22 |
| $5\times10^{-6}$ | 1.780 | 2.539 | -22.16 |
| $2\times10^{-6}$ | 3.21 | 5.499 | -40.58 |

$^{a}$ Chloride is the reference ion, and $\beta'$ values are taken to be zero.

对于零离子强度的溶液，连续混合结与受限扩散结的值分别与 Henderson 公式和 Planck 公式算出的结果相符（见第 6.3 节）。图 6.1 给出了对 HCl-KCl 结所作更广泛计算的结果。表 6.2 中的部分结果已见于表 2.1，并曾在讨论第二类电极在极稀溶液中的误差时涉及。表 6.2 表明，该误差中只有一小部分属于“液接电位”。

![Figure 6.1: Calculated values of ΔΦ for free-diffusion, restricted-diffusion, and continuous-mixture boundaries between HCl and KCl. (a-c) graphs are for given concentrations of KCl on one side of the boundary. (d-f) graphs are for a given ratio of concentrations on the two sides of the boundary. The dashed lines represent ideal-solution calculations; the solid lines include activity-coefficient corrections.](images/Figure_6_1.png)

我们的计算能够与其他计算及实验结果相比较的液接界只有一个，即 $0.1\,\text{M}$ HCl-$0.1\,\text{M}$ KCl 结。MacInnes 和 Longsworth[16] 对自由扩散型的该结作了计算，报告值为 $28.19\,\text{mV}$，可与本研究的 $27.31\,\text{mV}$ 相比。Spiro[17] 讨论了含液接界的电池（包括盐桥），所针对的是跨结离子强度恒定的结与连续混合型结，并计入了活度系数校正。对于该 HCl-KCl 结，Spiro 算得 $29.07\,\text{mV}$，我们算得 $27.47\,\text{mV}$。实验结果列于表 6.1。关于这些比较的进一步讨论，见文献 [4]。

## 6.6 含液接界的电池

一旦知道了液接界的浓度分布，就可以计算组成不均匀对电池电位的影响。该过程首先处理电极平衡，由此可用两电极相邻溶液中离子电化学势之差表示电池电位（见第 2 章）。求此差值需在液接界区对方程 2.68 积分。也可以按第 6.1 节的做法，得到含液接电位的表达式，而该液接电位已在确定浓度分布的过程中求出。

对于第 2.6 节中涉及浓度变化的单一电解质的电池，应直接计算该积分，因为单一电解质溶液的迁移数和活度系数通常已知得相当准确，而且电池电位与液接界的形成方式无关。

对于电池 2.114，它涉及高氯酸溶液与氯化钠溶液之间的液接界，其电池电位在第 6.1 节中表示为

$$
\begin{aligned}
F U &= F U^{\theta} + \frac{1}{2} R T \ln p_{H_{2}}^{\alpha} - R T \ln \frac{c_{H^{+}}^{\beta}c_{Cl^{-}}^{\delta}}{\rho_{0}^{2}} \\
&\quad - R T \ln (f_{H^{+}}^{\beta}f_{Cl^{-}}^{\beta}) + F(\Phi^{\delta} - \Phi^{\beta}),
\end{aligned} \tag{6.11}
$$

其中 $F U^{\theta}$ 对应于表 2.2 中的条目 7，$\Phi$ 以氯离子为参考。此时使用准静电位尤为方便，因为无须在结内选取中间溶液（见方程 2.116）。取 $c_{HClO_{4}}^{\beta} = 0.05\,\text{M}$、$c_{NaCl}^{\delta} = 0.1\,\text{M}$，并取氢逸度为 $1\,\text{bar}$，对方程 6.11 中各项求值，得到

$$
U = 0.222 + 0 + 0.136 + 0.0096 + 0.0281 = 0.396 V, \tag{6.12}
$$

其中 0.0281 一项对应于表 6.1 中的连续混合结。

盐桥常用于隔开两种电解质溶液，有时给出的目的是“消除液接电位”。如果能够界定所要消除的液接电位，现在就有条件判断这一目的是否达到。（回想一下，第 6.1 节中的定义取决于参考物种 $n.$ 的选取。）这样的盐桥可以是

$$
\underset{\text{in H}_{2}\text{O}}{\text{HCl (0.1 M)}} \;|\; \underset{\text{in H}_{2}\text{O}}{\text{KCl (0.2 M)}} \;|\; \underset{\text{in H}_{2}\text{O}}{\text{HCl (0.2 M)}}. \tag{6.13}
$$

显然，盐桥并不能使两种盐酸溶液中 $\mu_{Cl^{-}}$ 的值相等。若各结均为连续混合型，则这一结组合的 $\Delta\Phi$（以氯离子为参考）为 $5.78\,\text{mV}$；这可以与 0.1 和 $0.2\,\text{M}$ HCl 溶液之间单一直接液接界的值 $\Delta\Phi = 10.31\,\text{mV}$ 相比较。

如果 KCl 的迁移数等于 0.5，且可以忽略活度系数对 1 的偏离，则盐桥两个结组合的液接电位应随 KCl 浓度增大而减小。如果一定要使用盐桥，也可以考虑改用下列一组结

$$
\underset{\text{in H}_{2}\text{O}}{\text{HCl (0.1 M)}} \;|\; \underset{\text{in H}_{2}\text{O}}{\text{KCl (0.1 M)}} \;|\; \underset{\text{in H}_{2}\text{O}}{\text{KCl (0.2 M)}} \;|\; \underset{\text{in H}_{2}\text{O}}{\text{HCl (0.2 M)}}. \tag{6.14}
$$

对于这一组结，$\Delta\Phi = 1.24\,\text{mV}$；并且，若 KCl 的迁移数为 0.5，则当所有浓度按比例降低时，$\Delta\Phi$ 的值将趋近于零。

## 6.7 Nernst 方程的误差

Nernst 方程所作的近似，是忽略液接电位、并忽略溶液中离子的活度系数。表 6.1 可以大致反映液接电位的量级范围。在方程 6.11 所处理的例子中，活度系数项达 $10\,\text{mV}$，液接电位达 $28\,\text{mV}$。

在判断忽略活度系数与忽略液接电位哪一个更严重之前，应当先考察选用不同物种作为参考物种 $n$ 的影响。当然，如果活度系数和液接电位都保留，这一影响就会抵消。对于溶液 $\delta$ 与 $\epsilon$ 之间的液接界，此差值可表示为

$$
F(\Phi_{n^{*}}^{\delta} - \Phi_{n^{*}}^{\epsilon}) = F(\Phi_{n}^{\delta} - \Phi_{n}^{\epsilon}) + \frac{R T}{z_{n^{*}}} (\ln \frac{f_{n^{*}}^{\delta}}{f_{n^{*}}^{\epsilon}} - \frac{z_{n^{*}}}{z_{n}} \ln \frac{f_{n}^{\delta}}{f_{n}^{\epsilon}} ), \tag{6.15}
$$

其中所选作 $n$ 的物种由准静电位的下标标出。活度系数可用习题 4.4 的形式体系计算。

对于下述结，我们有：

$$
\overset{\epsilon}{0.1\,\text{N}\,\text{KCl}} \;|\; \overset{\delta}{0.1\,\text{N}\,\text{HCl}}
$$

$$
(\Phi_{K^{+}}^{\delta} - \Phi_{K^{+}}^{\epsilon}) - (\Phi_{Cl^{-}}^{\delta} - \Phi_{Cl^{-}}^{\epsilon}) = 0.87\,\text{mV} \tag{6.16}
$$

和

$$
(\Phi_{H^{+}}^{\delta} - \Phi_{H^{+}}^{\epsilon}) - (\Phi_{K^{+}}^{\delta} - \Phi_{K^{+}}^{\epsilon}) = 0. \tag{6.17}
$$

对于下述结，我们有：

$$
\overset{\epsilon}{0.2\,\text{N}\,\text{KCl}} \;|\; \overset{\delta}{0.1\,\text{N}\,\text{HCl}}
$$

$$
(\Phi_{K^{+}}^{\delta} - \Phi_{K^{+}}^{\epsilon}) - (\Phi_{Cl^{-}}^{\delta} - \Phi_{Cl^{-}}^{\epsilon}) = 4.01\,\text{mV} \tag{6.18}
$$

和

$$
(\Phi_{H^{+}}^{\delta} - \Phi_{H^{+}}^{\epsilon}) - (\Phi_{K^{+}}^{\delta} - \Phi_{K^{+}}^{\epsilon}) = -0.87 mV. \tag{6.19}
$$

对于下述结，我们有：

$$
\overset{\epsilon}{0.1\,\text{N}\,\text{KCl}} \;|\; \overset{\delta}{0.05\,\text{N}\,\text{KNO}_{3},\,0.05\,\text{N}\,\text{KCl}}
$$

$$
(\Phi_{K^{+}}^{\delta} - \Phi_{K^{+}}^{\epsilon}) - (\Phi_{Cl^{-}}^{\delta} - \Phi_{Cl^{-}}^{\epsilon}) = -0.54\,\text{mV} \tag{6.20}
$$

和

$$
(\Phi_{NO_{3}^{-}}^{\delta} - \Phi_{NO_{3}^{-}}^{\epsilon}) - (\Phi_{Cl^{-}}^{\delta} - \Phi_{Cl^{-}}^{\epsilon}) = 0. \tag{6.21}
$$

这些例子表明，液接电位可能有几 mV 的不确定度，取决于为离子 $n$ 选取的是哪种物种；在某些情况下，这一不确定度甚至可与 $\Delta\Phi$ 本身的大小相当。

下面分析下述电池：

$$
\overset{\alpha}{\text{Pt}(s)} | \overset{\beta}{\text{Li(Hg)}} | \overset{\delta}{\text{LiNO}_{3},\text{KNO}_{3}\text{ in H}_{2}\text{O}} | \text{过渡区} | \overset{\epsilon}{\text{AgNO}_{3},\text{KNO}_{3}\text{ in H}_{2}\text{O}} | \overset{\chi}{\text{Ag}(s)} | \overset{\alpha'}{\text{Pt}(s)} \tag{6.22}
$$

其中 $KNO_{3}$ 以同一浓度存在于整个电池中。过渡区含有 $LiNO_{3}$ 和 $AgNO_{3}$ 的浓度梯度。（可与电池 2.108 比较。）电池电位可表示为

$$
F U = -F(\Phi^{\alpha} - \Phi^{\alpha'}) = \mu_{Li}^{\beta} - \mu_{Ag}^{\chi} + \mu_{Ag^{+}}^{\epsilon} - \mu_{Li^{+}}^{\delta} \tag{6.23}
$$

或者

$$
F U = F U^{\theta} + R T \ln \frac{a_{Li}^{\beta}c_{Ag^{+}}^{\epsilon}}{c_{Li^{+}}^{\delta}} + R T \ln \frac{f_{Ag^{+}}^{\epsilon}f_{K^{+}}^{\delta}}{f_{Li^{+}}^{\delta}f_{K^{+}}^{\epsilon}} + F(\Phi^{\epsilon} - \Phi^{\delta}), \tag{6.24}
$$

其中 $\Phi$ 以钾离子为参考，且

$$
F U^{\theta} = \mu_{Li}^{0} - \mu_{Ag}^{0} + R T \ln \frac{\lambda_{Ag^{+}}^{\theta}}{\lambda_{Li^{+}}^{\theta}} \tag{6.25}
$$

和

$$
a_{Li}^{\beta} = \frac{\lambda_{Li}^{\beta}}{\lambda_{Li}^{0}} . \tag{6.26}
$$

方程 6.24 中的活度系数项可表示为

$$
\ln \frac{f_{Ag^{+}}^{\epsilon}f_{K^{+}}^{\delta}}{f_{Li^{+}}^{\delta}f_{K^{+}}^{\epsilon}} = 2(\beta_{AgNO_{3}}' - \beta_{KNO_{3}}')c_{NO_{3}^{-}}^{\epsilon} - 2(\beta_{LiNO_{3}}' - \beta_{KNO_{3}}')c_{NO_{3}^{-}}^{\delta}. \tag{6.27}
$$

对 $c_{KNO_{3}} = 0.1\,\text{M}$ 、 $c_{AgNO_{3}}^{\epsilon} = 0.01\,\text{M}$ 和 $c_{LiNO_{3}}^{\delta} = 0.01\,\text{M}$ 进行计算，得到活度系数项对 $U$ 的贡献为 -$2.0\,\text{mV}$ ，液接电位的贡献为 -$0.47\,\text{mV}$ 。可见此时 Nernst 方程相当准确，只是由活度系数引起的误差略大于由液接电位引起的误差。

若取如下条件

$$
c_{Ag^{+}}^{\epsilon} = c_{Li^{+}}^{\delta} \ll c_{K^{+}}, \tag{6.28}
$$

则电池电位的表达式变为

$$
F U = F U^{\theta} + R T \ln a_{Li}^{\beta} + 2R T(\beta_{AgNO_{3}}' - \beta_{LiNO_{3}}')c_{NO_{3}^{-}}. \tag{6.29}
$$

因此，测得的电池电位应是 $c_{NO_{3}^{-}}$ 的线性函数。当 $c_{NO_{3}^{-}} \rightarrow 0$ 时，由截距即可确定标准电池电位。也就不必外推到无迁移电池所必需的低浓度。所以，全程含有支持电解质的电池虽然无助于测定活度系数，却可用于测定标准电池电位。

## 6.8 跨膜电位

在许多实际关注的电池中，膜构成接界区的全部或一部分。方程 2.66 仍可用于评估跨膜的电化学势变化，尽管在化学势发生变化的区域，迁移数的数值可能存在一定的不确定性。

膜可分为四类。有些膜在电学上相对惰性，例如用于反渗透脱盐的醋酸纤维素膜，多孔玻璃圆盘也可归入这一类。离子交换膜的带电基团键合在膜基质上。[18] 因此，它们倾向于排斥与固定电荷同号的同离子。所以，在阳离子交换树脂中，阴离子的迁移数很小。这类膜用于电渗析脱盐。第三类包括玻璃、陶瓷和固体电解质。[19,20] 在化学势变化的区域氢离子迁移数为 1 的玻璃膜，可用来构成一种电极，该电极实质上与氢电极一样对氢离子可逆。由于比氢电极方便，这类电极被用于 pH 的测量。生物膜[21,22] 构成有趣的一类，人们已对其进行了广泛研究，以弄清活细胞如何输运物质、又如何工作而产生神经冲动。

## 6.9 浸没于电解质溶液中的荷电膜

离子交换膜和燃料电池膜通常本质上是聚合物，其固定电荷的离子与聚合物链共价结合。最简单的形式是物理或化学交联的聚合物；交联可防止膜浸入电解质时溶解。图 6.2 示出了浸入电解质溶液中的这种膜。平衡时，热力学决定膜吸收溶剂和离子的程度（聚合物可以是任意形状，例如珠粒）。电解质溶液记为 $s$ ，聚合物膜相记为 $m$ 。为明确起见，我们设固定离子带负电，其电荷数为 $z_{-}^{b}$ ，平衡膜中固定离子的浓度为 $c_{-}^{b}$ 。膜是电中性的，其中含有带正电的反离子，其电荷数为 $z_{+}$ 。电解质溶液中带正电的离子与膜中的相同。若情况并非如此，且电解质大量过量，则会发生离子交换，两相中的大部分离子将相同。溶液中带负电的离子，其电荷数为 $z_{-}$ 。

![Figure 6.2: Schematic of a charged crosslinked polymer membrane with negative charges covalently bound to the polymer chains in contact with an electrolytic solution. Some of the ions in the electrolytic solution enter the membrane.](images/Figure_6_2.png)

在平衡状态下，两个相中每种移动物种的化学势是相等的。

$$
\mu_{i}^{m} = \mu_{i}^{s}, \tag{6.30}
$$

其中 $i$ 指物种（溶剂［例如水］以及可移动的正、负离子）。为简单起见，忽略溶剂，只考察离子平衡的后果。这通常称为唐南平衡。我们以正离子为参考来定义两相的准静电位 $\Phi^{m}$ 和 $\Phi^{s}$ 。由方程 3.18

$$
\mu_{+}^{s} = R T \ln c_{+} + z_{+}F\Phi^{s} \tag{6.31}
$$

和

$$
\mu_{+}^{m} = R T \ln c_{+}^{m} + z_{+}F\Phi^{m}, \tag{6.32}
$$

其中 $c_{+}$ 是溶液中正离子的浓度。为简单起见，不带上下标的符号均指溶液相。可移动的负离子在两相中是同一种离子，其电化学势由方程 3.19 给出，

$$
\mu_{-}^{s} = R T \ln c_{-} + z_{-}F\Phi^{s} + R T (\ln f_{-} - \frac{z_{-}}{z_{+}} \ln f_{+}) + R T (\ln a_{-}^{\theta} - \frac{z_{-}}{z_{+}} \ln a_{+}^{\theta}) \tag{6.33}
$$

和

$$
\mu_{-}^{m} = R T \ln c_{-}^{m} + z_{-}F\Phi^{m} + R T (\ln f_{-}^{m} - \frac{z_{-}}{z_{+}} \ln f_{+}^{m}) + R T (\ln a_{-}^{\theta,m} - \frac{z_{-}}{z_{+}} \ln a_{+}^{\theta,m}) \tag{6.34}
$$

其中上标 $\theta$ 表示二级参考态。我们使用相同的二级参考态来定义两相的化学势。

方程 6.31 和 6.32 给出

$$
F(\Phi^{s} - \Phi^{m}) = \frac{R T}{z_{+}} \ln ( \frac{c_{+}^{m}}{c_{+}} ). \tag{6.35}
$$

将方程 6.33 和 6.34 代入方程 6.30 时，正是由于采用了相同的二级参考态，涉及它们的各项才被消去。于是方程 6.30、6.33 和 6.34 给出

$$
F(\Phi^{s} - \Phi^{m}) = \frac{R T}{z_{-}} \ln ( \frac{c_{-}^{m}}{c_{-}} ) + \frac{R T}{z_{-}} \ln ( \frac{f_{-}^{m}}{f_{-}} ) - \frac{R T}{z_{+}} \ln ( \frac{f_{+}^{m}}{f_{+}} ). \tag{6.36}
$$

消去方程 6.35 和 6.36 之间的电位差，得到

$$
( \frac{c_{+}^{m}}{c_{+}} ) \frac{1}{z+} \mathcal{F} = ( \frac{c_{-}^{m}}{c_{-}} ) \frac{1}{z-} , \tag{6.37}
$$

其中

$$
\mathcal{F} = ( \frac{f_{+}^{m}}{f_{+}} ) \frac{1}{z+} ( \frac{f_{-}^{m}}{f_{-}} )^{-} \frac{1}{z-} \tag{6.38}
$$

是两相活度系数的电中性组合。

两相的电中性可表示为

$$
z_{+}c_{+} + z_{-}c_{-} = 0 \tag{6.39}
$$

和

$$
z_{+}c_{+}^{m} + z_{-}c_{-}^{m} + z_{-}^{b}c_{-}^{b} = 0. \tag{6.40}
$$

溶液相中的离子物种由 $(M^{z_{+}} )_{\nu_{+}} (X^{z_{-}} )_{\nu_{-}}$ 表示，其中

$$
z_{+}\nu_{+} + z_{-}\nu_{-} = 0. \tag{6.41}
$$

联立方程 6.37 及 6.39 至 6.41，可得

$$
f_{m}^{-} \frac{1}{\nu+} W^{-} \frac{\nu-}{\nu+} + W = -Q, \tag{6.42}
$$

其中 $f_{m}$ 是膜中离子的平均摩尔活度系数与溶液相中该系数之比，

$$
f_{m} = ( \frac{f_{+}^{m}}{f_{+}} )^{\nu_{+}}( \frac{f_{-}^{m}}{f_{-}} )^{\nu_{-}}, \tag{6.43}
$$

W 是同离子在膜中与在电解质溶液中的浓度之比，

$$
W = \frac{c_{-}^{m}}{c_{-}} , \tag{6.44}
$$

而 $Q$ 是膜中电荷密度与电解质溶液中电荷密度之比。

$$
Q = \frac{z_{-}^{b}c_{-}^{b}}{z_{+}c_{+}} . \tag{6.45}
$$

方程 6.42 是我们的主要结果。由此可将膜中同离子的浓度表示为膜上电荷与外部电解质溶液浓度的函数。有趣的是，该问题的解只是三个无量纲量之间的一个相当简单的关系式。 $Q$ 为负值，这正反映了我们的膜带负电这一事实。若假设 $f_{m} = 1$ ，即膜中与电解质溶液中的活度系数相同（它们不必等于 1），则可设定 W 的值并算出相应的 $Q$ 。对 $\nu_{-}/\nu_{+} = 1/2$ 、1 和 2 三种情形，结果绘于图 6.3。膜中反离子的浓度可由方程 6.40 直接求得。

在上面讨论中，膜中的电荷密度等于 $Fz_{-}^{b}c_{-}^{b}$ 。这一数值是在膜完全电离时得到的。然而，聚合物中的电离程度受沿聚合物主链的库仑斥力影响。在荷电程度高的体系中，这种斥力导致部分电离，即相当多的反离子仍紧邻固定离子。这种现象有时称为反离子凝聚。[23] 此时，必须将 $c_{-}^{b}$ 解释为膜内的有效电荷浓度。这种荷电很稀的膜类似于第 23 章讨论的半导体固体，后者假定带电基团是电离的。

如果 $c_{-}^{b}$ 可独立确定，那么测定 $c_{+}^{m}$ 随 $c_{+}$ 的变化（例如滴定膜中的同离子），即可得到平衡膜中相对于外部溶液的活度系数。用实验测得的 W 随 $Q$ 变化的数值代入方程 6.42，即可得到 $f_{m}$ 。若该电解质的平均质量摩尔活度系数已有表征（例如表 4.1 至 4.3 以及图 4.2 和 4.3），或已按第 4.6 节所述方法测定，便可算出该系数。值得注意的是，活度系数的二级参考态通常取为无限稀释的电解质溶液。

![Figure 6.3: Dependence of the coion and counterion concentrations in the membrane on concentration of the electrolytic solution for different values of v-/v+. Ion concentrations in the membrane are normalized by the charge concentration within the membrane, assumed to be negatively charged. fm has been taken to be unity.](images/Figure_6_3.png)

以对其中一种可移动离子可逆的参比电极测得的两个平衡相之间的电位差为零。因此，该电位差与两相间的准静电位差（ $\Phi^{s} - \Phi^{m}$ ）无关，而后者显然不为零。结合方程 6.35，测定膜中同离子的浓度即可测出（ $\Phi^{s} - \Phi^{m}$ ）。

最后，带有正固定电荷的膜也可类似处理；此时同离子为正离子，并按图 6.3 那样被排斥，反离子则为负离子。

## 习题

6.1 处理下述电池的电位：

$$
\overset{\alpha}{\text{Pt}(s),\,\text{H}_{2}(g)} | \overset{\beta}{\text{HCl in H}_{2}\text{O}} | \text{过渡区} | \overset{\delta}{\text{KNO}_{3}\text{ in H}_{2}\text{O}} | \overset{\epsilon}{\text{K(Hg)}} | \overset{\alpha'}{\text{Pt}(s).}
$$

(a) 借助每个电极的平衡关系以及中性组分化学势的定义，用各相中（电子除外）各物种的化学势和电化学势表示电池电位。

(b) 简要讨论如何利用方程 2.66 或 2.68 处理接界区。

(c) 标准电池电位的表达式是什么，它的值是多少？

(d) 用准静电位重新表示 (a) 的结果，并务必在定义准静电位时指明参考离子。

(e) 写出该电池的 Nernst 方程。

(f) $\beta$ 和 $\delta$ 两溶液的电解质浓度均为 $0.1\,\text{mol/kg}$ 。试对 (d) 的结果中出现的任一活度系数组合给出数值估计，并分别说明 Debye-Hückel 项的贡献与 Debye-Hückel 项以外各项的贡献。

(g) 你预期 (d) 的结果中出现的液接电位大小约为（选择一项）：(i) $2\,\text{mV}$ ，(ii) $10\,\text{mV}$ ，还是 (iii) $30\,\text{mV}$ ？

6.2 利用在大表面积电极上沉积铜的方法，可从含硫酸钠和硫酸（作为支持电解质）的稀水废液中除去铜离子。若出水口处的电极相对于当量甘汞电极可维持在 -$0.25\,\text{V}$ 而不致析氢过甚，则出水中铜的浓度最低可降至多少？请同时以 mg/L 表示答案。（铜的摩尔质量为 $63.5\,\text{g/mol}$ 。）可应用 Nernst 方程，并忽略液接电位与活度系数修正。

6.3 尽可能准确地估计下述电池的电位：

$$
\text{Fe} | \text{2 M FeCl}_{2}\text{ in H}_{2}\text{O} | \text{Membrane} | \text{2 M FeCl}_{3}, \text{0.5 M FeCl}_{2}\text{ in H}_{2}\text{O} | \text{Inert graphite.}
$$

尽可能用符号表示所有各项。有些参数可能难以估计，但含有这些参数的项可能很小。请尽最大努力对总电池电位作出数值估计，而不必花过多时间去获取准确的参数值。

6.4 对于下述电池：

$$
\overset{\alpha}{\text{Pt}(s)} | \overset{\beta}{\text{Hg}(l)} | \overset{\delta}{\text{Hg}_{2}\text{Cl}_{2}(s)} | \overset{\epsilon}{\text{KCl saturated in H}_{2}\text{O}} | \text{过渡区} | \overset{\lambda}{\text{Hg ions in 4 M NaCl soln}} | \overset{\phi}{\text{Hg}(l)} | \overset{\alpha'}{\text{Pt}(s),}
$$

其反应、$F U^{\theta}$ 与 $U^{\theta}$ (V) 列于下表。

| Reaction | $F U^{\theta}$ | $U^{\theta}$ (V) |
| :---: | :---: | :---: |
| 1. $Hg_{2}^{2+} \rightarrow 2Hg^{2+} + 2e^{-}$ | $\frac{1}{2}\mu_{H_{2}}^{*} - \frac{1}{2}R T\ln\lambda_{Hg_{2}^{2+}}^{\theta} + R T\ln(\lambda_{Hg^{2+}}^{\theta}/\lambda_{H^{+}}^{\theta})$ | 0.920 |
| 2. $Hg \rightarrow Hg^{2+} + 2e^{-}$ | $\frac{1}{2}\mu_{H_{2}}^{*} - \frac{1}{2}\mu_{Hg}^{0} + \frac{1}{2}R T\ln\lambda_{Hg^{2+}}^{\theta}/(\lambda_{H^{+}}^{\theta})^{2}$ | 0.8545 |
| 3. $2Hg \rightarrow Hg_{2}^{2+} + 2e^{-}$ | $\frac{1}{2}\mu_{H_{2}}^{*} - \mu_{Hg}^{0} + \frac{1}{2}R T\ln\lambda_{Hg_{2}^{2+}}^{\theta}/(\lambda_{H^{+}}^{\theta})^{2}$ | 0.789 |
| 4. $Hg + 2Cl^{-} \rightarrow HgCl_{2} + 2e^{-}$ | $\frac{1}{2}\mu_{H_{2}}^{*} - \frac{1}{2}\mu_{Hg}^{0} - R T\ln\lambda_{Cl^{-}}^{\theta} + \frac{1}{2}R T\ln\lambda_{HgCl_{2}}^{\theta}/(\lambda_{H^{+}}^{\theta})^{2}$ | 0.4768 |
| 5. $Hg + 3Cl^{-} \rightarrow HgCl_{3}^{-} + 2e^{-}$ | $\frac{1}{2}\mu_{H_{2}}^{*} - \frac{1}{2}\mu_{Hg}^{0} - \frac{3}{2}R T\ln\lambda_{Cl^{-}}^{\theta} + \frac{1}{2}R T\ln\lambda_{HgCl_{3}^{-}}^{\theta}/(\lambda_{H^{+}}^{\theta})^{2}$ | 0.4434 |
| 6. $Hg + 4Cl^{-} \rightarrow HgCl_{4}^{2-} + 2e^{-}$ | $\frac{1}{2}\mu_{H_{2}}^{*} - \frac{1}{2}\mu_{Hg}^{0} - 2R T\ln\lambda_{Cl^{-}}^{\theta} + \frac{1}{2}R T\ln\lambda_{HgCl_{4}^{2-}}^{\theta}/(\lambda_{H^{+}}^{\theta})^{2}$ | 0.4138 |
| 7. $Hg_{2}^{2+} + 6Cl^{-} \rightarrow 2HgCl_{3}^{-} + 2e^{-}$ | $\frac{1}{2}\mu_{H_{2}}^{*} - \frac{1}{2}R T\ln\lambda_{Hg_{2}^{2+}}^{\theta}(\lambda_{H^{+}}^{\theta})^{2} - R T\ln(\lambda_{Cl^{-}}^{\theta})^{3}/\lambda_{HgCl_{3}^{-}}^{\theta}$ | 0.09787 |
| 8. $Hg_{2}^{2+} + 8Cl^{-} \rightarrow 2HgCl_{4}^{2-} + 2e^{-}$ | $\frac{1}{2}\mu_{H_{2}}^{*} - \frac{1}{2}R T\ln\lambda_{Hg_{2}^{2+}}^{\theta}(\lambda_{H^{+}}^{\theta})^{2} - R T\ln(\lambda_{Cl^{-}}^{\theta})^{4}/\lambda_{HgCl_{4}^{2-}}^{\theta}$ | 0.03852 |

使右电极的电位相对于左电极维持在 $-0.1\,\text{V}$。在体系基本处于平衡、且上表已给出氯化物溶液中若干汞物种的标准电极电位的条件下，试估算总汞浓度及其在主要汞物种之间的分布。饱和 KCl 溶液可取为 $4.17\,\text{M}$。计算中忽略活度系数与液接电位的修正。

6.5 对于习题 6.4 中的电池，试对液接电位作数值估算。同样，你可以将所有活度系数均取为 1。

6.6 用于生产 $Cl_{2}$ 和 NaOH 的电池可以表示如下：

$$
\overset{\alpha}{\text{Pt}(s),\,\text{H}_{2}(g)} | \overset{\beta}{\text{NaOH in H}_{2}\text{O (2.8 mol/kg)}} | \text{过渡区} | \overset{\delta}{\text{NaCl in H}_{2}\text{O (3.2 mol/kg)}} | \overset{\alpha'}{\text{Pt}(s),\,\text{Cl}_{2}(g)}
$$

（图示各列依次为 $H_{2}(g)$、$H_{2}O$ 区域、$H_{2}O$、$Cl_{2}(g)$；两种溶液的浓度分别为 $2.8\,\text{mol/kg}$ 与 $3.2\,\text{mol/kg}$。）试用指定相中指定物种的化学势和电化学势，写出开路电池电位的表达式；给出标准电池电位的表达式，并求出该量的数值。

6.7 对于习题 6.6 中的电池，得到电池开路电位的 Nernst 方程。

6.8 对于习题 6.6 中的电池，估计液接电位的数值。确保你的方法和假设清晰。

6.9 在习题 6.6 电池过渡区的某点，NaOH 的质量摩尔浓度为 $2.5\,\text{mol/kg}$ ，NaCl 的质量摩尔浓度为 $0.2\,\text{mol/kg}$ 。试用公式说明你将如何求算溶质的相关活度系数和溶剂的渗透系数。列出你在计算中将要用到的几乎所有参数的数值，但不必真正进行计算。

6.10 在习题 6.6 中，用什么样的参比电极 (而不是像 $Cl_{2}$ 或 $H_{2}$ 这样的气体电极) 来探测电池两侧溶液中的电位？

6.11 用 $0.1\,\text{mol/kg}$ KOH 溶液在填充柱中吸收空气流中的二氧化碳。在流体离开柱底之前，KOH 几乎全部转化为 $KHCO_{3}$。试估算柱顶液体相对于柱底液体的静电位。$KHCO_{3}$ 中的 $H$ 从何而来？假设为稀溶液且无电流通过。温度为 $25^\circ\text{C}$。

6.12 某电化学电池的一个区域含有 $0.2\,\text{mol/kg}$ HCl 的 $H_{2}O$ 溶液，第二个区域含有 $0.1\,\text{mol/kg}$ HCl 的 $H_{2}O$ 溶液。将密度较小的溶液置于竖直管中密度较大的溶液之上，使两种溶液相互扩散。每种溶液中都浸入一支银-氯化银电极和一支氢电极——共四支电极（见图 6.4）。请尽你所能计算各溶液中 HCl 的活度系数 $\gamma_{\pm}$ ，并写出计算过程。

6.13 在本质上组成均匀的溶液中，处理由一个氢电极和一个 Ag-AgCl 电极组成的两个电池的电位差。也就是说，参考图 6.4，计算 $U_{4} - U_{2}$ 和 $U_{3} - U_{1}$ 的数值。

6.14 考虑两种溶液之间的液接界（见图 6.4）。

(a) 你认为 $0.1\,\text{mol/kg}$ 溶液还是 $0.2\,\text{mol/kg}$ 溶液中的静电位更高？

(b) 定性描述两种溶液之间这种静电位差得以建立的机制。

(c) 如果该液接界由稳态扩散穿过多孔玻璃塞形成，而不是以不受限制的方式进行瞬态扩散形成，那么这个电位差是否会得出不同的数值？请解释。

![Figure 6.4: Four electrodes in a cell with a liquid junction.](images/Figure_6_4.png)

6.15 试处理习题 6.12 电池中两个氢电极之间的电位差 $U_{2} - U_{1}$ ，并求出其数值。请以电极 1 为参考，给出电极 2、3 和 4 的电位数值，从而概括四支电极的电位。（这一概括还需要习题 6.13 的结果。）

6.16 为得到习题 6.12 电池中结区的浓度分布，你会尝试求解哪个方程？对于方程中出现的各项物性参数，宜取怎样的数值？（本题的这一部分可能需要参阅第 11 章或第 17 章。）

在确定浓度分布之后，为得到结区中静电位的分布，你会尝试求解哪个方程？对于该方程中出现的物性参数，你会取用怎样的数值？在同时确定了浓度分布与电位分布之后，你又将如何着手确定结区内的电荷分布？

## 符号说明

- $a_{i}$ 物种 $i$ 的相对活度

- $a_{i}^{\theta}$ 表示二级参考态的量， $\text{L/mol}$

- $c_{i}$ 物种 $i$ 的摩尔浓度， $\text{mol/L}$

- $D_{i}$ 物种 $i$ 的扩散系数， $cm^{2}/s$

- $f_{i}$ 物种 $i$ 的摩尔活度系数

- $F$ 法拉第常数，$96,487\,\text{C/mol}$

- $i$ 电流密度， $A/cm^{2}$

- $L$ 限制扩散结的厚度， $\text{cm}$

- $p_{i}$ 物种 $i$ 的分压或逸度， $\text{bar}$

- $R$ 通用气体常数， $8.3143\,\text{J/mol}$ \cdot $K$

- $t_{i}^{0}$ 物种 $i$ 相对于物种 0 速度的迁移数

- $T$ 绝对温度， $K$

- $u_{i}$ 物种 $i$ 的淌度， $cm^{2}\cdot mol/J\cdot s$

- $U$ 开路电池电位， $V$

- $U^{\theta}$ 标准电池电位， $V$

- $x$ 距离， $\text{cm}$

- $z_{i}$ 物种 $i$ 的电荷数

- $\kappa$ 电导率， $\text{S/cm}$

- $\lambda_{i}$ 物种 $i$ 的绝对活度

- $\lambda_{i}^{\theta}$ 表示二级参考态的量， $\text{kg/mol}$

- $\mu_{i}$ 物种 $i$ 的电化学势， $\text{J/mol}$

- $\rho_{0}$ 纯溶剂密度， $g/cm^{3}$

- $\Phi$ 电位， $V$

## 参考文献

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

## 第二部分：电极动力学与界面现象

分析电化学系统所需的第二个基础电化学领域，是了解界面上发生的过程。本部分论述电化学这一领域的各个方面，特别是双电层结构模型与电极过程动力学。最后，还讨论电动现象与电毛细现象；这些现象在分析电化学系统时虽然常常可以忽略，但它们是电化学与胶体化学的基本组成部分。

## 第二部分：电极动力学与界面现象

分析电化学系统所需的第二个基础电化学领域，是了解界面上发生的过程。本部分论述电化学这一领域的各个方面，特别是双电层结构模型与电极过程动力学。最后，还讨论电动现象与电毛细现象；这些现象在分析电化学系统时虽然常常可以忽略，但它们是电化学与胶体化学的基本组成部分。
