# 附录 A：偏摩尔体积

偏摩尔体积有时被用作溶液的性质。然而，实验实际测量的是溶液的密度。对于 $n$ 组分体系，在给定温度和压力下，密度是 $n - 1$ 个独立浓度 $c_{i}$ 的函数。设溶液的密度 $\rho$ 由这些 $n - 1$ 个浓度的实验关联式给出：

$$
\rho = \rho(c_{1},c_{2}, … ,c_{n-1}). \tag{A.1}
$$

本节旨在说明如何由实验密度数据计算各组分的偏摩尔体积。但这里不涉及单个离子的偏摩尔体积，而只涉及溶液中性组分的偏摩尔体积。因此，该方法同样适用于非电解质溶液。

组分 $j$ 的偏摩尔体积由下式给出

$$
V_{j} = ( \frac{\partial V}{\partial n_{j}} )_{T,p,n_{i}\,(i \neq j)}. \tag{A.2}
$$

其中 $V$ 是溶液的体积，$n_{i}$ 是溶液中组分 $i$ 的摩尔数。溶液的密度也可表示为

$$
\rho = \sum_{i=1}^{n}c_{i}M_{i} = \frac{1}{V} \sum_{i=1}^{n}n_{i}M_{i}, \tag{A.3}
$$

其中 $M_{i}$ 是组分 $i$ 的摩尔质量，且 $n_{i} = c_{i}V$。

由方程 A.2 和 A.3 可得，组分 $j$ 的偏摩尔体积为

$$
\begin{aligned}
V_{j} &= \frac{1}{\rho} \frac{\partial}{\partial n_{j}} \sum_{i=1}^{n}n_{i}M_{i} + (\sum_{i=1}^{n}n_{i}M_{i}) \frac{\partial(1/\rho)}{\partial n_{j}} \\
&= \frac{M_{j}}{\rho} - \frac{V}{\rho} \frac{\partial\rho}{\partial n_{j}} .
\end{aligned} \tag{A.4}
$$

根据密度关联式 A.1，我们得到

$$
\begin{aligned}
\frac{\partial\rho}{\partial n_{j}} &= \sum_{k=1}^{n-1} \frac{\partial\rho}{\partial c_{k}} \frac{\partial c_{k}}{\partial n_{j}} = \sum_{k=1}^{n-1} \frac{\partial\rho}{\partial c_{k}} \frac{\partial(n_{k}/V)}{\partial n_{j}} \\
&= \sum_{k=1}^{n-1} \frac{\partial\rho}{\partial c_{k}} ( \frac{1}{V} \frac{\partial n_{k}}{\partial n_{j}} - \frac{n_{k}}{V^{2}} \frac{\partial V}{\partial n_{j}} ) = \sum_{k=1}^{n-1} \frac{\partial\rho}{\partial c_{k}} ( \frac{\delta_{jk}}{V} - \frac{c_{k}}{V} V_{j}),
\end{aligned} \tag{A.5}
$$

其中 $\delta_{jk}$ 为 Kronecker δ，当 $j = k$ 时 $\delta_{jk} = 1$，当 $j \neq k$ 时 $\delta_{jk} = 0$。

将方程 A.5 代入方程 A.4，可得

$$
V_{j} = \frac{M_{j}}{\rho} - \frac{1}{\rho} \sum_{k=1}^{n-1} \frac{\partial\rho}{\partial c_{k}} \delta_{jk} + \frac{V_{j}}{\rho} \sum_{k=1}^{n-1} c_{k} \frac{\partial\rho}{\partial c_{k}} . \tag{A.6}
$$

求解 $V_{j}$，可得

$$
V_{j} = \frac{M_{j} - \sum_{k=1}^{n-1} \frac{\partial\rho}{\partial c_{k}} \delta_{jk}}{\rho - \sum_{k=1}^{n-1} c_{k} \frac{\partial\rho}{\partial c_{k}}} = \frac{M_{j} - \frac{\partial\rho}{\partial c_{j}} (1 - \delta_{jn})}{\rho - \sum_{k=1}^{n-1} c_{k} \frac{\partial\rho}{\partial c_{k}}} . \tag{A.7}
$$

具体来说，对于单一盐溶液，其密度由 $\rho = \rho(c)$ 给出，其中 $c$ 即盐的浓度，此时电解质的偏摩尔体积为

$$
V_{e} = \frac{M_{e} - \frac{d\rho}{dc}}{\rho - c \frac{d\rho}{dc}} , \tag{A.8}
$$

溶剂的偏摩尔体积为

$$
V_{0} = \frac{M_{0}}{\rho - c \frac{d\rho}{dc}} . \tag{A.9}
$$

如果密度是浓度的线性函数，则电解质和溶剂的偏摩尔体积是恒定的。相反，如果一种组分的偏摩尔体积是恒定的，则另一种组分的偏摩尔体积也是恒定的，并且密度是浓度的线性函数。
