# ch9: EN/ZH aligned prose blocks. Key = ZH block index. "EN: (unaligned)" means no reliable EN match; review against the English chapter file.

## [0]
EN: # Chapter 9: Electrokinetic Phenomena
ZH: # 第 9 章：电动现象

## [1]
EN: ELECTROKINETIC PHENOMENA This chapter deals with the effects observed when the diffuse double layer and an external electric field interact in relation to a hydrodynamic flow. A tangential electric field can produce a small change in velocity over the very small thickness of the double layer, and a shear stress or velocity gradient at the surface can produce electrical effects.
ZH: 本章讨论分散双电层与外部电场相互作用并伴随流体流动时所观察到的各种效应。切向电场可使双电层极薄厚度内的速度发生微小变化，而表面的剪切应力或速度梯度则能产生电效应。

## [2]
EN: This subject is important in the study of colloids. It also yields some information on the structure of the electrical double layer at a solid-solution interface, which cannot be studied with the aid of the interfacial tension. The treatment here is incomplete, particularly with regard to experimental results for specific interfaces, and the reader is referred to the literature.[1-3]
ZH: 这一课题对胶体研究很重要。它还能提供一些关于固-溶液界面处双电层结构的信息，而这些信息无法借助界面张力来获得。这里的讨论并不完整，尤其是关于特定界面的实验结果，读者可参阅文献 [1-3]。

## [3]
EN: ## 9.1 DISCONTINUOUS VELOCITY AT AN INTERFACE
ZH: ## 9.1 界面处的不连续速度

## [4]
EN: Suppose that we have a planar, solid dielectric in contact with an electrolytic solution and that there is a tangential electric field (see Figure 9.1). A double layer can exist at the surface due to the specific adsorption of ions, and this means that there will be a counterbalancing charge in a diffuse layer. The structure of this diffuse layer is discussed in Section 7.4. The tangential electric field exerts a force on the charge in the diffuse layer. This layer, being part of the solution, is mobile and can be expected to move relative to the solid as a result of the electric field.
ZH: 设有一块平面固体电介质与电解质溶液接触，并存在切向电场（见图 9.1）。由于离子的特性吸附，表面可能存在双电层，这意味着分散层中必然存在与之相抵的电荷。该分散层的结构已在第 7.4 节中讨论。切向电场对分散层中的电荷施加作用力。该层是溶液的一部分，可以移动，因而可以预期它会因电场作用而相对固体运动。

## [5]
EN: The tangential electric field is taken to be uniform throughout the dielectric and the solution. The structure of the double layer will then not be disturbed from that treated in Section 7.4. The resulting motion of the solution will be described by the Navier-Stokes equation 15.10 with the electrical force included (see equation 15.5). This equation is simplified by the fact that the velocity is only in the $x$ direction and depends only on the distance $y$ from the dielectric. In the steady state and with no significant gradient of the dynamic pressure, we have (see equation B.9 in Appendix $B$)
ZH: 切向电场取为在整个电介质和溶液中均匀。于是，双电层的结构不会偏离第 7.4 节所讨论的结构。溶液由此产生的运动由计入电场力的 Navier-Stokes 方程 15.10 描述（见方程 15.5）。由于速度只沿 $x$ 方向，且只取决于离电介质的距离 $y$，该方程可以简化。在稳态且动压梯度不显著时，有（见附录 $B$ 中的方程 B.9）

## [8]
EN: Substitution of Poisson’s equation 3.8 gives
ZH: 代入泊松方程 3.8，可得

## [10]
EN: and integration gives
ZH: 积分得

## [12]
EN: the integration constant being evaluated from the fact that both $\partial v_{x}/\partial y$ and $\partial\Phi/\partial y$ are zero outside the diffuse layer. A second integration gives
ZH: 积分常数由 $\partial v_{x}/\partial y$ 和 $\partial\Phi/\partial y$ 在分散层外均为零这一事实确定。再积分一次得

## [14]
EN: where $v_{0}$ is the value of the velocity outside the diffuse layer.
ZH: 其中 $v_{0}$ 是分散层外的速度值。

## [15]
EN: If we take $\zeta$ to be the value of $\Phi - \Phi_{\infty}$ at the plane where $v_{x} = 0$, equation 9.4 yields
ZH: 若取 $\zeta$ 为 $v_{x} = 0$ 所在平面处 $\Phi - \Phi_{\infty}$ 的值，则由方程 9.4 得

## [17]
EN: The zeta potential $\zeta$ can be roughly associated with the potential $\Phi_{2}$ at the inner limit of the diffuse layer, since this is the plane where we should expect the velocity $v_{x}$ to become zero. However, we are unlikely to have an independent determination of $\Phi_{2}$ at a solid-solution interface.
ZH: zeta 电位 $\zeta$ 可以粗略地与分散层内边界处的电位 $\Phi_{2}$ 相联系，因为该平面正是我们预期速度 $v_{x}$ 变为零之处。然而，对于固-溶液界面，我们很难独立测定 $\Phi_{2}$。

## [18]
EN: The zeta potential is a property of the dielectric-solution interface and is due to the amount of specific adsorption at that interface. Because $\mu$ and $\epsilon$ are unlikely to be constant through the diffuse layer, $\zeta$ should more be regarded as a macroscopic variable relating the velocity $v_{0}$ to the tangential electric field $E_{x}$, and its relationship to the potential $\Phi_{2}$ thereby becomes more remote.
ZH: zeta 电位是电介质-溶液界面的一种性质，取决于该界面上的特性吸附量。由于 $\mu$ 和 $\epsilon$ 在分散层内未必恒定，$\zeta$ 更应视为把速度 $v_{0}$ 与切向电场 $E_{x}$ 联系起来的宏观变量，它同电位 $\Phi_{2}$ 的关系也就变得更为间接。

## [19]
EN: Because of the thinness of the diffuse layer compared to macroscopic dimensions, equation 9.5 can be regarded as a relation between the local slip velocity $v_{0}$ and the local tangential field $E_{t}$, even though the dielectric-solution interface is not planar, the tangential electric field is not uniform, and the gradient of the dynamic pressure is not zero. We shall attempt to clarify the meaning of this approximation in the context of a straight capillary through a dielectric; and this approximation will be applied to spherical, colloidal particles in the treatment of electrophoretic velocities and sedimentation potentials.
ZH: 由于分散层相对于宏观尺度很薄，即使电介质-溶液界面并非平面、切向电场不均匀、动压梯度也不为零，方程 9.5 仍可视为局部滑移速度 $v_{0}$ 与局部切向场 $E_{t}$ 之间的关系。我们将结合电介质中的直毛细管来阐明这一近似的含义；并将把该近似用于处理球形胶体颗粒的电泳速度和沉降电位。

## [20]
EN: Small metal particles behave much like small dielectric particles if the metal behaves like an ideally polarizable electrode (see Section 7.1). Then, the electric field is essentially zero within the metal, and the local polarization varies because of the tangential electric field. As long as the polarization does not become so great as to violate the condition of ideal polarizability, equation 9.5 can be applied to relate the local slip velocity $v_{0}$ to the local tangential electric field $E_{t}$. With metal particles, one has the possibility to vary the charge density on the metal side of the interface.
ZH: 如果金属表现得像理想极化电极 (见第 7.1 节)，那么小金属粒子的行为就很像小介电粒子。这样，金属内部的电场基本为零，局部极化因切向电场而变化。只要极化不变得太大以至于违反理想极化条件，就可以应用方程 9.5 将局部滑移速度 $v_{0}$ 与局部切向电场 $E_{t}$ 联系起来。对于金属粒子，人们可以改变界面金属侧的电荷密度。

## [21]
EN: Levich[4] preferred to replace the zeta potential by the charge density $q_{2}$ in the diffuse layer. With the Debye-Hückel approximation we can relate $\zeta$ and $q_{2}$ by
ZH: Levich[4] 则倾向于用分散层中的电荷密度 $q_{2}$ 代替 zeta 电位。借助 Debye-Hückel 近似，可将 $\zeta$ 与 $q_{2}$ 联系起来：

## [23]
EN: (see Problem 7.6) so that equation 9.5 becomes
ZH: （见习题 7.6），于是方程 9.5 变为

## [25]
EN: A zeta potential can be on the order of $0.1\,\text{V}$. For a relative dielectric constant $\epsilon/\epsilon_{0}$ of 78.3, a viscosity $\mu$ of 0.89 mPa $s$, and an electric field of $10\,\text{V/cm}$, equation 9.5 yields
ZH: zeta 电位可达 $0.1\,\text{V}$ 量级。取相对介电常数 $\epsilon/\epsilon_{0}$ 为 78.3、黏度 $\mu$ 为 0.89 mPa $s$、电场为 $10\,\text{V/cm}$，由方程 9.5 得

## [27]
EN: This is a relatively small value and can be neglected in many applications.
ZH: 这是一个相对较小的值，在许多应用中可以被忽略。

## [28]
EN: ## 9.2 ELECTRO-OSMOSIS AND THE STREAMING POTENTIAL
ZH: ## 9.2 电渗与流动电位

## [29]
EN: Let us consider a capillary of radius $r_{0}$ in a dielectric material. The capillary is filled with an electrolytic solution, and there is a uniform electric field in the direction $z$ along the axis of the capillary. However, the electric field is not zero in the radial direction. Instead, Poisson’s equation is obeyed in the form
ZH: 考虑电介质材料中半径为 $r_{0}$ 的毛细管。管内充满电解质溶液，沿毛细管轴线 $z$ 方向存在均匀电场。但电场在径向并不为零，而是满足如下形式的泊松方程：

## [31]
EN: The term $\partial^{2}\Phi/\partial z^{2}$ is zero since the axial electric field $E_{z}$ is constant. The momentum equation (see Chapter 15) can be written
ZH: 由于轴向电场 $E_{z}$ 恒定，项 $\partial^{2}\Phi/\partial z^{2}$ 为零。动量方程（见第 15 章）可写为

## [33]
EN: the electric force $E_{z}\rho_{e}$ appearing in the force balance.
ZH: 式中电场力 $E_{z}\rho_{e}$ 出现在力平衡中。

## [34]
EN: Substitution of equation 9.10 into equation 9.9 and integration twice with respect to $r$, subject to the conditions that $v_{z} = 0$ at $r = r_{0}$ and $v_{z}$ and $\Phi$ are finite at $r = 0$, give
ZH: 将方程 9.10 代入方程 9.9，并对 $r$ 积分两次，边界条件为 $r = r_{0}$ 处 $v_{z} = 0$、$r = 0$ 处 $v_{z}$ 与 $\Phi$ 均为有限值，可得

## [36]
EN: Hence, the volumetric flow rate $Q$ can be expressed as
ZH: 因此，体积流量 $Q$ 可以表示为

## [38]
EN: Now, let us turn our attention to the electric current. We express the flux density of a species as (see equation 11.1)
ZH: 下面转向电流。将某物种的通量密度表示为（见方程 11.1）

## [40]
EN: The concentrations do not vary in the $z$ direction for a given value of $r$; hence, there is no diffusion term in equation 9.13. The current density in the solution becomes
ZH: 对给定的 $r$，浓度沿 $z$ 方向不变；因此方程 9.13 中没有扩散项。溶液中的电流密度变为

## [42]
EN: where
ZH: 其中

## [44]
EN: is the conductivity (see equation 11.7) and
ZH: 是电导率（见方程 11.7），而

## [46]
EN: is the charge density. The total current $I$ can be expressed as
ZH: 是电荷密度。总电流 $I$ 可表示为

## [48]
EN: Now substitute equation 9.11 for $v_{z}$ and equation 9.9 for $\rho_{e}$.
ZH: 现在用方程 9.11 代替 $v_{z}$ ，用方程 9.9 代替 $\rho_{e}$ 。

## [50]
EN: Notice that the coefficient of $E_{z}$ in equation 9.12 is identical to the coefficient of -dp/dz in equation 9.18. This is an example of the Onsager reciprocal relation.
ZH: 注意，方程 9.12 中 $E_{z}$ 的系数与方程 9.18 中 -dp/dz 的系数相同。这是 Onsager 倒易关系的一例。

## [51]
EN: To obtain explicit expressions for the potential distribution within the capillary, let us use the Debye-Hückel approximation 4.7:
ZH: 为得到毛细管内电位分布的显式表达式，采用 Debye-Hückel 近似 4.7：

## [53]
EN: where $\phi = \Phi - \Phi_{r=0}$ and $c_{i}^{0}$ is the concentration of species $i$ on the center line of the capillary.
ZH: 其中 $\phi = \Phi - \Phi_{r=0}$，$c_{i}^{0}$ 是毛细管中心线上物种 $i$ 的浓度。

## [54]
EN: Now equation 9.9 becomes
ZH: 此时方程 9.9 变为

## [56]
EN: or
ZH: 或者

## [58]
EN: where
ZH: 其中

## [60]
EN: and
ZH: 和

## [62]
EN: is the Debye length.
ZH: 是 Debye 长度。

## [63]
EN: The solution to equation 9.21 is
ZH: 方程 9.21 的解为

## [65]
EN: where $I_{0}$ is the modified Bessel function of the first kind, of order zero. The coefficient of $I_{0}$ is evaluated from the condition that $\psi = 0$ at $x = 0$. The other solution, $K_{0}(x)$, of the homogeneous form of equation 9.21 is unbounded at $x = 0$ and must be discarded.
ZH: 其中 $I_{0}$ 为零阶第一类修正贝塞尔函数。$I_{0}$ 的系数由 $x = 0$ 处 $\psi = 0$ 的条件确定。方程 9.21 的齐次形式的另一解 $K_{0}(x)$ 在 $x = 0$ 处无界，应舍去。

## [66]
EN: The approximate expression for the charge density now is
ZH: 现在电荷密度的近似表达式为

## [68]
EN: Note that the charge density on the center line of the capillary is not exactly zero. We should now like to relate the constant $\Gamma$ to the surface charge density $q_{2}$ per unit of circumferential area of the capillary:
ZH: 注意，毛细管中心线上的电荷密度并不严格为零。下面希望把常数 $\Gamma$ 与单位周长面积上的表面电荷密度 $q_{2}$ 联系起来：

## [70]
EN: or
ZH: 或者

## [72]
EN: or
ZH: 或者

## [74]
EN: where $R_{0} = r_{0}/\lambda$ and $I_{1}$ is the modified Bessel function of the first kind, of order one. Also,
ZH: 其中 $R_{0} = r_{0}/\lambda$，$I_{1}$ 为一阶第一类修正贝塞尔函数。此外，

## [76]
EN: and
ZH: 和

## [78]
EN: We are now in a position to evaluate the integrals in equations 9.12 and 9.18:
ZH: 现在可以计算方程 9.12 和 9.18 中的积分：

## [80]
EN: $^{r_{0}} \partial\Phi^{2} \lambda^{2}q_{2}^{2}^{R_{0}}$ $\int$ ( ) rdr $= \int I^{2}(x)x dx$ $_{0} \partial r \epsilon^{2}I_{1}^{2}(R_{0})_{0}^{1}$
ZH: $^{r_{0}} \partial\Phi^{2} \lambda^{2}q_{2}^{2}^{R_{0}}$ $\int$ ( ) rdr $= \int I^{2}(x)x dx$ $_{0} \partial r \epsilon^{2}I_{1}^{2}(R_{0})_{0}^{1}$

## [83]
EN: and
ZH: 和

## [85]
EN: where
ZH: 其中

## [87]
EN: and
ZH: 和

## [89]
EN: is the conductivity on the centerline of the capillary.
ZH: 是毛细管中心线上的电导率。

## [90]
EN: Equation 9.18 now becomes
ZH: 方程 9.18 变为

## [92]
EN: and equation 9.12 becomes
ZH: 而方程 9.12 变为

## [94]
EN: Figure 9.2 shows the velocity profile in the capillary when there is no pressure drop, $dp/dz = 0$. This can be obtained from equation 9.11, which now becomes
ZH: 图 9.2 示出无压降（$dp/dz = 0$）时毛细管中的速度分布。这可由方程 9.11 得到，该式此时变为

## [96]
EN: In the absence of a pressure drop, an axial electric field can induce a flow in the capillary, and this is known as electro-osmosis. The average velocity or flow rate is then given by equation 9.38 as
ZH: 无压降时，轴向电场可在毛细管中引起流动，这称为电渗。平均速度（即流速）则由方程 9.38 给出

## [98]
EN: and is tabulated in Table 9.1 as a function of $R_{0}$, the ratio of the radius of the capillary to the Debye length. For large values of $R_{0}$, the diffuse layer is relatively thin, and the velocity variation occurs near the wall. This velocity change is given approximately as $\lambda q_{2}E_{z}/\mu$ and is essentially the same as that given by equation 9.7.
ZH: 表 9.1 中将其列为 $R_{0}$（即毛细管半径与 Debye 长度之比）的函数。当 $R_{0}$ 较大时，分散层相对较薄，速度变化发生在壁面附近。这种速度变化近似为 $\lambda q_{2}E_{z}/\mu$，与方程 9.7 给出的结果基本相同。

## [102]
EN: The second term on the right in equation 9.39 corresponds to the usual velocity profile induced by a pressure gradient $dp/dz$. The experiment might be constrained by a condition of no net flow, $Q = 0$, rather than no pressure drop. In this case, the axial electric field induces a pressure drop rather than a flow, and this pressure drop is given according to equation 9.38 as
ZH: 方程 9.39 右端的第二项对应于由压力梯度 $dp/dz$ 引起的常见速度分布。实验也可能受无净流量（$Q = 0$）而非无压降的条件约束。此时，轴向电场引起的是压降而不是流动，该压降按方程 9.38 为

## [104]
EN: also tabulated in Table 9.1. The velocity is not zero throughout the capillary; the second term in equation 9.39 now assumes a magnitude such that the average velocity is zero. The local velocity profile is shown in Figure 9.3. For large values of $R_{0}$, there appears to be a velocity discontinuity at the wall of magnitude $v_{0} = \lambda q_{2}E_{z}/\mu$, in agreement with equation 9.7. This velocity change actually occurs over the thickness of the diffuse layer, which is now very small compared to the radius of the capillary. Superimposed on this is a parabolic Poiseuille velocity profile given by the last term in equation 9.39.
ZH: 也在表 9.1 中列出。毛细管内各处的速度并不为零；方程 9.39 中的第二项此时取这样的量值，使平均速度为零。局部速度分布如图 9.3 所示。当 $R_{0}$ 较大时，壁面处似乎存在量值为 $v_{0} = \lambda q_{2}E_{z}/\mu$ 的速度跃变，这与方程 9.7 一致。这种速度变化实际发生在分散层厚度范围内，而该厚度相对毛细管半径已非常小。在此基础上还叠加了由方程 9.39 末项给出的抛物线形 Poiseuille 速度分布。

## [106]
EN: Equation 9.12 or 9.38 shows how an axial electric field can give rise to fluid flow or a pressure drop, that is, how electrical phenomena can produce fluid mechanical phenomena. On the other hand, equation 9.18 or 9.37 shows how a pressure drop can produce an electric current or a potential drop. Suppose that the electrolytic solution is forced by a pressure drop to flow through the capillary and that the electrical conditions impose a zero net current. Then, the fluid flow generates the so-called streaming potential, given by equation 9.37 as
ZH: 方程 9.12 或 9.38 表明，轴向电场如何引起流体流动或压降，即电学现象如何产生流体力学现象。另一方面，方程 9.18 或 9.37 表明，压降如何产生电流或电位降。设压降迫使电解液流过毛细管，且电学条件要求净电流为零，则流体流动产生所谓的流动电位，由方程 9.37 给出为

## [108]
EN: where
ZH: 其中

## [110]
EN: One may prefer to relate the streaming potential to the flow rate rather than the pressure drop. Elimination of $dp/dz$ between equations 9.37 and 9.38 then gives
ZH: 人们或许更希望把流动电位与流量而不是压降联系起来。于是由方程 9.37 和 9.38 消去 $dp/dz$ ，可得

## [112]
EN: where
ZH: 其中

## [114]
EN: If the electrical conditions impose a zero potential drop, for example, by having large reversible electrodes at the ends of the capillary and shorting these electrodes together, then the resulting streaming current can be expressed according to equations 9.37 and 9.38 as
ZH: 若电学条件要求电位降为零，例如在毛细管两端设置大面积可逆电极并将两端电极短接，则由此产生的流动电流按方程 9.37 和 9.38 可表示为

## [116]
EN: The above development shows how a unified treatment can be given to the phenomena of electro-osmosis and the streaming potential. In the former, electrical effects can give rise to fluid flow, and in the latter fluid flow gives rise to electrical effects. In reality, the two are interrelated by equations 9.37 and 9.38, in which there are two driving forces, $E_{z}$ and $dp/dz$, and two flow quantities, $I$ and $Q$. However, the electrical effects and the fluid flow phenomena are not separated in these equations.
ZH: 上述推导表明，电渗现象与流动电位现象可以采用统一的处理方式。前者是电学效应引起流体流动，后者是流体流动引起电学效应。实际上，两者由方程 9.37 和 9.38 相互关联，其中有两个驱动力 $E_{z}$ 和 $dp/dz$ ，以及两个流动量 $I$ 和 $Q$ 。不过，这些方程并未把电学效应与流体流动现象分开。

## [117]
EN: Let us take an example of pure water in a capillary of radius $r_{0} = 20\,\text{\mum}$ $= 0.002\,\text{cm}$. We assume the ionic species to be $H^{+}$ and $OH^{-}$ ions with concentrations $c_{+}^{0} = c_{-}^{0} = 10^{-7}mol/liter$ at $25^\circ\text{C}$. Then the Debye length is $\lambda = 0.96\,\text{\mum}$, and $R_{0}$ is about 20. We take $q_{2} = 0.01 \mu C/cm^{2}$, corresponding to a zeta potential of about -$138\,\text{mV}$. From these values, we find $q F\lambda_{-8} q^{2}$ $^{2} = 5.4, \kappa^{0} = 5.5 \times 10\,\text{S/cm}$,^{2} $= 2.05$, $\epsilon RT \mu\kappa^{0}$ $\kappa_{avg} \kappa \kappa'$ $\Gamma = 1.3 \times 10^{-7}, = 1.15,^{eff} = 1.089,^{eff} = 1.059$.
ZH: 下面以半径为 $r_{0} = 20\,\text{\mum}$ $= 0.002\,\text{cm}$ 的毛细管中的纯水为例。设离子物种为 $H^{+}$ 和 $OH^{-}$ 离子，其浓度 $c_{+}^{0} = c_{-}^{0} = 10^{-7}mol/liter$ ，温度为 $25^\circ\text{C}$ 。此时Debye 长度为 $\lambda = 0.96\,\text{\mum}$ ， $R_{0}$ 约为 20。取 $q_{2} = 0.01 \mu C/cm^{2}$ ，相应于约 -$138\,\text{mV}$ 的 ζ电位。由这些数值可得 $q_{2}F\lambda/\epsilon RT = 5.4$ 、 $\kappa^{0} = 5.5 \times 10^{-8}\,\text{S/cm}$ 、 $q_{2}^{2}/\mu\kappa^{0} = 2.05$ 、 $\Gamma = 1.3 \times 10^{-7}$ 、 $\kappa_{avg}/\kappa^{0} = 1.15$ 、 $\kappa_{eff}/\kappa_{avg} = 1.089$ 、 $\kappa_{eff}'/\kappa_{avg} = 1.059$ 。

## [118]
EN: $\kappa^{0} \kappa_{avg} \kappa_{avg}$ Under these conditions, the application of $100\,\text{V}$ across the capillary, with no net fluid flow, should generate a pressure difference equivalent to a column of water $7.3\,\text{cm}$ high.
ZH: 在这些条件下，若在毛细管两端施加 $100\,\text{V}$ 电压且无净流体流动，则应产生相当于 $7.3\,\text{cm}$ 高水柱的压差。

## [119]
EN: Frequently, the diffuse layer is very thin compared to other geometric lengths, and we want to develop an approximate method of analysis that recognizes this fact. For large values of $R_{0}$, the diffuse layer is confined to a region close to the wall where the cylindrical geometry is not important. Outside this region, the solution is electrically neutral. We consider first the fluid flow and then the current flow.
ZH: 通常，分散层比其他几何尺度薄得多，因此需要建立一种能反映这一事实的近似分析方法。当 $R_{0}$ 较大时，分散层局限于紧靠管壁的区域，在该区域内圆柱几何形状无关紧要。在此区域之外，溶液是电中性的。下面先讨论流体流动，再讨论电流流动。

## [120]
EN: For large values of $R_{0}$, equation 9.39 reduces to
ZH: 对于较大的 $R_{0}$ 值，方程 9.39 可简化为

## [122]
EN: where
ZH: 其中

## [124]
EN: Equation 9.47 applies outside the diffuse layer and corresponds to the solution of equation 9.10 with zero charge density and with the boundary condition that $v_{z} = v_{0}$ at $r = r_{0}$. This value of $v_{0}$ comes from the treatment of the thin diffuse layer according to Section 9.1.
ZH: 方程 9.47 适用于分散层之外，它对应于方程 9.10 在电荷密度为零时的解，其边界条件为在 $r = r_{0}$ 处 $v_{z} = v_{0}$ 。 $v_{0}$ 的这一取值来自按第 9.1 节对薄分散层的处理。

## [125]
EN: Thus, one treats the fluid mechanical problem by solving the momentum equation as though the solution were electrically neutral, but with a slip velocity at a solid wall which is related to the tangential component of the electric field by equations 9.48, 9.7, or 9.5. Figures 9.2 and 9.3 show how this situation is approximated more closely as $R_{0}$ increases.
ZH: 因此，处理流体力学问题时，可把溶液视为电中性来求解动量方程，但在固体壁面处保留一个滑移速度，后者按方程 9.48、9.7 或 9.5 与电场的切向分量相联系。图 9.2 和图 9.3 表明，随着 $R_{0}$ 增大，这一近似越来越接近实际情形。

## [126]
EN: Equation 9.47 yields the flow rate as
ZH: 由方程 9.47 可得流量为

## [128]
EN: which is also obtained from equation 9.38 as $R_{0}$ becomes infinite.
ZH: 当 $R_{0}$ 趋于无穷大时，由方程 9.38 也可得到同一结果。

## [129]
EN: The situation for the current relationships is simple at first sight. As $R_{0}$ approaches infinity, $\kappa_{avg}$, $\kappa_{eff}$, and $\kappa_{eff}'$ all approach $\kappa^{0}$, and equation 9.37 becomes
ZH: 乍看之下，电流关系似乎很简单。当 $R_{0}$ 趋于无穷大时， $\kappa_{avg}$ 、 $\kappa_{eff}$ 和 $\kappa_{eff}'$ 均趋于 $\kappa^{0}$ ，方程 9.37 化为

## [131]
EN: This yields the correct asymptotic forms for the streaming potential and the streaming current according to equations 9.42, 9.44, and 9.46. Outside the diffuse layer, the solution is taken to be electrically neutral with the conductivity $\kappa^{0}$, and this region obviously contributes the term $\kappa^{0}E_{Z}$ to equation 9.50. The last term must come then from the diffuse layer.
ZH: 由方程 9.42、9.44 和 9.46 可知，这样得到的是流动电位和流动电流的正确渐近形式。在分散层之外，溶液按电中性处理，电导率为 $\kappa^{0}$ ，这一区域显然给出方程 9.50 中的 $\kappa^{0}E_{Z}$ 项。因此，最后一项只能来自分散层。

## [132]
EN: For the purpose of examining the contribution of the diffuse layer, we want to define a surface current density $j_{s}$, attributed to the diffuse layer, so that the total current is expressed as
ZH: 为考察分散层的贡献，现引入归因于分散层的表面电流密度 $j_{s}$ ，使总电流可表示为

## [134]
EN: the surface current density being multiplied by the circumference in order to obtain the contribution to the total current. Substitution of equation 9.51 into equation 9.37 yields, in the limit of large $R_{0}$,
ZH: 其中表面电流密度乘以周长，即得到它对总电流的贡献。将方程 9.51 代入方程 9.37，在 $R_{0}$ 很大时可得

## [136]
EN: where
ZH: 其中

## [138]
EN: is the surface conductivity and $\beta$ is the velocity derivative $\partial v_{z}/\partial y$ just outside the diffuse layer ($y$ being the distance from the surface). In the present case,
ZH: 是表面电导率， $\beta$ 是分散层外侧紧邻处的速度导数 $\partial v_{z}/\partial y$ （ $y$ 为到表面的距离）。在本例中，

## [140]
EN: (see equation 9.47).
ZH: （见方程 9.47）。

## [141]
EN: The terms in equations 9.52 and 9.53 are subject to physical interpretation. The first term on the right in equation 9.53 might be termed the surface excess conductivity, due to the fact that the ionic concentrations within the diffuse layer differ from their bulk values. This quantity can be positive or negative and is zero for a symmetric electrolyte with equal cation and anion mobilities. In the Debye-Hückel approximation (again for a symmetric electrolyte), $c_{+} + c_{-}$ is uniform within the diffuse layer. Therefore, replacing less mobile ions by more mobile counterions would increase the local conductivity. If this approximation were relaxed, one should expect the ionic strength to increase in the diffuse layer, and this would lead to more positive values of the surface excess conductivity.
ZH: 方程 9.52 和 9.53 中的各项均可作物理解释。方程 9.53 右端第一项可称为表面过剩电导率，因为分散层内的离子浓度与本体的浓度不同。该量可正可负，对于阳离子与阴离子迁移率相等的对称电解质，其值为零。在 Debye-Hückel 近似下（仍针对对称电解质）， $c_{+} + c_{-}$ 在分散层内是均匀的。因此，用迁移率较大的反离子取代迁移率较小的离子，会使局部电导率增大。若放宽这一近似，则可预期分散层中的离子强度增大，从而使表面过剩电导率取更大的正值。

## [142]
EN: The last term in equation 9.53 might be called the surface convective conductivity and is due to the motion of the fluid in the diffuse layer as it is induced by the electric field. Since the induced velocity is proportional to $q_{2}$ and the charge density is proportional to $q_{2}$, the surface convective conductivity is proportional to the square of $q_{2}$ and is always positive.
ZH: 方程 9.53 中的最后一项可称为表面对流电导率，它源于电场诱导下分散层内流体的运动。由于诱导速度与 $q_{2}$ 成正比，电荷密度也与 $q_{2}$ 成正比，故表面对流电导率与 $q_{2}$ 的平方成正比，且始终为正。

## [143]
EN: A shear stress in the fluid near the surface induces further fluid motion in the diffuse layer and leads to an additional convective contribution to the surface current density. This term is written in terms of $\beta$ in order to refer to a quantity relevant to the local conditions at the interface. In some cases, erosion corrosion may be related to this last term in equation 9.52 because the shear stress may vary over the surface.[5,6] This causes the surface current density to vary, and if this current cannot be supplied by the bulk solution because of its low conductivity, it can lead to a corrosion reaction at a metal surface.
ZH: 表面附近流体中的剪切应力会引起分散层内进一步的流体运动，并对表面电流密度产生附加的对流贡献。这一项用 $\beta$ 表示，是为了引用与界面局部条件有关的物理量。在某些情况下，冲刷腐蚀可能与方程 9.52 中的最后一项有关，因为剪切应力可能沿表面变化。[5,6] 这会使表面电流密度发生变化，而如果该电流因本体溶液电导率低而无法由其提供，就可能导致金属表面发生腐蚀反应。

## [144]
EN: If the solid surface itself were moving, it would be necessary to include an additional convective term in equation 9.52 when the surface current density includes only the current on the mobile side of the double layer. The interface as a whole remains electrically neutral.
ZH: 若固体表面本身在运动，而表面电流密度只计入双电层可动侧的电流，则需在方程 9.52 中再引入一个对流项。就整体而言，界面仍保持电中性。

## [145]
EN: Equations 9.51 and 9.52 lead to the expression
ZH: 由方程 9.51 和 9.52 可得

## [147]
EN: for the total current. Comparison with equation 9.50 shows that the surface conductivity can be neglected for large values of $r_{0}/\lambda$.
ZH: 这就是总电流的表达式。与方程 9.50 比较可知，当 $r_{0}/\lambda$ 较大时，表面电导率可以忽略不计。

## [148]
EN: Equation 9.52 and equation 9.48 or 9.5 are vector equations relating to the surface current density, the slip velocity at the surface, the tangential electric field, and the shear stress. They can be applied in other geometric situations where the diffuse layer can be taken to be thin compared to other characteristic lengths. In this approximation, the diffuse layer is essentially planar, and these equations could be refined to account for the fact that the planar diffuse layer can be solved without the Debye-Hückel approximation.
ZH: 方程 9.52 以及方程 9.48 或 9.5 是涉及表面电流密度、表面滑移速度、切向电场和剪切应力的矢量方程。它们也可用于分散层相对于其他特征长度可视为很薄的其他几何情形。在这一近似下，分散层实质上是平面的；由于平面分散层可以不用 Debye-Hückel 近似求解，这些方程还可进一步修正以计入这一点。

## [149]
EN: ## 9.3 ELECTROPHORESIS
ZH: ## 9.3 电泳

## [150]
EN: Electrophoresis means the motion of a dielectric particle in an electrolytic solution under the influence of an electric field. The electric field interacts with the diffuse layer to produce a relative motion of the solid and the fluid, as discussed in Section 9.1. This relative motion serves to propel the particle through the fluid. The analysis applies equally well to a metallic particle, if the potential jump across the interface is in a range where the surface is ideally polarizable and the charge in the diffuse layer is essentially uniform over the surface of the particle.
ZH: 电泳是指在电场作用下，介电粒子在电解质溶液中的运动。电场与分散层相互作用，使固体与流体之间产生相对运动（见第 9.1 节），正是这种相对运动推动粒子在流体中前进。如果界面两侧的电位跃变处于表面为理想极化电极的范围内，且分散层中的电荷在粒子表面基本均匀，则上述分析同样适用于金属粒子。

## [151]
EN: Consider a spherical particle of radius $r_{0}$, and let the origin of a spherical coordinate system be fixed in the center of the particle. With this convention, the fluid moves past the particle in a steady manner, and, far from the particle, the $z$ component of the velocity is $v_{\infty}$. Let the $z$ component of the electric field be $E_{\infty}$ far from the particle. The objective is to relate $v_{\infty}$ to $E_{\infty}$. Gravitational forces are neglected.
ZH: 考虑一个半径为 $r_{0}$ 的球形粒子，取球坐标系的原点位于粒子中心。按此约定，流体稳态地流过粒子，在远离粒子处速度的 $z$ 分量为 $v_{\infty}$ 。设远离粒子处电场的 $z$ 分量为 $E_{\infty}$ 。目标是建立 $v_{\infty}$ 与 $E_{\infty}$ 之间的关系。此处不计重力。

## [152]
EN: Outside the diffuse layer, the solution is electrically neutral, the fluid motion satisfies the Navier-Stokes equation 15.10 and the continuity equation 15.3, and the electric potential satisfies Laplace’s equation 11.16. With the assumption that the diffuse layer is thin compared to the radius of the particle, the fluid mechanical equations are to be solved with the boundary conditions that the velocity approaches the uniform velocity at infinity, that the fluid exerts no net force on the particle including the diffuse layer, and that the slip velocity at the surface matches the tangential electric field according to equation 9.48
ZH: 在分散层之外，溶液为电中性；流体运动满足 Navier-Stokes 方程 15.10 和连续性方程 15.3，电位满足 Laplace 方程 11.16。设分散层比粒子半径薄得多，则流体力学方程的求解需采用如下边界条件：速度在无穷远处趋于均匀来流速度；流体对粒子（连同分散层）不施加净力；表面滑移速度按方程 9.48 与切向电场相匹配。

## [154]
EN: The potential is to satisfy Laplace’s equation subject to the conditions that the electric field approaches the uniform field at infinity and there is a charge balance at the interface
ZH: 电位应满足 Laplace 方程，其条件是电场在无穷远处趋于均匀场，且界面处满足电荷平衡

## [156]
EN: where $\nabla_{s} \cdot j_{s}$ is the surface divergence of the surface current density.
ZH: 其中 $\nabla_{s} \cdot j_{s}$ 是表面电流密度的表面散度。

## [157]
EN: An exact solution of the Navier-Stokes equation satisfying the condition at infinity and the condition of zero net force on the particle plus the diffuse layer is
ZH: 满足无穷远处条件以及粒子与分散层所受净力为零这一条件的 Navier-Stokes 方程的精确解为

## [160]
EN: It is not always realized that this is an exact solution of the Navier-Stokes and continuity equations.
ZH: 人们并不总能意识到，这其实是 Navier-Stokes 方程和连续性方程的精确解。

## [161]
EN: From these results,
ZH: 根据这些结果，

## [163]
EN: and the surface current density from equation 9.52 becomes
ZH: 由方程 9.52 得到的表面电流密度变为

## [165]
EN: where $E_{\theta}$ has been eliminated by means of equation 9.56. The surface divergence of the surface current density therefore is
ZH: 其中已借助方程 9.56 消去 $E_{\theta}$ 。因此，表面电流密度的表面散度为

## [167]
EN: and boundary condition 9.57 becomes
ZH: 边界条件 9.57 变成

## [169]
EN: The solution of Laplace’s equation satisfying condition 9.63 and giving the proper electric field at infinity is
ZH: 满足条件 9.63 并在无穷远处给出正确电场的 Laplace 方程的解为

## [171]
EN: where
ZH: 其中

## [173]
EN: Equation 9.64 yields the tangential electric field at the surface of the particle:
ZH: 方程 9.64 给出了粒子表面的切向电场：

## [175]
EN: Substitution of this result into equation 9.56 yields the final expression for the electrophoretic velocity in terms of the applied field:
ZH: 将这一结果代入方程 9.56，即得到以施加电场表示的电泳速度最终表达式：

## [177]
EN: $r_{0}^{2}\kappa\mu \kappa r_{0}$ The second term in the denominator in equation 9.67 is of order $\lambda^{0}/r_{0}^{2}$ and is small compared to the last term, which is of order $\lambda/r_{0}$. Both terms should be negligible compared to the first term, and the electrophoretic velocity can be expressed in terms of the zeta potential as
ZH: 方程 9.67 分母中的第二项为 $\lambda^{0}/r_{0}^{2}$ 量级，与末项相比较小，后者的量级为 $\lambda/r_{0}$ 。与第一项相比，这两项均可忽略，于是电泳速度可用 ζ电位表示为

## [179]
EN: Recall that $v_{\infty}$ is the velocity of the fluid with respect to the particle. Therefore, a particle with a positive zeta potential moves in the direction of the electric field.
ZH: 注意， $v_{\infty}$ 是流体相对于粒子的速度。因此，ζ电位为正的粒子沿电场方向运动。

## [180]
EN: ## 9.4 SEDIMENTATION POTENTIAL
ZH: ## 9.4 沉降电位

## [181]
EN: Small particles will fall through an electrolytic solution in a gravitational field with essentially a Stokes velocity profile. This is not an exact solution of the Navier-Stokes equation; rather, it applies for small values of the Reynolds number Re $= 2v_{\infty}r_{0}/v$. If the particle has a positive zeta potential, then the charge in the diffuse layer is negative. The shear stress near the particle will cause a surface current density to flow from the back of the particle to the front. This current must then flow through the bulk of the solution from the front to the back. This means that the potential behind a particle with a positive zeta potential will be negative relative to the potential in front of the particle. A number of particles falling through the solution then establishes an electric field whose magnitude is given by
ZH: 在重力场中，小粒子将以基本上是 Stokes 速度分布的形式穿过电解质溶液。这并不是 Navier-Stokes 方程的精确解；它只适用于雷诺数 Re $= 2v_{\infty}r_{0}/v$ 很小的情况。如果粒子具有正的 ζ电位，则分散层中的电荷为负。粒子附近的剪切应力会使表面电流密度由粒子后端流向前端。该电流随后必须经由溶液本体由前端流回后端。这意味着，对于具有正 ζ电位的粒子，其后方溶液的电位相对于前方为负。当许多粒子在溶液中沉降时，便会建立起一个电场，其大小为

## [183]
EN: $\kappa r_{0} r_{0}^{2}\kappa\mu$ where $n$ is the number of particles per unit volume of the system. $E_{z}$ is in the direction opposite to the velocity $v_{\infty}$, of the particles. The same remarks apply to the terms in the denominator of this equation as to those in equation 9.67.
ZH: 其中 $n$ 是系统单位体积内的粒子数。 $E_{z}$ 的方向与粒子的速度 $v_{\infty}$ 相反。对方程 9.67 分母中各项的说明同样适用于本方程的分母。

## [184]
EN: By means of a force balance, the velocity of fall is given as
ZH: 通过力平衡，下落速度可以表示为

## [186]
EN: $\kappa r_{0} r_{0}^{2}\kappa\mu$ which differs insignificantly from the velocity for an uncharged particle
ZH: 该速度与不带电粒子的速度相差甚微

## [188]
EN: given by Stokes’s law since $\lambda^{2}q_{2}^{2}/r_{0}^{2}\kappa\mu$ is of order $\lambda^{2}/r_{0}^{2}$. In equations 9.70 and 9.71, $\rho'$ is the density of the particle, $\rho$ is the density of the electrolytic solution, and $g$ is the magnitude of the gravitational acceleration.
ZH: 该速度由 Stokes 定律给出，因为 $\lambda^{2}q_{2}^{2}/r_{0}^{2}\kappa\mu$ 为 $\lambda^{2}/r_{0}^{2}$ 量级。在方程 9.70 和 9.71 中， $\rho'$ 是粒子的密度， $\rho$ 是电解质溶液的密度， $g$ 是重力加速度的大小。

## [189]
EN: The sedimentation potential is analogous to the streaming potential discussed in Section 9.2. In both cases, the relative motion of a solid and an electrolytic solution gives rise to electrical effects. However, the sedimentation potential is not much studied because it is difficult to obtain an appreciable magnitude experimentally.
ZH: 沉降电位与第 9.2 节讨论的流动电位类似。在这两种情况下，固体与电解质溶液的相对运动都会产生电学效应。然而，由于实验上难以获得可观的数值，对沉降电位的研究并不多。

## [190]
EN: By adding shorted reversible electrodes to the system, one could maintain a zero electric field. One should then observe a sedimentation current analogous to the streaming current discussed in Section 9.2.
ZH: 若在系统中接入短路的可逆电极，则可维持电场为零。这时应能观察到沉降电流，它与第 9.2 节讨论的流动电流类似。

## [191]
EN: ## PROBLEMS
ZH: ## 习题

## [192]
EN: 9.1 (a) For a diffuse layer, the electrokinetic slip velocity is given by equation 9.5, $\epsilon\zeta E_{x}$ $v = -$ , $^{0} \mu$ equation 9.7 being valid only when the Debye-Hückel approximation is applicable. The second basic electrokinetic equation is equation 9.52. Show that in general this equation should be replaced by $j_{s} = \kappa_{s}E_{x} - \epsilon\beta\zeta$, where the surface conductivity is $\epsilon^{2}^{\zeta}$ $\kappa = F^{2} \sum z^{2}u \Gamma + \int E d\Phi$.
ZH: 9.1 (a) 对于分散层，电动滑移速度由方程 9.5 给出， $v_{0} = -\epsilon\zeta E_{x}/\mu$ ，方程 9.7 只有在 Debye-Hückel 近似适用时才成立。第二个基本的动电方程是方程 9.52。证明一般情况下该方程应替换为 $j_{s} = \kappa_{s}E_{x} - \epsilon\beta\zeta$ ，其中表面电导率为 $\kappa_{s} = F^{2}\sum_{i}z_{i}^{2}u_{i}\Gamma_{i,d} + \frac{\epsilon^{2}}{\mu}\int_{0}^{\zeta}E_{y}d\Phi$ 。

## [193]
EN: $^{s}_{i}^{i}^{i}^{i,d} \mu_{0}^{y}$ Here $E_{y}$ is given as a function of $\Phi$ by equation 7.37, and $q_{2}$ can be determined in terms of $\zeta$ from equation 7.38.
ZH: 这里 $E_{y}$ 由方程 7.37 给出为 $\Phi$ 的函数，而 $q_{2}$ 可由方程 7.38 按 $\zeta$ 确定。

## [194]
EN: (b) For a solution of a binary, symmetric electrolyte, $q_{2}$ and $\zeta$ are related by $2\epsilon RT zF\zeta$ $q = - sinh$ .
ZH: (b) 对于二元对称电解质溶液， $q_{2}$ 与 $\zeta$ 的关系为 $q_{2} = -\frac{2\epsilon RT}{zF\lambda}\sinh\frac{zF\zeta}{2RT}$ 。

## [195]
EN: $^{2} zF\lambda$ 2RT Show that the expression for the surface conductivity becomes $\lambda q_{2}^{2}$ $\kappa\lambda^{2}zFq_{2} zF\zeta \mu$ $\kappa = (t - t - tanh$ ) $+$ , $^{s} \epsilon RT^{+}^{-} 4RT_{2}$ √ $zF\lambda q$ $1 + 1 + (^{2}$ ) $2\epsilon RT$ where $\kappa$ is the conductivity of the bulk solution and $u_{+}$ $t = 1 - t =$ $^{+}^{-} u_{+} + u_{-}$ is the cation transference number.
ZH: 证明表面电导率的表达式变为 $\kappa_{s} = \frac{\kappa\lambda^{2}zFq_{2}}{\epsilon RT}(t_{+} - t_{-} - \tanh\frac{zF\zeta}{4RT}) + \frac{\lambda q_{2}^{2}/\mu}{1 + \sqrt{1 + (\frac{zF\lambda q_{2}}{2\epsilon RT})^{2}}}$ ，其中 $\kappa$ 是本体溶液的电导率， $t_{+} = 1 - t_{-} = u_{+}/(u_{+} + u_{-})$ 为阳离子迁移数。

## [196]
EN: (c) Show that when the Debye-Hückel approximation is valid, that is, when $zF\zeta/RT \ll$ 1, the results in part (b) reduce to equations 9.6 and 9.53. Notice that the surface excess conductivity in part (b) is higher than that in equation 9.53, while the surface convective conductivity is lower.
ZH: (c) 证明当 Debye-Hückel 近似成立时，即在 $zF\zeta/RT \ll$ 1 时，(b) 问的结果可归结为方程 9.6 和 9.53。请注意，(b) 问中的表面过剩电导率高于方程 9.53 中的相应值，而表面对流电导率则较低。

## [197]
EN: (unaligned)
ZH: 9.2 根据问题 9.1 证明：方程 9.55 应写为 $I/(\pi r_{0}^{2}) = E_{z}(\kappa^{0} + 2\kappa_{s}/r_{0}) + (\epsilon\zeta/\mu)(dp/dz)$，因此，当 $r_{0}/\lambda$ 较大时，流动电位（方程 9.42 和 9.44）应写为 $-\mu E_{z}\kappa^{0}/(\epsilon\zeta\,dp/dz) = \pi r_{0}^{4}E_{z}\kappa^{0}/(8\epsilon\zeta Q) = 1$，此时 $I = 0$；而流动电流（方程 9.46）应写为 $I\mu/(\pi r_{0}^{2}\epsilon\zeta\,dp/dz) = -Ir_{0}^{2}/(8\epsilon\zeta Q) = 1$，此时 $E_{z} = 0$。

## [198]
EN: (unaligned)
ZH: 对方程 9.49，以及零流量下的压降（方程 9.41）和零压降下的流量（方程 9.40）的表达式作相应的修改。

## [199]
EN: (unaligned)
ZH: 9.3 根据问题 9.1 证明：电泳速度（方程 9.67）应写为 $v_{\infty} = (-E_{\infty}\epsilon\zeta/\mu)/[1 + \kappa_{s}/(\kappa r_{0}) - \epsilon^{2}\zeta^{2}/(r_{0}^{2}\kappa\mu)]$，或者在实际应用中写为方程 9.68。沉降电位（方程 9.69）应写为 $E_{z} = 6\pi n v_{\infty}r_{0}\epsilon\zeta/\kappa$。

## [200]
EN: 9.4 (a) Is the normal component of the current density continuous at an interface if the normal component is to be evaluated just outside the interface?
ZH: 这些方程之所以按正文中的形式写出，是为了便于与第 10 章中的相应结果进行比较。

## [201]
EN: (b) Rationalize or convince yourself of the validity of equation 9.57.
ZH: 9.4 (a) 若电流密度的法向分量须在紧靠界面外侧取值，则该法向分量在界面上是否连续？

## [202]
EN: 9.5 Justify the material balance for a species at an interface:
ZH: (b) 说明方程 9.57 成立的理由，或自行论证其有效性。

## [203]
EN: (unaligned)
ZH: (c) 取 $v_{\infty} = 0.3\,\text{cm/s}$、$\lambda = 1\,\text{nm}$、$r_{0} = 20\,\mu\text{m}$、$\mu = 0.89$ mPa·s、$\kappa_{s}/\lambda = 0.01\,\text{S/cm}$ 和 $q_{2} = 7\,\mu\text{C/cm}^{2}$，由方程 9.62 估算 $\nabla_{s} \cdot j_{s}$ 的量级。

## [204]
EN: (unaligned)
ZH: 9.5 论证界面处某一物种的物质平衡关系：

## [205]
EN: (unaligned)
ZH: $\partial\Gamma_{i}/\partial t + \nabla_{s} \cdot \mathbf{J}_{is} = N_{iy}^{0} - N_{iy}^{\infty}$，其中 $J_{is}$ 是物种 $i$ 的表面通量，$N_{iy}^{0}$ 是表面处通量的法向分量，该通量参与法拉第电极反应，而 $N_{iy}^{\infty}$ 是紧靠分散层外侧处通量的法向分量。试用此方程导出方程 9.57。

## [206]
EN: ## NOTATION
ZH: ## 符号说明

## [207]
EN: - $c_{i}$ concentration of species $i, mol/cm^{3}$
ZH: - $c_{i}$ 物种 $i$ 的浓度， $mol/cm^{3}$

## [208]
EN: - $E$ electric field, $\text{V/cm}$
ZH: - $E$ 电场， $\text{V/cm}$

## [209]
EN: - $E_{\infty}$ electric field far from the particle, $\text{V/cm}$
ZH: - $E_{\infty}$ 远离粒子的电场， $\text{V/cm}$

## [210]
EN: - $F$ Faraday’s constant, 96,$487\,\text{C}$/mol
ZH: - $F$ 法拉第常数， $96{,}487\,\text{C/mol}$

## [211]
EN: - $g$ magnitude of the gravitational acceleration, $cm/s^{2}$
ZH: - $g$ 重力加速度的大小， $cm/s^{2}$

## [212]
EN: - $i$ current density, $A/cm^{2}$
ZH: - $i$ 电流密度， $A/cm^{2}$

## [213]
EN: - $I$ total current, $\text{A}$
ZH: - $I$ 总电流， $\text{A}$

## [214]
EN: - $j_{s}$ surface current density, $\text{A/cm}$
ZH: - $j_{s}$ 表面电流密度， $\text{A/cm}$

## [215]
EN: - $n$ number of particles per unit volume of the system, $cm^{-3}$
ZH: - $n$ 系统单位体积内的粒子数， $cm^{-3}$

## [216]
EN: - $N_{i}$ flux of species $i, mol/cm^{2}\cdot s$
ZH: - $N_{i}$ 物种 $i$ 的通量， $mol/cm^{2}\cdot s$

## [217]
EN: - $p$ pressure, $N/cm^{2}$
ZH: - $p$ 压力， $N/cm^{2}$

## [218]
EN: - $q_{2}$ surface charge density in the diffuse layer, $C/cm^{2}$
ZH: - $q_{2}$ 分散层中的表面电荷密度， $C/cm^{2}$

## [219]
EN: - $Q$ volumetric flow rate, $cm^{3}/s$
ZH: - $Q$ 体积流率， $cm^{3}/s$

## [220]
EN: - $r$ radial distance in spherical or cylindrical coordinates, $\text{cm}$
ZH: - $r$ 球面或圆柱坐标系中的径向距离， $\text{cm}$

## [221]
EN: - $r_{0}$ radius of particle or capillary, $\text{cm}$
ZH: - $r_{0}$ 粒子或毛细管的半径， $\text{cm}$

## [222]
EN: - $R$ universal gas constant, $8.3143\,\text{J/mol}$\cdot $K$
ZH: - $R$ 通用气体常数， $8.3143\,\text{J/mol}\cdot\text{K}$

## [223]
EN: - $R_{0} r_{0}/\lambda$
ZH: - $R_{0} = r_{0}/\lambda$

## [224]
EN: - Re $2v_{\infty}r/v$, $\text{the Reynolds number}$
ZH: - Re $2v_{\infty}r/v$，雷诺数

## [225]
EN: - $T$ absolute temperature, $K$
ZH: - $T$ 绝对温度， $K$

## [226]
EN: - $u_{i}$ mobility of species $i, cm^{2}\cdot mol/J\cdot s$
ZH: - $u_{i}$ 物种 $i$ 的淌度， $cm^{2}\cdot mol/J\cdot s$

## [227]
EN: - $v$ fluid velocity, $\text{cm/s}$
ZH: - $v$ 流体速度， $\text{cm/s}$

## [228]
EN: - $v_{0}$ electrokinetic velocity discontinuity, $\text{cm/s}$
ZH: - $v_{0}$ 电动速度跃变， $\text{cm/s}$

## [229]
EN: - $v_{\infty}$ velocity far from the particle, $\text{cm/s}$
ZH: - $v_{\infty}$ 远离粒子的速度， $\text{cm/s}$

## [230]
EN: - $x$ distance along a surface, $\text{cm}$
ZH: - $x$ 沿表面的距离， $\text{cm}$

## [231]
EN: - $x r/\lambda$
ZH: - $x = r/\lambda$

## [232]
EN: - $y$ distance from surface, $\text{cm}$
ZH: - $y$ 与表面的距离， $\text{cm}$

## [233]
EN: - $z$ distance along capillary or in direction of particle motion, $\text{cm}$
ZH: - $z$ 沿毛细管或粒子运动方向的距离， $\text{cm}$

## [234]
EN: - $z_{i}$ charge number of species $i$
ZH: - $z_{i}$ 物种 $i$ 的电荷数

## [235]
EN: - $\beta$ velocity derivative outside diffuse layer, $s^{-1}$
ZH: - $\beta$ 分散层外的速度导数， $s^{-1}$

## [236]
EN: - $\Gamma$ dimensionless charge density on axis of capillary
ZH: - $\Gamma$ 毛细管轴上的无量纲电荷密度

## [237]
EN: - $\epsilon$ permittivity, $\text{F/cm}$
ZH: - $\epsilon$ 介电常数， $\text{F/cm}$

## [238]
EN: - $\epsilon_{0}$ permittivity of free space, $8.8542 \times 10^{-14}$ F/cm
ZH: $\epsilon_{0}$ 真空电容率， $8.8542 \times 10^{-14}$ F/cm

## [239]
EN: - $\zeta$ zeta potential, $V$
ZH: - $\zeta$ zeta 电位， $V$

## [240]
EN: - $\theta$ angle from the axis of particle motion
ZH: - $\theta$ 与粒子运动轴线的夹角

## [241]
EN: - $\kappa$ solution conductivity, $\text{S/cm}$
ZH: - $\kappa$ 溶液电导率， $\text{S/cm}$

## [242]
EN: - $\kappa_{s}$ surface conductivity, $S$
ZH: - $\kappa_{s}$ 表面电导率， $S$

## [243]
EN: - $\lambda$ Debye length, $\text{cm}$
ZH: - $\lambda$ Debye 长度， $\text{cm}$

## [244]
EN: - $\mu$ viscosity, $mPa\cdot s$
ZH: - $\mu$ 黏度， $mPa\cdot s$

## [245]
EN: - $v$ kinematic viscosity, $cm^{2}/s$
ZH: - $v$ 运动黏度， $cm^{2}/s$

## [246]
EN: - $\rho$ density, $g/cm^{3}$
ZH: - $\rho$ 密度， $g/cm^{3}$

## [247]
EN: - $\rho_{e}$ electric charge density, $C/cm^{3}$
ZH: - $\rho_{e}$ 电荷密度， $C/cm^{3}$

## [248]
EN: - $\phi \Phi - \Phi_{r=0}$
ZH: - $\phi = \Phi - \Phi_{r=0}$

## [249]
EN: - $\Phi$ electric potential, $V$
ZH: - $\Phi$ 电位， $V$

## [250]
EN: - $\psi F\phi/RT$, dimensionless potential
ZH: - $\psi = F\phi/RT$，无量纲电位

## [251]
EN: ## REFERENCES
ZH: ## 参考文献
