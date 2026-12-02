# 第 9 章：电动现象

本章讨论分散双电层与外部电场相互作用并伴随流体流动时所观察到的各种效应。切向电场可使双电层极薄厚度内的速度发生微小变化，而表面的剪切应力或速度梯度则能产生电效应。

这一课题对胶体研究很重要。它还能提供一些关于固-溶液界面处双电层结构的信息，而这些信息无法借助界面张力来获得。这里的讨论并不完整，尤其是关于特定界面的实验结果，读者可参阅文献 [1-3]。

## 9.1 界面处的不连续速度

设有一块平面固体电介质与电解质溶液接触，并存在切向电场（见图 9.1）。由于离子的特性吸附，表面可能存在双电层，这意味着分散层中必然存在与之相抵的电荷。该分散层的结构已在第 7.4 节中讨论。切向电场对分散层中的电荷施加作用力。该层是溶液的一部分，可以移动，因而可以预期它会因电场作用而相对固体运动。

切向电场取为在整个电介质和溶液中均匀。于是，双电层的结构不会偏离第 7.4 节所讨论的结构。溶液由此产生的运动由计入电场力的 Navier-Stokes 方程 15.10 描述（见方程 15.5）。由于速度只沿 $x$ 方向，且只取决于离电介质的距离 $y$，该方程可以简化。在稳态且动压梯度不显著时，有（见附录 $B$ 中的方程 B.9）

$$
\mu \frac{\partial^{2}v_{x}}{\partial y^{2}} + \rho_{e}E_{x} = 0. \tag{9.1}
$$

![Figure 9.1: Velocity produced by a tangential electric field in the diffuse charge layer. A positive charge in the diffuse layer will produce a negative zeta potential and will result in a positive value of v0 if Ex is also positive.](images/Figure_9_1.png)

代入泊松方程 3.8，可得

$$
\mu \frac{\partial^{2}v_{x}}{\partial y^{2}} - \epsilon \frac{\partial^{2}\Phi}{\partial y^{2}} E_{x} = 0, \tag{9.2}
$$

积分得

$$
\mu \frac{\partial v_{x}}{\partial y} = \epsilon \frac{\partial\Phi}{\partial y} E_{x}, \tag{9.3}
$$

积分常数由 $\partial v_{x}/\partial y$ 和 $\partial\Phi/\partial y$ 在分散层外均为零这一事实确定。再积分一次得

$$
\mu(v_{x} - v_{0}) = \epsilon(\Phi - \Phi_{\infty})E_{x}, \tag{9.4}
$$

其中 $v_{0}$ 是分散层外的速度值。

若取 $\zeta$ 为 $v_{x} = 0$ 所在平面处 $\Phi - \Phi_{\infty}$ 的值，则由方程 9.4 得

$$
v_{0} = - \frac{\epsilon\zeta E_{x}}{\mu} . \tag{9.5}
$$

zeta 电位 $\zeta$ 可以粗略地与分散层内边界处的电位 $\Phi_{2}$ 相联系，因为该平面正是我们预期速度 $v_{x}$ 变为零之处。然而，对于固-溶液界面，我们很难独立测定 $\Phi_{2}$。

zeta 电位是电介质-溶液界面的一种性质，取决于该界面上的特性吸附量。由于 $\mu$ 和 $\epsilon$ 在分散层内未必恒定，$\zeta$ 更应视为把速度 $v_{0}$ 与切向电场 $E_{x}$ 联系起来的宏观变量，它同电位 $\Phi_{2}$ 的关系也就变得更为间接。

由于分散层相对于宏观尺度很薄，即使电介质-溶液界面并非平面、切向电场不均匀、动压梯度也不为零，方程 9.5 仍可视为局部滑移速度 $v_{0}$ 与局部切向场 $E_{t}$ 之间的关系。我们将结合电介质中的直毛细管来阐明这一近似的含义；并将把该近似用于处理球形胶体颗粒的电泳速度和沉降电位。

如果金属表现得像理想极化电极 (见第 7.1 节)，那么小金属粒子的行为就很像小介电粒子。这样，金属内部的电场基本为零，局部极化因切向电场而变化。只要极化不变得太大以至于违反理想极化条件，就可以应用方程 9.5 将局部滑移速度 $v_{0}$ 与局部切向电场 $E_{t}$ 联系起来。对于金属粒子，人们可以改变界面金属侧的电荷密度。

Levich[4] 则倾向于用分散层中的电荷密度 $q_{2}$ 代替 zeta 电位。借助 Debye-Hückel 近似，可将 $\zeta$ 与 $q_{2}$ 联系起来：

$$
q_{2} = - \frac{\epsilon\zeta}{\lambda} , \tag{9.6}
$$

（见习题 7.6），于是方程 9.5 变为

$$
v_{0} = \frac{q_{2}\lambda E_{x}}{\mu} . \tag{9.7}
$$

zeta 电位可达 $0.1\,\text{V}$ 量级。取相对介电常数 $\epsilon/\epsilon_{0}$ 为 78.3、黏度 $\mu$ 为 0.89 mPa $s$、电场为 $10\,\text{V/cm}$，由方程 9.5 得

$$
v_{0} = -7.8 \times 10^{-3} cm/s. \tag{9.8}
$$

这是一个相对较小的值，在许多应用中可以被忽略。

## 9.2 电渗与流动电位

考虑电介质材料中半径为 $r_{0}$ 的毛细管。管内充满电解质溶液，沿毛细管轴线 $z$ 方向存在均匀电场。但电场在径向并不为零，而是满足如下形式的泊松方程：

$$
\frac{1}{r} \frac{\partial}{\partial r} (r \frac{\partial\Phi}{\partial r} ) = - \frac{\rho_{e}}{\epsilon} . \tag{9.9}
$$

由于轴向电场 $E_{z}$ 恒定，项 $\partial^{2}\Phi/\partial z^{2}$ 为零。动量方程（见第 15 章）可写为

$$
- \frac{d p}{d z} + \frac{\mu}{r} \frac{\partial}{\partial r} (r \frac{\partial v_{z}}{\partial r} ) + E_{z}\rho_{e} = 0, \tag{9.10}
$$

式中电场力 $E_{z}\rho_{e}$ 出现在力平衡中。

将方程 9.10 代入方程 9.9，并对 $r$ 积分两次，边界条件为 $r = r_{0}$ 处 $v_{z} = 0$、$r = 0$ 处 $v_{z}$ 与 $\Phi$ 均为有限值，可得

$$
v_{z} = E_{z} \frac{\epsilon}{\mu} (\Phi - \Phi_{r=r_{0}}) - \frac{d p}{d z} \frac{r_{0}^{2} - r^{2}}{4\mu} . \tag{9.11}
$$

因此，体积流量 $Q$ 可以表示为

$$
\begin{aligned}
\frac{Q}{2\pi} &= \int_{0}^{r_{0}} r v_{z} d r = E_{z} \frac{\epsilon}{\mu} \int_{0}^{r_{0}} r(\Phi - \Phi_{r=r_{0}})d r - \frac{d p}{d z} \int_{0}^{r_{0}} r \frac{r_{0}^{2} - r^{2}}{4\mu} d r \\
&= -E_{z} \frac{\epsilon}{2\mu} \int_{0}^{r_{0}} r^{2} \frac{\partial\Phi}{\partial r} d r - \frac{r_{0}^{4}}{16\mu} \frac{d p}{d z} .
\end{aligned} \tag{9.12}
$$

下面转向电流。将某物种的通量密度表示为（见方程 11.1）

$$
N_{iz} = z_{i}u_{i}Fc_{i}E_{z} + c_{i}v_{z}. \tag{9.13}
$$

对给定的 $r$，浓度沿 $z$ 方向不变；因此方程 9.13 中没有扩散项。溶液中的电流密度变为

$$
i_{z} = F\sum_{i}z_{i}N_{iz} = F^{2}E_{z}\sum_{i}z_{i}^{2}u_{i}c_{i} + Fv_{z}\sum_{i}z_{i}c_{i} = \kappa E_{z} + v_{z}\rho_{e}, \tag{9.14}
$$

其中

$$
\kappa = F^{2}\sum_{i}z_{i}^{2}u_{i}c_{i} \tag{9.15}
$$

是电导率（见方程 11.7），而

$$
\rho_{e} = F\sum_{i}z_{i}c_{i} \tag{9.16}
$$

是电荷密度。总电流 $I$ 可表示为

$$
\frac{I}{2\pi} = \int_{0}^{r_{0}} r i_{z} d r = E_{z}\int_{0}^{r_{0}} r\kappa d r + \int_{0}^{r_{0}} r v_{z} \rho_{e} d r. \tag{9.17}
$$

现在用方程 9.11 代替 $v_{z}$ ，用方程 9.9 代替 $\rho_{e}$ 。

$$
\begin{aligned}
\frac{I}{2\pi} &= E_{z}\int_{0}^{r_{0}} r\kappa d r - \frac{E_{z}\epsilon^{2}}{\mu} \int_{0}^{r_{0}}(\Phi - \Phi_{r=r_{0}}) \frac{\partial}{\partial r} (r \frac{\partial\Phi}{\partial r} )d r \\
&\quad +\epsilon \frac{d p}{d z} \int_{0}^{r_{0}} \frac{r_{0}^{2} - r^{2}}{4\mu} \frac{\partial}{\partial r} (r \frac{\partial\Phi}{\partial r} )d r \\
&= E_{z}\int_{0}^{r_{0}} r\kappa d r + E_{z} \frac{\epsilon^{2}}{\mu} \int_{0}^{r_{0}} r( \frac{\partial\Phi}{\partial r} )^{2}d r + \frac{d p}{d z} \frac{\epsilon}{2\mu} \int_{0}^{r_{0}} r^{2} \frac{\partial\Phi}{\partial r} d r.
\end{aligned} \tag{9.18}
$$

注意，方程 9.12 中 $E_{z}$ 的系数与方程 9.18 中 $-d p/d z$ 的系数相同。这是 Onsager 倒易关系的一例。

为得到毛细管内电位分布的显式表达式，采用 Debye-Hückel 近似 4.7：

$$
c_{i} = c_{i}^{0}e^{-z_{i}F\phi/R T} \approx c_{i}^{0}(1 - \frac{z_{i}F\phi}{R T} ), \tag{9.19}
$$

其中 $\phi = \Phi - \Phi_{r=0}$，$c_{i}^{0}$ 是毛细管中心线上物种 $i$ 的浓度。

此时方程 9.9 变为

$$
\frac{1}{r} \frac{\partial}{\partial r} (r \frac{\partial\phi}{\partial r} ) = - \frac{F}{\epsilon} \sum_{i}z_{i}c_{i}^{0} + \frac{F}{\epsilon} \sum_{i}z_{i}^{2}c_{i}^{0} \frac{F\phi}{R T} \tag{9.20}
$$

或者

$$
\frac{1}{x} \frac{d}{d x} (x \frac{d\psi}{d x} ) = -\Gamma + \psi, \tag{9.21}
$$

其中

$$
\psi = \frac{F\Phi}{R T} , x = \frac{r}{\lambda} , \Gamma = \frac{\sum_{i}z_{i}c_{i}^{0}}{\sum_{i} z_{i}^{2}c_{i}^{0}} , \tag{9.22}
$$

和

$$
\lambda = ( \frac{\epsilon R T}{F^{2}\sum_{i}z_{i}^{2}c_{i}^{0}} )^{1/2} \tag{9.23}
$$

是 Debye 长度。

方程 9.21 的解为

$$
\psi = \Gamma - \Gamma I_{0}(x), \tag{9.24}
$$

其中 $I_{0}$ 为零阶第一类修正贝塞尔函数。$I_{0}$ 的系数由 $x = 0$ 处 $\psi = 0$ 的条件确定。方程 9.21 的齐次形式的另一解 $K_{0}(x)$ 在 $x = 0$ 处无界，应舍去。

现在电荷密度的近似表达式为

$$
\rho_{e} = F(\Gamma - \psi)\sum_{i}z_{i}^{2}c_{i}^{0} = \Gamma I_{0}(x)F\sum_{i}z_{i}^{2}c_{i}^{0} = \frac{\Gamma I_{0}(x)\epsilon R T}{F\lambda^{2}} . \tag{9.25}
$$

注意，毛细管中心线上的电荷密度并不严格为零。下面希望把常数 $\Gamma$ 与单位周长面积上的表面电荷密度 $q_{2}$ 联系起来：

$$
\int_{0}^{r_{0}} 2\pi r\rho_{e}d r = 2\pi r_{0}q_{2} \tag{9.26}
$$

或者

$$
\frac{\Gamma\epsilon R T}{F} \int_{0}^{R_{0}} x I_{0}(x) d x = r_{0}q_{2} \tag{9.27}
$$

或者

$$
\Gamma = \frac{q_{2}F\lambda}{\epsilon R T I_{1}(R_{0})} , \tag{9.28}
$$

其中 $R_{0} = r_{0}/\lambda$，$I_{1}$ 为一阶第一类修正贝塞尔函数。此外，

$$
\rho_{e} = \frac{q_{2}I_{0}(x)}{\lambda I_{1}(R_{0})} , \tag{9.29}
$$

和

$$
\frac{\partial\Phi}{\partial r} = \frac{R T}{\lambda F} \frac{d\psi}{d x} = - \frac{q_{2}}{\epsilon} \frac{I_{1}(x)}{I_{1}(R_{0})} . \tag{9.30}
$$

现在可以计算方程 9.12 和 9.18 中的积分：

$$
\begin{aligned}
\frac{\epsilon}{2\mu} \int_{0}^{r_{0}} r^{2} \frac{\partial\Phi}{\partial r} d r &= - \frac{\lambda^{3}q_{2}}{2\mu I_{1}(R_{0})} \int_{0}^{R_{0}} x^{2}I_{1}(x)d x \\
&= - \frac{\lambda q_{2}r_{0}^{2}}{2\mu} \frac{I_{2}(R_{0})}{I_{1}(R_{0})} = - \frac{\lambda q_{2}r_{0}^{2}}{2\mu} [ \frac{I_{0}(R_{0})}{I_{1}(R_{0})} - \frac{2}{R_{0}} ] ,
\end{aligned} \tag{9.31}
$$

$$
\begin{aligned}
\int_{0}^{r_{0}} ( \frac{\partial\Phi}{\partial r} )^{2} r d r &= \frac{\lambda^{2}q_{2}^{2}}{\epsilon^{2}I_{1}^{2}(R_{0})} \int_{0}^{R_{0}} I_{1}^{2}(x)x d x \\
&= \frac{q_{2}^{2}\lambda r_{0}}{\epsilon^{2}} { \frac{I_{0}(R_{0})}{I_{1}(R_{0})} - \frac{R_{0}}{2} [ \frac{I_{0}^{2}(R_{0})}{I_{1}^{2}(R_{0})} - 1] } \\
&= \frac{q_{2}^{2}r_{0}^{2}}{2\epsilon^{2}} [1 - \frac{I_{0}(R_{0})I_{2}(R_{0})}{I_{1}^{2}(R_{0})} ],
\end{aligned} \tag{9.32}
$$

$$
\int_{0}^{r_{0}} r c_{i} d r = \frac{c_{i}^{0}r_{0}^{2}}{2} {1 + z_{i} \frac{q_{2}\lambda F}{\epsilon R T} [ \frac{2}{R_{0}} - \frac{1}{I_{1}(R_{0})} ]}, \tag{9.33}
$$

和

$$
\int_{0}^{r_{0}} r\kappa d r = \frac{r_{0}^{2}}{2} \kappa_{avg}, \tag{9.34}
$$

其中

$$
\kappa_{avg} = \kappa^{0}{1 + \frac{q_{2}\lambda F}{\epsilon R T} [ \frac{2}{R_{0}} - \frac{1}{I_{1}(R_{0})} ] \frac{\sum_{i}z_{i}^{3}u_{i}c_{i}^{0}}{\sum_{i}z_{i}^{2}u_{i}c_{i}^{0}} } \tag{9.35}
$$

和

$$
\kappa^{0} = F^{2}\sum_{i}z_{i}^{2}u_{i}c_{i}^{0} \tag{9.36}
$$

是毛细管中心线上的电导率。

方程 9.18 变为

$$
\frac{I}{\pi r_{0}^{2}} = ⟨ i_{z}⟩ = E_{z}{\kappa_{avg} + \frac{q_{2}^{2}}{\mu} [1 - \frac{I_{0}(R_{0})I_{2}(R_{0})}{I_{1}^{2}(R_{0})} ]} - \frac{d p}{d z} \frac{\lambda q_{2}}{\mu} \frac{I_{2}(R_{0})}{I_{1}(R_{0})} , \tag{9.37}
$$

而方程 9.12 变为

$$
\frac{Q}{\pi r_{0}^{2}} = ⟨ v_{z}⟩ = E_{z} \frac{\lambda q_{2}}{\mu} \frac{I_{2}(R_{0})}{I_{1}(R_{0})} - \frac{r_{0}^{2}}{8\mu} \frac{d p}{d z} . \tag{9.38}
$$

图 9.2 示出无压降（$d p/d z = 0$）时毛细管中的速度分布。这可由方程 9.11 得到，该式此时变为

$$
v_{z} = \frac{\lambda q_{2}E_{z}}{\mu I_{1}(R_{0})} [I_{0}(R_{0}) - I_{0}(x)] - \frac{d p}{d z} \frac{r_{0}^{2} - r^{2}}{4\mu} . \tag{9.39}
$$

无压降时，轴向电场可在毛细管中引起流动，这称为电渗。平均速度（即流速）则由方程 9.38 给出

$$
\frac{\mu⟨ v_{z}⟩}{\lambda q_{2}E_{z}} = \frac{I_{2}(R_{0})}{I_{1}(R_{0})} when \frac{d p}{d z} = 0 \tag{9.40}
$$

表 9.1 中将其列为 $R_{0}$（即毛细管半径与 Debye 长度之比）的函数。当 $R_{0}$ 较大时，分散层相对较薄，速度变化发生在壁面附近。这种速度变化近似为 $\lambda q_{2}E_{z}/\mu$，与方程 9.7 给出的结果基本相同。

![Figure 9.2: Velocity profile in the capillary when there is no pressure drop; this is the case of electro-osmosis.](images/Figure_9_2.png)

Table 9.1 Dimensionless flow rate $μ⟨v_{z}⟩/\lambda q_{2}E_{z}$ as function of R0 in the absence of a pressure drop

| $R_{0}$ | $I_{2}(R_{0})/I_{1}(R_{0})$ | $R_{0}$ | $I_{2}(R_{0})/I_{1}(R_{0})$ |
| :---: | :---: | :---: | :---: |
| 0 | 0 | 10 | 0.85419 |
| 0.1 | 0.02499 | 20 | 0.92599 |
| 0.2 | 0.04992 | 50 | 0.97015 |
| 0.5 | 0.12372 | 100 | 0.98504 |
| 1 | 0.24019 | 250 | 0.99401 |
| 2 | 0.43313 | 500 | 0.99700 |
| 5 | 0.71934 | $\infty$ | 1.0 |

方程 9.39 右端的第二项对应于由压力梯度 $d p/d z$ 引起的常见速度分布。实验也可能受无净流量（$Q = 0$）而非无压降的条件约束。此时，轴向电场引起的是压降而不是流动，该压降按方程 9.38 为

$$
\frac{r_{0}^{2}}{8\lambda q_{2}E_{z}} \frac{d p}{d z} = \frac{I_{2}(R_{0})}{I_{1}(R_{0})} when Q = 0, \tag{9.41}
$$

也在表 9.1 中列出。毛细管内各处的速度并不为零；方程 9.39 中的第二项此时取这样的量值，使平均速度为零。局部速度分布如图 9.3 所示。当 $R_{0}$ 较大时，壁面处似乎存在量值为 $v_{0} = \lambda q_{2}E_{z}/\mu$ 的速度跃变，这与方程 9.7 一致。这种速度变化实际发生在分散层厚度范围内，而该厚度相对毛细管半径已非常小。在此基础上还叠加了由方程 9.39 末项给出的抛物线形 Poiseuille 速度分布。

![Figure 9.3: Velocity profile in the capillary when there is no net fluid flow.](images/Figure_9_3.png)

方程 9.12 或 9.38 表明，轴向电场如何引起流体流动或压降，即电学现象如何产生流体力学现象。另一方面，方程 9.18 或 9.37 表明，压降如何产生电流或电位降。设压降迫使电解液流过毛细管，且电学条件要求净电流为零，则流体流动产生所谓的流动电位，由方程 9.37 给出为

$$
\frac{\mu E_{2}\kappa_{eff}}{\lambda q_{2}(d p/d z)} = \frac{I_{2}(R_{0})}{I_{1}(R_{0})} with I = 0, \tag{9.42}
$$

其中

$$
\kappa_{eff} = \kappa_{avg} + \frac{q_{2}^{2}}{\mu} [1 - \frac{I_{0}(R_{0})I_{2}(R_{0})}{I_{1}^{2}(R_{0})} ]. \tag{9.43}
$$

人们或许更希望把流动电位与流量而不是压降联系起来。于是由方程 9.37 和 9.38 消去 $d p/d z$ ，可得

$$
- \frac{\pi r_{0}^{4}E_{z}\kappa_{eff}'}{8\lambda q_{2}Q} = \frac{I_{2}(R_{0})}{I_{1}(R_{0})} with I = 0, \tag{9.44}
$$

其中

$$
\kappa_{eff}' = \kappa_{avg} + \frac{q_{2}^{2}}{\mu} [1 - \frac{I_{0}(R_{0})I_{2}(R_{0})}{I_{1}^{2}(R_{0})} - \frac{8}{R_{0}^{2}} \frac{I_{2}^{2}(R_{0})}{I_{1}^{2}(R_{0})} ]. \tag{9.45}
$$

若电学条件要求电位降为零，例如在毛细管两端设置大面积可逆电极并将两端电极短接，则由此产生的流动电流按方程 9.37 和 9.38 可表示为

$$
\frac{-I\mu}{\pi r_{0}^{2}\lambda q_{2}(d p/d z)} = \frac{I r_{0}^{2}}{8\lambda q_{2}Q} = \frac{I_{2}(R_{0})}{I_{1}(R_{0})} with E_{z} = 0. \tag{9.46}
$$

上述推导表明，电渗现象与流动电位现象可以采用统一的处理方式。前者是电学效应引起流体流动，后者是流体流动引起电学效应。实际上，两者由方程 9.37 和 9.38 相互关联，其中有两个驱动力 $E_{z}$ 和 $d p/d z$ ，以及两个流动量 $I$ 和 $Q$ 。不过，这些方程并未把电学效应与流体流动现象分开。

下面以半径为 $r_{0} = 20\,\mu m$ $= 0.002\,\text{cm}$ 的毛细管中的纯水为例。设离子物种为 $H^{+}$ 和 $OH^{-}$ 离子，其浓度 $c_{+}^{0} = c_{-}^{0} = 10^{-7}mol/L$ ，温度为 $25^\circ\text{C}$ 。此时 Debye 长度为 $\lambda = 0.96\,\mu m$ ， $R_{0}$ 约为 20。取 $q_{2} = 0.01 \mu C/cm^{2}$ ，相应于约 -$138\,\text{mV}$ 的 ζ电位。由这些数值可得 $q_{2}F\lambda/\epsilon R T = 5.4$ 、 $\kappa^{0} = 5.5 \times 10^{-8}\,\text{S/cm}$ 、 $q_{2}^{2}/\mu\kappa^{0} = 2.05$ 、 $\Gamma = 1.3 \times 10^{-7}$ 、 $\kappa_{avg}/\kappa^{0} = 1.15$ 、 $\kappa_{eff}/\kappa_{avg} = 1.089$ 、 $\kappa_{eff}'/\kappa_{avg} = 1.059$ 。

在这些条件下，若在毛细管两端施加 $100\,\text{V}$ 电压且无净流体流动，则应产生相当于 $7.3\,\text{cm}$ 高水柱的压差。

通常，分散层比其他几何尺度薄得多，因此需要建立一种能反映这一事实的近似分析方法。当 $R_{0}$ 较大时，分散层局限于紧靠管壁的区域，在该区域内圆柱几何形状无关紧要。在此区域之外，溶液是电中性的。下面先讨论流体流动，再讨论电流流动。

对于较大的 $R_{0}$ 值，方程 9.39 可简化为

$$
v_{z} = v_{0} - \frac{d p}{d z} \frac{r_{0}^{2} - r^{2}}{4\mu} , \tag{9.47}
$$

其中

$$
v_{0} = \frac{\lambda q_{2}E_{z}}{\mu} . \tag{9.48}
$$

方程 9.47 适用于分散层之外，它对应于方程 9.10 在电荷密度为零时的解，其边界条件为在 $r = r_{0}$ 处 $v_{z} = v_{0}$ 。 $v_{0}$ 的这一取值来自按第 9.1 节对薄分散层的处理。

因此，处理流体力学问题时，可把溶液视为电中性来求解动量方程，但在固体壁面处保留一个滑移速度，后者按方程 9.48、9.7 或 9.5 与电场的切向分量相联系。图 9.2 和图 9.3 表明，随着 $R_{0}$ 增大，这一近似越来越接近实际情形。

由方程 9.47 可得流量为

$$
\frac{Q}{\pi r_{0}^{2}} = ⟨ v_{z}⟩ = E_{z} \frac{\lambda q_{2}}{\mu} - \frac{r_{0}^{2}}{8\mu} \frac{d p}{d z} , \tag{9.49}
$$

当 $R_{0}$ 趋于无穷大时，由方程 9.38 也可得到同一结果。

乍看之下，电流关系似乎很简单。当 $R_{0}$ 趋于无穷大时， $\kappa_{avg}$ 、 $\kappa_{eff}$ 和 $\kappa_{eff}'$ 均趋于 $\kappa^{0}$ ，方程 9.37 化为

$$
\frac{I}{\pi r_{0}^{2}} = ⟨ i_{z}⟩ = \kappa^{0}E_{z} - \frac{\lambda q_{2}}{\mu} \frac{d p}{d z} . \tag{9.50}
$$

由方程 9.42、9.44 和 9.46 可知，这样得到的是流动电位和流动电流的正确渐近形式。在分散层之外，溶液按电中性处理，电导率为 $\kappa^{0}$ ，这一区域显然给出方程 9.50 中的 $\kappa^{0}E_{Z}$ 项。因此，最后一项只能来自分散层。

为考察分散层的贡献，现引入归因于分散层的表面电流密度 $j_{s}$ ，使总电流可表示为

$$
I = \pi r_{0}^{2}\kappa^{0}E_{z} + 2\pi r_{0}j_{s}, \tag{9.51}
$$

其中表面电流密度乘以周长，即得到它对总电流的贡献。将方程 9.51 代入方程 9.37，在 $R_{0}$ 很大时可得

$$
j_{s} = \kappa_{s}E_{z} + \beta\lambda q_{2}, \tag{9.52}
$$

其中

$$
\kappa_{s} = \frac{q_{2}\lambda^{2}F^{3}}{\epsilon R T} \sum_{i}z_{i}^{3}u_{i}c_{i}^{0} + \frac{\lambda q_{2}^{2}}{2\mu} \tag{9.53}
$$

是表面电导率， $\beta$ 是分散层外侧紧邻处的速度导数 $\partial v_{z}/\partial y$ （ $y$ 为到表面的距离）。在本例中，

$$
\beta = - \frac{r_{0}}{2\mu} \frac{d p}{d z} \tag{9.54}
$$

（见方程 9.47）。

方程 9.52 和 9.53 中的各项均可作物理解释。方程 9.53 右端第一项可称为表面过剩电导率，因为分散层内的离子浓度与本体的浓度不同。该量可正可负，对于阳离子与阴离子迁移率相等的对称电解质，其值为零。在 Debye-Hückel 近似下（仍针对对称电解质）， $c_{+} + c_{-}$ 在分散层内是均匀的。因此，用迁移率较大的反离子取代迁移率较小的离子，会使局部电导率增大。若放宽这一近似，则可预期分散层中的离子强度增大，从而使表面过剩电导率取更大的正值。

方程 9.53 中的最后一项可称为表面对流电导率，它源于电场诱导下分散层内流体的运动。由于诱导速度与 $q_{2}$ 成正比，电荷密度也与 $q_{2}$ 成正比，故表面对流电导率与 $q_{2}$ 的平方成正比，且始终为正。

表面附近流体中的剪切应力会引起分散层内进一步的流体运动，并对表面电流密度产生附加的对流贡献。这一项用 $\beta$ 表示，是为了引用与界面局部条件有关的物理量。在某些情况下，冲刷腐蚀可能与方程 9.52 中的最后一项有关，因为剪切应力可能沿表面变化。[5,6] 这会使表面电流密度发生变化，而如果该电流因本体溶液电导率低而无法由其提供，就可能导致金属表面发生腐蚀反应。

若固体表面本身在运动，而表面电流密度只计入双电层可动侧的电流，则需在方程 9.52 中再引入一个对流项。就整体而言，界面仍保持电中性。

由方程 9.51 和 9.52 可得

$$
\frac{I}{\pi r_{0}^{2}} = E_{z}(\kappa^{0} + \frac{2\kappa_{s}}{r_{0}} ) - \frac{d p}{d z} \frac{\lambda q_{2}}{\mu} \tag{9.55}
$$

这就是总电流的表达式。与方程 9.50 比较可知，当 $r_{0}/\lambda$ 较大时，表面电导率可以忽略不计。

方程 9.52 以及方程 9.48 或 9.5 是涉及表面电流密度、表面滑移速度、切向电场和剪切应力的矢量方程。它们也可用于分散层相对于其他特征长度可视为很薄的其他几何情形。在这一近似下，分散层实质上是平面的；由于平面分散层可以不用 Debye-Hückel 近似求解，这些方程还可进一步修正以计入这一点。

## 9.3 电泳

电泳是指在电场作用下，介电粒子在电解质溶液中的运动。电场与分散层相互作用，使固体与流体之间产生相对运动（见第 9.1 节），正是这种相对运动推动粒子在流体中前进。如果界面两侧的电位跃变处于表面为理想极化电极的范围内，且分散层中的电荷在粒子表面基本均匀，则上述分析同样适用于金属粒子。

考虑一个半径为 $r_{0}$ 的球形粒子，取球坐标系的原点位于粒子中心。按此约定，流体稳态地流过粒子，在远离粒子处速度的 $z$ 分量为 $v_{\infty}$ 。设远离粒子处电场的 $z$ 分量为 $E_{\infty}$ 。目标是建立 $v_{\infty}$ 与 $E_{\infty}$ 之间的关系。此处不计重力。

在分散层之外，溶液为电中性；流体运动满足 Navier-Stokes 方程 15.10 和连续性方程 15.3，电位满足 Laplace 方程 11.16。设分散层比粒子半径薄得多，则流体力学方程的求解需采用如下边界条件：速度在无穷远处趋于均匀来流速度；流体对粒子（连同分散层）不施加净力；表面滑移速度按方程 9.48 与切向电场相匹配。

$$
v_{\theta} = \frac{\lambda q_{2}E_{\theta}}{\mu} \quad\quad\text{at}\quad r = r_{0}. \tag{9.56}
$$

电位应满足 Laplace 方程，其条件是电场在无穷远处趋于均匀场，且界面处满足电荷平衡

$$
\kappa \frac{\partial\Phi}{\partial r} = \nabla_{s} \cdot \mathbf{j}_{s} \quad\quad\text{at}\quad r = r_{0}, \tag{9.57}
$$

其中 $\nabla_{s} \cdot j_{s}$ 是表面电流密度的表面散度。

满足无穷远处条件以及粒子与分散层所受净力为零这一条件的 Navier-Stokes 方程的精确解为

$$
v_{r} = (1 - \frac{r_{0}^{3}}{r^{3}} )v_{\infty}\cos \theta, \tag{9.58}
$$

$$
v_{\theta} = -(1 + \frac{r_{0}^{3}}{2r^{3}} )v_{\infty}\sin \theta. \tag{9.59}
$$

人们并不总能意识到，这其实是 Navier-Stokes 方程和连续性方程的精确解。

根据这些结果，

$$
\beta = \frac{3}{2} \frac{v_{\infty}}{r_{0}} \sin \theta, \tag{9.60}
$$

由方程 9.52 得到的表面电流密度变为

$$
j_{s} = \frac{3}{2} \frac{v_{\infty}\lambda q_{2}}{r_{0}} (1 - \frac{\kappa_{s}\mu r_{0}}{\lambda^{2}q_{2}^{2}} )\sin \theta. \tag{9.61}
$$

其中已借助方程 9.56 消去 $E_{\theta}$ 。因此，表面电流密度的表面散度为

$$
\nabla_{s} \cdot \mathbf{j}_{s} = \frac{1}{r_{0}\sin \theta} \frac{\partial}{\partial\theta} (j_{s}\sin \theta) = \frac{3v_{\infty}\lambda q_{2}}{r_{0}^{2}} (1 - \frac{\kappa_{s}\mu r_{0}}{\lambda^{2}q_{2}^{2}} )\cos \theta, \tag{9.62}
$$

边界条件 9.57 变成

$$
\frac{\partial\Phi}{\partial r} = \frac{3v_{\infty}\lambda q_{2}}{r_{0}^{2}\kappa} (1 - \frac{\kappa_{s}\mu r_{0}}{\lambda^{2}q_{2}^{2}} )\cos \theta. \tag{9.63}
$$

满足条件 9.63 并在无穷远处给出正确电场的 Laplace 方程的解为

$$
\Phi = -[r + ( \frac{1}{2} + A) \frac{r_{0}^{3}}{r^{2}} ]E_{\infty}\cos \theta, \tag{9.64}
$$

其中

$$
A = \frac{3v_{\infty}\lambda q_{2}}{2r_{0}^{2}\kappa E_{\infty}} (1 - \frac{\kappa_{s}\mu r_{0}}{\lambda^{2}q_{2}^{2}} ). \tag{9.65}
$$

方程 9.64 给出了粒子表面的切向电场：

$$
E_{\theta} = -( \frac{3}{2} + A)E_{\infty}\sin \theta. \tag{9.66}
$$

将这一结果代入方程 9.56，即得到以施加电场表示的电泳速度最终表达式：

$$
v_{\infty} = \frac{\frac{E_{\infty}\lambda q_{2}}{\mu}}{1 - \frac{\lambda^{2}q_{2}^{2}}{r_{0}^{2}\kappa\mu} + \frac{\kappa_{s}}{\kappa r_{0}}} . \tag{9.67}
$$

方程 9.67 分母中的第二项为 $\lambda^{0}/r_{0}^{2}$ 量级，与末项相比较小，后者的量级为 $\lambda/r_{0}$ 。与第一项相比，这两项均可忽略，于是电泳速度可用 ζ电位表示为

$$
v_{\infty} = - \frac{E_{\infty}\epsilon\zeta}{\mu} . \tag{9.68}
$$

注意， $v_{\infty}$ 是流体相对于粒子的速度。因此，ζ电位为正的粒子沿电场方向运动。

## 9.4 沉降电位

在重力场中，小粒子将以基本上是 Stokes 速度分布的形式穿过电解质溶液。这并不是 Navier-Stokes 方程的精确解；它只适用于雷诺数 Re $= 2v_{\infty}r_{0}/v$ 很小的情况。如果粒子具有正的 ζ电位，则分散层中的电荷为负。粒子附近的剪切应力会使表面电流密度由粒子后端流向前端。该电流随后必须经由溶液本体由前端流回后端。这意味着，对于具有正 ζ电位的粒子，其后方溶液的电位相对于前方为负。当许多粒子在溶液中沉降时，便会建立起一个电场，其大小为

$$
E_{z} = \frac{\frac{-6\pi n v_{\infty}r_{0}\lambda q_{2}}{\kappa}}{1 + \frac{\kappa_{s}}{\kappa r_{0}} - 2 \frac{\lambda^{2}q_{2}^{2}}{r_{0}^{2}\kappa\mu}} , \tag{9.69}
$$

其中 $n$ 是系统单位体积内的粒子数。 $E_{z}$ 的方向与粒子的速度 $v_{\infty}$ 相反。对方程 9.67 分母中各项的说明同样适用于本方程的分母。

通过力平衡，下落速度可以表示为

$$
v_{\infty} = \frac{2(\rho' - \rho)g r_{0}^{2}}{9\mu} \frac{1 + \frac{\kappa_{s}}{\kappa r_{0}} - 2 \frac{\lambda^{2}q_{2}^{2}}{r_{0}^{2}\kappa\mu}}{1 + \frac{\kappa_{s}}{\kappa r_{0}} - \frac{\lambda^{2}q_{2}^{2}}{r_{0}^{2}\kappa\mu}} , \tag{9.70}
$$

该速度与不带电粒子的速度相差甚微

$$
v_{\infty} = \frac{2(\rho' - \rho)g r_{0}^{2}}{9\mu} \tag{9.71}
$$

该速度由 Stokes 定律给出，因为 $\lambda^{2}q_{2}^{2}/r_{0}^{2}\kappa\mu$ 为 $\lambda^{2}/r_{0}^{2}$ 量级。在方程 9.70 和 9.71 中， $\rho'$ 是粒子的密度， $\rho$ 是电解质溶液的密度， $g$ 是重力加速度的大小。

沉降电位与第 9.2 节讨论的流动电位类似。在这两种情况下，固体与电解质溶液的相对运动都会产生电学效应。然而，由于实验上难以获得可观的数值，对沉降电位的研究并不多。

若在系统中接入短路的可逆电极，则可维持电场为零。这时应能观察到沉降电流，它与第 9.2 节讨论的流动电流类似。

## 习题

9.1 (a) 对于分散层，电动滑移速度由方程 9.5 给出，

$$
v_{0} = -\epsilon\zeta E_{x}/\mu,
$$

方程 9.7 只有在 Debye–Hückel 近似适用时才成立。第二个基本的动电方程是方程 9.52。证明一般情况下该方程应替换为

$$
j_{s} = \kappa_{s}E_{x} - \epsilon\beta\zeta,
$$

其中表面电导率为

$$
\kappa_{s} = F^{2}\sum_{i}z_{i}^{2}u_{i}\Gamma_{i,d} + \frac{\epsilon^{2}}{\mu}\int_{0}^{\zeta}E_{y}d\Phi.
$$

(b) 对于二元对称电解质溶液， $q_{2}$ 与 $\zeta$ 的关系为

$$
q_{2} = -\frac{2\epsilon R T}{z F\lambda}\sinh\frac{z F\zeta}{2R T}.
$$

证明表面电导率的表达式变为

$$
\kappa_{s} = \frac{\kappa\lambda^{2}zFq_{2}}{\epsilon R T}(t_{+} - t_{-} - \tanh\frac{z F\zeta}{4R T}) + \frac{\lambda q_{2}^{2}/\mu}{1 + \sqrt{1 + (\frac{z F\lambda q_{2}}{2\epsilon R T})^{2}}},
$$

其中 $\kappa$ 是本体溶液的电导率， $t_{+} = 1 - t_{-} = u_{+}/(u_{+} + u_{-})$ 为阳离子迁移数。

(c) 证明当 Debye-Hückel 近似成立时，即在 $z F\zeta/R T \ll$ 1 时，(b) 问的结果可归结为方程 9.6 和 9.53。请注意，(b) 问中的表面过剩电导率高于方程 9.53 中的相应值，而表面对流电导率则较低。

9.2 根据习题 9.1 证明：方程 9.55 应写为

$$
I/(\pi r_{0}^{2}) = E_{z}(\kappa^{0} + 2\kappa_{s}/r_{0}) + (\epsilon\zeta/\mu)(d p/d z),
$$

因此，当 $r_{0}/\lambda$ 较大时，流动电位（方程 9.42 和 9.44）应写为

$$
-\mu E_{z}\kappa^{0}/(\epsilon\zeta\,d p/d z) = \pi r_{0}^{4}E_{z}\kappa^{0}/(8\epsilon\zeta Q) = 1,
$$

此时 $I = 0$；而流动电流（方程 9.46）应写为

$$
I\mu/(\pi r_{0}^{2}\epsilon\zeta\,d p/d z) = -I r_{0}^{2}/(8\epsilon\zeta Q) = 1,
$$

此时 $E_{z} = 0$。对方程 9.49，以及零流量下的压降（方程 9.41）和零压降下的流量（方程 9.40）的表达式作相应的修改。

9.3 根据习题 9.1 证明：电泳速度（方程 9.67）应写为

$$
v_{\infty} = \frac{-E_{\infty}\epsilon\zeta/\mu}{1 + \kappa_{s}/(\kappa r_{0}) - \epsilon^{2}\zeta^{2}/(r_{0}^{2}\kappa\mu)},
$$

或者在实际应用中写为方程 9.68。沉降电位（方程 9.69）应写为

$$
E_{z} = 6\pi n v_{\infty}r_{0}\epsilon\zeta/\kappa.
$$

这些方程之所以按正文中的形式写出，是为了便于与第 10 章中的相应结果进行比较。

9.4 (a) 若电流密度的法向分量须在紧靠界面外侧取值，则该法向分量在界面上是否连续？

(b) 说明方程 9.57 成立的理由，或自行论证其有效性。

(c) 取 $v_{\infty} = 0.3\,\text{cm/s}$、$\lambda = 1\,\text{nm}$、$r_{0} = 20\,\mu\text{m}$、$\mu = 0.89$ mPa·s、$\kappa_{s}/\lambda = 0.01\,\text{S/cm}$ 和 $q_{2} = 7\,\mu\text{C/cm}^{2}$，由方程 9.62 估算 $\nabla_{s} \cdot j_{s}$ 的量级。

9.5 论证界面处某一物种的物质平衡关系：

$$
\frac{\partial\Gamma_{i}}{\partial t} + \nabla_{s}\cdot\mathbf{J}_{is} = N_{iy}^{0} - N_{iy}^{\infty},
$$

其中 $J_{is}$ 是物种 $i$ 的表面通量，$N_{iy}^{0}$ 是表面处通量的法向分量，该通量参与法拉第电极反应，而 $N_{iy}^{\infty}$ 是紧靠分散层外侧处通量的法向分量。试用此方程导出方程 9.57。

## 符号说明

- $c_{i}$ 物种 $i$ 的浓度， $mol/cm^{3}$

- $E$ 电场， $\text{V/cm}$

- $E_{\infty}$ 远离粒子的电场， $\text{V/cm}$

- $F$ 法拉第常数， $96,487\,\text{C/mol}$

- $g$ 重力加速度的大小， $cm/s^{2}$

- $i$ 电流密度， $A/cm^{2}$

- $I$ 总电流， $\text{A}$

- $j_{s}$ 表面电流密度， $\text{A/cm}$

- $n$ 系统单位体积内的粒子数， $cm^{-3}$

- $N_{i}$ 物种 $i$ 的通量， $mol/cm^{2}\cdot s$

- $p$ 压力， $N/cm^{2}$

- $q_{2}$ 分散层中的表面电荷密度， $C/cm^{2}$

- $Q$ 体积流率， $cm^{3}/s$

- $r$ 球面或圆柱坐标系中的径向距离， $\text{cm}$

- $r_{0}$ 粒子或毛细管的半径， $\text{cm}$

- $R$ 通用气体常数， $8.3143\,\text{J/mol}\cdot\text{K}$

- $R_{0} = r_{0}/\lambda$

- Re $2v_{\infty}r/v$，雷诺数

- $T$ 绝对温度， $K$

- $u_{i}$ 物种 $i$ 的淌度， $cm^{2}\cdot mol/J\cdot s$

- $v$ 流体速度， $\text{cm/s}$

- $v_{0}$ 电动速度跃变， $\text{cm/s}$

- $v_{\infty}$ 远离粒子的速度， $\text{cm/s}$

- $x$ 沿表面的距离， $\text{cm}$

- $x = r/\lambda$

- $y$ 与表面的距离， $\text{cm}$

- $z$ 沿毛细管或粒子运动方向的距离， $\text{cm}$

- $z_{i}$ 物种 $i$ 的电荷数

- $\beta$ 分散层外的速度导数， $s^{-1}$

- $\Gamma$ 毛细管轴上的无量纲电荷密度

- $\epsilon$ 介电常数， $\text{F/cm}$

$\epsilon_{0}$ 真空介电常数， $8.8542 \times 10^{-14}$ F/cm

- $\zeta$ zeta 电位， $V$

- $\theta$ 与粒子运动轴线的夹角

- $\kappa$ 溶液电导率， $\text{S/cm}$

- $\kappa_{s}$ 表面电导率， $S$

- $\lambda$ Debye 长度， $\text{cm}$

- $\mu$ 黏度， $mPa\cdot s$

- $v$ 运动黏度， $cm^{2}/s$

- $\rho$ 密度， $g/cm^{3}$

- $\rho_{e}$ 电荷密度， $C/cm^{3}$

- $\phi = \Phi - \Phi_{r=0}$

- $\Phi$ 电位， $V$

- $\psi = F\phi/R T$，无量纲电位

## 参考文献

1. J. Th. $G$. Overbeek, “Electrokinetic Phenomena,” in $H. R$. Kruyt, ed., Colloid Science, Vol. $I$ (Amsterdam: Elsevier, 1952), pp. 194-244.

2. A. J. Rutgers and $M$. De Smet, “Electrokinetic Researches in Capillary Systems and in Colloidal Solutions,” in Electrochemical Constants, National Bureau of Standards (U.S.) Circular 524 (1953), pp. 263-279.

3. A. Klinkenberg and J. $L$. van der Minne, eds., Electrostatics in the Petroleum Industry (Amsterdam: Elsevier, 1958).

4. Veniamin $G$. Levich, Physicochemical Hydrodynamics, section 94 (Englewood Cliffs, NJ: Prentice-Hall, 1962).

5. $T. R$. Beck, $D$. W. Mahaffey, and J. $H$. Olsen, “Wear of Small Orifices by Streaming Surrent Driven Corrosion,” Journal of Basic Engineering, 92 (1970), 782-788.

6. $T. R$. Beck, $D$. W. Mahaffey, and J. $H$. Olsen. “Pitting and Deposits with an Organic Fluid by Electrolysis and by Fluid Flow,” Journal of the Electrochemical Society, 119 (1972), 155-160.
