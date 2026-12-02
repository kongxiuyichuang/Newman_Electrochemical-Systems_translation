# 第 10 章：电毛细现象

在电解液中，带电汞滴的运动可导致比固体颗粒大得多的电泳速度和沉降电位，因为液滴内部能够形成环流。表面运动导致较大的表面电流密度，从而产生较大的沉降电位。在电泳中，电场力并不施加在固体表面附近，因而速度更大。

对于汞滴，我们可以忽略通常的电动效应，因为表面速度本身远大于第 9.1 节所讨论的电动速度不连续量。于是我们把汞滴视为理想极化电极，其表面张力随液滴上的局部电极电位而变化。在电泳情形下，表面张力的这些变化推动液滴穿过溶液；在沉降情形下，它们还会影响液滴在重力场中的下落速度。

Christiansen[1] 于 1903 年描述了电毛细运动的机理与观察结果。Frumkin 和 Levich[2-4] 对该现象作了详细的理论分析。

## 10.1 界面动力学

界面处的力平衡在第 15.3 节中讨论。对于球形液滴，方程 15.14 为

$$
\tau_{r\theta}' - \tau_{r\theta} + \frac{1}{r_{0}} \frac{\partial\sigma}{\partial\theta} = 0, \tag{10.1}
$$

其中 $\tau_{r\theta}'$ 是液滴内流体施加在界面上的 $\theta$ 方向的力， $-\tau_{r\theta}$ 是液滴外流体施加的力。剪切应力与牛顿流体的速度导数有关：

$$
\tau_{r\theta} = -\mu[r \frac{\partial}{\partial r} ( \frac{v_{\theta}}{r} ) + \frac{1}{r} \frac{\partial v_{r}}{\partial\theta} ]. \tag{10.2}
$$

表面张力驱动的流动可以引起多种有趣的现象。表面张力通常取决于界面附近溶液的组成。在传质研究中，会出现表面张力的不均匀性，从而导致所谓的界面湍流。[5,6] 在 Marangoni 效应中，表面张力的不均匀性源于溶液中各组分蒸发速率的差异。当液滴在含表面活性剂的溶液中下落时，表面张力的不均匀性会阻碍液滴内部的环流，使液滴像固体球一样下落。[7,8] 类似的情形也会阻碍下落液膜上波纹的形成。

在汞滴的电毛细运动中，溶液中电位的不均匀会使表面张力发生变化。若存在外加电场，这种变化可以产生类似电泳的运动；它也可能像上述表面活性剂那样阻碍液滴的下落。电毛细运动还可以导致用滴汞电极测得的极谱电流中出现某些极大值。[9,10]

如果适当考虑流体-流体界面处表面张力的变化，那么表面黏度这一概念的价值就值得怀疑。

## 10.2 汞滴的电毛细运动

外部电场中汞滴的电毛细运动，与第 9.3 节所讨论的固体颗粒的电泳运动十分相似。液滴外的速度分布同样由方程 9.58 和 9.59 给出，因此

$$
v_{\theta} = - \frac{3}{2} v_{\infty}\sin \theta \quad\quad\text{at}\quad r = r_{0} \tag{10.3}
$$

以及

$$
\tau_{r\theta} = - \frac{3\mu v_{\infty}}{r_{0}} \sin \theta \quad\quad\text{at}\quad r = r_{0}. \tag{10.4}
$$

由于界面整体现在都在运动，表面电流密度为

$$
j_{s} = -q v_{\theta} \quad\quad\text{at}\quad r = r_{0}, \tag{10.5}
$$

其中 -q 为双电层溶液侧的电荷密度。我们取 $q$ 在液滴表面上基本恒定，因此表面散度为

$$
\nabla_{s}\cdot\mathbf{j}_{s} = \frac{3q v_{\infty}}{r_{0}} \cos \theta. \tag{10.6}
$$

对于理想极化液滴，流入和流出表面的电流不可能来自液滴内部。因此，电流来自电解质溶液，方程 9.57 适用：

$$
\frac{\partial\Phi}{\partial r} = \frac{3q v_{\infty}}{r_{0}\kappa} \cos \theta \quad\text{at}\quad r = r_{0}. \tag{10.7}
$$

这构成了 Laplace 方程的一个边界条件，另一个边界条件是远离液滴处的均匀场。因此，液滴外溶液中的电位同样由方程 9.64 给出，其中

$$
A = \frac{3q v_{\infty}}{2r_{0}\kappa E_{\infty}} . \tag{10.8}
$$

液滴内部的速度分布为

$$
v_{r}' = \frac{3}{2} ( \frac{r^{2}}{r_{0}^{2}} - 1)v_{\infty}\cos \theta, \tag{10.9}
$$

$$
v_{\theta}' = - \frac{3}{2} (2 \frac{r^{2}}{r_{0}^{2}} - 1)v_{\infty}\sin \theta. \tag{10.10}
$$

这不是 Navier-Stokes 方程的精确解，而是蠕动流运动方程的近似形式的解。由方程 10.9 和 10.10 可得

$$
\tau_{r\theta}' = \frac{9}{2} \frac{\mu'v_{\infty}}{r_{0}} \sin \theta \quad\quad\text{at}\quad r = r_{0}. \tag{10.11}
$$

表面运动还会在双电层的金属侧产生表面电流密度。然而，由于金属的电导率高，这部分电流很容易由液滴内部供给，因此液滴内的电位仍保持均匀。于是，Lippmann 方程 7.26 可将表面张力的变化与液滴附近溶液中电位的变化联系起来：

$$
\frac{\partial\sigma}{\partial\theta} = -q \frac{\partial U}{\partial\theta} = q \frac{\partial\Phi}{\partial\theta} \quad\quad\text{at}\quad r = r_{0}. \tag{10.12}
$$

结合方程 9.64，可得

$$
\frac{\partial\sigma}{\partial\theta} = qr_{0}E_{\infty}( \frac{3}{2} + A)\sin \theta. \tag{10.13}
$$

最后，将方程 10.4、10.8、10.11 和 10.13 代入力平衡方程 10.1，即可由电场 $E_{\infty}$ 确定速度 $v_{\infty}$：

$$
v_{\infty} = \frac{-qE_{\infty}r_{0}}{2\mu + 3\mu' + \frac{q^{2}}{\kappa}} . \tag{10.14}
$$

与方程 9.67 和 9.68 的情形相同，带正电的液滴沿电场方向运动，其中 $v_{\infty}$ 为流体相对于颗粒的速度。

Levich[11] 从俄文文献中引用了方程 10.14 的实验验证实例。由于液滴上的表面电荷可以改变（见图 7.9），这种验证可以做得相当全面。可以看出，方程 10.14 中的速度可以比方程 9.67 或 9.68 给出的通常电泳速度大 $r_{0}/\lambda$ 量级的倍数。同样与方程 9.67 不同，方程 10.14 分母中的最后一项一般不能忽略；在低电导率的介质中，电毛细运动的速度可能很小。

双电层中的电荷是电毛细运动的起因，并构成方程 10.14 的分子。切向电场使表面张力发生变化，从而推动液滴（见方程 10.12）。然而，如果双电层携带表面电流的能力相对于本体溶液过强，它就会削弱切向电场，进而减小液滴周围表面张力的变化。这将降低电泳运动的速度，正如方程 10.14 分母中最后一项所表示的那样。

## 10.3 下落汞滴的沉降电位

如第 9.4 节所述，汞滴穿过电解质溶液下落时会产生沉降电位，其方式与固体颗粒大体相同。此时，方程 9.69 由下式代替：

$$
E_{z} = \frac{2\pi n v_{\infty}r_{0}^{2} \frac{q\mu}{\kappa}}{\mu + \mu' + \frac{q^{2}}{3\kappa}} , \tag{10.15}
$$

其中 $E_{z}$ 的方向与颗粒速度 $v_{\infty}$ 的方向相反。液滴的下落速度现由下式给出：

$$
v_{\infty} = \frac{2(\rho' - \rho)g r_{0}^{2}}{3\mu} \frac{\mu + \mu' + \frac{q^{2}}{3\kappa}}{2\mu + 3\mu' + \frac{q^{2}}{\kappa}} . \tag{10.16}
$$

现在，沉降电位和下落速度都可以通过实验验证，正如 Levich 所介绍的那样。[12] 对于较大的 $q^{2}/\kappa$ 值，液滴按 Stokes 定律像固体颗粒一样下落：

$$
v_{\infty} = \frac{2(\rho' - \rho)g r_{0}^{2}}{9\mu} . \tag{10.17}
$$

此时，双电层中电荷的运动会在液滴周围建立起电位分布，该分布决定了表面张力的变化，从而强烈地阻碍表面的运动。另一方面，当表面电荷较小时，液滴的内部环流不受阻碍，液滴以略大的速度下落：

$$
v_{\infty} = \frac{2(\rho' - \rho)g r_{0}^{2}}{3\mu} \frac{\mu + \mu'}{2\mu + 3\mu'} . \tag{10.18}
$$

当液滴的黏度 $\mu'$ 小于溶液的黏度 $\mu$ 时，该速度可比 Stokes 速度大 50%。

下落液滴的沉降电位比方程 9.69 给出的固体颗粒的沉降电位大得多，约大 $r_{0}/\lambda$ 倍。与方程 9.69 和 9.70 中的相应项不同，方程 10.15 和 10.16 分母中涉及 $q^{2}/\kappa$ 的项一般不能忽略。

## 符号说明

- $E_{\infty}$ 远离液滴处的电场， $\text{V/cm}$

- $g$ 重力加速度的大小， $cm/s^{2}$

- $j_{s}$ 表面电流密度， $\text{A/cm}$

- $n$ 体系中单位体积内的液滴数， $cm^{-3}$

- $q$ 双电层汞侧的表面电荷密度， $C/cm^{2}$

- $r$ 距液滴中心的径向距离， $\text{cm}$

- $r_{0}$ 汞滴的半径， $\text{cm}$

- $U$ 电极电位， $V$

- $v_{r}$ 沿 $r$ 方向的速度， $\text{cm/s}$

- $v_{\theta}$ 沿 $\theta$ 方向的速度， $\text{cm/s}$

- $v_{\infty}$ 远离液滴处的速度， $\text{cm/s}$

- $\theta$ 与液滴运动轴线之间的夹角

- $\kappa$ 溶液电导率， $\text{S/cm}$

- $\lambda$ Debye 长度， $\text{cm}$

- $\mu$ 黏度， $mPa\cdot s$

- $\rho$ 密度， $g/cm^{3}$

- $\sigma$ 表面张力， $\text{mN/m}$

- $\tau_{r\theta}$ 剪切应力， $N/cm^{2}$

- $\Phi$ 溶液中的电位， $V$

- 上标

- ' 表示液滴内的量

## 参考文献

1. C. Christiansen, “Kapillarelektrische Bewegungen,” Annalen der Physik, ser. 4, 12 (1903), 1072-1079.

2. A. Frumkin and $B$. Levich, “The Motion of Solid and Liquid Metallic Bodies in Solutions of Electrolytes. I,” Acta Physicochimica URSS, 20 (1945), 769-808.

3. A. Frumkin and $B$. Levich, “The Motion of Solid and Liquid Metallic Bodies in Solutions of Electrolytes. II. Motion in the Field of Gravity.” Acta Physicochimica URSS, 2I (1946), 193-212.

4. $V$. Levich, “Dvizhenie tverdykh $i$ zhidkikh metallicheskikh chastits $v$ rastvorakh elektrolitov. III. Obshchaya teoriya,” Zhumal Fizicheskoi Khimii, 21 (1947), 689-701.

5. Thomas $K$. Sherwood and James C. Wei, “Interfacial Phenomena in Liquid Extraction,” Industrial and Engineering Chemistry, 49 (1957), 1030-1034.

6. C. $V$. Sternling and $L. E$. Scriven, “Interfacial Turbulence: Hydrodynamic Stability and Marangoni Effect,” AIChE Journal, 5 (1959), 514-523.

7. A. Frumkin and $V$. Levich, “O vliyanii poverkhnostno-aktivnykh veshchestv na dvizhenie na granitse zhidkikh sred,” Zhurnal Fizicheskoi Khimii, 21 (1947), 1183-1204.

8. John Newman, “Retardation of falling drops,” Chemical Engineering Science, 22 (1967), 83-85.

9. A. Frumkin and $B$. Bruns, “Über Maxima der Polarisationskurven von Quecksilberkathoden,” Acta Physicochimica URSS, $I$ (1934), 232-246.

10. A. Frumkin and $V$. Levich, “Dvizhenie tverdykh $i$ zhedkikh metallicheskikh chastits $v$ rastvorakh elektrolitov. $IV$. Maksimumy na krivy tok-napryazhenie kapel’ nogo elektroda,” Zhumal Fizicheskoi Khimii, 21 (1947), 1335-1349.

11. Veniamin $G$. Levich, Physiecochemical Hydrodynamics, Section 10.1 (Englewood Cliffs, NJ: Prentice-Hall, 1962).

12. Ibid., Sections 10.2 and 10.3.

## 第三部分：电解质溶液中的输运过程

通常，电化学过程的速率取决于反应物通过扩散和对流输运到电极表面的速率。在另一些过程中，溶液中的欧姆电位降起决定作用。本书的这一部分从描述的角度讨论电解质溶液中的输运过程，即电迁移和扩散。例如，人们认识到导电是带电物种运动的表现，但并不认为用物种的分子性质定量表征导电是至关重要的。若有实测值可用，工程应用并不需要由分子理论预测的输运性质值。

稀溶液的基本扩散定律在第 11 章中给出，并在第 12 章中针对浓溶液加以修正。稀溶液理论已成功地应用于许多电化学问题，足以用于近似分析，所有电化学家对它都或多或少有所了解。然而，除无限稀释的情形外，要仔细定义输运性质就必须对该理论加以修正。此外，有些问题若用稀溶液理论处理，会导致循环论证或错误的推理，一个典型的例子就是液接电位与单个离子活度系数的问题。这类问题在浓溶液理论中可以得到澄清或回避。

应当注意，第 11 章所建立的稀溶液理论的结论，会因浓溶液理论而需要加以限定或重新解释。书中并不总是明确指出某一具体结果在浓溶液理论中是具有很强的类比性，还是几乎没有意义。

热效应与输运性质在第 13 章和第 14 章中阐述。计算对流速度所需的流体力学在第 15 章中介绍。

传输方程采用矢量记号表述，以保证一般性与简洁性。理解此类方程所需信息的简要说明见附录 $B$。

第 11 章和第 12 章主要取自 J. Newman 的《电解溶液中的输运过程》，载于 C. W. Tobias 主编的《电化学与电化学工程进展》第 5 卷；版权所有 ©1967，John Wiley & Sons, Inc.，经许可重印。
