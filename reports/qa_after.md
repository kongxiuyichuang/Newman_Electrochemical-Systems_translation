# QA 报告（审校后）

| 章 | 未改动块 | 原块数 | 未译英文段 | 未配对$ | 可疑词 |
|---|---|---|---|---|---|
| appA | 3 | 23 | 0 | 0 | 0 |
| appB | 1 | 37 | 0 | 0 | 0 |
| appC | 11 | 168 | 17 | 0 | 0 |
| ch10 | 4 | 94 | 0 | 0 | 0 |
| ch11 | 31 | 298 | 0 | 0 | 0 |
| ch12 | 23 | 288 | 0 | 0 | 0 |
| ch13 | 40 | 233 | 0 | 0 | 0 |
| ch14 | 6 | 144 | 0 | 0 | 0 |
| ch15 | 70 | 369 | 0 | 0 | 0 |
| ch16 | 2 | 55 | 0 | 0 | 0 |
| ch17 | 48 | 497 | 0 | 0 | 0 |
| ch18 | 32 | 318 | 0 | 0 | 1 |
| ch19 | 26 | 281 | 0 | 0 | 0 |
| ch1 | 26 | 173 | 0 | 0 | 1 |
| ch20 | 5 | 97 | 0 | 0 | 0 |
| ch21 | 21 | 188 | 0 | 0 | 0 |
| ch22 | 39 | 447 | 0 | 0 | 0 |
| ch23 | 35 | 332 | 0 | 0 | 0 |
| ch24 | 19 | 223 | 0 | 0 | 0 |
| ch2 | 90 | 522 | 0 | 0 | 1 |
| ch3 | 7 | 95 | 0 | 0 | 0 |
| ch4 | 45 | 348 | 0 | 0 | 1 |
| ch5 | 30 | 192 | 0 | 0 | 0 |
| ch6 | 22 | 247 | 0 | 0 | 2 |
| ch7 | 32 | 261 | 0 | 0 | 2 |
| ch8 | 50 | 441 | 0 | 0 | 0 |
| ch9 | 33 | 259 | 0 | 0 | 0 |

可疑词合计：量表(?![示征达])=3; 公式\s=2; 动力学电阻=1; 等式\s=1; 挥发性=1

## appC 未译英文段 17
- SUBROUTINE MATINV (N,M,DETERM) IMPLICIT REAL*8(A-H,O-Z) COMMON A(6,6),B(6,6),C(6,402),D(6,13) DIMENSION ID(6) DETERM=1.0
- SUBROUTINE AUTOBAND IMPLICIT REAL*8 (A-H,O-Z) DIMENSION CC(6,402),DC(6),EQ(6) COMMON A(6,6),B(6,6),C(6,402),D(6,13),G(6)
- 4 $EQ(4)=0.0$ ! insert appropriate equation here C and similarly for the other equations.
- C PROGRAM MIGR IMPLICIT REAL*8 (A-H,O-Z) COMMON A(6,6),B(6,6),C(6,402),D(6,13),G(6),X(6,6),Y(6,6),N,NJ C Program for eff
- 99 READ *, N,CR0 IF(N.LE.0) STOP C IR is the number of the limiting reactant.
- $IR=N-1$ $NM1=N-1$ C D(I) is multiplied by 1.E5 before reading as DIF(I). C Equivalent ionic conductances (with a sign) 
- READ 102, ( $U(I),DIF(I),Z(I),S(I),REF(I),I=1,NM1$ ) $DIFMAX=0.0$ DO 98 $1=1,NM1$ IF(DIF(I).GT.DIFMAX) $DIFMAX=DIF(I)$ 9
- READ *, MODE,NJ,Scm3 if(mode.eq.1) then CONST=0.0 PRINT *, ' Nernst stagnant diffusion layer' AMPD=1.0 XIMAX=1.0 elseif(
- C(IR,J)= CR0 + (CIN(IR) -CR0)*dble(NJ-J)/dble(NJ-1) C(N,J)= 0.0 ! initialization DO 4 I=1,NM1 4 IF(I.NE.IR) C(I,J)= CIN(
- DO 14 $I=1,NM1$ IF(I.EQ.IR) GO TO 14 $Q=S(I)*DIF(IR)/S(IR)/DIF(I)$ $Q2=(S(I)/S(IR)*U(IR)*CR0-U(I)*C(I,NJ))/DIF(I)$ $PP=U
- B(IR,IR)=1.0 endif endif CALL BAND(J) if(j.lt.nj) go to 7 do i=1,n do j=1,nj c(i,j)=cold(i,j)+c(i,j) ! add corrections e
- AN=0.0 ETA0=0.0 CAPINF=0.0 DO 16 I=1,NM1 AN=AN-S(I)*Z(I) IF(S(I).EQ.0.0 .OR. CIN(I).EQ.0.0) GO TO 16 ETA0=ETA0+S(I)*DLOG
- 5 0 ! N, CR0 -197.600 5.26000 -1.00000 -4.00000 OH- ! U(I), DIF(I), Z(I), REF(I) -76.340 2.03200 -1.00000 0.00000 Cl- 50
- $c$ Transient, multicomponent migration and diffusion.
- IMPLICIT REAL*8 (A-H,O-Z) COMMON A(11,11),B(11,11),C(11,402),D(11,23),G(11),X(11,11),Y(11,11),N,NJ dimension cold(11,402
- do i=2,nm Dif(1,i)=dif(1,i)*ctot ! mol/cm-s, Dli times total concentration Dif(i,1)=Dif(1,i) cin(1)=cin(1)-cin(i) ! solv
- b(nm+i,nm+i)=b(nm+i,nm+i)-c(k,j)*dif(1,3)/dif(i,k)/2.0 d(nm+i,nm+i)=d(nm+i,nm+i)-c(k,j+1)*dif(1,3)/dif(i,k)/2.0 b(nm+i,n
## ch18 可疑词 1
- 动力学电阻:1
## ch1 可疑词 1
- 量表(?![示征达]):1
## ch2 可疑词 1
- 等式\s:1
## ch4 可疑词 1
- 挥发性:1
## ch6 可疑词 2
- 公式\s:2
## ch7 可疑词 2
- 量表(?![示征达]):2
