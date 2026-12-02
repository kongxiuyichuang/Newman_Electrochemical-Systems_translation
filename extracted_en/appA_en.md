# Appendix A: Partial Molar Volumes

PARTIAL MOLAR VOLUMES Partial molar volumes are occasionally used as properties of solutions. However, the density of the solution is the quantity that is measured experimentally. For $n$ components, the density is a function of $n - 1$ independent concentrations $c_{i}$ at a given temperature and pressure. Let us suppose that the density $\rho$ of the solution is given by the experimental correlation in terms of these $n - 1$ concentrations:

$$
\rho = \rho(c_{1},c_{2}, … ,c_{n-1}). \tag{A.1}
$$

We want to show here how to calculate the partial molar volumes of the components from the experimental density data. However, we are not concerned here with the partial molar volumes of individual ions, only with those of the neutral components of the solution. The method is thus equally applicable to nonelectrolytic solutions.

The partial molar volume of component $j$ is given by

$$
V_{j} = ( \frac{\partial V}{\partial n_{j}} )_{Ti,\neq p,jn^{i}}, \tag{A.2}
$$

where $V$ is the volume of the solution and $n_{i}$ is the number of moles of component $i$ in the solution. The density of the solution is also given by

$$
\rho = \sum_{i=1}^{n}c_{i}M_{i} = \frac{1}{V} \sum_{i=1}^{n}n_{i}M_{i}, \tag{A.3}
$$

where $M_{i}$ is the molar mass of component $i$ and $n_{i} = c_{i}V$.

From equations A.2 and A.3, the partial molar volume of component $j$ is

$$
\begin{aligned}
V_{j} &= \frac{1}{\rho} \frac{\partial}{\partial n_{j}} \sum_{i=1}^{n}n_{i}M_{i} + (\sum_{i=1}^{n}n_{i}M_{i}) \frac{\partial(1/\rho)}{\partial n_{j}} \\
&= \frac{M_{j}}{\rho} - \frac{V}{\rho} \frac{\partial\rho}{\partial n_{j}} .
\end{aligned} \tag{A.4}
$$

From the density correlation A.1 we obtain

$$
\begin{aligned}
\frac{\partial\rho}{\partial n_{j}} &= \sum_{k=1}^{n-1} \frac{\partial\rho}{\partial c_{k}} \frac{\partial c_{k}}{\partial n_{j}} = \sum_{k=1}^{n-1} \frac{\partial\rho}{\partial c_{k}} \frac{\partial(n_{k}/V)}{\partial n_{j}} \\
&= \sum_{k=1}^{n-1} \frac{\partial\rho}{\partial c_{k}} ( \frac{1}{V} \frac{\partial n_{k}}{\partial n_{j}} - \frac{n_{k}}{V^{2}} \frac{\partial V}{\partial n_{j}} ) = \sum_{k=1}^{n-1} \frac{\partial\rho}{\partial c_{k}} ( \frac{\delta_{jk}}{V} - \frac{c_{k}}{V} V_{j}),
\end{aligned} \tag{A.5}
$$

where $\delta_{jk}$ is the Kronecker delta, $\delta_{jk} = 1$ for $j = k$, and $\delta_{jk} = 0$ for $j \neq k$.

Substitution of equation A.5 into equation A.4 yields

$$
V_{j} = \frac{M_{j}}{\rho} - \frac{1}{\rho} \sum_{k=1}^{n-1} \frac{\partial\rho}{\partial c_{k}} \delta_{jk} + \frac{V_{j}}{\rho} \sum_{k=1}^{n-1} c_{k} \frac{\partial\rho}{\partial c_{k}} . \tag{A.6}
$$

Solving for $V_{j}$, we obtain

$$
V_{j} = \frac{M_{j} - \sum_{k=1} \frac{\partial\rho}{\partial c_{k}} \delta_{jk}}{\rho - \sum^{n-1} c_{k}^{\partial\rho}} = \frac{M_{j} - \frac{\partial\rho}{\partial c_{j}} (1 - \delta_{jn})}{\rho - \sum^{n-1} c_{k}^{\partial\rho}} . \tag{A.7}
$$

In particular, for a single salt solution where the density is given by $\rho = \rho(c), c$ being the concentration of the salt, the partial molar volume of the electrolyte is

$$
V_{e} = \frac{M_{e} - \frac{d\rho}{dc}}{\rho - c \frac{d\rho}{dc}} , \tag{A.8}
$$

and the partial molar volume of the solvent is

$$
V_{0} = \frac{M_{0}}{\rho - c \frac{d\rho}{dc}} . \tag{A.9}
$$

If the density is a linear function of the concentration, the partial molar volumes of the electrolyte and the solvent are constant. Conversely, if the partial molar volume of one component is constant, the partial molar volume of the other component is also constant, and the density is a linear function of concentration.
