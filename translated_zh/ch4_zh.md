# 第 4 章：活度系数

由于离子之间存在长程库仑相互作用，稀溶液中电解质的活度系数与非电解质溶液不同，Debye 与 Hückel 的静电理论对此作了解释。该理论是在一定浓度范围内对活度系数进行经验关联的基础，其中也包括若干种电解质溶液的活度系数。

## 4.1 稀溶液中的离子分布

电解质溶于溶剂时会解离成阳离子和阴离子，这就是溶液导电性的来源。如第 2.3 节所述，这种解离也体现在溶液的热力学性质上。例如，它使方程 2.28 中出现因子 $v$，并造成电解质溶液的凝固点大幅下降和蒸气压显著降低。

由于离子之间存在电性的吸引与排斥作用，即使在稀溶液中，离子的分布也并非完全随机。因此，其热力学性质进一步偏离非电解质溶液的性质。Debye 与 Hückel[1] 采用静电模型定量描述了这些离子分布。

假设价数为 $z_{c}$ 的离子位于坐标原点。与该中心离子电荷相反的离子将被吸引向原点，同号离子则被排斥。离子与溶剂分子的随机热运动倾向于抵消这种电效应，促使离子呈随机分布。这两种相互竞争效应的平衡可用离子浓度的 Boltzmann 分布表示：

$$
c_{i} = c_{i\infty}\exp (- \frac{z_{i}F\Phi}{R T} ), \tag{4.1}
$$

其中 $c_{i\infty}$ 是物种 $i$ 的平均浓度， $\Phi$ 是围绕中心离子建立的静电位。每个摩尔的电相互作用能表示为 $z_{i}F\Phi$ ，其他对相互作用能的贡献被忽略。远离中心离子时，势 $\Phi$ 趋近于零，因此 $c_{i}$ 趋近于 $c_{i\infty}$ 。

电位 $\Phi$ 不仅由中心离子产生，也由被吸引向原点或被原点排斥的其他离子产生。其分布服从 Poisson 方程 3.8。

$$
\nabla^{2}\Phi = - \frac{\rho_{e}}{\epsilon} = - \frac{F}{\epsilon} \sum_{i}z_{i}c_{i}. \tag{4.2}
$$

在平衡态溶液中，径向对称性占主导地位。在球面坐标系下，以中心离子为原点，方程 4.2 变为

$$
\frac{1}{r^{2}} \frac{d}{d r} (r^{2} \frac{d\Phi}{d r} ) = - \frac{\rho_{e}}{\epsilon} = - \frac{F}{\epsilon} \sum_{i}z_{i}c_{i\infty}\exp (- \frac{z_{i}F\Phi}{R T} ). \tag{4.3}
$$

由于短程斥力的作用，其他离子的中心不可能进入距中心离子 a 以内的范围。因此，方程 4.1 以及由此导出的方程 4.3 仅适用于 $r >$ a。将 Gauss 定律 3.10 应用于 $r =$ a 以内的区域，即可得到 $r =$ a 处的边界条件：

$$
\frac{d\Phi}{d r} = - \frac{z_{c}e}{4\pi\epsilon a^{2}} \quad\quad\text{at}\quad r = a. \tag{4.4}
$$

这相当于说中心离子周围的电荷分布恰好平衡了该离子上的电荷。因此，对方程 4.3 从 a 到 $\infty$ 的积分得到

$$
r^{2} \frac{d\Phi}{d r} |_{a}^{\infty} = -\int_{a}^{\infty} \frac{\rho_{e}r^{2}}{\epsilon} d r \tag{4.5}
$$

$$
\int_{a}^{\infty}\rho_{e}4\pi r^{2} d r = 4\pi\epsilon a^{2} \frac{d\Phi}{d r} |_{r=a} = -z_{c}e. \tag{4.6}
$$

左边是电荷密度 $\rho_{e}$ 在 $r =$ a 以外体积上的积分，它等于中心离子上电荷 $z_{c}e$ 的负值。

此时方程 4.3 已用已知的平均浓度 $c_{i\infty}$ 和其他已知参数来描述中心离子附近的电位分布。为求解该方程，Debye 与 Hückel 假定指数很小，对方程 4.3 中的指数项作了近似：

$$
\exp (- \frac{z_{i}F\Phi}{R T} ) \approx 1 - \frac{z_{i}F\Phi}{R T} . \tag{4.7}
$$

方程 4.3 变为

$$
\frac{1}{r^{2}} \frac{d}{d r} (r^{2} \frac{d\Phi}{d r} ) = \frac{\Phi}{\lambda^{2}} , \tag{4.8}
$$

其中 $\lambda$ 为 Debye 长度，由下式给出

$$
\lambda = ( \frac{\epsilon R T}{F^{2}\sum_{i} z_{i}^{2}c_{i\infty}} )^{1/2}. \tag{4.9}
$$

含有 $\sum_{i} z_{i} c_{i\infty}$ 的项为零，因为溶液平均而言是电中性的。

方程 4.8 满足边界条件 4.4 以及 $r$ 趋于无穷时 $\Phi$ 趋于零这一条件的解为

$$
\Phi = \frac{z_{c}e}{4\pi\epsilon r} \frac{e^{(a-r)/\lambda}}{1 + a/\lambda} . \tag{4.10}
$$

若只有中心离子，其电位应为 $z_{c}e/4\pi\epsilon r$。因此，方程 4.10 表明，被吸引向原点的其他离子因与中心离子符号相反，使电位的大小降低，并使其在距中心离子较远处迅速消失。于是，一定距离处的离子被这些其他离子屏蔽，感受不到中心离子的电荷。

Debye 长度 $\lambda$ 是描述电位分布的重要参数。对于 $25^\circ\text{C}$ 下 $0.1\,\text{M}$ 的 1-1 型电解质水溶液，其值为 $\lambda = 9.6 \times 10^{-8}$ cm $= 0.96\,\text{nm}$。它与离子电荷和浓度的平方根成反比，与介电常数和绝对温度的平方根成正比。图 4.1 给出了按方程 4.1 和 4.10 计算的 $25^\circ\text{C}$ 下 $0.1\,\text{M}$ 的 1-1 型电解质水溶液中中心阳离子附近的阴离子与阳离子分布。屏蔽离子在中心离子周围形成离子云，其厚度约为Debye 长度 $\lambda$ 的量级。

参数 a 通常取为各对水合离子半径之和的平均值。对于只含一种阴离子和一种阳离子的溶液，阳离子与阴离子半径之和在这一平均值中占主导，因为长程斥力往往使同号离子难以在短距离内相互作用。

![Figure 4.1: Ionic distributions near a central cation, according to the theory of Debye and Hückel, for a 0.1 M aqueous solution of a uni-univalent electrolyte at 25 °C.](images/Figure_4_1.png)

## 4.2 自由能的电学贡献

对于由解离离子组成的理想溶液，离子的中性组合的活度系数应等于 1。离子间的库仑电作用力使体系明显偏离理想行为。这一效应可通过如下思想实验来评估。取一定体积的溶剂，另取一个储液器，它是一大体积、离子高度稀释的溶液。设想将电荷从离子上移去，此过程涉及一定量的功 $w_{1}$。然后，在恒容下将失去电荷的离子从储液器可逆地转移到上述体积的溶剂中。该过程所涉及的功即为亥姆霍兹自由能 A 变化的理想（非电学）贡献。此时，新溶液中某种溶质的平均浓度为 $c_{i}$。

最后，使离子同时重新充电至各自的电荷水平，此过程消耗的功为 $w_{2}$。该功 $w_{2}$ 与 $w_{1}$ 不同，因为此时离子的浓度已足够高，彼此间产生屏蔽，中心离子周围的电位分布由方程 4.10 给出。亥姆霍兹自由能的电学贡献即取为这两项功之差：

$$
A_{el} = w_{2} - w_{1}. \tag{4.11}
$$

剩下的问题是如何定量地表达这一结果。

将电荷元 $d q$ 从无限远处移至距中心离子 $r =$ a 处所需的功为 $\Phi(r =$ a) $d q$。由于所有离子是同时充电的，令 $\xi$ 表示充电过程中任一时刻任一离子所带电荷占其最终电荷的份额，可使表述简便。于是，离子上的电荷为 $z_{i}e\xi$，且 $d q = z_{i}e d\xi$，$\xi$ 在充电过程中由 0 变到 1。方程 4.10 中的 $a/\lambda$ 应表示为 $\xi a/\lambda$，因为 $\lambda$ 与电荷水平成反比。

因此，对一个价数为 $z_{j}$ 的中心离子充电，对 $w_{2} - w_{1}$ 的贡献为：

$$
\int_{0}^{1}[ \frac{z_{j}e\xi}{4\pi\epsilon a} \frac{1}{1 + \xi a/\lambda} - \frac{z_{j}e\xi}{4\pi\epsilon a} ]z_{j}ed\xi = - \frac{z_{j}^{2}e^{2}}{4\pi\epsilon\lambda} \int_{0}^{1} \frac{\xi^{2}d\xi}{1 + \xi a/\lambda} . \tag{4.12}
$$

括号中的项是相应于 $w_{2}$ 与 $w_{1}$ 的两种充电过程在 $r =$ a 处的电位之差。亥姆霍兹自由能的电学贡献则为对各单个离子充电所得贡献之和：

$$
A_{el} = w_{2} - w_{1} = -\sum_{j}L n_{j} \frac{z_{j}^{2}e^{2}}{4\pi\epsilon\lambda} \int_{0}^{1} \frac{\xi^{2} d\xi}{1 + \xi a/\lambda} , \tag{4.13}
$$

其中 $n_{j}$ 为物种 $j$ 的摩尔数，$L$ 为阿伏伽德罗常数。积分得

$$
A_{el} = - \frac{F e}{12\pi\epsilon\lambda} \tau( \frac{a}{\lambda} )\sum_{j}z_{j}^{2}n_{j}, \tag{4.14}
$$

其中

$$
\tau(x) = \frac{3}{x^{3}} [\ln (1 + x) - x + \frac{1}{2} x^{2}]. \tag{4.15}
$$

某物种的化学势可由亥姆霍兹自由能经适当求导得到（见方程 2.8）：

$$
\mu_{i} = ( \frac{\partial A}{\partial n_{i}} )_{T,V,n_{j}} = ( \frac{\partial A}{\partial c_{i}} )_{T,V,c_{j}}( \frac{\partial c_{i}}{\partial n_{i}} )_{T,V,n_{j}} = \frac{1}{V} ( \frac{\partial A}{\partial c_{i}} )_{T,V,c_{j}}. \tag{4.16}
$$

由方程 4.14 可得

$$
\frac{A_{el}}{V} = - \frac{F e}{12\pi\epsilon\lambda} \tau( \frac{a}{\lambda} )\sum_{j}z_{j}^{2}c_{j}. \tag{4.17}
$$

因此，化学势的电学贡献为

$$
\mu_{i,el} = - \frac{F e}{12\pi\epsilon} \frac{\tau(a/\lambda)}{\lambda} z_{i}^{2} - \frac{F e}{12\pi\epsilon} \sum_{j}z_{j}^{2}c_{j} \frac{d\tau(x)}{d x} |_{x=a/\lambda}( \frac{\partial(1/\lambda)}{\partial c_{i}} )_{T,V,c_{j}}. \tag{4.18}
$$

第二项来自 $\lambda$ 依赖于 $c_{i}$ 这一事实。还应注意，只有这些化学势的中性组合才与相的电状态无关。对方程 4.18 求导可得

$$
\mu_{i,el} = - \frac{z_{i}^{2}F e}{8\pi\epsilon\lambda} \frac{1}{1 + a/\lambda} . \tag{4.19}
$$

上述求取电学效应对热力学性质影响的方法称为 Debye 充电过程。利用所谓的 Güntelberg 充电过程，可以更直接地得到化学势的电学贡献。方程 4.16 表明，某物种的化学势等于在恒温恒容下将该物种 1 mol 转移到大量溶液中的可逆功。因此，$\mu_{i}$ 的电学贡献来自在其余离子均已带电的溶液中为一个离子或 1 mol 离子充电的过程。于是，在此过程中Debye 长度 $\lambda$ 被当作常数，从而得到

$$
\mu_{i,el} = L\int_{0}^{1}[ \frac{z_{i}e\xi}{4\pi\epsilon a} \frac{1}{1 + a/\lambda} - \frac{z_{i}e\xi}{4\pi\epsilon a} ]z_{i}ed\xi = - \frac{z_{i}^{2}F e}{8\pi\epsilon\lambda} \frac{1}{1 + a/\lambda} . \tag{4.20}
$$

这个结果与方程 4.19 相符。

对于稀溶液，活度系数现在可以表示为

$$
\ln f_{i} = \ln \gamma_{i} = - \frac{z_{i}^{2}F e}{8\pi\epsilon R T\lambda} \frac{1}{1 + a/\lambda} . \tag{4.21}
$$

活度系数通过 Debye 长度 $\lambda$ 依赖于溶液的组成。因此，引入溶液的摩尔离子强度 $I'$ 较为方便：

$$
I' = \frac{1}{2} \sum_{i}z_{i}^{2}c_{i}. \tag{4.22}
$$

于是，方程 4.21 变为

$$
\ln f_{i} = \ln \gamma_{i} = - \frac{z_{i}^{2}\alpha'\sqrt{I'}}{1 + B'a\sqrt{I'}} , \tag{4.23}
$$

其中

$$
B' = \frac{F}{\sqrt{\epsilon R T/2}} , \tag{4.24}
$$

$$
\alpha' = \frac{F e}{8\pi\epsilon R T} B' = \frac{F^{2}e\sqrt{2}}{8\pi(\epsilon R T)^{3/2}} . \tag{4.25}
$$

实际应用中常采用质量摩尔浓度，质量摩尔离子强度定义为

$$
I = \frac{1}{2} \sum_{i}z_{i}^{2}m_{i} = \frac{I'}{c_{0}M_{0}} . \tag{4.26}
$$

在稀溶液中，$c_{0}M_{0}$ 近似等于纯溶剂的密度 $\rho_{0}$，故可写作 $I' = \rho_{0}I$。因此，用质量摩尔离子强度表示时，活度系数由下式给出

$$
\ln f_{i} = \ln \gamma_{i} = - \frac{z_{i}^{2}\alpha\sqrt{I}}{1 + B a\sqrt{I}} , \tag{4.27}
$$

其中

$$
\alpha = \alpha'\sqrt{\rho_{0}} \quad\quad\text{and}\quad B = B'\sqrt{\rho_{0}}. \tag{4.28}
$$

表 4.1 给出了水溶液中这些参数的值。

当离子强度趋于零时，Debye-Hückel 极限定律是方程 4.23 或 4.27 的极限形式。

$$
\ln f_{i} = \ln \gamma_{i} \rightarrow -z_{i}^{2}\alpha'\sqrt{I'} = -z_{i}^{2}\alpha\sqrt{I}. \tag{4.29}
$$

这一形式已经实验验证，表明活度系数的对数与离子强度的平方根成正比。这比在非电解质溶液中所见到的浓度依赖关系更强。极限定律与参数 a 无关。出现在 $\alpha$ 和 $\alpha'$ 中的所有量均可独立测量。在稀溶液中，非电学因素对活度系数对数的贡献应与浓度或离子强度的一次方成正比。因此，Debye 与 Hückel 极限定律之所以成立，是因为长程电作用力的效应远大于通常遇到的效应。然而，Debye 与 Hückel 理论并未计入其他效应，故其适用范围仅限于稀溶液。

方程 4.16 并未直接给出关于溶剂化学势电学贡献的信息。但可为此使用 Gibbs-Duhem 方程。在恒温恒压下作微小变化时，该方程写作

$$
\sum_{i}c_{i}d\mu_{i} = 0 \tag{4.30}
$$

Table 4.1 Debye-Hückel parameters for aqueous solutions

| $T$ (°C) | 0 | 25 | 50 | 75 |
| :---: | :---: | :---: | :---: | :---: |
| $\alpha', (L/mol)^{1/2}$ | 1.1325 | 1.1779 | 1.2374 | 1.3115 |
| $\alpha, (kg/mol)^{1/2}$ | 1.1324 | 1.1762 | 1.2300 | 1.2949 |
| $B', (L/mol)^{1/2}/nm$ | 3.249 | 3.291 | 3.346 | 3.411 |
| $B, (kg/mol)^{1/2}/nm$ | 3.248 | 3.287 | 3.326 | 3.368 |

或

$$
-d\mu_{0} = M_{0} \sum_{i\neq0} m_{i}d\mu_{i} = R T M_{0} \sum_{i\neq0} m_{i} d(\ln m_{i} \gamma_{i}). \tag{4.31}
$$

将方程 4.27 代入，得

$$
\begin{aligned}
-d\mu_{0} &= R T M_{0}[\sum_{i\neq0} d m_{i} - 2\alpha I d( \frac{\sqrt{I}}{1 + B a\sqrt{I}} )] \\
&= R T M_{0}[\sum_{i\neq0} d m_{i} - \frac{2\alpha I}{(1 + B a\sqrt{I})^{2}} d\sqrt{I}].
\end{aligned} \tag{4.32}
$$

积分给出

$$
\frac{\mu_{0}^{0} - \mu_{0}}{R T} = -\ln ( \frac{\lambda_{0}}{\lambda_{0}^{0}} ) = M_{0} \sum_{i\neq0} m_{i} - \frac{2}{3} \alpha M_{0}I^{3/2}\sigma(B a\sqrt{I}), \tag{4.33}
$$

其中

$$
\sigma(x) = \frac{3}{x^{3}} [x - 2\ln (1 + x) - \frac{1}{1 + x} + 1]. \tag{4.34}
$$

与方程 2.34 的比较表明，渗透系数 $\phi$ 为

$$
\phi = 1 - \frac{\frac{2}{3} \alpha I^{3/2}\sigma(B a\sqrt{I})}{\sum_{i\neq0}m_{i}} . \tag{4.35}
$$

由于当离子强度趋近于零时， $\sigma$ 趋近于 1，因此 $1 - \phi$ 与电解质稀溶液中离子强度的平方根成正比。

## 4.3 Debye-Hückel 模型的局限性

Debye 与 Hückel 关于离子溶液活度系数的表达式仅在稀溶液中有效。这一有限的有效范围可从以下三方面讨论：即使在非电解质溶液中也十分重要却被忽略的因素、数学近似 4.7，以及统计力学原理的正确运用。

Debye 与 Hückel 理论只专门考虑了离子间的长程电相互作用。即便在这一范围内，介电常数等物理性质也取为纯溶剂的值。浓度较高时，离子-溶剂相互作用和离子间的短程相互作用变得重要，溶剂化与缔合不容忽视。即使在非电解质溶液中，这些效应对活度系数对数的贡献也与溶质浓度成正比。因此，当这些项与平方根项大小相当时，Debye-Hückel 理论便不能再充分描述热力学性质。若不同时考虑这些非库仑相互作用，单纯改进电学贡献并无多大用处。

Debye 与 Hückel 引入的唯一重要的数学近似是方程 4.7。该近似的有效性取决于 $z_{i}F\Phi/R T$ 是否远小于 1，也就是说 $z_{i}z_{c}eF/4\pi\epsilon RTa$ 应当很小。然而，对水中的 1-1 型电解质，该比值已大于 1；对于更高价型以及水以外的溶剂，情况更糟。此外，该比值与浓度无关，因此还不能立即断定，即使 Debye-Hückel 极限定律也不受这一近似所引入误差的影响。

幸运的是，Debye-Hückel 极限定律可通过该问题的奇异摄动处理加以证实。方程 4.12 或 4.20 中涉及的是离子云在 $r =$ a 处产生的电位。对于极稀溶液，Debye 长度变得很大。这意味着组成离子云的大部分离子距中心离子相当远，在彼处由中心离子产生的电位已大大减弱，近似 4.7 成立。因此，在大部分反号电荷所在的区域可得到浓度分布的有效近似；这又给出了离子云在 $r =$ a 处产生的电位的正确值。尽管中心离子附近总存在近似 4.7 不成立的区域，仍能得到上述结果。

值得注意的是，尽管参数 a 并不出现在 Debye-Hückel 极限定律中，但除非假定 a 取非零值，否则非线性化问题除离子云集中于原点这一情形外没有解。

方程 4.3 称为 Poisson-Boltzmann 方程，人们已投入大量精力求解不带 Debye 与 Hückel 近似 4.7 的该方程。Gronwall 等[2] 和 La Mer 等[3] 对小参数 $z_{i}z_{c}eF/4\pi\epsilon RTa$ 得到了级数展开。当然，这与对小浓度值所作的级数展开并不相同。最近，Guggenheim[4-7] 报道了 Poisson-Boltzmann 方程计算机求解的结果。他得出结论：对 1-1 型电解质水溶液，Gronwall 的展开相对 Debye 与 Hückel 的解并无显著改进；而对于更高价型，Gronwall 给出的项并不充分。Guggenheim 表示，对于更高价型，在非库仑效应尚不显著的低浓度下，Poisson-Boltzmann 方程的精确解有望比 Debye 与 Hückel 的结果有实质改进。

最后应注意，Debye 与 Hückel 理论并不是统计力学原理的直接应用。人们甚至会感到惊奇：充电过程竟能对亥姆霍兹自由能给出正确的电学贡献。Debye 与 Hückel 模型中的不一致性，最先在按 Debye 与 Güntelberg 两种充电过程对 $\mu_{i,el}$ 作精细计算而得到不同结果时暴露出来。Onsager 已清楚地讨论了这些问题[8]。方程 4.1 中 Boltzmann 因子所应采用的相互作用能是平均力势，即在考虑与溶剂及其他离子的全部相互作用后，与离子虚位移相对应的平均力的积分。它不一定等于 $z_{i}F\Phi$。

Onsager 曾用一个例子说明这一矛盾。设 $j$ 型中心离子周围的电位为 $\Phi_{j}$。在原点处的体积元中找到 $j$ 型离子的概率与 $c_{j\infty}$ 成正比。按照 Debye 和 Hückel 的模型，在已知原点处有一个 $j$ 型离子的条件下，在距离 $r$ 处的体积元中找到 $i$ 型离子的条件概率与 $c_{i\infty} exp(-z_{i}F\Phi_{j}/R T)$ 成正比。因此，在一点处找到 $j$ 型离子、并在与之相距 $r$ 的一点处找到 $i$ 型离子的概率与 $c_{j\infty}c_{i\infty} exp(-z_{i}F\Phi_{j}/R T)$ 成正比。然而，不论把哪一种离子视为中心离子，这个概率都必须相同。因此，必须有

$$
c_{j\infty}c_{i\infty}\exp (- \frac{z_{i}F\Phi_{j}}{R T} ) = c_{i\infty}c_{j\infty}\exp (- \frac{z_{j}F\Phi_{i}}{R T} ), \tag{4.36}
$$

其中右端项是当把 $i$ 型离子视为中心离子时该概率的 Debye 和 Hückel 表达式。这两式相等，就要求

$$
z_{i}\Phi_{j}(r) = z_{j}\Phi_{i}(r). \tag{4.37}
$$

为使论证完整，还需证明：对于电位 $\Phi_{j}(r)$ 和 $\Phi_{i}(r)$ 由 Poisson-Boltzmann 方程的解所确定的某些情形，方程 4.37 确实不成立。最简单的情形是不对称电解质（见习题 4.1）。对于对称电解质，方程 4.37 恰好不会被违反。然而，这并不意味着在这些情形下基本模型就无可非议：对于 $\mu_{i,el}$，Debye 和 Güntelberg 的充电过程仍然给出不同的结果。

人们常错误地认为，Debye 和 Hückel 的模型之所以不自洽，是因为它违反了静电叠加原理。这一原理体现在 Poisson 方程 4.2 中：若所有电荷都加倍而位置不变，则由给定电荷分布产生的电位将处处加倍。其实，不自洽源于对该问题的统计处理不当。

Onsager 所指出的困难已由 Mayer 克服。[9] 他把统计力学的原理应用于 Debye 和 Hückel 的物理模型，即在连续介电流体中运动的、直径为 a 的硬球离子。Mayer 和 Mayer 著作的第 13 章 [10] 以及 McMillan 和 Mayer 的文章 [11] 中所述及集团积分的基本统计方法，构成了 Mayer 研究离子溶液的出发点。由于库仑力的长程性质，这一推广并不容易，而集团方法本身也远非简单。

Mayer 能够得到 Debye-Hückel 极限定律，而无须引入任何类似于近似 4.7 的做法。他还汇集了用于计算活度系数对数的表达式，这些表达式在 $c^{3/2}$ 阶项的精度内是准确的。他建议不对小 $c$ 值作展开而直接计算这些项，尽管尚无严格依据可以指望由此获得更高的准确度。

由于本节开头所述的原因，若不考虑非库仑效应，就无法得到活度系数的高阶修正，因此这里不再进一步讨论统计方法。Résibois[12] 指出：“令人失望的是，必须承认 D-H 理论的严格论证是电解质理论领域近期进展中所取得的最重要成果。”

## 4.4 二元溶液

本节考虑单一电解质的溶液，该电解质解离为 $v_{+}$ 个电荷数为 $z_{+}$ 的阳离子和 $v_{-}$ 个电荷数为 $z_{-}$ 的阴离子。这类溶液的热力学性质已得到广泛研究；活度系数和渗透系数在 Lewis 和 Randall[13] 以及 Robinson 和 Stokes[14] 的著作中有总结。

由于单个离子的活度系数可能取决于相的电状态，所以应把方程 4.27 给出的活度系数组合成平均质量摩尔活度系数 $\gamma_{+-}$：

$$
\ln \gamma_{+-} = \frac{z_{+}z_{-}\alpha\sqrt{I}}{1 + B a\sqrt{I}} . \tag{4.38}
$$

根据方程 4.35，渗透系数的对应形式为

$$
\phi = 1 + \frac{1}{3} z_{+}z_{-}\alpha\sqrt{I}\sigma(B a\sqrt{I}). \tag{4.39}
$$

为了计入 Debye 和 Hückel 理论中所忽略的效应，可以在这些表达式中加入附加项：

$$
\begin{aligned}
\ln \gamma_{+-} &= \frac{z_{+}z_{-}\alpha\sqrt{I}}{1 + B a\sqrt{I}} + A_{2}m + A_{3}m^{3/2} \\
&\quad + A_{4}m^{2} + · · · + A_{n}m^{n/2} + · · ·,
\end{aligned} \tag{4.40}
$$

$$
\begin{aligned}
\phi &= 1 + \frac{1}{3} z_{+}z_{-}\alpha\sqrt{I}\sigma(B a\sqrt{I}) + \frac{1}{2} A_{2}m + \frac{3}{5} A_{3}m^{3/2} \\
&\quad + \frac{2}{3} A_{4}m^{2} + · · · + \frac{n}{n + 2} A_{n}m^{n/2} + · · ·,
\end{aligned} \tag{4.41}
$$

其中方程 4.41 是由方程 4.40 借助 Gibbs-Duhem 方程 2.38 导出的。各 A 值可由方程 4.40 拟合活度系数数据、或由方程 4.41 拟合渗透系数数据而经验地确定。所取的项数足以保证良好的拟合，但不应赋予由此得到的各 A 值以特殊意义。

在许多场合，只需舍弃高于 $A_{2}m$ 的项即可。Guggenheim[15] 于是将 $A_{2}$ 写成如下形式

$$
A_{2} = \frac{4\nu_{+}\nu_{-}}{\nu_{+} + \nu_{-}} \beta. \tag{4.42}
$$

进一步建议对所有电解质取相同的 $B a$ 值（例如 Ba $= 1 (kg/mol)^{1/2}$，这相当于 $25^\circ\text{C}$ 的水溶液中 a $= 0.304\,\text{nm}$）。这一做法的优点是，现在每种电解质只有一个可调参数，可以用线性回归拟合。

方程 4.38 表明，在 Debye-Hückel 表达式下，同一电荷类型的所有电解质其活度系数都相同。偏离这一规律必定与离子和溶剂之间以及离子彼此之间的特定相互作用有关。因此，参数 $\beta$ 可以看作是对这些特定相互作用的描述。按照 Brønsted 的离子特定相互作用原理，[16] 同号电荷的离子相互排斥到如此程度，以致它们之间的相互作用是非特定的。这是下一节处理多组分溶液的基础，而 $A_{2}$ 正是着眼于这一目标才用方程 4.42 表示的。该处理同样要求对所有电解质取相同的 $B a$ 值。

表 4.2 给出了 1-1 型电解质在 $25^\circ\text{C}$ 下的 $\beta$ 值，表 4.3 则给出 2-1 型与 1-2 型电解质的相应值。

Pitzer 和 Brewer[13] 以一种电解质作为参考，处理 $ln (\gamma_{+-}/\gamma_{KCl})$ 或 $ln(\gamma_{+-}/\gamma_{CaCl_{2}})$。在这些比值中，电的效应或库仑效应应大部分相消；若参考电解质与被研究的电解质属于同一价型，则在稀溶液中该比值的对数应与 $m$ 成正比。因此，Pitzer 和 Brewer 用 KCl 作为 1-1 电解质的参考，用 $CaCl_{2}$ 作为 2-1 和 1-2 电解质的参考。更早的时候，Lewis 和 Randall[17] 曾用类似的比较来帮助外推到无限稀释，所针对的是低浓度数据缺失或不可靠的电解质。Pitzer 和 Brewer 未能找到价型更高、且具有彼此一致数据的合适参考电解质。

为了说明电解质活度系数的行为，图 4.2 显示了 HCl 和 $HNO_{3}$ 的 $\gamma_{+-}$ 。 $\gamma_{+-}$ 的对数在低浓度下显示出对√m 的线性依赖性，正如方程 4.38 或 4.40 所预测的那样，而 HCl 和 $HNO_{3}$ 的 $\gamma_{+-}$ 值在低浓度下相互接近。因此，电效应在 $\gamma_{HCl}/\gamma_{HNO_{3}}$ 比值中趋于抵消，这个比值在低浓度下显示出对 $m$ 的线性依赖性，正如图 4.3 所示。该曲线的斜率应与 $\beta_{HCl} - \beta_{HNO_{3}}$ 成正比。

Table 4.2 Values of $\beta$ (kg/mol) for 1-1 electrolytes at $25^\circ\text{C}$ and for $B a = 1\,(\mathrm{kg/mol})^{1/2}$

| Salt | $\beta$ (kg/mol) | Salt | $\beta$ (kg/mol) | Salt | $\beta$ (kg/mol) | Salt | $\beta$ (kg/mol) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| HCl | 0.27 | NaOH | 0.06 | KOH | 0.13 | RbCl | 0.06 |
| HBr | 0.33 | NaF | 0.07 | KF | 0.13 | RbBr | 0.05 |
| HI | 0.36 | NaCl | 0.15 | KCl | 0.10 | RbI | 0.04 |
| $\mathrm{HClO_{4}}$ | 0.30 | NaBr | 0.17 | KBr | 0.11 | $\mathrm{RbNO_{3}}$ | -0.14 |
| $\mathrm{HNO_{3}}$ | $0.20^{a}$ | NaI | 0.21 | KI | 0.15 | $\mathrm{RbC_{2}H_{3}O_{2}}$ | 0.26 |
| LiOH | $-0.21^{b}$ | $\mathrm{NaClO_{3}}$ | 0.10 | $\mathrm{KClO_{3}}$ | -0.04 | CsOH | 0.35 |
| LiCl | 0.22 | $\mathrm{NaClO_{4}}$ | 0.13 | $\mathrm{KBrO_{3}}$ | -0.07 | CsCl | 0.00 |
| LiBr | 0.26 | $\mathrm{NaBrO_{3}}$ | 0.01 | $\mathrm{KIO_{3}}$ | -0.07 | CsBr | 0.00 |
| LiI | 0.35 | $\mathrm{NaNO_{3}}$ | 0.04 | $\mathrm{KNO_{3}}$ | -0.11 | CsI | -0.01 |
| $\mathrm{LiClO_{4}}$ | 0.34 | $\mathrm{NaC_{2}H_{3}O_{2}}$ | 0.23 | $\mathrm{KC_{2}H_{3}O_{2}}$ | 0.26 | $\mathrm{CsNO_{3}}$ | -0.15 |
| $\mathrm{LiNO_{3}}$ | 0.21 | NaCNS | 0.20 | KCNS | 0.09 | $\mathrm{CsC_{2}H_{3}O_{2}}$ | 0.28 |
| $\mathrm{LiC_{2}H_{3}O_{2}}$ | 0.18 | $\mathrm{NaH_{2}PO_{4}}$ | -0.06 | $\mathrm{KH_{2}PO_{4}}$ | -0.16 | $\mathrm{TlClO_{4}}$ | -0.17 |
| $\mathrm{NH_{4}Cl}$ | $0.10^{b}$ | $\mathrm{NH_{4}NO_{3}}$ | $-0.10^{b}$ | $\mathrm{AgNO_{3}}$ | -0.14 | $\mathrm{TlNO_{3}}$ | -0.36 |
| $\mathrm{TlC_{2}H_{3}O_{2}}$ | -0.04 |  |  |  |  |  |  |

^a Source: Guggenheim and Turgeon.[18] Reproduced with permission of The Royal Society of Chemistry. a Derived from Ref.[7]. b Derived from Ref.[13].

Table 4.3 Values of $\beta$ and $Ba$ for 2-1 and 1-2 electrolytes at $25^\circ\text{C}$

| Salt | $3Ba\,(\mathrm{kg/mol})^{1/2}$ | $8\beta/3\ln 10$ (kg/mol) | Salt | $3Ba\,(\mathrm{kg/mol})^{1/2}$ | $8\beta/3\ln 10$ (kg/mol) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| $\mathrm{MgCl_{2}}$ | 2.75 | 0.206 | $\mathrm{Mg(NO_{3})_{2}}$ | 2.65 | 0.208 |
| $\mathrm{CaCl_{2}}$ | 2.66 | 0.169 | $\mathrm{Ca(NO_{3})_{2}}$ | 2.40 | 0.052 |
| $\mathrm{SrCl_{2}}$ | 2.70 | 0.125 | $\mathrm{Sr(NO_{3})_{2}}$ | 2.40 | -0.043 |
| $\mathrm{BaCl_{2}}$ | 2.70 | 0.066 | $\mathrm{Co(NO_{3})_{2}}$ | 2.75 | 0.148 |
| $\mathrm{MnCl_{2}}$ | 2.70 | 0.148 | $\mathrm{Cu(NO_{3})_{2}}$ | 2.65 | 0.122 |
| $F eCl_{2}$ | 2.70 | 0.162 | $\mathrm{Zn(NO_{3})_{2}}$ | 2.85 | 0.172 |
| $\mathrm{CoCl_{2}}$ | 2.70 | 0.188 | $\mathrm{Cd(NO_{3})_{2}}$ | 2.75 | 0.104 |
| $\mathrm{NiCl_{2}}$ | 2.70 | 0.188 | $\mathrm{Mg(ClO_{4})_{2}}$ | 3.25 | 0.356 |
| $\mathrm{CuCl_{2}}$ | 2.70 | 0.084 | $\mathrm{Li_{2}SO_{4}}$ | 2.45 | -0.065 |
| $\mathrm{MgBr_{2}}$ | 2.80 | 0.291 | $\mathrm{Na_{2}SO_{4}}$ | 2.20 | -0.165 |
| $\mathrm{CaBr_{2}}$ | 2.80 | 0.212 | $\mathrm{K_{2}SO_{4}}$ | 1.85 | -0.087 |
| $\mathrm{SrBr_{2}}$ | 2.80 | 0.176 | $\mathrm{Rb_{2}SO_{4}}$ | 2.30 | -0.148 |
| $\mathrm{BaBr_{2}}$ | 2.70 | 0.140 | $\mathrm{Cs_{2}SO_{4}}$ | 2.30 | -0.113 |

^a Source: Guggenheim and Stokes.[19] Reproduced with permission of The Royal Society of Chemistry.

![Figure 4.2: Mean molal activity coefficients of HCl (from Ref. [13]) and HNO3 (from Ref. [23]) and the ratio of the activity coefficients of the two acids.](images/Figure_4_2.png)

![Figure 4.3: Ratio of the activity coefficients of HCl and HNO3 plotted against the molality.](images/Figure_4_3.png)

Robinson 和 Stokes[14] 给出了水合作用的化学模型，并得到了一个可以拟合活度系数数据的双参数方程。

## 4.5 多组分溶液

方程 4.40 和 4.41 表达了二元溶液的活度系数和渗透系数随组成的变化。在给定温度和压力下，参数 $\alpha$、Ba 和各 A 值均取为常数；也就是说，它们与溶质浓度无关。活度系数和渗透系数并非彼此独立；方程 4.41 可以借助 Gibbs-Duhem 关系从方程 4.40 导出。由于混合物各组分的化学势并不独立，要避免不一致，最简便的方法是由总自由能的表达式导出化学势。采用 Gibbs 自由能而不用 Helmholtz 自由能，是为了能在恒压下而非恒容下通过微分得到化学势（见方程 2.8）；而且若参数在给定压力下为常数，Gibbs-Duhem 方程也更易于应用。

对于含几种电解质的中等稀溶液，我们将 Gibbs 自由能表示为 [21,22]

$$
\begin{aligned}
\frac{G}{R T} &= \frac{n_{0}\mu_{0}^{0}}{R T} + \sum_{j\neq0} n_{j}[\ln (m_{j}\lambda_{j}^{\theta}) - 1] \\
&\quad - \frac{2}{3} \alpha\sqrt{I}\tau(B a\sqrt{I})\sum_{j}z_{j}^{2}n_{j} + \sum_{i\neq0} \sum_{j\neq0} \beta_{i.j}n_{i}m_{j},
\end{aligned} \tag{4.43}
$$

其中 $\mu_{0}^{0}$ 是相同温度和压力下纯溶剂的化学势。

方程 4.43 右边的前两项可以看作是对自由能的理想贡献，但应认识到这只是一种说法。理想贡献本应用摩尔分数、粒子分数、体积分数或浓度来表示，因为当溶剂浓度趋于零时，质量摩尔浓度趋于无穷大。请注意，由于整个溶液是电中性的，第二项中各 $\lambda_{j}^{\theta}$ 的组合按 2.3 节的原理是唯一确定的。

方程 4.43 右边的第三项代表方程 4.14 所表示的电的贡献，当离子强度趋于零时 Ba√I 趋近于 $a/\lambda$。还应记住，a 表示各水合离子对半径之和的平均值，而对给定溶液只能取一个 a 值。

方程 4.43 中的最后一项是对离子对之间特定相互作用效应的首次近似，我们取 $\beta_{i,j} = \beta_{j,i}$。（这并不失一般性，因为 $n_{i}m_{j} = n_{j}m_{i}.$）按照 Brønsted 的离子特定相互作用原理，若 $z_{i}z_{j} > 0$，即对于一对同号电荷的离子 $i$ 和 $j$，则令 $\beta_{i,j}$ 为零。

方程 4.43 中采用质量摩尔浓度和质量摩尔离子强度 $I$，因为这样可简化微分，并便于使用 Gibbs-Duhem 方程。此外，Scatchard[22] 从理论基础上论证，质量摩尔离子强度更适合描述对自由能的电的贡献。

按方程 2.8 对方程 4.43 求微分，得到溶质组分的化学势：

$$
\frac{\mu_{k}}{R T} = \ln (m_{k}\lambda_{k}^{\theta}) - \frac{z_{k}^{2}\alpha\sqrt{I}}{1 + B a\sqrt{I}} + 2 \sum_{j\neq0} \beta_{k,j}m_{j} \tag{4.44}
$$

对于溶剂的化学势，

$$
\frac{\mu_{0}}{R T} = \frac{\mu_{0}^{0}}{R T} - M_{0} \sum_{j\neq0} m_{j} + \frac{2}{3} \alpha M_{0}I^{3/2}\sigma(B a\sqrt{I}) - M_{0} \sum_{i\neq0} \sum_{j\neq0} \beta_{i,j}m_{i}m_{j}. \tag{4.45}
$$

因此，溶质活度系数为

$$
\ln \gamma_{k} = - \frac{z_{k}^{2}\alpha\sqrt{I}}{1 + B a\sqrt{I}} + 2 \sum_{j\neq0} \beta_{k,j}m_{j}, \tag{4.46}
$$

渗透系数为

$$
\phi = 1 - \frac{\frac{2}{3} \alpha I^{3/2}\sigma(B a\sqrt{I}) - \sum_{i\neq0} \sum_{j\neq0}\beta_{i,j}m_{i}m_{j}}{\sum_{i\neq0}m_{i}} . \tag{4.47}
$$

虽然方程 4.44 和 4.46 适用于单个离子，但其中并未包含对相的电状态的依赖。因此，如 2.3 节所述，这些表达式只能用于离子的电中性组合。

作为 Brønsted 离子特定相互作用原理的结果，对于同号电荷的一对离子有 $\beta_{i,j} = 0$。这意味着多组分溶液的这些方程中出现的每个 $\beta$ 都对应一个阳离子和一个阴离子，因而可以由该电解质二元溶液的活度系数或渗透系数测定来确定。表 4.2 和表 4.3 给出了这类数值。然而，拟合二元溶液数据时必须采用相同的 $B a$ 值。对于表 4.3 中的体系，应选取一个 Ba 的平均值，并由原始数据重新计算 $\beta$ 值；随后应当用同一 Ba 值计算表 4.2 中各体系的 $\beta$ 值。Pitzer 和 Brewer[13] 的表格对这些计算很有帮助，因为它们给出的是相对于参考电解质 KCl 或 $CaCl_{2}$ 的活度系数。

上面介绍的理论之所以有价值，是因为它使我们能够由二元溶液的测量结果预测多组分溶液的热力学性质。对于两种电解质的溶液，当离子强度 $I$ 保持不变时，可以预测各电解质活度系数的对数随其中一种电解质的质量摩尔浓度线性变化。这种行为是常见的。

Table 4.4 Values of $\beta$ for ions of like charge

| Ions | $\beta$ (kg/mol) |
| :---: | :---: |
| $\mathrm{H^{+}-Li^{+}}$ | 0.021 |
| $\mathrm{H^{+}-Na^{+}}$ | 0.015 |
| $\mathrm{H^{+}-K^{+}}$ | -0.010 |
| $\mathrm{Li^{+}-Na^{+}}$ | 0.006 |
| $\mathrm{Li^{+}-K^{+}}$ | -0.022 |
| $\mathrm{Cl^{-}} -\mathrm{NO_{3}^{-}}$ | 0.01 |

当上述处理显得不够充分时，可以在自由能表达式 4.43 中加入更多的项。对于 1-1 价电解质，Guggenheim[7,23] 放松了 Brønsted 原理，允许同号电荷离子对的 $\beta_{i,j}$ 不为零。（对于 $i = j.$ 仍有 $\beta_{i,j}$ 为零。）$\beta’s$ 的新值（见表 4.4）不适用于二元溶液，而且略小于异号电荷离子对的相应值，这在一定程度上与 Brønsted 原理相符。这一修改对混合电解质中的活度系数影响不大，但在混合焓的关联中也许更为重要。

除方程 4.43 中的项外，Scatchard[22,24] 通常还保留质量摩尔浓度的三次及更高阶项。Harned 和 Robinson[25] 综述了含几种电解质的溶液的平衡性质。他们讨论了与自由能的几种表示形式相对应的活度系数的行为，并对已做过测量的体系给出了文献出处。

## 4.6 活度系数的测定

电解质溶液的活度系数可以用适用于非电解质溶液的方法测定。这里特别提及凝固点测量、蒸气压测量和等压法。其他方法则涉及原电池电位的测量，是电解质溶液所特有的。Robinson 和 Stokes[14] 以及 Lewis 和 Randall[13] 对这些方法及其他方法作了综述。

若溶液能与纯固体溶剂平衡共存，则凝固点降低的测量就很有用。此时，在溶液的凝固点处，

$$
\mu_{0}(T) = \mu_{0,s}(T), \tag{4.48}
$$

其中 $\mu_{0,s}$ 表示固体溶剂的化学势。其次，必须把化学势校正到同一温度（因为数据是在各溶液的凝固点下测得的），通常校正到纯溶剂凝固点的温度 $T_{f}$。这一校正依据下述关系式进行：

$$
\frac{\partial\mu_{i}/T}{\partial T} = - \frac{H_{i}}{T^{2}} , \tag{4.49}
$$

其中 $H_{i}$ 是所讨论相中组分 $i$ 的偏摩尔焓。于是

$$
\frac{\mu_{0}(T_{f})}{T_{f}} = \frac{\mu_{0}(T)}{T} - \int_{T}^{T_{f}} \frac{H_{0}}{T^{2}} d T, \tag{4.50}
$$

和

$$
\frac{\mu_{0,s}(T_{f})}{T_{f}} = \frac{\mu_{0}^{0}(T_{f})}{T_{f}} = \frac{\mu_{0,s}(T)}{T} - \int_{T}^{T_{f}} \frac{H_{0,s}}{T^{2}} d T, \tag{4.51}
$$

这里我们已经注意到，在 $T_{f}$ 下纯液体溶剂与固体溶剂处于平衡。因此，我们有

$$
\frac{\mu_{0}(T_{f}) - \mu_{0}^{0}(T_{f})}{T_{f}} = R \ln \frac{\lambda_{0}}{\lambda_{0}^{0}} = -\phi RM_{0}\nu m = -\int_{T}^{T_{f}} \frac{H_{0} - H_{0,s}}{T^{2}} d T. \tag{4.52}
$$

测量给出质量摩尔浓度为 $m$ 的溶液的凝固点。上述计算随即给出该 $m$ 溶液在纯溶剂凝固点 $T_{f}$ 下的渗透系数。最后，可以借助 Gibbs-Duhem 方程 2.36 将渗透系数换算为活度系数。凝固点降低的测量是获得电解质溶液（尤其是稀溶液）活度系数准确值的重要来源。该计算程序由 Lewis 和 Randall[17] 建立，并由 Pitzer 和 Brewer[13] 详细描述，其中包括对溶液热性质的处理。

许多电解质不挥发，测量蒸气压即可得到溶液中溶剂的化学势，从而直接给出渗透系数。绝对蒸气压的测量只需对某一个体系进行；此后，对其他体系只需作等压测量。这相当于测定这样的溶液浓度：它与溶剂活度已知的标准体系的给定溶液具有相同的蒸气压。许多电解质溶液的渗透系数已用等压法测定，但在约 $0.1\,\text{m}$ 以下精度不足。

电化学电池的开路电位将在第 2 章中详细讨论。这些电位为确定溶质的化学势提供了一种方法。考虑电池 2.106:

$$
\overset{\alpha}{\text{Pt}(s),\,\text{H}_{2}(g)} | \overset{\beta}{\text{HCl in H}_{2}\text{O}} | \text{过渡区} | \overset{\delta}{\text{HCl in H}_{2}\text{O}} | \overset{\epsilon}{\text{AgCl}(s)} | \overset{\lambda}{\text{Ag}(s)} | \overset{\alpha'}{\text{Pt}(s).} \tag{4.53}
$$

如果忽略 $\beta$ 和 $\delta$ 溶液之间氯离子电化学势的差异，电池电位可以表示为 (见方程 2.107)

$$
F U = -F(\Phi^{\alpha} - \Phi^{\alpha'}) = F U^{\theta} + \frac{1}{2} R T \ln p_{H_{2}}^{\alpha} - 2R T \ln (m_{HCl}^{\beta} \gamma_{HCl}^{\beta}), \tag{4.54}
$$

其中

$$
F U^{\theta} = \frac{1}{2} \mu_{H_{2}}^{*} - \mu_{Ag}^{0} + \mu_{AgCl}^{0} - 2R T \ln \lambda_{HCl}^{\theta}. \tag{4.55}
$$

应选择一个被忽略项 $\mu_{Cl^{-}}^{\beta} - \mu_{Cl^{-}}^{\delta}$ 尽可能小的系统。对于当前系统，氯化银的溶解度较低，表 2.1 显示，当 HCl 浓度大于 $10^{-4} m$ 时，误差小于 $0.23\,\text{mV}$ 。

方程 4.54 可以用来直接从测量的电池电位计算 $\gamma_{HCl}$ 。然而，这要求已知标准电池电位 $U^{\theta}$ ，而这是由二级参考态的定义 2.18 确定的。为了最准确地外推到无限稀释，可以利用这样一个事实：在稀溶液中，活度系数的行为如下 (见方程 4.40 和 4.42)

$$
\ln \gamma_{HCl} = - \frac{\alpha\sqrt{m}}{1 + \sqrt{m}} + 2\beta_{HCl}m, \tag{4.56}
$$

其中 $\alpha$ 是已知的 Debye-Hückel 常数（见方程 4.28）。因此，可以定义一个二级量 $U'$：

$$
F U' = F U - \frac{1}{2} R T \ln p_{H_{2}}^{\alpha} + 2R T \ln m - \frac{2R T\alpha\sqrt{m}}{1 + \sqrt{m}} , \tag{4.57}
$$

其中 $m$ 表示 $m_{HCl}^{\beta}$。那么，在方程 4.56 适用的范围内，$U'$ 在稀溶液中的行为如下：

$$
U' = U^{\theta} - \frac{4R T\beta_{HCl}m}{F} . \tag{4.58}
$$

$U'$ 对 $m$ 作图，在 $m = 0$ 附近应为直线。该直线的截距为 $U^{\theta}$，斜率为 $-4R T\beta_{HCl}/F$。这一方法能把电池数据最准确地外推到无限稀释，看来最早由 Schumb 等人[26] 使用。现在可以用方程 4.54 计算 $\gamma_{HCl}$ 的值，这些值对应于二级参考态 2.18。

对于某些电解质，可能找不到对两种离子都可逆的电极，或者这种电极难以操作。这时可以采用带液接的电池，例如电池 2.91：

$$
\overset{\alpha}{\text{Pt}(s)} | \overset{\beta}{\text{Hg}(l)} | \overset{\delta}{\text{HgO}(s)} | \overset{\epsilon}{\text{KOH in H}_{2}\text{O}} | \text{过渡区} | \overset{\lambda}{\text{KOH in H}_{2}\text{O}} | \overset{\delta'}{\text{HgO}(s)} | \overset{\beta'}{\text{Hg}(l)} | \overset{\alpha'}{\text{Pt}(s),} \tag{4.59}
$$

这样便可用单一类型的电极构成电池。该电池的电位由下式给出：

$$
F U = -F(\Phi^{\alpha} - \Phi^{\alpha'}) = \int_{\lambda}^{\epsilon} (t_{K^{+}}^{0} + \frac{1}{2} M_{0}m)d\mu_{KOH}. \tag{4.60}
$$

若已知迁移数 $t_{K^{+}}^{0}$，则通过测量该电池的电位，可以研究这种电解质溶液的活度系数和渗透系数。

对于热力学测量，一般应避免使用带液接的电池。不过，当液接只涉及单一电解质的溶液时，电池电位与液接的形成方式无关，并且可以按方程 4.60 用热力学性质和输运性质明确地表示。

## 4.7 弱电解质

硫酸的水溶液涉及硫酸根离子与硫酸氢根离子之间的平衡：

$$
\mathrm{H^{+}} + \mathrm{SO_{4}^{2-}} \rightleftharpoons \mathrm{HSO_{4}^{-}}. \tag{4.61}
$$

由于该平衡进行得很快，只有两个独立组分，可以取为 $H_{2}SO_{4}$ 和 $H_{2}O$ 。在处理溶质的活度系数时，可以把溶液看作由下列物种集合之一组成：

(a) $H_{2}SO_{4}$ 和 $H_{2}O$

(b) $H^{+}, HSO_{4}^{-}$ 和 $H_{2}O$

(c) $H^{+}, SO_{4}^{2-}$ 和 $H_{2}O$ 在后两种情形下，所处理的是氢离子与硫酸氢根离子的平均活度系数，或者是氢离子与硫酸根离子的平均活度系数。

在第 2.3 节中，我们讨论了把电解质按解离处理与不考虑其解离这两种处理方式的区别。上述三种表述中的任何一种，都为描述该体系全部相关的热力学性质提供了一致的基础；不过表述 (a) 和 (b) 的缺点在于，它们没有考虑溶质在无限稀释时的聚集状态，因而无法应用方程 2.18 和 2.19 来定义二级参考态。

我们可以尝试把平衡 4.61 明确考虑在内，写作

$$
\mu_{H^{+}} + \mu_{SO_{4}^{2-}} = \mu_{HSO_{4}^{-}} \tag{4.62}
$$

定义平衡常数，例如：

$$
K = \frac{c_{H^{+}}^{*}c_{SO_{4}^{2-}}^{*}f_{H^{+}}^{*}f_{SO_{4}^{2-}}^{*}}{c_{HSO_{4}^{-}}^{*} f_{HSO_{4}^{-}}^{*}} = \frac{a_{HSO_{4}^{-}}^{*}}{a_{H^{+}}^{*}a_{SO_{4}^{2-}}^{*}} . \tag{4.63}
$$

我们在这些量上加注星号，以表明它们所依据的是把溶液看作由水分子以及氢离子、硫酸氢根离子和硫酸根离子组成的观点。例如， $c_{i}^{*}$ 并不是可以用常规分析方法测定的独立组分的化学计量浓度。

热力学常数 $K$ 与浓度无关。除这个常数之外，我们还引入了一个额外的浓度和一个额外的活度系数。习题 4.6 表明，如果已知某个微观浓度（例如 $c_{HSO_{4}^{-}}^{*}$ ）随化学计量浓度变化的函数关系，如何计算 $K, f_{H^{+}}^{*} f_{HSO_{4}^{-}}^{*}$ 和 $(f_{H^{+}}^{*} )^{2}f_{SO_{4}^{2-}}^{*}$ 。然而应当强调，这种做法已超出热力学的严格范围。

在用超出热力学方法范围的手段研究弱电解质的平衡时，人们可以采用微观模型，假定微观物种的活度系数由某种适当简化的理论给出（见第 4.5 节），再拟合宏观热力学量，以确定 $K$ 的最佳值以及微观模型的其他任何参数。输运性质也可以用来帮助确定这些参数的取值。

在缺乏完整数据时，这种方法对于预测宏观量的行为可能很有价值，例如用于水中酚类化合物的活度。对于硫酸，数据已相当完整，但这种方法可以为关联活度系数的浓度依赖性提供指导（参考文献 [14]，$p$. 213）。

第二种方法是使用拉曼光谱来提供关于微观物种浓度的独立证据。然后，我们可以获得 $K$ 的可靠值，确定微观活度系数的值，并将这些值与习题 4.6 中概述的简单理论模型进行比较。

Young 等人给出了硫酸溶液的拉曼光谱测量结果 [27]。根据这些结果，我们可以直接计算

$$
K' = \frac{c_{H^{+}}^{*}c_{SO_{4}^{2-}}^{*}}{c_{HSO_{4}^{-}}^{*}} = \frac{Kf_{HSO_{4}^{-}}^{*}}{f_{H^{+}}^{*}f_{SO_{4}^{2-}}^{*}} . \tag{4.64}
$$

这个量可用于由化学计量浓度反求微观浓度的数值。可以看到， $K'$ 是通过活度系数而依赖于浓度的。由前几节的推导可以预期，能够用微观（即“真实”）离子强度 $I_{r}$ 来关联 $K'$ ：

$$
I_{r} = \frac{1}{2} \sum_{i}z_{i}^{2}c_{i}^{*}. \tag{4.65}
$$

Young 数据的这种关联示于图 4.4，其中实验点由下述方程关联：

$$
\ln \frac{K'}{K} = \frac{5.29\sqrt{I_{r}}}{1 + 0.56\sqrt{I_{r}}} , \tag{4.66}
$$

其中 $I_{r}$ 以 mol/L 表示。取自参考文献 [14]（$p$. 387）的 $K = 0.0104\,\text{mol}$/L 值也在图 4.4 中给出。图中的数据点延伸至硫酸化学计量浓度 $2.95\,\text{M}$ 。

在数据很不完整的情况下，例如硫酸铜与硫酸的溶液，这种关联对于估计微观物种浓度可能很有价值。弱酸与弱碱的相互作用涉及化学反应，可以显著降低有关物质的挥发性。Edwards 等人 [28] 对这一众所周知的事实作了详细阐述。

![Figure 4.4: Correlation of the second dissociation constant of sulfuric acid with the true ionic strength.](images/Figure_4_4.png)

## 习题

4.1 建立含电荷数 $z_{+}$ 的阳离子和电荷数 $z_{-}$ 的阴离子的溶液的 Poisson–Boltzmann 方程。令 $x = r/\lambda$；以阳离子为中心离子时，令 $\phi_{+} = z_{-}F\Phi/R T$；以阴离子为中心离子时，令 $\phi_{-} = z_{+}F\Phi/R T$。证明 $\phi_{+} - \phi_{-}$ 满足微分方程

$$
\frac{1}{x^{2}}\frac{d}{d x}(x^{2}\frac{d(\phi_{+} - \phi_{-})}{d x}) = \frac{z_{+}}{z_{+} - z_{-}}(e^{-\phi_{-}} - e^{-z_{-}\phi_{-}/z_{+}}) - \frac{z_{-}}{z_{+} - z_{-}}(e^{-z_{+}\phi_{+}/z_{-}} - e^{-\phi_{+}}),
$$

$$
\frac{d(\phi_{+} - \phi_{-})}{d x} = 0 \quad \text{在}\; x = a/\lambda, \quad \phi_{+} - \phi_{-} \rightarrow 0 \quad \text{当}\; x \rightarrow \infty.
$$

Onsager 判据要求 $\phi_{+}(x) = \phi_{-}(x)$（见方程 4.37）。当 $z_{+}$ 不等于 $-z_{-}$，即对于非对称电解质时，该判据能否被严格满足？

4.2 如习题 4.1 那样建立 Poisson–Boltzmann 方程。设 $\delta = a/\lambda$ 和 $S = -z_{+}z_{-}F e/4\pi\epsilon RTa$，使得 $r = a$ 处的边界条件变为

$$
\delta\frac{d\phi_{+}}{d x} = S \quad \text{在}\; x = \delta.
$$

为了论证 Debye–Hückel 极限定律，我们希望求解 $\delta$ 较小时的问题，即浓度较低时的情形。

(a) 用奇异扰动展开求其解，取内变量为 $x = x/\delta$，外变量为 $\tilde{x} = x$。（奇异扰动技术在电化学问题中的应用见参考文献 [29]。）在内区，离子云产生的电位在一级近似下可以忽略。在外区，电位很小，指数形式的 Boltzmann 项可以线性化。

(b) 利用 (a) 的结果和 Güntelberg 充电过程来论证 Debye–Hückel 极限定律。如果可能，求出小 $\delta$ 展开中的下一项。

(c) 使用 Debye 充电过程重复 (b) 部分。

4.3 第 4.2 节使用了亥姆霍兹自由能，第 4.5 节使用了吉布斯自由能。对于 $0.1\,\text{mol/kg}$ 的溶液，计算 A 与 $G$ 之差，并与自由能的电学贡献相比较。给出在恒容与恒压两种条件下求得的 A 对 $n_{i}$ 的偏导数之差的表达式。按方程 4.31 确定溶剂的化学势是否完全合理？由方程 4.40 推出方程 4.41 是否完全严格？

4.4（这是一个非常困难的问题。）Smyrl 与 Newman[30] 将溶质物种的摩尔活度系数基本上表示为如下形式（比较方程 4.46）：

$$
\ln f_{i} - \frac{z_{i}}{z_{n}} \ln f_{n} = - \frac{\alpha' z_{i}(z_{i} - z_{n})\sqrt{I'}}{1 + B'a\sqrt{I'}} + 2\sum_{j \neq 0}\left(\beta'_{i,j} - \frac{z_{i}}{z_{n}}\beta'_{n,j}\right)c_{j},
$$

其中求和遍及溶质物种，对于同号离子对 $\beta'_{i,j} = 0$，并且 $\beta'_{i,j} = \beta'_{j,i}$。

(a) 这个表达式是否符合 $\partial\mu_{i}/\partial m_{j} = \partial\mu_{j}/\partial m_{i}?$ 的热力学要求。

(提示：如果将 $f_{i} = 1$ 应用于多组分系统中的所有物种，则在热力学上是不一致的。)

(b) 证明：若 Smyrl 与 Newman 的表达式要与质量摩尔活度系数的相应表达式在溶质浓度的 $c$ 阶项以内等价，则

$$
\begin{aligned}
&2\sum_{j \neq 0}\left(\beta'_{i,j} - \frac{z_{i}}{z_{n}}\beta'_{n,j}\right)c_{j} \\
&\quad = 2\sum_{j \neq 0}\left(\beta'_{i,j} - \frac{z_{i}}{z_{n}}\beta_{n,j}\right)\frac{c_{j}}{\rho_{0}} - \left(1 - \frac{z_{i}}{z_{n}}\right)\left(\frac{c_{0}M_{0}}{\rho_{0}} - 1\right) + O(c^{3/2})
\end{aligned}
$$

这里，$\rho_{0}$ 是纯溶剂的密度。

(c) 证明对于单一电解质的溶液，

$$
\beta'_{+-} = \frac{\beta_{+-}}{\rho_{0}} + \frac{\nu V_{e}}{4\nu_{+}\nu_{-}},
$$

其中 $V_{e}$ 是无限稀释溶液中电解质的偏摩尔体积。对于 $V_{e} = 27\,\text{cm}^{3}$/mol，将修正项的数值与表 4.2 中 1-1 型电解质的 $\beta_{+-}/\rho_{0}$ 典型值作比较。

4.5 假设几种电解质溶液的吉布斯自由能可以表示为：

$$
\frac{G}{R T} = \frac{n_{0}\mu_{0}^{0}}{R T} + \sum_{j \neq 0}n_{j}[\ln(m_{j}\lambda_{j}^{\theta}) - 1] - \frac{2}{3}\alpha\sqrt{I}\tau(B a\sqrt{I})\sum_{j}z_{j}^{2}n_{j} - \frac{1}{2}\sum_{i \neq 0}\sum_{j \neq 0}\epsilon_{i,j}z_{i}z_{j}n_{i}m_{j} + …
$$

这里最后几项包含 $\epsilon_{i,j}$，用以反映溶质离子对之间的短程特异性相互作用。因子 $z_{i}z_{j}$ 完全是为了方便而引入的。

(a) 讨论：为什么即使不包含描述物种 $i$ 与溶剂相互作用的 $\epsilon_{i,0}$ 这类项，该表达式仍然足够普遍。

(b) 证明可以不失一般性地要求 $\epsilon_{i,j} = \epsilon_{j,i}$ 。

(c) 由于离子满足电中性关系 $\sum z_{i}m_{i} = 0$ ，各离子的质量摩尔浓度并非相互独立。

因此，既然 $\epsilon_{i,j}$ 无法单独确定，可定义

$$
\beta_{i,j} = -\frac{1}{4}z_{i}z_{j}(2\epsilon_{i,j} - \epsilon_{i,i} - \epsilon_{j,j}),
$$

使 $\beta_{i,j} = \beta_{j,i}$ 且 $\beta_{i,i} = 0$。证明

$$
-\frac{1}{2}\sum_{i \neq 0}\sum_{j \neq 0}\epsilon_{i,j}z_{i}z_{j}n_{i}m_{j} = \sum_{i \neq 0}\sum_{j \neq 0}\beta_{i,j}n_{i}m_{j}.
$$

你认为 $\beta_{i,j}$ 值是否可以通过实验测定？

(d) 证明对于单一电解质的溶液，$G$ 的表达式化为

$$
\frac{G}{R T} = \frac{n_{0}\mu_{0}^{0}}{R T} + \sum_{j \neq 0}n_{j}[\ln(m_{j}\lambda_{j}^{\theta}) - 1] - \frac{2}{3}\alpha\sqrt{I}\tau(B a\sqrt{I})\sum_{j}z_{j}^{2}n_{j} + 2\beta_{+-}M_{0}n_{0}m_{+}m_{-}.
$$

第 (c) 部分说明了为什么单一电解质溶液不存在 $\beta_{++}$ 或 $\beta_{--}$。

(e) 对于含同种电荷数 $z_{+}$ 的阳离子和同种电荷数 $z_{-}$ 的阴离子的混合物，Guggenheim[7] 以相对于参考电解质的形式表示自由能，该参考电解质的 $\beta_{+-} = \beta_{+-}^{0}$。设参考自由能 $G^{0}$ 表示 (d) 中的表达式，其中 $\beta_{+-}$ 用 $\beta_{+-}^{0}$ 替换，且 $m_{+}$ 与 $m_{-}$ 的含义为

$$
m_{+} = \sum_{+}m_{i} = \nu_{+}m \quad \text{和} \quad m_{-} = \sum_{-}m_{i} = \nu_{-}m,
$$

这里 $m$ 是溶液的总质量摩尔浓度。证明超额自由能由下式给出：

$$
\frac{G - G^{0}}{R T} = M_{0}n_{0}\left[\sum_{i \neq 0}\sum_{j \neq 0}\beta_{i,j}m_{i}m_{j} - 2\beta_{+-}^{0}m_{+}m_{-}\right] = (\phi - \phi^{0})M_{0}n_{0}\nu m,
$$

并证明阳离子 $k$ 与阴离子 $l$ 的平均质量摩尔活度系数满足

$$
\nu\ln\frac{\gamma_{k,l}}{\gamma_{+-}^{0}} = 2\nu_{+}\sum_{i \neq 0}\Delta_{k,i}m_{i} + 2\nu_{-}\sum_{i \neq 0}\Delta_{l,i}m_{i}.
$$

(f) 令 $\Delta_{i,j} = \beta_{i,j} - \beta_{+-}^{0}$（当 $z_{i}z_{j} < 0$ 时），$\Delta_{i,j} = \beta_{i,j}$（当 $z_{i}z_{j} > 0$ 时）。

请注意， $\beta_{+-}^{0}$ 为带相反电荷的离子给出了 $\beta_{i,j}$ 的参考值，而对于带相同电荷的离子则没有这样的参考值。

上述各题表明，第 4.5 节所给出的理论（其中对于带相反电荷的离子并不假定 $\beta_{i,j}$ 为零）足以严格地说明电解质混合物活度系数直至 $m$ 阶的行为。

4.6 对于第 4.7 节中考虑的硫酸溶液，

(a) 用氢离子、硫酸氢根离子和硫酸根离子的微观浓度，表示氢离子和硫酸根离子的化学计量浓度。

(b) 证明吉布斯-杜亥姆方程适用于该模型体系：

在恒定温度和压力下， $\sum c_{i}^{*}d\mu_{i} = 0$ 。

(c) 由方程 4.63 证明：当离子强度趋于零时

$$
c_{H^{+}}^{*} \rightarrow c_{H^{+}}, \quad c_{SO_{4}^{2-}}^{*} \rightarrow c_{SO_{4}^{2-}}, \quad c_{HSO_{4}^{-}}^{*} \rightarrow \frac{c_{H^{+}}c_{SO_{4}^{2-}}}{K},
$$

其中 $K$ 尚待确定。假设方程 2.19 适用于该模型体系。

(d) 应用方程 2.19 和第 (c) 部分的结果来证明 $(a_{H^{+}}^{\theta} )^{2}a_{SO_{4}^{2-}}^{\theta} = (a_{H^{+}}^{*} )^{2}a_{SO_{4}^{2-}}^{*}$ 。

(e) 由 (d) 和 (a) 证明

$$
(f_{H^{+}}^{*})^{2}f_{SO_{4}^{2-}}^{*} = \frac{c_{H^{+}}^{2}c_{SO_{4}^{2-}}}{(c_{H^{+}}^{*})^{2}c_{SO_{4}^{2-}}^{*}}f_{H^{+},SO_{4}^{2-}}^{3} = \frac{c_{H^{+}}^{2}c_{SO_{4}^{2-}}f_{H^{+},SO_{4}^{2-}}^{3}}{(c_{H^{+}} - c_{HSO_{4}^{-}}^{*})^{2}(c_{SO_{4}^{2-}} - c_{HSO_{4}^{-}}^{*})},
$$

其中 $f_{H^{+},SO_{4}^{2-}}$ 是氢离子与硫酸根离子的平均摩尔活度系数，可以用热力学方法测定。

(f) 若 $c_{HSO_{4}^{-}}^{*}$ 可以在一个化学计量浓度下测得，则由上述结果即可知道同一浓度下 $(f_{H^{+}}^{*})^{2}f_{SO_{4}^{2-}}^{*}$ 的值。证明

$$
Kf_{H^{+}}^{*}f_{HSO_{4}^{-}}^{*} = \frac{c_{H^{+}}^{2}c_{SO_{4}^{2-}}f_{H^{+},SO_{4}^{2-}}^{3}}{(c_{H^{+}} - c_{HSO_{4}^{-}}^{*})c_{HSO_{4}^{-}}^{*}},
$$

并讨论：若已知 $c_{HSO_{4}^{-}}^{*}$ 随化学计量浓度变化的函数关系，如何分别求得 $K$ 和 $f_{H^{+}}^{*}f_{HSO_{4}^{-}}^{*}$。

请注意，在本题中，即使对模型体系，我们也只使用了离子的中性组合的活度系数。

## 符号说明

- a 离子的平均直径， $\text{cm}$

- $a_{i}^{*}$ 从微观角度表示二级参考态的性质， $\text{L/mol}$

- A 亥姆霍兹自由能， $\text{J}$

- $A_{n}$ 单个电解质溶液热力学性质表达式中的系数

- $B$ Debye-Hückel 参数， $(kg/mol)^{1/2}/nm$

- $B'$ Debye-Hückel 参数， $(L/mol)^{1/2}/nm$

- $c_{i}$ 物种 $i$ 的摩尔浓度， $\text{mol/L}$

- $e$ 电子电荷， $1.60210 \times 10^{-19}$ C

- $f_{i}$ 物种 $i$ 的摩尔活度系数

- $F$ 法拉第常数，$96,487\,\text{C/mol}$

- $G$ Gibbs 函数， $\text{J}$

- $H_{i}$ 物种 $i$ 的偏摩尔焓， $\text{J/mol}$

- $I$ 质量摩尔离子强度， $\text{mol/kg}$

- $I'$ 摩尔离子强度， $\text{mol/L}$

- $I_{r}$ “真”离子强度， $\text{mol/L}$

- $K$ 解离常数， $\text{mol/L}$

- $K'$ 解离常数， $\text{mol/L}$

- $L$ 阿伏伽德罗数， $6.0225 \times 10^{23}/mol$

- $m$ 单个电解质的质量摩尔浓度， $\text{mol/kg}$

- $m_{i}$ 物种 $i$ 的质量摩尔浓度， $\text{mol/kg}$

- $M_{i}$ 物种 $i$ 的摩尔质量， $\text{g/mol}$

- $n_{i}$ 物种 $i$ 的摩尔数， $\text{mol}$

- $p_{i}$ 物种 $i$ 的分压或逸度， $\text{bar}$

- $q$ 电荷， $\text{C}$

- $r$ 径向位置坐标， $\text{cm}$

- $R$ 通用气体常数， $8.3143\,\text{J/mol}$·$K$

- $t_{i}^{0}$ 物种 $i$ 相对于物种 0 速度的迁移数

- $T$ 绝对温度， $K$

- $U$ 开路电池电位， $V$

- $U^{\theta}$ 标准电池电位， $V$

- $U'$ 修正开路电位， $V$

- $V$ 体积， $cm^{3}$

- $w_{1}, w_{2}$ 充电过程的可逆电功， $\text{J}$

- $z_{i}$ 物种 $i$ 的电荷数

- $\alpha$ Debye-Hückel 常数， $(kg/mol)^{1/2}$

- $\alpha'$ Debye-Hückel 常数， $(L/mol)^{1/2}$

- $\beta_{i,j}$ 离子–离子特异性相互作用系数， $\text{kg/mol}$

- $\gamma_{i}$ 物种 $i$ 的质量摩尔活度系数

- $\gamma_{+-}$ 电解质的平均质量摩尔活度系数

- $\epsilon$ 介电常数， $\text{F/cm}$

- $\lambda$ Debye 长度， $\text{cm}$

- $\lambda_{i}$ 物种 $i$ 的绝对活度

- $\lambda_{i}^{\theta}$ 表示二级参考态的性质， $\text{kg/mol}$

- $\mu_{i}$ 物种 $i$ 的化学势或电化学势， $\text{J/mol}$

- $v$ 一个电解质分子解离成的离子数

- $v_{+}, v_{-}$ 一个电解质分子解离成的阳离子数和阴离子数

- $\xi$ 电荷分数

- $\rho_{e}$ 电荷密度， $C/cm^{3}$

- $\rho_{0}$ 纯溶剂密度， $g/cm^{3}$

- $\sigma$ 见方程 4.34

- $\tau$ 见方程 4.15

- $\phi$ 渗透系数

- $\Phi$ 电位， $V$

- 下标

- el 电的

- 0 溶剂

- * 从微观角度看

- $\infty$ 在本体溶液中

## 参考文献

1. P. Debye and $E$. Hückel, “Zur Theorie der Elektrolyte,” Physikalische Zeitschrift, 24 (1923), 185-206.

2. $T. H$. Gronwall, Victor $K$. La Mer, and Karl Sandved, “Über den Einfluss der sogenannten höheren Glieder in der Debye-Hückelschen Theorie der Lösungen starker Elektrolyte,” Physikalische Zeitschrift, 29 (1928), 358-393.

3. Victor $K$. La Mer, $T. H$. Gronwall, and Lotti J. Greiff. “The Influence of Higher Terms of the Debye-Hückel Theory in the Case of Unsymmetric Valence Type Electrolytes,” Journal of Physical Chemistry, 35 (1931), 2245-2288.

4. $E$. A. Guggenheim, “The Accurate Numerical Solution of the Poisson-Boltzmann Equation,” Transactions of the Faraday Society, 55 (1959), 1714-1724.

5. $E$. A. Guggenheim, “Activity Coefficients and Osmotic Coefficients of 2:2 Electrolytes,” Transactions of the Faraday Society, 56 (1960), 1152-1158.

6. $E$. A. Guggenheim, “Activity Coefficients of 2:1 Electrolytes,” Transactions of the Faraday Society, 58 (1962), 86-87.

7. $E$. A. Guggenheim, Applications of Statistical Mechanics (Oxford: Clarendon, 1966).

8. Lars Onsager, “Theories of Concentrated Electrolytes,” Chemical Reviews, 13 (1933), 73-89.

9. Joseph $E$. Mayer, “The Theory of Ionic Solutions,” Journal of Chemical Physics, 18 (1950), 1426-1436.

10. Joseph Edward Mayer and Maria Goeppert Mayer, Statistical Mechanics (New York: Wiley, 1940).

11. William $G$, McMillan, Jr., and Joseph $E$. Mayer, “The Statistical Thermodynamics of Multicomponent Systems,” Journal of Chemical Physics, 13 (1945), 276-305.

12. Pierre $M. V$. Résibois, Electrolyte Theory (New York: Harper & Row, 1968), $p$. 29.

13. Gilbert Newton Lewis and Merle Randall, revised by Kenneth $S$. Pitzer and Leo Brewer, Thermodynamics (New York: McGraw-Hill, 1961).

14. $R$. A. Robinson and $R. H$. Stokes, Electrolyte Solutions (New York: Academic, 1959).

15. $E$. A. Guggenheim, Thermodynamics (Amsterdam: North-Holland, 1959).

16. J. $N$. Brønsted, “Studies on Solubility. $IV$. The Principle of the Specific Interaction of Ions,” Journal of the American Chemical Society, 44 (1922), 877-898.

17. Gilbert $N$. Lewis and Merle Randall, “The Activity Coefficient of Strong Electrolytes,” Journal of the American Chemical Society, 43 (1921), 1112-1154.

18. $E$. A. Guggenheim and J. C. Turgeon, “Specific Interaction of Ions,” Transactions of the Faraday Society, 51 (1955), 747-761.

19. $E$. A. Guggenheim and $R. H$. Stokes, “Activity Coefficients of 2:1 and 1:2 Electrolytes in Aqueous Solution from Isopiestic Data,” Transactions of the Faraday Society, 54 (1958), 1646-1649.

20. W. A. Roth and $K$. Scheel, eds., Landolt-Börnstein Physikalisch-chemische Tabellen, 5, supplement 3, part 3 (Berlin: Springer, 1936), $p$. 2145.

21. $E$. A. Guggenheim, “The Specific Thermodynamic Properties of Aqueous Solutions of Strong Electrolytes,” Philosophical Magazine, Ser. 7, 19 (1935), 588-643.

22. George Scatchard, “Concentrated Solutions of Strong Electrolytes,” Chemical Reviews, 79 (1936), 309-327.

23. $E$. A. Guggenheim, “Mixtures of 1:1 Electrolytes,” Transactions of the Faraday Society, 62 (1966), 3446-3450.

24. George Scatchard, “Osmotic Coefficients and Activity Coefficients in Mixed Electrolyte Solutions,” Journal of the American Chemical Society, 83 (1961), 2636-2642.

25. $H. S$. Harned and $R$. A. Robinson, Multicomponent Electrolyte Solutions (Oxford: Pergamon, 1968).

26. Walter C. Schumb, Miles $S$. Sherrill, and Sumner $B$. Sweetser, “The Measurement of the Molal F erric-F errous Electrode Potential,” Journal of the American Chemical Society, 59 (1937), 2360-2365.

27. $T. F$. Young, $L. F$. Maranville, and $H. M$. Smith, “Raman Spectral Investigations of Ionic Equilibria in Solutions of Strong Electrolytes,” in Walter J. Hamer, ed., The Structure of Electrolytic Solutions (New York: Wiley, 1959), pp 35-63.

28. Thomas J. Edwards, John Newman, and John Prausnitz, “Thermodynamics of Aqueous Solutions Containing Volatile Weak Electrolytes,” AlChE Journal, 21 (1975), 248-259.

29. John Newman, “The Polarized Diffuse Double Layer.” Transactions of the Faraday Society, 61 (1965) 2229-2237.

30. William $H$. Smyrl and John Newman, “Potentials of Cells with Liquid Junctions.” Journal of Physical Chemistry, 72 (1968), 4660-4671.
