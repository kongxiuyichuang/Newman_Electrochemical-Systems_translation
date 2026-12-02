# 第 13 章：热效应

电化学系统具有传质与化学反应的复杂相互作用，如前面各章所述。但等温的情形很少见。热量在系统中产生并被移出系统，温度还会因蒸发、冷凝和沉淀而改变。本章需要描述传质如何在非均匀温度场中被改变，然后讨论化学成分复杂区域中传热的基本关系。各梯度与传热、传质速率所构成的组合是相互耦合的，因此在给定相内，传热会影响传质，反之亦然。相间传质也能产生热，这在电化学系统中尤为重要。第 13.3 节讨论可逆与不可逆产热，以说明它如何取决于电流和表面过电位。第 13.4 节讨论这些复杂系统中电状态量化的若干方面，这一功能在等温系统中由参比电极承担。该节还给出另一种计算界面产热的方法，它或许更为简便，且无需使用量热计。该方法需测量各电极的开路电位随单个电极温度的变化，从而可确定热究竟在哪个电极处产生。对整体电池的开路电位的温度依赖性作类似测量，则可将完整电池中的可逆产热与电池反应的熵变联系起来。

Hirschfelder 等人 [1] 对支配性的输运定律作了完整而严格的描述。本节的目的在于说明：若把 $\mu_{i}$ 视为离子物种的电化学势（而不是化学势），这些方程同样适用于电化学系统。Agar[2] 和 Denbigh[3] 对这里所涉及的不可逆热力学作了清晰易懂的阐述。

## 13.1 热扩散

多组分扩散方程 12.1 将扩散的驱动力与因物种相对运动而产生的阻力联系起来。当温度和压力梯度同时存在时，其推广形式为 [1]

$$
\begin{aligned}
&\quad c_{i}(\nabla\mu_{i} + \overline{S}_{i}\nabla T - \frac{M_{i}}{\rho} \nabla p) - R T \sum_{j} \frac{c_{i}c_{j}}{c_{T}\mathcal{D}_{i j}} ( \frac{D_{j}^{T}}{\rho_{j}} - \frac{D_{i}^{T}}{\rho_{i}} )\nabla \ln T \\
&= R T \sum_{j} \frac{c_{i}c_{j}}{c_{T}\mathcal{D}_{i j}} (\mathbf{v}_{j} - \mathbf{v}_{i}),
\end{aligned} \tag{13.1}
$$

其中 $\overline{S}_{i}$ 和 $D_{i}^{T}$ 分别为物种 $i$ 的偏摩尔熵和热扩散系数。第一处修改是：扩散与迁移的驱动力现在按该方程的第一项写出。即使温度和压力发生变化，这些驱动力之和现在也为零。此外，它们能正确描述重力场或离心场中的平衡（参见习题 13.1）。另外，如果 $\nabla T \neq$ 0，则 $\nabla\mu_{i}$ 本身没有意义，因为此时熵的一级参考态不再相消。

第二处修改是引入热扩散，即方程 13.1 中含 $\nabla ln T$ 的那些项。除 $n - 1$ 个驱动力 $c_{i}[\nabla\mu_{i} + \overline{S}_{i}\nabla T - (M_{i}/\rho)\nabla p]$ 之外，温度梯度是系统中新增的一个驱动力；为简洁起见，这些驱动力有时记作 $d_{i}$。压力梯度其实并不是传热和传质的独立驱动力；相反，它是流体流动的驱动力，如第 15 章所述。温度梯度可以贡献于传质，如方程 13.1 所示。这一过程称为热扩散，也称 Soret 效应，即在溶液中维持的温度梯度会导致组成的变化。其逆过程称为 Dufour 效应，将在下一节提到。然而，热扩散在工业系统中通常并不重要。热扩散系数 $D_{i}^{T}$ 是附加的输运性质，其中只有 $n - 1$ 个是独立的，因为它们总是以差值的形式出现在方程 13.1 中。把 $D_{i}^{T} /\rho_{i}$ 称为热扩散系数更有意义，因为该量具有 $cm^{2}/s$ 的单位，并且对二元溶液而言 $D_{A}^{T} /\rho_{A} - D_{B}^{T} /\rho_{B}$ 近似为常数。因此，我们定义一组冗余的系数

$$
A_{j}^{i} = \frac{D_{j}^{T}}{\rho_{j}} - \frac{D_{i}^{T}}{\rho_{i}} \tag{13.2}
$$

以便节省符号，并使 $A_{j}^{i}$ 具有 $cm^{2}/s$ 的单位。

对于二元电解质，联立方程 13.1 可得

$$
\mathbf{N}_{+} = - \frac{\nu_{+}\mathcal{D}}{\nu R T} \frac{c_{T}}{c_{0}} c(\nabla\mu_{e} + \overline{S}_{e}\nabla T - \frac{M_{e}}{\rho} \nabla p) + \frac{\mathbf{i}t_{+}^{0}}{z_{+}F} + c_{+}\mathbf{v}_{0} + c_{+}\mathcal{D}\sigma\nabla T. \tag{13.3}
$$

这是方程 12.8 的推广，其中 $\mathcal{D}$ 和 $t_{+}^{0}$ 由方程 12.10 和 12.11 定义，而 $\sigma$ 称为 Soret 系数，即

$$
\sigma = \frac{1}{\mathcal{D}T} (t_{-}^{0}A_{0}^{+} + t_{+}^{0}A_{0}^{-}). \tag{13.4}
$$

若以质量分数为驱动力、以质量平均速度为参考速度，方程 12.19 现在变为

$$
\begin{aligned}
\mathbf{N}_{+} &= - \nu_{+} \frac{\rho D}{M_{e}} \nabla\omega_{e} + \frac{\mathbf{i}t_{+}}{z_{+}F} + c_{+}\mathbf{v} - \frac{\nu_{+}\mathcal{D}c_{T}c}{\nu} \frac{M_{0}}{R T\rho} (\overline{V}_{e} - \frac{M_{e}}{\rho} )\nabla p \\
&\quad + c_{+}\omega_{0}\sigma\mathcal{D}\nabla T,
\end{aligned} \tag{13.5}
$$

其中 $D$ 由方程 12.12 给出，$t_{+}$ 由方程 12.17 之后给出。因此，微分物料平衡 12.17 由下式代替：

$$
\rho(\frac{\partial\omega_{e}}{\partial t} + \mathbf{v}\cdot\nabla\omega_{e}) = \nabla\cdot(\rho D\nabla\omega_{e}) - \frac{M_{e}\mathbf{i}\cdot\nabla t_{+}}{z_{+}\nu_{+}F} + \frac{M_{0}}{\nu}\nabla\cdot[\mathcal{D}c_{T}\omega_{e}(\overline{V}_{e} - \frac{M_{e}}{\rho})\frac{\nabla p}{R T}] - \nabla \cdot (\omega_{e}\omega_{0}\rho\mathcal{D}\sigma\nabla T). \tag{13.6}
$$

由熵产生和热力学第二定律可知，$\sigma$ 受下述不等式的约束

$$
\sigma^{2} \leq \frac{c_{T}k'}{\nu c_{0}c\mathcal{D}R T^{2}} , \tag{13.7}
$$

其中 $k'$ 是热导率（参见第 13.2 节）。因此，$\sigma$ 可正可负，取决于在热扩散作用下是溶剂还是电解质向热壁迁移。

按照第 12.6 节和第 12.7 节的推导，我们可以将方程 13.1 求逆，进而得到

$$
\mathbf{i} = - \frac{\kappa}{F} \sum_{i} \frac{t_{i}^{0}}{z_{i}} (\nabla\mu_{i} + \overline{S}_{i}\nabla T - \frac{M_{i}}{\rho} \nabla p) - F\sum_{i}z_{i}c_{i}A_{i}^{0}\nabla \ln T, \tag{13.8}
$$

其中迁移数 $t_{i}^{0}$ 和电导率 $\kappa$ 分别由方程 12.63 和 12.60 给出。

对于二元电解质，该方程变为

$$
\begin{aligned}
\mathbf{i} &= - \frac{\kappa t_{+}^{0}}{z_{+}\nu_{+}F} (\nabla\mu_{e} + \overline{S}_{e}\nabla T - \frac{M_{e}}{\rho} \nabla p) - z_{+}\nu_{+}F c A_{+}^{-}\nabla \ln T \\
&\quad - \frac{\kappa}{z_{-}F} (\nabla\mu_{-} + \overline{S}_{-}\nabla T - \frac{M_{-}}{\rho} \nabla p).
\end{aligned} \tag{13.9}
$$

$\mu_{e}$ 的全导数是

$$
\begin{aligned}
\nabla\mu_{e} &= ( \frac{\partial\mu_{e}}{\partial m} )_{T,p}\nabla m + ( \frac{\partial\mu_{e}}{\partial T} )_{m,p}\nabla T + ( \frac{\partial\mu_{e}}{\partial p} )_{m,T}\nabla p \\
&= \nu R T(1 + \frac{\partial \ln \gamma_{\pm}}{\partial \ln m} )_{T,p} \frac{\nabla m}{m} - \overline{S}_{e}\nabla T + \overline{V}_{e} \nabla p,
\end{aligned} \tag{13.10}
$$

因此，方程 13.9 中括号内的第一项也可以写作

$$
\nabla\mu_{e} + \overline{S}_{e}\nabla T - \frac{M_{e}}{\rho} \nabla p = \frac{\nu R T}{\omega_{e}\omega_{0}} (1 + \frac{\partial \ln \gamma_{\pm}}{\partial \ln m} )_{T,p}\nabla\omega_{e} + (\overline{V}_{e} - \frac{M_{e}}{\rho} )\nabla p. \tag{13.11}
$$

注意，方程 13.9 中出现的热扩散系数组合与方程 13.3、13.4 和 13.6 中出现的不相同。在方程 13.9 中，$A_{+}^{-}\nabla ln T$ 项是新出现的，它表明温度梯度如何直接影响电流流动。由此可见，热、质量和电荷的通量在某种意义上都是相互关联的。

在温度变化的溶液中定义电位，比在组成变化的溶液中更为困难。即使使用参比电极，也必须考虑电极引线与电位测量装置之间的热电效应（见第 13.4 节和 Newman[4]）。方程 13.9 是表示传导效应的方程 11.23 或 12.27 的类似形式，即欧姆定律的推广。目前，我们暂以 $\nabla\mu_{-} + \overline{S}_{-}\nabla T - (M_{-}/\rho)\nabla p$ 表示溶液电状态空间变化的影响。

Tyrrell[5] 综述了电解质溶液中 Soret 系数的一些测量结果。$\sigma$ 的值约为 2 至 $5 \times 10^{-3} K^{-1}$。

## 13.2 产热、能量守恒与传热

电解质溶液与非电解质溶液由相同的基本方程描述，只是当化学势 $\mu_{i}$ 适用于离子物种时，须注意将其视为电化学势。由热力学第一定律可导出微分能量平衡，其中包含流动流体的动能。再用动量方程 15.4 减去这部分机械能，即得热能平衡。借助混合物的相应热力学关系，可将其写成如下形式 [6]

$$
\begin{aligned}
&\quad \rho\hat{C}_{p}( \frac{\partial T}{\partial t} + \mathbf{v} \cdot \nabla T) + ( \frac{\partial \ln \rho}{\partial \ln T} )_{p,\omega} ( \frac{\partial p}{\partial t} + \mathbf{v} \cdot \nabla p) \\
&= -\nabla \cdot \mathbf{q} - \tau∶\nabla\mathbf{v} + \sum_{i}\overline{H}_{i}(\nabla \cdot \mathbf{J}_{i} - R_{i}).
\end{aligned} \tag{13.12}
$$

右侧最后一项表示由扩散、迁移和化学反应引起的热效应。其中， $J_{i}$ 是物种 $i$ 相对于质量平均速度的通量密度：

$$
\mathbf{J}_{i} = \mathbf{N}_{i} - c_{i}\mathbf{v}. \tag{13.13}
$$

右侧第二项和第三项以及左侧最后一项表示机械能向热能的不可逆与可逆转化，其中 $\tau$ 是应力（参见第 15.2 节）。$-\tau :\nabla v$ 这一项称为黏性耗散。

热通量 $q$ 可以表示为

$$
\mathbf{q} = \sum_{i}\overline{H}_{i}\mathbf{J}_{i} - k\nabla T + \mathbf{q}^{(x)}, \tag{13.14}
$$

这三项分别是：由物种相互扩散所携带的热量、通过热导率 $k$ 的传导传热，以及由下式给出的 Dufour 能量通量密度：

$$
\mathbf{q}^{(x)} = -\sum_{i} \frac{D_{i}^{T}}{\rho_{i}} c_{i}(\nabla\mu_{i} + \overline{S}_{i}\nabla T - \frac{M_{i}}{\rho} \nabla p). \tag{13.15}
$$

Dufour 效应是热扩散的逆效应，已在第 13.1 节讨论，它说明了相互扩散所诱导的热量的收支。热扩散系数 $D_{i}^{T}$ 与上一节引入的相同。同样，Dufour 效应在工业系统中通常并不重要。将方程 13.14 代入方程 13.12，得到

$$
\begin{aligned}
&\quad \rho\hat{C}_{p}( \frac{\partial T}{\partial t} + \mathbf{v} \cdot \nabla T) + ( \frac{\partial \ln \rho}{\partial \ln T} )_{p,\omega} ( \frac{\partial p}{\partial t} + \mathbf{v} \cdot \nabla p) \\
&= \nabla \cdot (k\nabla T) - \nabla \cdot \mathbf{q}^{(x)} - \sum_{i}\mathbf{J}_{i}\cdot \nabla \overline{H}_{i} - \tau∶\nabla\mathbf{v} - \sum_{i}\overline{H}_{i}R_{i}.
\end{aligned} \tag{13.16}
$$

扩散和迁移引起的热效应现在以修正形式出现。

对于 $20^\circ\text{C}$ 的水，$\partial ln \rho/\partial T = - 0.207 \times 10^{-3} K^{-1}$。由于 $C_{p} = 4.1819\,\text{J}$/g $\cdot K$，方程 13.16 左侧最后一项中 $1\,\text{bar}$ 的压力变化仅相当于第一项中 $0.00145\,\text{K}$ 的温度变化。因此，对于凝聚相，方程 13.16 中的压力项通常可以忽略。更一般地，系统中的压力变化需通过求解流体力学（第 15 章）来计算。

对于二元电解质，热通量可表示为

$$
-k\nabla T + \mathbf{q}^{(x)} = -k'\nabla T + \mathcal{D}T\sigma\mathbf{d}_{e} + \frac{z_{+}c_{+}F}{\kappa} A_{+}^{-}\mathbf{i}. \tag{13.17}
$$

这里已由方程 13.9 引入电流密度，以避免在溶液中使用电位。这也意味着，如果不允许任何电流通过溶液，所测得的热导率会略有不同：

$$
k' = k - \frac{(z_{+}\nu_{+}Fc)^{2}}{\kappa T} (A_{-}^{+})^{2}. \tag{13.18}
$$

若再进一步，要求所有物种的通量为零，则有

$$
\mathbf{q} = -k^{''}\nabla T, \tag{13.19}
$$

其中

$$
k^{''} = k' - \frac{\mathcal{D}R c_{0}c}{c_{T}} T^{2}\sigma^{2}. \tag{13.20}
$$

因此，若未特别注意系统内组成会发生变化，并让系统在热扩散方面达到稳态，则热通量的测量给出的是热导率 $k^{''}$ 而不是 $k'$。要得到 $k'$，必须另行测量 Soret 系数。显然，在文献中报道或使用热导率时需谨慎。不过，$k, k'$ 和 $k^{''}$ 之间的差异通常很小（见习题 13.11）。$k^{''}$ 的多组分形式将在后面的方程 13.26 中给出。总之，当 $d_{i} = 0$ 时适用 $k$，当 $\mathbf{i} = 0$ 时适用 $k'$，而 $k^{''}$ 显然就是实验中传质速率为零时自然会测得的热导率，这种情况比设法保持所有 $d_{i}$ 都等于零更容易实现。（热力学第二定律表明 $k^{''}$ 从不为负；参见方程 13.7。）

电系统与非电系统之间的一个重要区别在于：由于电流通过，电能会转化为热能，即焦耳热。这源于热通量方程 13.14 中的第一项。例如，电流密度 $i$ 可与通量密度 $i = F\sum_{i}z_{i}J_{i}$ 相联系；在温度、压力和组成均匀的溶液中，偏摩尔焓与电化学势相关，因而与电位相关。

$$
\nabla \overline{H}_{i} = \nabla\mu_{i} = z_{i}F\nabla\Phi, \tag{13.21}
$$

这一关系在第 2.2 节中已按此意义使用。因此，

$$
-\nabla \cdot \sum_{i}\overline{H}_{i}\mathbf{J}_{i} = -\sum_{i}\mathbf{J}_{i} \cdot \nabla \overline{H}_{i} = -\mathbf{i} \cdot \nabla\Phi = \frac{\mathbf{i} \cdot \mathbf{i}}{\kappa} . \tag{13.22}
$$

因此我们得出结论：方程 13.14 中的第一项绝非可以忽略，而方程 13.16 右侧的第三项可以部分归因于焦耳热。

当 $k'$ 为常数，或 $\rho$ 和 $C_{p}$ 为常数时，宜将热扩散率定义为 $k'/\rho\hat{C}_{p}$。于是热能平衡 13.16 类似于对流扩散方程 11.21，但带有由焦耳热、黏性耗散和化学反应产热构成的源项。对于 $20^\circ\text{C}$ 的水，热扩散率的值为 $1.43 \times 10^{-3} cm^{2}/s$，约为水溶液中扩散系数的 100 倍。

## 13.3 界面产热

下面针对只发生一个电极反应的界面作能量衡算

$$
\sum_{i}s_{i}M_{i}^{z_{i}} \rightarrow 0 \tag{13.23}
$$

该反应处于稳态（因而排除了带电双电层中的能量储存，参见第 7 章）。$^{*}$此时总能量通量密度必须连续：

$$
\Delta[( \frac{1}{2} \rho v^{2} + \rho\hat{U} + p)v_{y} + q_{y}] = 0, \tag{13.24}
$$

其中 $y$ 是由电极指向溶液的距离，$v_{y}$ 是相对于界面测得的速度。

可以使用方程 13.1 在热流密度方程 13.14 和 13.15 中将驱动力 $d_{i}$ 替换为流密度 $N_{i}$ 。经过大量的代数处理 [4]，这可以重新排列成方便或规范的形式。

$$
\mathbf{q} = \sum_{i}\overline{H}_{i}\mathbf{J}_{i} - k^{''}\nabla T - R T \sum_{i}\mathbf{N}_{i} \sum_{j} \frac{c_{j}A_{j}^{i}}{c_{T}\mathcal{D}_{i j}} , \tag{13.25}
$$

其中

$$
k^{''} = k - \frac{R}{2} \sum_{i}\sum_{j} \frac{c_{i}c_{j}}{c_{T}\mathcal{D}_{i j}} (A_{j}^{i})^{2}. \tag{13.26}
$$

忽略动能并使用 $\overline{H}_{i} = \mu_{i} + T\overline{S}_{i}$ 关系式，能量平衡 13.24 变为

$$
-k^{''} \frac{\partial T}{\partial y} + k_{I}^{''} \frac{\partial T_{I}}{\partial y} = i_{y}\eta_{s} + i_{y}\Pi, \tag{13.27}
$$

其中 $I$ 表示电极相，

$$
\eta_{s} = \frac{1}{n F} \sum_{i}s_{i}\mu_{i} \tag{13.28}
$$

是电化学反应的表面过电位（见方程 8.2 或 23.42），而

$$
\Pi = \frac{T}{n F} \sum_{i}s_{i}\overline{S}_{i} - \frac{R T}{n F} (\sum_{i}s \sum_{i j} \frac{c_{j}A_{j}^{i}}{c_{T}\mathcal{D}_{i j}} )_{soln} - \frac{R T}{n F} (\sum_{i}s \sum_{i j} \frac{c_{j}A_{j}^{i}}{c_{T}\mathcal{D}_{i j}} )_{I} \tag{13.29}
$$

是 帕尔贴 系数。这样，$i_{y}\eta_{S}$ 代表界面上的不可逆产热，$i_{y}\Pi$ 则是可逆产热。$\Pi$ 含有两类截然不同的项。偏摩尔熵之和虽然包含界面两侧的带电物种，却代表了界面可逆产热的主要贡献，并主要量化了电池中各个电极处产生多少热。热扩散系数项则代表一项修正，若 Dufour 能量可忽略，该修正为零。之所以写成两个独立的项，是为了提醒我们：对 $j$ 的求和只包括 $s_{i}$ 所代表相中的物种。

Seebeck 系数一词，或者也可能称原电池 Seebeck 系数，有时用来表示 $-\Pi/T$。

对于整个电化学电池，两个电极处的可逆热效应相减，即得到一个常被测量的量。于是 $Q_{rev} = I(\Pi_{neg} - \Pi_{pos})$，其中 $Q_{rev}$ 是电池中产生的热，$I$ 是负（或左）电极处的电流，该电极上的阳极电流取为正。例如，对于电池 2.106——它涉及一个银–氯化银电极和一个氢电极——产生的可逆热为

$$
Q_{rev} = \frac{I T}{F} (\overline{S}_{HCl}^{\beta} + \overline{S}_{Ag}^{\lambda} - \frac{1}{2} \overline{S}_{H_{2}}^{\alpha} - \overline{S}_{AgCl}^{\varepsilon}), \tag{13.30}
$$

括号内的量即整个电池反应的熵变：

$$
\frac{1}{2} H_{2} + AgCl \rightleftharpoons Ag + HCl. \tag{13.31}
$$

这里忽略了 $\beta$ 相与 $\delta$ 相之间的差别。整个电池反应的熵变可由可逆电池电位的温度系数求得（见方程 2.107）：

$$
\overline{S}_{HCl}^{\beta} + \overline{S}_{Ag}^{\lambda} - \frac{1}{2} \overline{S}_{H_{2}}^{\alpha} - \overline{S}_{AgCl}^{\varepsilon} = F( \frac{\partial U}{\partial T} )_{p}, \tag{13.32}
$$

因此，方程 13.30 变成

$$
Q_{rev} = I T( \frac{\partial U}{\partial T} )_{p}, \tag{13.33}
$$

$U$ 是相对于负 (或左) 电极的正 (或右) 电极处的电位。应当注意，电化学电池的可逆热与反应的焓变无关，而是与熵变有关。焓变适用于压力-体积系统，但不适用于电气系统。(同样，当一个电极的温度发生变化时，珀尔帖热量可以与电位的变化有关，这使我们能够将热量的产生局部地归因于一个电极或另一个电极，请参见下一节。)

有些文献不用热扩散系数 $A_{j}^{i}$，而采用称为迁移热的量 $Q_{i}^{*}$。对于二元电解质，根据 Denbigh[3]（第 78 页及以下）可给出如下关系：

$$
Q_{+}^{*} = - \frac{z_{+}z_{-}\nu_{+}\nu_{-}F^{2}c}{\nu_{+}\kappa} A_{+}^{-} - \frac{\nu R T^{2}c_{0}t_{-}^{0}}{\nu_{+}c_{T}} \sigma. \tag{13.34}
$$

对于 $Q_{-}^{*}$ 也存在对称形式。在没有电流流动时，可预期电解质的扩散涉及下述量：

$$
Q_{e}^{*} = \nu_{+}Q_{+}^{*} + \nu_{-}Q_{-}^{*} = - \frac{\nu R T^{2}c_{0}}{c_{T}} \sigma, \tag{13.35}
$$

其中不出现 $A_{+}^{-}$ 项。

$Q_{i}^{*}$ 的一个合适的多组分形式是

$$
Q_{i}^{*} = -R T \sum_{j} \frac{c_{j}A_{j}^{i}}{c_{T}\mathcal{D}_{i j}} , \tag{13.36}
$$

这是方程 13.25 所提示的一种形式。

## 13.4 热原电池

计算界面处的产热需要知道 $\Pi$。本节介绍如何利用实验数据计算电池中各电极的 $\Pi_{i}$，从而确定可逆热在哪个电极上产生。

图 13.1 示出一个简单的热原电池：硫酸铜水溶液夹在两块水平铜电极之间，上电极的温度高于下电极。两根铜线在电位计处处于相同温度，此时测得的二者之间的电位差为多少？本实验考察无电流通过时的稳态（Soret 扩散已经发生），此时所有组分的通量均为零。此外，我们忽略重力场引起的压力变化。

![Figure 13.1: Thermogalvanic cell.](images/Figure_13_1.png)

在这种情况下，方程 13.3 或 13.5 简化为

$$
\nabla\mu_{e} + \overline{S}_{e}\nabla T = \frac{\nu c_{0}R T\sigma}{c_{T}} \nabla T \tag{13.37}
$$

或

$$
\nabla \ln m = \frac{\nabla\omega_{e}}{\omega_{e}\omega_{0}} = \frac{\mathcal{D}\sigma}{D} \nabla T = \frac{c_{0}\sigma\nabla T}{c_{T}(1 + \frac{\partial \ln \gamma_{\pm}}{\partial \ln m} )} , \tag{13.38}
$$

其中最后一个表达式中 $\nabla T$ 的系数称为实用索雷特系数。因此，这些方程描述了溶液组成的变化如何与索雷特系数 $\sigma$ 相关，或者如何通过测量组成的这种变化来确定索雷特系数。方程 13.1 变成

$$
\nabla\mu_{+} = -\overline{S}_{+}\nabla T + R( \frac{c_{0}A_{0}^{+}}{c_{T}\mathcal{D}_{0+}} + \frac{c_{-}A_{-}^{+}}{c_{T}\mathcal{D}_{+-}} )\nabla T \tag{13.39}
$$

或

$$
\frac{\nabla\mu_{+}}{z_{+}F} = ( \frac{R c_{0}T\sigma\mathcal{D}}{z_{+}Fc_{T}\mathcal{D}_{0+}} + \xi_{+})\nabla T, \tag{13.40}
$$

其中

$$
\xi_{+} = \frac{z_{+}c_{+}F}{\kappa T} A_{-}^{+} - \frac{\overline{S}_{+}}{z_{+}F} \tag{13.41}
$$

该量或可称为热电系数（见习题 13.2）。方程 13.40 用于评估溶液内部电状态的变化。我们把上述分析推广到电极反应不同的情形，但仍限于二元电解质。因此，它不仅可以应用于 $CuSO_{4}$ 热电池，也可以应用于氢/氧燃料电池或氢/银-氯化银电池 2.106。

与第 2 章中一样，我们可以写出

$$
F U = F(\Phi_{2} - \Phi_{1}) = \mu_{e^{-}}^{(1)}(T_{1}) - \mu_{e^{-}}^{(2)}(T_{1}). \tag{13.42}
$$

由于图 13.1 中的下引线是等温的，因此 $\mu_{e^{-}}^{(1)}$ 没有变化，但对于上引线 (见习题 13.2)

$$
\mu_{e^{-}}(T_{2}) - \mu_{e^{-}}(T_{1}) = F\int_{T_{1}}^{T_{2}} \xi_{lead} d T, \tag{13.43}
$$

其中

$$
\xi_{lead} = \frac{1}{F} [-\overline{S}_{e^{-}} + \frac{R c_{+}A_{+}^{-}}{c_{T}\mathcal{D}_{+-}} ]_{lead}. \tag{13.44}
$$

将上述结果逐次代入 $F U$ 的方程，可得

$$
\begin{aligned}
F U &= \mu_{e^{-}}^{(1)}(T_{1}) - \mu_{e^{-}}^{(2)}(T_{2}) + F\int_{T_{1}}^{T_{2}}\xi_{lead}^{(2)}d T\\
&= \sum_{i\neq e^{-}} ( \frac{s_{i,1}}{n_{1}} - \frac{s_{i,2}}{n_{2}} )\mu_{i}(T_{1}) + \sum_{i\neq e^{-}}\frac{s_{i,2}}{n_{2}} [\mu_{i}(T_{1}) - \mu_{i}(T_{2})] + F\int_{T_{1}}^{T_{2}}\xi_{lead}^{(2)}d T.
\end{aligned} \tag{13.45}
$$

第一项即 $F U_{2,1}(T_{1})$，也就是 $T_{1}$ 下等温电池的开路电位。

接下来须计算两个温度下 $\mu_{i}$ 之差，这通常需要将形如方程 13.39 或 13.40 的表达式沿溶液从一个温度积分到另一个温度。然而，电池 2.106 中诸如 Ag、$H_{2}$ 和 AgCl 这样的非溶液相并不是溶液组分，只需对摩尔熵积分。因此可得

$$
\begin{aligned}
F U &= F U_{2,1}(T_{1}) + \sum_{i\neq e^{-}}\frac{s_{i,2}}{n_{2}}\int_{T_{1}}^{T_{2}}\frac{d\mu_{i}}{d T}d T + F\int_{T_{1}}^{T_{2}}\xi_{lead}^{(2)}d T\\
&= F U_{2,1}(T_{1}) - \sum_{i\neq e^{-}}\frac{s_{i,2}}{n_{2}}\int_{T_{1}}^{T_{2}}\overline{S}_{i}d T - \int_{T_{1}}^{T_{2}}\left[ \frac{s_{+,2}}{n_{2}}Q_{+}^{*} + \frac{s_{-,2}}{n_{2}}Q_{-}^{*} + \frac{s_{0,2}}{n_{2}}Q_{0}^{*} \right]\frac{d T}{T}\\
&\quad + F\int_{T_{1}}^{T_{2}}\xi_{lead}^{(2)}d T.
\end{aligned} \tag{13.46}
$$

$Q_{+}^{*}, Q_{-}^{*}$ 和 $Q_{0}^{*}$ 的形式可以在方程 13.34 和习题 13.12 中找到。现在，经过一些代数运算，我们有

$$
\begin{aligned}
F U &= F U_{2,1}(T_{1}) - \sum_{i\neq e^{-}}\frac{s_{i,2}}{n_{2}}\int_{T_{1}}^{T_{2}}\overline{S}_{i}d T + \int_{T_{1}}^{T_{2}}\frac{z_{+}\nu_{+}F^{2}cA_{+}^{-}}{\kappa T}d T\\
&\quad + \int_{T_{1}}^{T_{2}}\frac{\nu R T^{2}}{c_{T}}\sigma( \frac{c_{0}t_{-}^{0}}{\nu_{+}}\frac{s_{+,2}}{n_{2}} + \frac{c_{0}t_{+}^{0}}{\nu_{-}}\frac{s_{-,2}}{n_{2}} - \frac{cs_{0,2}}{n_{2}} )\frac{d T}{T} + F\int_{T_{1}}^{T_{2}}\xi_{lead}^{(2)}d T.
\end{aligned} \tag{13.47}
$$

与方程 13.29 的比较表明，开路电位为

$$
U = U_{2,1}(T_{1}) - \int_{T_{1}}^{T_{2}} \frac{\Pi_{2}}{T} d T. \tag{13.48}
$$

通过适当修改推导，这也可以写成

$$
U = U_{2,1}(T_{2}) - \int_{T_{1}}^{T_{2}} \frac{\Pi_{1}}{T} d T. \tag{13.49}
$$

因此，

$$
( \frac{\partial U}{\partial T_{1}} )_{T_{2}} = \frac{\Pi_{1}}{T_{1}} \tag{13.50}
$$

以及

$$
( \frac{\partial U}{\partial T_{2}} )_{T_{1}} = - \frac{\Pi_{2}}{T_{2}} . \tag{13.51}
$$

一个附带的问题是 $\Pi_{1} - \Pi_{2} \neq - T\Delta S/n F$，此时反而多出一个含 $\sigma$ 的项：对铅酸电池（见参考文献 [4]）如此，对电池 2.106 可能如此，但对 $CuSO_{4}$ 体系或氢/氧燃料电池则不然。

## 13.5 结语

微分能量平衡 13.16 是计算电化学电池内温度分布的基础。热传导可将热能带入、带出电池或使其穿过电池，而焦耳热则是一种不可逆的热能来源。能量通量方程见第 13.2 节。电极边界处的可逆与不可逆热源见方程 13.27。电池外围适用标准的传导、对流和/或辐射传热边界条件。在许多情况下，电化学电池是热薄的，即电池内的温度梯度并不重要，但仍需计算电池内的温升，因为热量在电池中产生并被带出电池。此时可采用方程 22.19 中的简化能量平衡，其中放电时（或负电极呈阳极性时）$I$ 为正。以温度固定的第二个电极为参比，分别测量每个电极的 $\partial U/\partial T$ ，即可得到帕尔贴热（见方程 13.50），这是在两电极之间分配可逆热的依据。简化能量平衡（22.19）不含混合热；电流中断后松弛过程中观察到的这些热效应，在关于一般能量平衡的研究（Bernardi 等 [7] 和 Thomas 与 Newman [8]）中有更详细的讨论。 $U - T \partial U/\partial T$ 即热中性电位或焓电位；当 $V$ 低于 $U - T \partial U/\partial T$ 且 $I$ 为正时，过程放热，温度将升高。

## 习题

13.1 (a) 证明：在温度均匀的区域中处于重力平衡时，物种化学势的变化满足 $\nabla\mu_{i} = (M_{i}/\rho)\nabla p$。

试通过考察如下可逆过程来证明：在场中某一点取出一摩尔该物种，使其逆重力方向移动，再在另一点将其重新引入。若有可能，应避免假设重力场是均匀的。

考察上述过程可为扩散驱动力 $c_{i}[\nabla\mu_{i} + \overline{S}_{i}\nabla T - (M_{i}/\rho)\nabla p]$ 的表达式提供一定的依据，因为在此类平衡状态下该驱动力应降为零。

(b) 考虑这个关系是否正确描述了离心机中浓度的平衡分布。

(c) NaCl 的摩尔质量为 $58.44\,\text{g/mol}$，$H_{2}O$ 的摩尔质量为 18.015。如果表层海水中 NaCl 的浓度为 $0.5\,\text{M}$、$H_{2}O$ 的浓度为 $55\,\text{M}$，那么在 $2000\,\text{m}$ 深处，$H_{2}O$ 和 NaCl 的平衡浓度是否都会更高？

13.2 (a) 热电偶由金属 $I$ 和金属 II 组成，一个接点处于温度 $T$，另一个接点处于温度 $T_{R}$，电位测量即在该温度下进行。在没有电流通过的情况下，证明测得的电位差（见图 13.2）为

$$
\Phi_{\Pi} - \Phi_{I} = \int (\xi_{\Pi} - \xi_{I}) d T
$$

其中对每种金属，

$$
\xi = ( \frac{D_{-}^{T}}{\rho_{-}} - \frac{D_{+}^{T}}{\rho_{+}} )\frac{z_{-}c_{-}F}{\kappa T} + \frac{\overline{S}_{-}}{z_{-}F}
$$

这两种金属均可视为由电子和金属离子组成。电子在温度 $T$ 下于两种金属之间达到平衡。本题在一定程度上说明，由热电偶的性质能够确定 $\xi$ 所对应的物理量。

![Figure 13.2: Thermocouple.](images/Figure_13_2.png)

(b) 对于给定的导线尺寸，当两端短接时，通过热电偶的电流为多少？

(c) 现希望研究 $223\,\text{K}$ 下液氨中浓差电池的电位：

$$
\begin{aligned}
&\text{Cu}(283\,\text{K})\;|\;\text{W}\;|\;\text{Pb}\;|\;\text{NaSCN/NH}_{3}\text{/Pb}^{2+}(223\,\text{K})\
&\;|\;\text{过渡区}\;|\;\text{NaSCN/NH}_{3}\text{/Pb}^{2+}(223\,\text{K})\;|\;\text{Pb}\;|\;\text{W}\;|\;\text{Cu}(293\,\text{K})
\end{aligned}
$$

来自电池的钨棒与铜线接触，但由于疏忽，这些接触发生在略有不同的温度下，283 和 $293\,\text{K}$ 。

证明在 $223\,\text{K}$ 下测量电池电位所引入的误差为 $\Delta\Phi = \int_{283}^{293} (\xi_{w} - \xi_{Cu})d T$ 。

13.3 再次讨论热原电池的开路电位，此时假设温度分布迅速建立，因而溶液的组成仍等于初始的（均匀）组成。请注意，对于习题 13.1 中的热电偶系统，这可能是一个自然的假设，因为其中一个引线是合金。

13.4 另一种电极反应不同的热原电池可能是

$$
\underset{T_{1}}{\text{Pb}} | \underset{T_{1}}{\text{PbSO}_{4}} | \text{H}_{2}\text{SO}_{4},\ \text{H}_{2}\text{O} | \underset{T_{2}}{\text{PbSO}_{4}} | \underset{T_{2}}{\text{PbO}_{2}} | \underset{T_{1}}{\text{Pb}}.
$$

端部引线保持在相同温度 $T_{1}$，以便对电位作出明确的定义。如图所示，两个半电池处于不同的温度。 $H_{2}SO_{4}$ 溶液和其中一根 Pb 引线中存在温度梯度。试导出热原电池电位的表达式，并将其与所得的帕尔贴系数和热原电池系数的表达式进行比较。

13.5 如果将 Pb 引线换成 Cu 引线，并在电池另一侧的 Pb 引线处再增加一根 Cu 引线，习题 13.4 中电池的电位将如何变化？

13.6 重做习题 13.4，但改用氢/银-氯化银电池 2.97。写出电池 2.97 每个电极的 $\Pi$，并证明热扩散项相互抵消，从而按方程 13.30 得到 $Q_{rev}$ 。

13.7 设 $\sigma$ 和 $A_{-}^{+}$ 是二元电解质溶液的两个性质。证明 $D_{i}^{T}$ 的任何其他组合，如 $A_{+}^{0}$，都可表示为这两个性质的线性组合。

13.8 求二元溶液在索雷特效应下达到稳态时的浓度分布。使用方程 13.38，并取近似 $\mathcal{D} = D$ 。

13.9 对于第 13.4 节中的硫酸铜溶液，如果溶液组成 (m) 是均匀的，则证明方程 13.40 被 $\nabla\mu_{+}/z_{+}F = \xi_{+} \nabla T$ 所取代。同时获得这种情况下方程 13.47 的修正形式。

13.10 估计方程 13.20 中修正项的大小，并与 $20^\circ\text{C}$ 时水的热导率（$0.60\,\text{W}$/m$\cdot K$）相比较。

13.11 证明 $\sum_{i}c_{i}Q_{i}^{*} = 0$ 。

13.12 对于二元电解质，证明 $Q_{0}^{*} = vcRT^{2}\sigma/c_{T}$ 。

## 符号说明

- $A_{j}^{i}$ 修正热扩散系数， $cm^{2}/s$

- $c$ 单一电解质的摩尔浓度， $mol/cm^{3}$

- $c_{i}$ 物种 $i$ 的浓度， $mol/cm^{3}$

- $c_{T}$ 溶液总浓度， $mol/cm^{3}$

- $\hat{C}_{p}$ 恒压热容，J/g $\cdot K$

- $D$ 实测的电解质扩散系数， $cm^{2}/s$

- $D_{i}^{T}$ 物种 $i$ 的热扩散系数， $g/cm\cdot s$

- $\mathcal{D}$ 基于热力学驱动力的电解质扩散系数， $cm^{2}/s$

- $\mathcal{D}_{i j}$ 物种 $i$ 与 $j$ 相互作用的扩散系数， $cm^{2}/s$

- $e^{-}$ 电子的符号

- $F$ 法拉第常数，$96,487\,\text{C/mol}$

- $\overline{H}_{i}$ 物种 $i$ 的偏摩尔焓， $\text{J/mol}$

- $i$ 电流密度， $A/cm^{2}$

- $I$ 电池电流， $\text{A}$

- $J_{i}$ 物种 $i$ 相对于质量平均速度的摩尔通量密度， $mol/cm^{2} \cdot s$

- $k$ 热导率，J/cm $\cdot s \cdot K$

- $k'$ 热导率，J/cm $\cdot s \cdot K$

- $k^{''}$ 热导率，J/cm $\cdot s \cdot K$

- $m$ 单一电解质的质量摩尔浓度， $\text{mol/kg}$

- $M_{i}$ 物种 $i$ 化学式的符号

- $M_{i}$ 物种 $i$ 的摩尔质量， $\text{g/mol}$

- $n$ 参与电极反应的电子数

- $n$ 溶液中存在的物种数量

- $N_{i}$ 物种 $i$ 的通量密度， $mol/cm^{2} \cdot s$

- $p$ 压力， $N/cm^{2}$

- $q$ 热通量密度， $J/cm^{2} \cdot s$

- $q^{(x)}$ 杜福能量通量密度， $J/cm^{2} \cdot s$

- $q'$ 传导和杜福能量通量密度， $J/cm^{2} \cdot s$

- $Q_{rev}$ 可逆传热速率， $\text{J/s}$

- $Q_{i}^{*}$ 物种 $i$ 的迁移热， $\text{J/mol}$

- $R$ 通用气体常数， $8.3143\,\text{J/mol}$ $\cdot K$

- $R_{i}$ 物种 $i$ 的均相生成速率， $mol/cm^{3} \cdot s$

- $s_{i}$ 电极反应中物种 $i$ 的化学计量系数

- $\overline{S}_{i}$ 物种 $i$ 的偏摩尔熵，J/mol $\cdot K$

- $t$ 时间， $s$

- $t_{i}$ 物种 $i$ 相对于质量平均速度的迁移数

- $t_{i}^{0}$ 物种 $i$ 相对于物种 0 速度的迁移数

- $T$ 绝对温度， $K$

- $U$ 可逆电池电位， $V$

- $U$ 单位质量内能， $\text{J/g}$

- $v$ 质量平均速度， $\text{cm/s}$

- $v_{i}$ 物种 $i$ 的速度， $\text{cm/s}$

- $V_{i}$ 物种 $i$ 的偏摩尔体积， $cm^{3}/mol$

- $y$ 距电极的距离， $\text{cm}$

- $z_{i}$ 物种 $i$ 的电荷数

- $\gamma_{+-}$ 电解质的平均质量摩尔活度系数

- $\eta_{s}$ 表面过电位， $V$

- $\kappa$ 电导率， $\text{S/cm}$

- $\mu_{e}$ 电解质的化学势， $\text{J/mol}$

- $\mu_{i}$ 物种 $i$ 的电化学势， $\text{J/mol}$

- $v$ 一摩尔电解质离解成的离子摩尔数

- $v_{+},v_{-}$ 一分子电解质解离所生成的阳离子和阴离子数

- $\xi$ 热电系数， $V/K$

- $\Pi$ 帕尔贴系数， $V$

- $\rho$ 密度， $g/cm^{3}$

- $\rho_{i}$ 单位体积中物种 $i$ 的质量， $g/cm^{3}$

- $\sigma$ 索雷特系数， $K^{-1}$

- $\tau$ 应力， $N/cm^{2}$

- $\Phi$ 电位， $V$

- $\omega_{i}$ 物种 $i$ 的质量分数

- 下标

- $e$ 电解质

- 0 溶剂

## 参考文献

1. Joseph O. Hirschfelder, Charles $F$. Curtiss, and $R$. Byron Bird, Molecular Theory of Gases and Liquids (New York: Wiley, 1954), $p$. 718.

2. J. $N$. Agar, “Thermogalvanic Cells,” in Paul Delahay, ed., Advances in Electrochemistry and Electrochemical Engineering (New York: Interscience, 1963), pp. 31-121.

3. $K. G$. Denbigh, The Thermodynamics of the Steady State (London: Methuen, 1951).

4. John Newman, “Thermoelectric Effects in Electrochemical Systems,” Industrial and Engineering Chemistry Research, 34 (1995), 3208-3216.

5. $H$. J. $V$ Tyrrell. “Thermal-Diffusion Phenomena in Electrolytes and the Constants Involved,” in Electrochemical Constants, National Bureau of Standards ($U. S.$) Circular 524 (1953), pp. 119-129.

6. $R$. Byron Bird, Warren $E$. Stewart, and Edwin $N$. Lightfoot, Transport Phenomena (New York: Wiley, 2002), 2nd edition (equation $F$, Table 19.2-4).

7. $D$. Bernardi, $E$. Pawlikowski, and J. Newman, “A General Energy Balance for Battery Systems,” Journal of the Electrochemical Society, 132 (1985), 5-12.

8. Karen $E$. Thomas and John Newman, ‘Thermal Modeling of Porous Insertion Electrodes,” Journal of the Electrochemical Society, 150 (2003), A176-A192.
