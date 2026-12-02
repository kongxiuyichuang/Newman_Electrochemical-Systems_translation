# Appendix C: Numerical Solution of Coupled, Ordinary Differential Equations

NUMERICAL SOLUTION OF COUPLED, ORDINARY DIFFERENTIAL EQUATIONS The mathematical modeling of physical phenomena usually finds expression in partial differential equations. Often these reduce to ordinary differential equations, either because only one independent variable is pertinent or because of the applicability of a special technique such as a similarity transformation or the method of separation of variables. The availability of digital computers and a generalized method of solution allows such problems to be treated without the drastic approximations frequently needed to obtain analytic solutions. The original problems are often nonlinear and involve several dependent variables, but by a proper linearization of such problems a convergent iteration scheme usually results, although convergence cannot generally be assured. We discuss here the errors involved in the finite-difference calculations, the linearization of nonlinear problems, the method of solving the linearized equations, and an example by two different methods. Since other, very different techniques (such as the Runge-Kutta method) work well with initial-value problems, attention is restricted here to boundary-value problems-that is, with boundary conditions at $x = 0$ and $x = L$ or $x = \infty$. The procedure used here has been found to be quite useful in a variety of problems, and it seems appropriate to report it[1,2] so that other workers can implement it with ease.

Boundary-value problems of interest in the present context arise, for example, in the following situations:

1. Mass transfer into a semi-infinite, stagnant medium (penetration model).

2. Mass transfer in a stagnant film or a porous solid, as encountered with heterogeneous catalysis or porous electrode.

3. Mass transfer in boundary layers possessing profiles similar in the distance along a surface. This can include both free and forced convection, and for large Schmidt numbers the similarity of the hydrodynamics ceases to be essential (see Sections 17.5 and 17.6).

4. Velocity distributions in self-similar boundary layers. (See, for example, the hydrodynamics of a rotating disk in Section 15.4.)

5. Distribution of charge and mass in diffuse, electric double layers.

6. Distributions of potential and of hole and electron concentrations in semiconductor electrodes.

The concentration distributions of several species may be coupled among themselves or with the velocity and temperature fields for a number of reasons.

1. The diffusion coefficients, viscosity, and other physical properties depend upon the composition, temperature, and pressure.

2. The interfacial velocity at the surface is related to the rate of mass transfer.

3. The species may be charged and interact with each other through the electric potential.

4. The components may be involved in heterogeneous or homogeneous reactions described by equilibrium or rate expressions.

5. For free convection, the fluid motion results from density differences created by nonuniform composition and temperature.

The calculation procedure was first generalized to an arbitrary number of coupled equations for treating the effect of ionic migration on limiting currents (see Chapter 19), where an arbitrary number of species may be involved.

## C.1 ERRORS IN FINITE-DIFFERENCE CALCULATIONS

In simulation, we frequently use finite-difference approximations to the governing differential equations. This necessarily involves an error, which, however, can be made smaller by using more mesh nodes, characterized by the mesh interval $h$ between nodes. For example, we can write, for a first derivative,

$$
\frac{dc_{i}}{dx} |_{j} = \frac{c_{i}(j + 1) - c_{i}(j - 1)}{2h} + O(h^{2}). \tag{C.1}
$$

Here the mesh points are at $x_{j}$, where $x_{j+1} - x_{j} = h$. By using a central difference, the error is of order $h^{2}$. This can be a test of our computer program; a calculated overall or local answer should yield a straight line when plotted against $h^{2}$ on linear scales. Using successively smaller values of $h$ permits us to extrapolate to the correct answer.

To obtain the error order, expand the unknown, $c_{i}$, in a Taylor series around the mesh point $j$. Express $c_{i}(j + 1)$ and $c_{i}(j - 1)$ in terms of this series. Eliminate the value of $c_{i}(j)$ between the two equations and divide by 2h.

For a first-order differential equation, jagged results are obtained when a central difference is used because, in a sense, adjacent points are not connected to each other; in the calculation the point $j - 1$ is connected to the point at $j + 1$. However, the use of a backward (or forward) difference yields an error of order $h$:

|

$$
\frac{dc_{i}}{dx} |_{j} = \frac{c_{i}(j) - c_{i}(j - 1)}{h} + O(h). \tag{C.2}
$$

At small values of $h$, this error is larger than an error of $O(h^{2})$.

The situation can be redeemed by instead writing the equation half-way between mesh points:

$$
\frac{dc_{i}}{dx} |_{j-1/2} = \frac{c_{i}(j) - c_{i}(j - 1)}{h} + O(h^{2}). \tag{C.3}
$$

Practically, this means that any other terms in the equation must also be evaluated at this half-mesh point. For example, since $D_{i}(j - 1/2) \approx [D_{i}(j) + D_{i}(j -$ 1)]/2,

$$
D_{i} \frac{dc_{i}}{dx} |_{j-1/2} = \frac{D_{i}(j) + D_{i}(j - 1)}{2} \frac{c_{i}(j) - c_{i}(j - 1)}{h} + O(h^{2}). \tag{C.4}
$$

For second-order differential equations, central differences are appropriate:

$$
\frac{d^{2}c_{i}}{dx^{2}} |_{j} = \frac{c_{i}(j + 1) + c_{i}(j - 1) - 2c_{i}(j)}{h^{2}} + O(h^{2}). \tag{C.5}
$$

Remember that these equations and their error orders can be verified by expanding quantities in Taylor series about the appropriate point.

There is another forward-difference formula for first derivatives:

$$
\frac{dc_{i}}{dx} |_{j} = - \frac{c_{i}(j + 2) - 4c_{i}(j + 1) + 3c_{i}(j)}{2h} + O(h^{2}). \tag{C.6}
$$

This is useful for expressing boundary conditions involving a derivative while still fitting it into the BAND structure. A similar backward-difference formula is useful when the derivative occurs at the right side of the domain:

$$
\frac{dc_{i}}{dx} |_{j} = \frac{c_{i}(j - 2) - 4c_{i}(j - 1) + 3c_{i}(j)}{2h} + O(h^{2}). \tag{C.7}
$$

Internal boundaries between different regions, such as between a negative porous electrode and a separator, can also be handled with the usual tridiagonal BAND structure by writing a material balance for the half-element on each side of the boundary and then adding them together. Accuracy to order $h^{2}$ can still be achieved by this control-volume approach.

Another approach to handling boundary conditions at the left or right side of a region is to use an image point, which is outside the region by a distance $h$. Accuracy to order $h^{2}$ is achieved by programming the governing equations at the real boundary point, as at interior points, and programming the derivative boundary condition with a central difference, using the image point and the point just inside the region. This equation is stored at the image point and requires use of the X or Y array (see equation C.16 or C.26). In effect, the unknown at the imaginary point is eliminated between these two equations.

For third- and fourth-order differential equations, it is usually convenient to define an auxiliary variable, such as $c_{k} = c_{i}^{''}$, and treat instead coupled first- or second-order equations.

A computer carries a limited number of significant figures, leading to a so-called round-off (truncation) error. Taking derivatives leads to a loss of significant figures, and this is aggravated by using a smaller mesh interval $h$ and more mesh points. Consequently, finite-difference and round-off errors work in opposite directions, one being larger at large $h$ and the other at small $h$. The user should be aware of the limitations of the computer and not push the calculations to too small a value of $h$ in a quest for very accurate results.

Another possible source of errors is convergence over nonlinearities, where the finite-difference equations are not completely satisfied. Such errors can be made as small as wished, particularly by using a method with quadratic convergence characteristics. Here, the error on the kth iteration is proportional to the square of that at the ($k -$ 1)th iteration (after these errors become small). This means that the number of correct significant figures doubles with each iteration. See the next section for more detailed discussion of how to achieve quadratic convergence.

A final source of error may be time stepping. This can have similar principles to finite-difference errors, with the time step $\Delta t$ playing the role of the mesh interval $h$. For example, one can regard battery simulation to involve coupled differential equations in distance, where what is to be solved at time $t$ looks like ordinary differential equations except that there is a dependence on the (now known) answers at $t - \Delta t$.

## C.2 CONVERGENCE OVER NONLINEARITIES

The Newton-Raphson method is frequently applied to a nonlinear governing equation with one unknown, $c$. Seek the solution of

$$
g(c) = 0. \tag{C.8}
$$

Let $c^\circ$ be an initial guess, and expand the function in a Taylor series about this point:

$$
g(c) = g(c^\circ) + \frac{dg}{dc} |_{^\circ}(c - c^\circ) + · · ·. \tag{C.9}
$$

Let $\Delta c = c - c^\circ$, and call this a change variable. As an approximation, neglect higher (quadratic, cubic, etc.) terms and set the result to zero:

$$
\Delta c = - \frac{g(c^\circ)}{dg/dc ^\circ} . \tag{C.10}
$$

Successive approximation, by setting $c^\circ$ to the old value of $c^\circ$ plus $\Delta c$, yields quadratic convergence.

This method can be extended to several unknowns. A multidimensional Taylor series is now used, and a matrix inversion is needed to obtain values of $\Delta c_{k}$. In finite-difference calculations, we are likely to be concerned with a more general problem of the form

$$
g_{i}(C_{k,j},C_{k,j+1},C_{k,j-1}) = 0, i = 1ton, j = 1tonj, k = 1ton. \tag{C.11}
$$

We consider a number $n$ of unknowns $C_{k}$ designated by the subscript $k$ and defined at the mesh points $j$ by means of $n$ governing equations $g_{i} = 0$, each of which can contain all the unknowns and is defined at all the mesh points.

Again, each equation is expanded in a multidimensional Taylor series around $C_{k}^\circ_{,j}$, terms beyond the linear are dropped, and the result is set equal to zero:

$$
0 = g_{i}^\circ_{,j} + \sum_{k} \frac{\partial g_{i,j}}{\partial C_{k,j-1}} |_{^\circ}\Delta C_{k,j-1} + \sum_{k} \frac{\partial g_{i,j}}{\partial C_{k,j}} |_{^\circ}\Delta C_{k,j} + \sum_{k} \frac{\partial g_{i,j}}{\partial C_{k,j-1}} |_{^\circ}\Delta C_{k,j+1} \tag{C.12}
$$

This can be written in the general form

$$
\sum_{k}A_{i}^\circ_{,k}\Delta C_{k,j-1} + B^\circ_{i,k}\Delta C_{k,j} + D^\circ_{i,k}\Delta C_{k,j+1} = g^\circ_{i,j}, \tag{C.13}
$$

where $^\circ$ | $^\circ$ | $^\circ$ |

$$
A_{i}^\circ_{,k} = - \frac{\partial g_{i,j}}{\partial C_{k,j-1}} |_{^\circ}, B^\circ_{i,k} = - \frac{\partial g_{i,j}}{\partial C_{k,j}} |_{^\circ}, D^\circ_{i,k} = - \frac{\partial g_{i,j}}{\partial C_{k,j-1}} |_{^\circ}. \tag{C.14}
$$

Equation C.13 is still a matrix equation to solve for $\Delta C_{k,j}$, but all $j$ must be considered at once. This is a tridiagonal matrix with respect to $j$:

B(1) D(1) A(2) B(2) D(2) A(3) B(3) D(3) 0 $\cdot$ ( ) $\Delta$ C $= G$, $\cdot$ $\cdot$ $0\,\text{A}$(nj $- 1$) B(nj $- 1$) D(nj $- 1$) A(nj) B(nj) where $G_{i} = g^\circ_{i,j}$; A, $B$, and $D$ represent ($n \times n$) submatrices embedded in an otherwise zero matrix; $G$ and $\Delta$ C are $n \times$ nj matrices. The A, $B$, C tridiagonal matrix shown above is ($n \times$ nj) $\times (n \times$ nj) if we count all the subarrays as $n \times n$. One wants to use an efficient matrix-inversion routine that takes advantage of the many zero elements. This routine, BAND(j), is described in more detail in the next section. One has here a convenient tool for handling coupled nonlinear differential equations, covering a variety of interesting problems.

To get a little more generality, terms at $j + 2$ and $j - 2$ are added at the ends to facilitate handling boundary conditions with derivatives.

$B D$ X A $B D$ A $B D$ 0 $\cdot$ ( ) $\Delta$ C $= G$, $\cdot$ $\cdot$ $0\,\text{A}$ $B D$ Y A $B$ where $^\circ$ | $^\circ$ |

$$
X^\circ_{i,k} = - \frac{\partial g_{i,j}}{\partial C_{k,j+2}} |_{^\circ} and Y^\circ_{i,k} = - \frac{\partial g_{i,j}}{\partial C_{k,j-2}} |_{^\circ}. \tag{C.15}
$$

## C.3 SOLUTION OF COUPLED, LINEAR, DIFFERENCE EQUATIONS

This section details the algorithm for solving for the unknowns. Because change variables $\Delta C_{k}$ do not need to be used, the program was written to solve a matrix equation where $G_{i}$ need not be zero when the program converges. Hence, the notation here uses $C_{k}$ instead of $\Delta C_{k}$ as the unknown.

The method is to start solving for the unknowns from left to right, but doing this requires a more complicated system because the values at $j + 1$ are not yet known. To handle this difficulty, the unknowns are expressed in terms of trial values $\xi_{k}(j)$ and a matrix $E$ that will allow later back substitution. This form is contained in equations (C.17, C.22), although the former requires an additional $x$ array to handle the X array. When reaching the right (nj) mesh point, there is enough information to calculate the unknowns $C_{k}(nj)$. Finally, one goes back through the system, from right to left, making back substitutions according to equation C.22 and lastly equation C.17. This procedure is elaborated upon below.

At $j = 1$, the equations are

$$
\sum_{k=1}^{n}B_{i,k}(1)C_{k}(1) + D_{i,k}(1)C_{k}(2) + X_{i,k}C_{k}(3) = G_{i}(1). \tag{C.16}
$$

There is no point for $j = 0$, so $A_{i,k}$ does not appear. However, in order to allow for the treatment of complex boundary conditions, the third term involving the unknowns at $j = 3$ has been added. For $j = 1$, let $C_{k}(j)$ take the form

$$
C_{k}(1) = \xi_{k}(1) + \sum_{l=1}^{n}E_{k,l}(1)C_{l}(2) + x_{k,l}C_{l}(3). \tag{C.17}
$$

The term in $x$ permits the term in X in equation C.16 to be handled. Substitution into equation C.16 shows that $\xi_{k}, E_{k,l}$, and $x_{k,l}$ satisfy the equations

$$
\sum_{k=1}^{n}B_{i,k}(1)\xi_{k}(1) = G_{i}(1), \tag{C.18}
$$

$$
\sum_{k=1}^{n}B_{i,k}(1)E_{k,l}(1) = -D_{i,l}(1), \tag{C.19}
$$

$$
\sum_{k=1}^{n}B_{i,k}(1)x_{k,l}(1) = -X_{i,l}, \tag{C.20}
$$

which all have the same matrix of coefficients $B_{i,k}$ and which can be readily solved.

For the intermediate points, the governing equations are

$$
\sum_{k=1}^{n}A_{i,k}(j)C_{k}(j - 1) + B_{i,k}(j)C_{k}(j) + D_{i,k}(j)C_{k}(j + 1) = G_{i}(j). \tag{C.21}
$$

For the intermediate points, except $j =$ nj, the unknowns $C_{k}$ assume the form

$$
C_{k}(j) = \xi_{k}(j) + \sum_{l=1}^{n}E_{k,l}(j)C_{l}(j + 1), \tag{C.22}
$$

a little simpler than equation C.17. Substitution of equation C.22 into equation C.21 to eliminate first $C_{k}(j - 1)$ and then $C_{k}(j)$ and setting the remaining coefficient of each $C_{k}(j + 1)$ equal to zero yield a set of equations for the determination of $\xi_{k}$ and $E_{k,l}$:

$$
\sum_{k=1}^{n}b_{i,k}(j)\xi_{k}(j) = G_{i}(j) - \sum_{l=1}^{n}A_{i,l}(j)\xi_{l}(j - 1), \tag{C.23}
$$

$$
\sum_{k=1}^{n}b_{i,k}(j)E_{k,m}(j) = -D_{i,m}(j), \tag{C.24}
$$

where

$$
b_{i,k}(j) = B_{i,k}(j) + \sum_{l=1}^{n}A_{i,l}(j)E_{l,k}(j - 1). \tag{C.25}
$$

The solution of these linear equations at each point $j$ is again straightforward, but the point at $j - 1$ must be calculated first, since $\xi_{k}(j - 1)$ appears on the right side of equation C.23 and $E_{k,l}(j - 1)$ appears in the matrix of coefficients $b_{i,k}$. The equations for $j = 2$ actually take a slightly different form since equation C.17 should be used instead of equation C.22 to eliminate $C_{k}(1)$ from equation C.21.

Finally, for $j =$ nj, one has

$$
\sum_{k=1}^{n}Y_{i,k}C_{k}(j - 2) + A_{i,k}(j)C_{k}(j - 1) + B_{i,k}(j)C_{k}(j) = G_{i}(j), \tag{C.26}
$$

where the coefficients $Y_{i,k}$ again allow the introduction of derivative boundary conditions at the upper limit ($x = L$) of the domain of interest, in the same way that the coefficients $X_{i,k}$ do at $x = 0$. If $C_{k}(j - 2)$ and $C_{k}(j - 1)$ are eliminated by means of equation C.22, then the values of $C_{k}(nj)$ can be determined from the resulting equations:

$$
\sum_{k=1}^{n}b_{i,k}(j)C_{k}(j) = G_{i}(j) - \sum_{l=1}^{n}Y_{i,l}\xi_{l}(j - 2) - \sum_{l=1}^{n}a_{i,l}(j)\xi_{l}(j - 1), \tag{C.27}
$$

where

$$
\begin{aligned}
a_{i,l}(j) &= A_{i,l}(j) + \sum_{m=1}^{n} Y_{i,m}E_{m,l}(j - 2) \\
b_{i,k}(j) &= B_{i,k}(j) + \sum_{l=1}^{n}a_{i,l}(j)E_{l,k}(j - 1).
\end{aligned} \tag{C.28}
$$

Having in hand values for $C_{k}(j)$ for $j =$ nj, one is now in a position to determine $C_{k}(j)$ in reverse order in $j$ from equation C.22 and finally to determine $C_{k}(1)$ from equation C.17. Such repetitive calculations are, of course, intended to be carried out with a digital computer.

Because the boundary-value problem involves boundary conditions at both $x = 0$ and $x = L$, it is not possible to start at either end and obtain final values of the unknowns; this is possible only for initial-value problems. Instead, BAND makes two passes through the domain of interest, in opposite directions. In equation C.22, $E_{k,l}$ allows the effects of the boundary conditions at $x = L$ to be propagated back through the domain, the effect not being realized until the back substitution is complete.

## C.4 PROGRAM FOR COUPLED, LINEAR DIFFERENCE EQUATIONS

All the steps for solving coupled, linear difference equations have been given above. However, to program these complicated steps is a bit tricky, and it is easy to make a mistake. Consequently, we give here subroutines, written in Fortran 77, for implementing the solution method. To solve a problem, one then only needs to write a main program that supplies values of A, $B, D$, and $G$ appropriate to that problem. Remember that $G$ represents the governing equations and A, $B$, and $D$ are derivatives according to equations C.14. An example of a main program that uses these subroutines is given in the next section.

To save storage space, the arrays A, $B, D$, and $G$ are to be supplied by the main program for each value of $j$, and the subroutine BAND(J) is to be called for each value of $j$. The values of X are to be supplied for $j = 1$, and the values of Y are to be supplied for $j =$ nj. The values of X are not to be disturbed for any intermediate calculations between $j = 1$ and $j =$ nj. The dimensions have been selected for $n = 6$, the number of unknown variables at each mesh point, and nj $= 402$, the number of mesh points including image points, if any. These can be changed appropriately for a particular problem. The second dimension of the $D$ array is to be 2n $+ 1$, to accommodate the 2n $+ 1$ unknowns represented in equations C.18, C.19, and C.20, although values need to be supplied only for the original $n$ by $n$ array. The second dimension of the $E$ array is $n + 1$ since $\xi_{k}$ is stored there.

The subroutine MATINV is used to solve the linear equations C.19, C.23, C.24, and C.27, which arise at each value of $j$. If, at any value of $j$, the determinant of the matrix of these equations is found to be zero, this fact is reported in the output. This usually indicates that all the equations have not been programmed or that they are not all independent. It can also indicate that the equations for $j = 1$ are not sufficient to determine the image points, although the equations for $j = 1$ and $j = 2$ would be sufficient to determine both the boundary point and the image point. In rare instances, it may indicate that the trial solution is inadequate and gives a zero determinant.

SUBROUTINE MATINV (N,M,DETERM) IMPLICIT REAL*8(A-H,O-Z) COMMON A(6,6),B(6,6),C(6,402),D(6,13) DIMENSION ID(6) $DETERM=1.0$ DO 1 $I=1,N$ 1 $ID(I)=0$ DO 18 $NN=1,N$ $BMAX=1.1$ DO 6 $1=1,N$ IF(ID(I).NE.0) GO TO 6 $BNEXT=0.0$ $BTRY=0.0$ DO $5\,\text{J}$=1,N IF(ID(J).NE.0) GO TO 5 IF(DABS(B(I,J)).LE.BNEXT) GO TO 5 $BNEXT=DABS(B(I,J))$ IF(BNEXT.LE.BTRY) GO TO 5 $BNEXT=BTRY$ $BTRY=DABS(B(I,J))$ $JC=J$ 5 CONTINUE IF(BNEXT.GE.BMAX*BTRY) GO TO 6 $BMAX=BNEXT/BTRY$ $IROW=I$ $JCOL=JC$ 6 CONTINUE IF(ID(JC).EQ.O) GO TO 8 $DETERM=0.0$ RETURN 8 $ID(JCOL)=1$ IF(JCOL.EQ.IROW) GO TO 12 DO $10\,\text{J}$=1,N $SAVE=B(IROW$, J) $B(IROW,J)=B(JCOL,J)$ 10 $B(JCOL,J)=SAVE$ DO $11\,\text{K}$=1,M $SAVE=D(IROW,K)$ $D(IROW,K)=D(JCOL,K)$ 11 $D(JCOL,K)=SAVE$ $12\,\text{F}$=1.0/B(JCOL,JCOL) DO $13\,\text{J}$=1,N 13 $B(JCOL,J)=B(JCOL,J)*F$ DO $14\,\text{K}$=1,M 14 $D(JCOL,K)=D(JCOL,K)*F$ DO 18 $I=1,N$ IF(I.EQ.JCOL) GO TO 18 $F=B(I,JCOL)$ DO $16\,\text{J}$=1,N 16 $B(I,J)=B(I,J)-F*B(JCOL,J)$ DO $17\,\text{K}$=1,M 17 $D(I,K)=D(I,K)-F*D(JCOL,K)$ 18 CONTINUE RETURN END Experience suggests that there are distinct advantages in solving for the change variables $\Delta c_{k}$, as developed in Section C.2. Some advantages of this procedure are:

1. The right side of the equation, which becomes $G_{i}(j)$, has a simple relationship to the original equation, thereby facilitating the checking of the computer program.

2. $G_{i}(j)$ will vanish when the iteration process converges. This provides a clear convergence criterion and ensures that if an answer is obtained it is correct, if $G_{i}(j)$ has been programmed correctly, even if $A_{i,k}, B_{i,k}$, and $D_{i,k}$ are in error. This iteration procedure might even help with the inversion of certain linear equations.

3. $A_{i,k}, B_{i,k}$, and $D_{i,k}$ can be calculated with greater ease because of the relationships represented by equation C.14. This can help obtain an analytic form for the coefficients because they are derivatives of $G_{i}(j)$, which is itself related back to the original equation. Furthermore, one can develop an AUTOBAND program in which the coefficients are calculated by numerical derivatives. This greatly speeds the programming, but there are two difficulties. The increment used for the numerical derivatives can lead to errors if it is too small, because of round-off error, or if it is too large, because it yields a poor approximation to the derivative. (See, however, item 2.) The numerical derivative must also be evaluated many times, and this significantly increases the computation time.

A sample of such an AUTOBAND program is given below. This is stated as a subroutine that would be called by a main program, and it succeeds in providing the information necessary for BAND by repeatedly calling the subroutine EQN(J,EQ,JP,K,DC), which in turn evaluates the governing equations (EQ(I)), written so as to equal zero when the correct answer has been obtained, with unknown C(K,JP) incremented by an amount DC.

SUBROUTINE AUTOBAND IMPLICIT REAL*8 (A-H,O-Z) DIMENSION CC(6,402),DC(6),EQ(6) COMMON A(6,6),B(6,6),C(6,402),D(6,13),G(6),X(6,6),Y(6,6),N,NJ $JCOUNT=0$ $DC(1)=2.E-7$ $DC(2)=0.00002$ $DC(4)=0.01*DABS(AMP)$ IF(DC(4).LT.1.d-5) $DC(4)=1.d-5$ $DC(3)=DC(4)/0.1$ $DC(5)=0.00001$ $DC(6)=0.00002$ 7 $JCOUNT=JCOUNT+1$ DO $8\,\text{J}$=1,NJ DO 8 $I=1,N$ 8 $CC(I,J)=C(I,J)$ $J=0$ DO 9 $I=1,N$ DO $9\,\text{K}$=1,N $Y(I,K)=0.0D0$ 9 $X(I,K)=0.0D0$ $10\,\text{J}$=J+1 DO 11 $I=1,N$ $G(I)=0.0D0$ DO $11\,\text{K}$=1,N $A(I,K)=0.0D0$ $B(I,K)=0.0D0$ 11 $D(I,K)=0.0D0$ CALL EQN(J,EQ,1,1,0.0D0) $G(1)=EQ(1)$ $G(2)=EQ(2)$ $G(3)=EQ(3)$ $G(4)=EQ(4)$ $G(5)=EQ(5)$ $G(6)=EQ(6)$ DO $20\,\text{K}$=1,N CALL EQN(J,EQ,J,K,DC(K)) DO 12 $I=1,N$ 12 $B(I,K)=-(EQ(I)-G(I))/DC(K)$ IF(J.EQ.l) GO TO 14 CALL EQN(J,EQ,J-l,K,DC(K)) DO 13 $I=1,N$ $13\,\text{A}$(I,K)=-(EQ(I)-G(I))/DC(K) 14 IF(J.EQ.NJ) GO TO 16 CALL EQN(J,EQ,J+1,K,DC(K)) DO 15 $I=1,N$ 15 $D(I,K)=-(EQ(I)-G(I))/DC(K)$ 16 IF(J.NE.1) GO TO 18 CALL EQN(J,EQ,J+2,K,DC(K)) DO 17 $I=1,N$ 17 $X(I,K)=-(EQ(I)-G(I))/DC(K)$ 18 IF(J.NE.NJ) GO TO 20 CALL EQN(J,EQ,J-2,K,DC(K)) DO 19 $I=1,N$ 19 $Y(I,K)=-(EQ(I)-G(I))/DC(K)$ 20 CONTINUE CALL BAND(J) IF(J.LT.NJ) GO TO 10 DO $21\,\text{J}$=1,NJ IF(C(1,J).LT.-0.99*CC(1,J)) $C(1,J)=-0.99*CC(1,J)$ IF(C(N,J).GT.0.05) $C(N,J)=0.05$ IF(C(N,J).LT.-0.05) $C(N,J)=-0.05$ DO 21 $1=1,N$ $21\,\text{C}$(I,J)=CC(I,J)+C(I,J) IF(JCOUNT.GT.1l) GO TO 22 IF(DABS(C(N,NJ)-CC(N,NJ)).GT.1.0D-11*DABS(CC(N,NJ))) GO TO 7 IF(DABS(C(1,NJ)-CC(1,NJ)).GT.1.OD-11*DABS(CC(1,NJ))) GO TO 7 22 RETURN END SUBROUTINE EQN(J,EQ,JP,K,DC) IMPLICIT REAL*8 (A-H.O-Z) COMMON A(6,6),B(6,6),C(6,402),D(6,13),G(6),X(6,6),Y(6,6),N,NJ DIMENSION EQ(6) $CSAVE=C(K,JP)$ $C(K,JP)=C(K,JP)+DC$ C EQUATION 1 . . .

1 $EQ(1)=0.0$ ! insert appropriate equation here C EQUATION 2 . . .

2 $EQ(2)=0.0$ ! insert appropriate equation here C EQUATION 3 . . .

3 $EQ(3)=0.0$ ! insert appropriate equation here C EQUATION 4 . . .

4 $EQ(4)=0.0$ ! insert appropriate equation here C and similarly for the other equations.

$C(K,JP)=CSAVE$ RETURN END

## C.5 PROGRAM FOR THE EFFECT OF IONIC MIGRATION ON LIMITING CURRENTS

This program gives an example of the use of the subroutines presented earlier to solve a particular problem, that of the effect of ionic migration on limiting currents (see Chapter 19). Each iteration begins at statement 5 and involves setting up the coefficients A, $B, D$, and $G$ for each value of $j$ followed by calling subroutine BAND(J) for each value of $j$. In the program, U(I) is proportional to $z_{i}u_{i}$, and the electric potential is the nth unknown variable, the other unknowns being the $n - 1$ species concentrations. MODE is 1 for a Nernst stagnant diffusion layer, 2 for a growing mercury drop or unsteady diffusion into a stagnant fluid, and 3 for a rotating disk. The mesh size is $H$, and CR0 is the concentration of the reactant at the electrode (equal to zero at the limiting current). For cases below the limiting current, the concentration overpotential is also calculated according to the dilute solution development in Section 20.1 (see equation 20.7).

![Figure C.1: BANDmap for migration program set up for oxygen reduction from a solution of NaCl. An alternative would be to use bulk boundary conditions only for the first four equations (for the potential and three concentrations) and to let one ion concentration in the bulk, say Cl-, to be determined by electroneutrality.](images/Figure_C_1.png)

The heart and core of the program lies between the dashed lines, and the really important statements, which define values of $G$, are underlined. This program is written with change variables $\Delta C_{k}$. You can follow the various values of $j$ and equation numbers $i$ which determine which equations or boundary conditions are specified.

Figure C.1 gives a BANDmap. This is an aid that shows explicitly what equations are being solved and how they fit in with the boundary equations. Here there is a material-balance equation for each solute species (equation 19.4 for the rotating disk and other boundary-layer flows, 19.9 for the growing mercury drop and other transient or penetration-type problems, or 19.12 for the Nernst stagnant diffusion layer and other quasi-potential problems), and electroneutrality (equation 16.3) constitutes the last equation so that the number of equations agrees with the number of unknowns. Equation 19.5 states the boundary conditions in the bulk solution. Equation 19.8 sets the concentration of the limiting reactant at the electrode, and equation 19.7 relates the flux densities at the electrode of the other species to that of the limiting reactant.

C PROGRAM MIGR IMPLICIT REAL*8 (A-H,O-Z) COMMON A(6,6),B(6,6),C(6,402),D(6,13),G(6),X(6,6),Y(6,6),N,NJ C Program for effect of migration on limiting current DIMENSION U(6),V(402),DIF(6),Z(6),S(6),CIN(6),REF(6),cold(6,402) 102 FORMAT (4F8.4.A6) 103 FORMAT (/4H $NJ=,I4,5H, H=,F6.4//34H$ SPECIES $U$ DIF $Z$ $1\,\text{S}$/(1X,A6,2X,F8.3,F8.5,2F5.1)) 106 FORMAT (28H ROTATING DISK, $Sc**(-1/3)=,F7.4$) 109 FORMAT (27X.F10.6/(1X,A6,2X, 2E12.5)) 110 FORMAT (/35H SPECIES CINF CZERO AMP) 111 FORMAT ($8X,’ETA=’,F9.4,’$ mV, $ETA0=’,F9.4,’$ mV’) 112 FORMAT (5f12.8) 113 FORMAT ( 6H $AMP2=,F10.6,5X,2HV=,F10.6,2X,7HJC0UNT=,I4$) $F = 0.96487$ $FRT=96487.0/8.3143/298.15$ $AA=0.51023262$ ! constant a for flow to a rotating disk $BB=-0.61592201$ ! constant $b$ for flow to a rotating disk C $N$ is the number of unknowns $=$ number of species $+ 1$ C CR0 is thev concentration of the limiting reactant at the electrode.

99 READ *, N,CR0 IF(N.LE.0) STOP C IR is the number of the limiting reactant.

$IR=N-1$ $NM1=N-1$ C D(I) is multiplied by 1.E5 before reading as DIF(I). C Equivalent ionic conductances (with a sign) are read as C U(I). These must be divided by $F$ to get z(i)u(i)F. C We divide by F/1.E5 so that the correct ratio of U(I)/DIF(I) C will be maintained. Then C(N,J) $=$ PHI will be in volts.

READ 102, ($U(I),DIF(I),Z(I),S(I),REF(I),I=1,NM1$) $DIFMAX=0.0$ DO 98 $1=1,NM1$ IF(DIF(I).GT.DIFMAX) $DIFMAX=DIF(I)$ 98 U(I) $=$ U(I)/F C Scm3 is the Schmidt number to the -1/3 power. A zero value C corresponds to the infinite-Schmidt-number approximation.

READ *, MODE,NJ,Scm3 if(mode.eq.1) then $CONST=0.0$ PRINT *, ’ Nernst stagnant diffusion layer’ $AMPD=1.0$ $XIMAX=1.0$ elseif(mode.eq.2) then $CONST= 2.0$ PRINT *, ’ growing drop or plane electrode’ $AMPD=1.128379167$ $XIMAX=3.3*(DIFMAX/DIF(IR))**0.5$ elseif(mode.eq.3) then $CONST= 3.0$ PRINT 106, Scm3 ! rotating disk $AMPD=1.119846522$ ! 1/GAMMA(4/3) $XIMAX=2.0*(DIFMAX/DIF(IR))**(1.0/3.0)$ endif $H=$ XIMAX/dble(NJ-1) PRINT 103, $NJ,H,(REF(I),U(I)*F,DIF(I),2(1),S(I),I=1,NM1)$ PRINT 110 96 READ *, ($CIN(I),I=1,NM1$) ! concentrations in the bulk $CIN(N)=0.0$ ! potential in the bulk IF(CIN(1).LT.0.0) GO TO 99 DO $4\,\text{J}$=1,NJ $V(J)=CONST*H*dble(NJ-J)*DIF(IR)$ C ZE is zeta in the Von Karman transformation for the C rotating disk, see section 15.4.

$ZE=H*dble(NJ-J)*(3./AA)**(1./3.)*Scm3$ IF(MODE.EQ.3) $V(J)=V(J)*H*dble(NJ-J)$ 1*(1.0-ZE/AA*(1./3.+BB/6.*ZE+(BB*ZE)**2/30.

1+AA*ZE**3/180.-(1.-4.*AA*BB)*ZE**4/1260.))

$C(IR,J)=$ CR0 $+$ (CIN(IR) -CR0)*dble(NJ-J)/dble(NJ-1) $C(N,J)= 0.0$ ! initialization DO 4 $I=1,NM1$ 4 IF(I.NE.IR) $C(I,J)=$ CIN(I) $JCOUNT=0$ $AMP=0.0$ 5 $JCOUNT=JCOUNT+1$ $J=0$ DO 6 $I=1,N$ DO $6\,\text{K}$=1,N $Y(I,K)=0.0$ 6 $X(I,K)=0.0$ $7\,\text{J}$=J+1 DO 8 $1=1,N$ $G(I)=0.0$ $cold(i,j)=c(i,j)$ DO $8\,\text{K}$=1,N $A(I,K)=0.0$ $B(I,K)=0.0$ 8 $D(I,K)=0.0$ -------------------------------------------------------------------if(j.eq.1) then C Boundary condition away from electrode DO 9 $I=1,N$ $G(I)=$ CIN(I)-c(i,j) 9 $B(I,I)=1.0$ else C Electroneutrality DO $11\,\text{K}$=1,NM1 $g(n)=g(n)-z(k)*c(k,j)$ 11 $B(N,K)=$ Z(K) if(j.lt.nj) then C Material balance at an interior point DO 12 $I=1,NM1$ $PP=$ U(I)/DIF(I)*(C(N,J+1)-C(N,J-1))/2.0 $PPP=$ U(I)/DIF(I)*(C(N,J+1)+C(N,J-1)-2.0*C(N,J)) $CP=$ (C(I,J+1) $-$ C(I,J-1))/2.0 $G(I)=$ PPP*C(I,J) $+$ PP*CP $-$ H*V(J)/DIF(I)*CP %+c(i,i+1)+c(i,i-1)-2.0*c(i,j) $A(I,I)= - 1.0 +$ PP/2.0 $-$ H*V(J)/2.0/DIF(I) $B(I,I)= 2.0 -$ PPP $D(I,I)= - 1.0 -$ PP/2.0 $+$ H*V(J)/2.0/DIF(I) $A(I,N)=$ U(I)/DIF(I)*(CP/2.0 $-$ C(I,J)) $B(I,N)=$ 2.0*U(I)/DIF(I)*C(I,J) 12 $D(I,N)= -$ U(I)/DIF(I)*(CP/2.0 $+$ C(I,J)) elseif(j.eq.nj) then C Boundary condition at electrode. C Each flux is related to the flux of the principal reactant C for a single electrode reaction.

DO 14 $I=1,NM1$ IF(I.EQ.IR) GO TO 14 $Q=S(I)*DIF(IR)/S(IR)/DIF(I)$ $Q2=(S(I)/S(IR)*U(IR)*CR0-U(I)*C(I,NJ))/DIF(I)$ $PP=U(I)/DIF(I)*(3.0*C(N,J)-4.0*C(N,J-1)+C(N,J-2))$ $G(I)=Q*(3.0*c(ir,j)-4.0*c(ir,j-1)+c(ir,j-2))$ %+Q2*(3.0*c(n,j)-4.0*c(n,j-1)+c(n,j-2)) %-(3.0*c(i,j)-4.0*c(i,j-l)+c(i,j-2)) $Y(I,IR)=-Q$ $A(I,IR)=4.0*Q$ $B(I,IR)=-3.0*Q$ $Y(I,N)=-Q2$ $A(I,N)=4.0*Q2$ $B(I,N)=-3.0*Q2$ $Y(I,I)=1.0$ $A(I,I)=-4.0$ $B(I,I)=3.0+PP$ 14 continue $G(IR)=CR0-c(ir,j)$ ! Set concentration of principal reactant.

$B(IR,IR)=1.0$ endif endif CALL BAND(J) if(j.lt.nj) go to 7 do $i=1,n$ do $j=1,nj$ $c(i,j)=cold(i,j)+c(i,j)$ ! add corrections enddo enddo -------------------------------------------------------------------$AMPO=AMP$ $I=IR$ $j=nj$ $CP=(2.5*C(I,J)-4.8*C(I,J-1)+3.6*C(I,J-2)-1.6*C(I,J-3)+0.3*C(I,J-4)$ 1)/1.2/H $PP=(2.5*C(N,J)-4.8*C(N,J-1)+3.6*C(N,J-2)-1.6*C(N,J-3)+0.3*C(N,J-4)$ 1)/1.2/H $AMP=-H*(U(I)*CR0*PP/DIF(I)+CP)/(CIN(I)-CR0)/AMPD$ if(dabs(amp-ampo).gt.1.e-5*dabs(amp). and. JCOUNT.le.10) go to 5 if(dabs(amp-ampo).gt.1.e-5*dabs(amp)) :PRINT *, ’ The next run did not converge’ PRINT 109, $AMP,(REF(I),C(I,1),C(I,NJ),I=1,NM1)$ $c$ print 112, ($h*(nj-j),(c(i,j),i=1,nm1),j=nj,1,-1$) IF(CR0.EQ.0.0) GO TO 96 C Calculation of concentration overpotential.

$AN=0.0$ $ETAO=0.0$ $CAPINF=0.0$ DO 16 $I=1,NM1$ $AN=AN-S(I)*Z(I)$ IF(S(I).EQ.0.0 .OR. CIN(I).EQ.0.0) GO TO 16 $ETA0=ETA0+S(I)*DLOG(CIN(I)/C(I,NJ))$ 16 $CAPINF=CAPINF+Z(I)*U(I)*CIN(I)$ $ETA0=ETA0/AN/FRT*1000.0$ $ETA=-AN/S(IR)*AMP/CAPINF*DIF(IR)*(CIN(IR)-CR0)*XIMAX*AMPD$ $ETA=(ETA+C(N,NJ)-C(N,1))*1000.0 +$ ETA0 PRINT 111, ETA,ETA0 GO TO 96 END A sample data file follows:

5 0 ! $N$, CR0 -197.600 5.26000 -1.00000-4.00000 OH- !U(I), DIF(I), Z(I), REF(I) -76.340 2.03200 -1.00000 0.00000 Cl50.110 1.33400 1.00000 0.00000 Na+ 0.000 2.00000 0.00000 1.00000 O2 3 101 0.032 ! MODE, NJ, Scm3 0.0 1.0 1.0 2.E-4 ! CIN (I) for $I = 1$ to NM1 -1.0 0.0 0.0 0.0 ! another set of bulk composition (or not) -5 0 0.0 ! another problem (or not)

## C.6 SECOND EXAMPLE: MULTICOMPONENT DIFFUSION

Programming for concentrated solutions is recorded in the study by Tribollet and Newman.[3] However, that procedure is rather complicated. The process is made much more simple by programming directly the ordinary differential equations, setting forth separately the material balances and the multicomponent diffusion equations.

We choose an example very similar to the preceding one-the effect of migration on limiting currents. The basic problem is the same as that developed in Chapter 19, and it is still possible to identify three subcases: (i) a stagnant Nernst diffusion layer, (ii) a similarity transformation for transient problems such as the growing mercury drop and diffusion into a semi-infinite stagnant medium, and (iii) boundary-layer problems, as exemplified by the rotating-disk electrode.

The transport problem for case 2 is developed explicitly here. The material balance

$$
\frac{\partial c_{i}}{\partial t} = -\nabla\cdot\mathbf{N}_{i}, \tag{C.29}
$$

without any homogeneous chemical reactions, transforms to

$$
\frac{dN_{i}}{d\eta} = \frac{2\eta}{c_{T}^{0}} \frac{dc_{i}}{d\eta} , \tag{C.30}
$$

where $y$

$$
\eta =_{2}\sqrt{\mathcal{D}_{0R}t} \tag{C.31}
$$

and

$$
N_{i} = \frac{2}{c_{T}^{0}} √ \frac{t}{\mathcal{D}_{0R}} N_{i}. \tag{C.32}
$$

The term $c_{T}^{0}$ is the bulk (constant) value of $c_{T}$, which equals $\sum c_{i}$ and $\mathcal{D}_{0R}$ is the value of the diffusion coefficient for interaction between the limiting reactant $R$ and the solvent.

To put a specific problem in our minds, let us treat reduction of $O_{2}$ in a NaCl solution at the limiting current; see Problem 11.4. The species are $H_{2}O, OH^{-}, Cl^{-}, Na^{+}$, and $O_{2}$. The first 5 (or nm) variables are the values of $N_{k}$ . The next five variables are the particle fractions $c_{k}/c_{T}$, numbered from $k =$ nm $+ 1$ to $k =$ 2nm (or $k = 6$ to 10). The last variable is $\Phi$, which becomes $C_{n}$ or $C_{11}$.

Only nm $- 1$ (or 4) multicomponent diffusion equations are independent. Equation 12.1 becomes

$$
c_{i}\nabla\mu_{i} = RT \sum_{k} \frac{1}{c_{T}\mathcal{D}_{ik}} (c_{i}\mathbf{N}_{k} - c_{k}\mathbf{N}_{i}). \tag{C.33}
$$

We approximate the electrochemical potential term according to

$$
\nabla\mu_{k} = RT\nabla \ln ( \frac{c_{k}}{c_{T}} ) + z_{k}F\nabla\Phi. \tag{C.34}
$$

Activity coefficients can be introduced if desired and if data are available.

After transformation, the multicomponent diffusion equation becomes

$$
\frac{dc_{i}}{d\eta} + \frac{z_{i}Fc_{i}}{RT} \frac{d\Phi}{d\eta} = \sum_{k} \frac{\mathcal{D}_{0R}}{\mathcal{D}_{ik}} (c_{i}N_{k} - c_{k}N_{i}). \tag{C.35}
$$

The multicomponent diffusion coefficients can also be dependent on composition if data are available. But in the sample program we take $\mathcal{D}_{i0} = \mathcal{D}_{0i} = \mathcal{D}_{i}$ for solutes where $\mathcal{D}_{0i}$ refers to the solute/solvent interaction and $D_{i}$ is the dilute solution diffusion coefficient (see, e.g., Table 11.1), and $\mathcal{D}_{ij} =$ a large number otherwise, so that these solute/solute interactions are negligible (recall the reciprocal relationship between $K_{ij}$ and $\mathcal{D}_{ij}$).

How these fit into the BAND(J) program is shown in the BANDmap in Figure C.2. Before looking at boundary conditions, note that equation 10 (or 2nm) relates to the fact that all concentrations add to $c_{T}$ or

$$
\sum_{k}x_{i} = 1, \tag{C.36}
$$

and equation C.11 (or 2nm $+ 1$) is the electroneutrality equation.

The first-order equations each provide room for one boundary condition. For some equations, backward differences are used to leave room for a boundary condition at the left. In the BANDmap this is done for the material balances. The last of these, labeled $R$, calls for setting the concentration of the limiting reactant ($O_{2}$ in this example) at the electrode. (Here the electrode is at the left, and the bulk solution is at the right. This is the reverse of that in the preceding example and Figure C.1.) $E$ represents a flux boundary condition for the other species, wherein this flux density is related by Faraday’s law to that of the limiting reactant (which is still unknown at the beginning of the problem):

$s_{i}$ $N = N$ at $x = 0$. (C.37) $^{i} s_{R}^{R}$ The next four (or nm $- 1$) equations are written with forward differences. This provides room for conditions of the concentrations of three species and the potential in the bulk. The other two bulk values can be regarded as being set by the last two equations. (This could be a problem if one tries to set the bulk concentration of a neutral species by electroneutrality. An alternative, like that used in the preceding example, would be to specify all six values with the last six equations. This requires care to make sure that the set values do actually satisfy equation C.36 and electroneutrality.)

![Figure C.2: BANDmap for the effect of migration, using multicomponent diffusion equations. Reduction of O2 from a solution of NaCl.](images/Figure_C_2.png)

The following computer program shows the heart of the program between the dashed lines, and the really important equations, those which define values for $G$, are underlined. You can follow the various values of $j$ and equation numbers $i$, which determine which equations or boundary conditions are specified.

$c$ Transient, multicomponent migration and diffusion.

IMPLICIT REAL*8 (A-H,O-Z) COMMON A(11,11),B(11,11),C(11,402),D(11,23),G(11),X(11,11) :,Y(11,11),N,NJ dimension cold(11,402),dif(7,7),z(7),s(7),ref(7),u(7),cin(7) 101 format (i4,a6,2el5.5,2f6.1) 102 format (4f8.4,A6) 99 READ *, n,cr0 if(n.le.0) stop read 102, ($U(i),dif(1,i),z(i),s(i),ref(i),i=2,n$) read *, mode,nj,Scm3 96 read *, ($cin(i),i=2,n$) IF(CIN(2).LT.0.0) STOP $cin(n+1)=0.0$ $nm=n$ ! number of species, including the solvent $n=2*n+1$ ! number of unknowns, including the potential $ctot=55.5d-3$ ! mol/cm3 $cin(1)=ctot*1000$.

do $i=2,nm$ $Dif(1,i)=dif(1,i)*ctot$ ! mol/cm-s, Dli times total concentration $Dif(i,1)=Dif(1,i)$ $cin(1)=cin(1)-cin(i)$ ! solvent concentration enddo do $i=1,nm$ do $k=1,nm$ if(dif(i,k).eq.0.0) $dif(i,k)=1.d6$ ! large value for solutes enddo enddo $h=6.0/dble(nj-1)$ do $j=1,nj$ ! initial values do $i=1,nm$ $c(i,j)=0.0$ ! flux densities $c(nm+i,j)=cin(i)/ctot/1000$. ! mole fractions enddo $c(n,j)=0.0$ ! potential enddo $c ref(1)=’$ H20’ $z(1)=0.0$ $s(1)=0.0$ do $i=1,nm$ print 101, i,ref(i),dif(1,i)/ctot,cin(i),z(i),s(i) enddo $jcount=0$ $jcount=jcount+1$ $j=0$ do $i=1,n$ do $k=1,n$ $x(i,k)=0.0$ $y(i,k)=0.0$ enddo enddo $j=j+l$ do $i=1,n$ $g(i)=0.0$ $cold(i,j)=c(i,j)$ do $k=1,n$ $a(i,k)=0.0$ $b(i,k)=0.0$ $d(i,k)=0.0$ enddo enddo -------------------------------------------------------------------$g(n-1)=1.0$ ! sum of mole fractions $= 1$ $g(n)=0.0$ ! electroneutrality do $i=1,nm$ $g(n-1)=g(n-1)-c(nm+i,j)$ $b(n-1,nm+i)=1.0$ $g(n)=g(n)-z(i)*c(nm+i,j)$ $b(n,nm+i)=z$ (i) enddo if(j.gt.1) then ! material balances do $i=1,nm$ $g(i)=c(i,j)-c(i,j-1)$ : -2.0*h*dble(j-1+j-2)/2.0*(c(nm+i,j)-c(nm+i,j-1)) $b(i,i)=-1.0$ $a(i,i)= 1.0$ $b(i,nm+i)=$ 2.0*h*dble(j-1+j-2)/2.0 $a(i,nm+i)=$ -2.0*h*dble(j-1+j-2)/2.0 enddo else ! boundary conditions at electrode $g(nm)=0.0-c(nm+nm,j)$ ! zero concentration of limiting reactant $b(nm,nm+nm)=1.0$ do $i=1,nm-1$ $g(i)=s(i)/s(nm)*c(nm,j)$ -c(i,j) ! relate flux density $b(i,i)=1.0$ ! to that of limiting reactant $b(i,nm)=-s(i)/s(nm)$ enddo endif if(j.lt.nj) then ! multicomponent-diffusion equations do $i=1,nm-1$ $g(nm+i)=-(c(nm+i,j+1)-c(nm+i,j))/h$ : -z(i)*(c(nm+i,j+1)+c(nm+i,j))/2.0*(c(n,j+1)-c(n,j))/h $d(nm+i,nm+i)=$ 1.0/h+z(i)/2.0*(c(n,j+1)-c(n,j))/h $b(nm+i,nm+i)=-1.0/h+z(i)/2.0*(c(n,j+1)-c(n,j))/h$ $b(nm+i,n)=-z(i)*(c(nm+i,j+1)+c(nm+i,j))/2.0/h$ $d(nm+i,n)=$ z(i)*(c(nm+i,j+1)+c(nm+i,j))/2.0/h do $k=1,nm$ if (k.ne.i) then $g(nm+i)=q(nm+i)+(c(nm+i,j)*c(k,j)+c(nm+i,j+1)*c(k,j+1)$ : -c(nm+k,j)*c(i,j)-c(nm+k,j+1)*c(i,j+1))*dif(1,3)/dif(i,k)/2.

$b(nm+i,nm+i)=b(nm+i,nm+i)-c(k,j$ )*dif(1,3)/dif(i,k)/2.0 $d(nm+i,nm+i)=d(nm+i,nm+i)-c(k,j+1)*dif(1,3)/dif(i,k)/2.0$ $b(nm+i,nm+k)=b(nm+i,nm+k)+c(i,j$ )*dif(1,3)/dif(i,k)/2.0 $d(nm+i,nm+k)=d(nm+i,nm+k)+c(i,j+1)*dif(1,3)/dif(i,k)/2.0$ $b(nm+i,k)=-c(nm+i,j$ )*dif(1,3)/dif(i,k)/2.0 $d(nm+i,k)=-c(nm+i,j+1)*dif(1,3)/dif(i,k)/2.0$ $b(nm+i,i)=$ b(nm+i,i)+c(nm+k,j )*dif(1,3)/dif(i,k)/2.0 $d(nm+i,i)=$ d(nm+i,i)+c(nm+k,j+1)*dif(l,3)/dif(i,k)/2.0 endif enddo enddo else ! boundary conditions at bulk do $i=3,nm+1$ $g(nm+i-2)=c(nm+i,j)-c(nm+i,j)$ ! set concentration or potential $b(nm+i-2,nm+i)=1.0$ enddo endif $c$ call band(j) if(j.lt.nj) go to 7 $nerr=0$ do $j=l,nj$ do $i=1,n$ if(dabs(c(i,j)).gt.1.d-10*dabs(cold(i,j)) :.and. dabs(c(i,j)).gt.1.d-18) $nerr=nerr+1$ $c(i,j)=cold(i,j)+c(i,j)$ enddo enddo -------------------------------------------------------------------------print *, nerr,’fluxes $’,(c(i,1),i=1,nm)$ if(nerr.gt.0 .and. jcount.lt.30) go to 5 print *, ’ $z$ OH- Cl- ’ :,’ Na+ O2’ print 999, (h*dble(j-1),ctot*1000.*c(7,j),ctot*1000.*c (8,j) :,ctot*1000.*c(9,j),Ctot*1000.*c(10,j), $j=1,nj$ print *, ’solution number ’,jcount 999 format (fl0.3, 4fl5.6) 997 format (fl0.3, Ip3el5.7) end Figure C.2 gives a BANDmap showing how the governing equations and boundary conditions fit into a BAND structure. This can be contrasted with that in Figure C.1. Here first-order equations are programmed directly, with forward or backward differences being used so that the boundary conditions can be fit in where appropriate.

Figure C.3 gives concentration profiles calculated by the program. This can be considered a solution to Problem 11.4(b), and the student can see how the profiles relate to electroneutrality, migration and diffusion of each species, and production or consumption, if any, in the electrode reaction.

![Figure C.3: Concentration profiles for reduction of O2 from a solution of NaCl, as calculated by the transient multicomponent-diffusion program.](images/Figure_C_3.png)

## C.7 DISCUSSION AND CONCLUSIONS

The procedure outlined here for solving coupled, nonlinear, difference equations by linearization and subsequent iteration is quite general and flexible and has proved useful for a number of problems. For special problems it may be possible to devise more efficient methods, but with a loss of generality and an expense of effort.

Two other methods might occur to one faced with a problem of the type treated here. One is to linearize and decouple the equations by taking the coefficients of the derivatives to be given by a trial solution, for example, approximate $c_{1}dc_{2}/dx$ by $c^\circ_{1}dc_{2}/dx$. Then, the decoupled equations are solved one after another in a cyclic process, producing new functions to be used as a trial solution. In general, the convergence behavior is poorer than for the present method, although there are special problems where the coupling is not strong and the method works.

A second method would be to treat the problem as an initial-value problem and to fabricate the needed initial conditions. This method requires little storage space, but the adjustment of the added initial conditions so as to satisfy the boundary conditions at $x = L$ can be tricky or impossible.

The errors in the present method arise from three sources, as discussed earlier: convergence errors for the nonlinear problem (which can be made negligibly small here), errors in the difference approximations to the differential equations (which decrease with the mesh interval $h$), and round-off errors in the computer (which increase as the mesh distance is decreased). Convergence may not be possible if there are sharp variations of the unknowns in some region of $x$; in such a case a singular-perturbation method may be appropriate.

## REFERENCES

1. John Newman , “Numerical Solution of Coupled, Ordinary Differential Equations,“ Industrial and Engineering Chemistry Fundamentals, 7 (1968), 514-517.

2. John Newman, “Numerical Solution of Coupled, Ordinary Differential Equations,” Lawrence Radiation Laboratory, University of California, Berkeley, August, 1967 (UCRL-17739).

3. Bernard Tribollet and John Newman, (1984). “Impedance Model for a Concentrated Solution. Application to the Electrodissolution of Copper in Chloride Solutions,” Journal of the Electrochemical Society, 131 (1984), 2780-2785.
