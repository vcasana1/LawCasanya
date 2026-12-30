# Álgebra de Nikodým para Möbius y paso a espacios tonelados (v6, 30-12-2026)

Etiquetas: [LIT] literatura, [DED] deducido aquí, [ADAPT] método conocido sobre objeto nuevo.
Cambios respecto de v5: correcciones del informe del revisor independiente (lista en §12). Lo demás, sin cambios.

## Variables

| Símbolo | Significado |
|---|---|
| $\alpha$ | irracional fijo; «casi todo $\alpha$» es respecto de Lebesgue en $[0,1)$ |
| $\mathcal J$ | álgebra de los Jordan-medibles de $[0,1)$ |
| $A_J$ | $\{n\ge1:\{n\alpha\}\in J\}$; $\mathcal A_\alpha$ el álgebra de los $A_J$ |
| $M(x)$, $Q(x)$ | $\sum_{n\le x}\mu(n)$, $\sum_{n\le x}\mu^2(n)$ |
| $S_x(\beta)$ | $\sum_{n\le x}\mu(n)e(n\beta)$ |
| $C(\beta)$ | $\sup_{x\ge2}\lvert S_x(\beta)\rvert/(x^{1/2}\log x)$ |
| $D_H(\alpha)$ | $\sum_{1\le k\le H}C(k\alpha)/k$ |
| $\theta$ | exponente de la cota; $\Theta=\sup\Re\rho$ |
| $\omega$ | función $\omega(N)\to\infty$ |
| $\kappa$ | exponente de recuento de la frontera, $0\le\kappa\le1$ |
| $\mathcal J^{(\kappa)}$ | $J$ cuya frontera toca $\le c_Jm^\kappa$ celdas $[i/m,(i+1)/m)$, para todo $m$ |
| $V(f)$ | variación total de $f$ en $[0,1)$ |
| $B_k$, $y_k$, $\Delta_k$ | bloques $[y_k,y_{k+1})$ y $\Delta_k=\sum_{n\in B_k}\mu(n)$ |
| $\mathcal Z$ | ideal de densidad cero en $\omega$ |
| (N), (sN), (wN) | propiedades de Nikodým ordinaria, fuerte y de red |

## 0. Corrección a lo dicho antes en el chat

Dije que (N) «no tiene por qué pasar a la imagen» del álgebra de Jordan. Es falso: (N), (sN) y (wN) pasan a toda imagen homomorfa (argumento de imagen inversa del Lema `lem:join` de Casana-Giner_Valdivia_Nikodym_v4).

## 1. El álgebra

$$A_J=\{n\ge1:\ \{n\alpha\}\in J\},\qquad \mathcal A_\alpha=\{A_J:\ J\in\mathcal J\}.\tag{1}$$

**Teorema 1.** $\mathcal A_\alpha$ tiene (N), (sN) y (wN); $\ell^\infty_0(\mathcal A_\alpha)$ es tonelado y no completo.

*Prueba.* [LIT] $\mathcal J$ tiene (N): Schachermayer 1982, Dissertationes Math. 214, Prop. 3.2–3.3 (comprobado por citas secundarias: Sobota; Głodkowski–Widz). [LIT] (sN): Valdivia 2013; (wN): López-Alfonso 2016 (de memoria, sin abrir). [DED] paso a la imagen: §0. $\square$

Hechos [DED]: $\mathcal A_\alpha$ contiene los conjuntos finitos; $A_J$ tiene densidad $\lvert J\rvert$.

## 2. Las medidas de Möbius

$$\nu^{\omega}_N(A)=\frac{\omega(N)}{N}\sum_{n\le N,\ n\in A}\mu(n).\tag{2}$$

**Lema 2 [DED].** $\sup_{A\in\mathcal A_\alpha}\lvert\nu^\omega_N(A)\rvert\ge\frac{\omega(N)}{N}\#\{n\le N:\mu(n)=1\}\sim\frac{3}{\pi^2}\omega(N)$. (Tomar $J=\{\{n\alpha\}:n\le N,\mu(n)=1\}$, finito.)

**Teorema 3 (sin tasa).** Para toda $\omega\to\infty$ existe $J\in\mathcal J$ con

$$\sum_{n\le N,\ \{n\alpha\}\in J}\mu(n)\ne O\big(N/\omega(N)\big),\tag{3}$$

y para todo $J\in\mathcal J$ la suma es $o(N)$. (Teorema 1 + Lema 2; $o(N)$ por Davenport [LIT] y aproximación por intervalos. También sale a mano con $J$ cerrado numerable.)

**Corolario 4 [DED].** Para $\theta<1$, $\mathcal G_\theta=\{A:\sum_{n\le N,n\in A}\mu(n)=O_A(N^\theta)\}$ no es conjunto de Nikodým para $ba(\mathcal A_\alpha)$.

**Teorema 5 (uniformidad) [DED].** Si $\mathcal B$ tiene (N) y $\mathcal B\subset\mathcal G_\theta$, existe $C$ con

$$\sum_i\Big\lvert\sum_{n\le N,\ n\in B_i}\mu(n)\Big\rvert\le C\,N^\theta\tag{4}$$

para toda partición finita $\{B_i\}\subset\mathcal B$.

## 3. El espacio de Banach $E=\mathbb C\mathbb 1\oplus A_w$

$$\lVert f\rVert_w=\sum_{k\ne0}\lvert c_k\rvert\,\lvert k\rvert^{1/2+\delta},\qquad f(t)=\sum_{k\ne0}c_ke(kt).\tag{5}$$

**Lema 6 [ADAPT: Carleson–Hunt].** $\int_0^1C(\beta)^2\,d\beta=B<\infty$.

*Prueba.* $M_j=\max_{x\le2^j}\lvert S_x\rvert$ cumple $\lVert M_j\rVert_2\le c\,Q(2^j)^{1/2}\le c\,2^{j/2}$ (desigualdad maximal de Carleson–Hunt). Para $x\in[2^{j-1},2^j]$, $j\ge2$: $\lvert S_x\rvert/(x^{1/2}\log x)\le M_j/(2^{(j-1)/2}(j-1)\log2)$. Sumar cuadrados en $j$. $\square$

**Teorema 7.** Fijado $\delta>0$, para casi todo $\alpha$ existe $K_\alpha=K_{\alpha,\delta}$ tal que para toda $f\in A_w$:

$$\Big\lvert\sum_{n\le x}\mu(n)f(n\alpha)\Big\rvert\le K_\alpha\lVert f\rVert_w\,x^{1/2}\log x.\tag{6}$$

*Prueba.* $\mathrm{med}\{C(k\alpha)>\lvert k\rvert^{1/2+\delta}\}\le B\lvert k\rvert^{-1-2\delta}$; Borel–Cantelli en $k$; sumar $\sum_kc_kS_x(k\alpha)$. $\square$

## 4. Intervalos y variación acotada: raíz cuadrada

**Lema 8 [DED].** Para casi todo $\alpha$ existe $K_\alpha$ con $D_H(\alpha)\le K_\alpha(\log 2H)^2$ para todo $H\ge1$.

*Prueba.* $\lVert D_H\rVert_2\le\sqrt B(1+\log H)$ por Minkowski y el Lema 6 ($\beta\mapsto k\beta$ conserva la medida). $\mathrm{med}\{D_{2^j}>j^2\}\ll j^{-2}$, sumable; $D_H$ es creciente en $H$. $\square$

**Teorema 9 [ADAPT: polinomios de Selberg–Vaaler].** Para casi todo $\alpha$ existe $K_\alpha$ tal que, para todo intervalo $I\subset[0,1)$ y todo $x\ge2$,

$$\sum_{n\le x,\ \{n\alpha\}\in I}\mu(n)=\lvert I\rvert\,M(x)+R_I(x),\qquad\lvert R_I(x)\rvert\le K_\alpha\,x^{1/2}(\log x)^3.\tag{7}$$

*Prueba.* Sea $H=\lfloor x^{1/2}\rfloor$. [LIT] (Selberg; Vaaler 1985; Montgomery, Ten Lectures, cap. 1) Hay polinomios trigonométricos $S^\pm$ de grado $\le H$ con $S^-\le\mathbb 1_I\le S^+$, $\widehat{S^\pm}(0)=\lvert I\rvert\pm\frac1{H+1}$ y $\lvert\widehat{S^\pm}(k)\rvert\le\frac1{H+1}+\frac1{\pi\lvert k\rvert}\le\frac2{\lvert k\rvert}$ para $0<\lvert k\rvert\le H$. Como $0\le S^+-\mathbb 1_I\le S^+-S^-$,

$$\sum_{n\le x}\mu(n)\mathbb 1_I(n\alpha)=\sum_{n\le x}\mu(n)S^+(n\alpha)+O\Big(\sum_{n\le x}(S^+-S^-)(n\alpha)\Big).\tag{8}$$

Primer sumando: $\widehat{S^+}(0)M(x)+\sum_{0<\lvert k\rvert\le H}\widehat{S^+}(k)S_x(k\alpha)$. El primer término es $\lvert I\rvert M(x)+O(x/H)$; el segundo es $\le4D_H(\alpha)x^{1/2}\log x\le4K_\alpha x^{1/2}\log x(\log2H)^2$ (Lema 8; $C(-\beta)=C(\beta)$).
Término de error: $S^+-S^-\ge0$ tiene integral $\frac2{H+1}$, luego coeficientes de módulo $\le\frac2{H+1}$, y

$$\sum_{n\le x}(S^+-S^-)(n\alpha)\le\frac{2x}{H+1}+\frac2{H+1}\sum_{0<\lvert k\rvert\le H}\frac1{2\lVert k\alpha\rVert}.\tag{9}$$

Para casi todo $\alpha$, $\lVert k\alpha\rVert\ge c_\alpha/(k\log^2(k+1))$ (Khinchin), los puntos $\lVert k\alpha\rVert$, $k\le H$, están separados $\ge c_\alpha/(2H\log^2(2H+1))$, y la suma es $\ll_\alpha H\log^3H$. Total: $x^{1/2}+x^{1/2}(\log x)^3+\log^3x$. Extremos: los polinomios se toman para el intervalo cerrado; cambiar el tipo de intervalo altera a lo sumo dos valores de $n$. Para $H=1$ léase $\log(2H)$ en lugar de $\log H$. Las constantes no dependen de $I$. $\square$

**Corolario 10 (variación acotada).** Para casi todo $\alpha$ y toda $f$ de variación acotada en $[0,1)$:

$$\Big\lvert\sum_{n\le x}\mu(n)f(\{n\alpha\})-\Big(\int_0^1f\Big)M(x)\Big\rvert\le K_\alpha\,V(f)\,x^{1/2}(\log x)^3.\tag{10}$$

*Prueba.* $f-f(0)$ es superposición $\int\mathbb 1_{(s,1)}\,d\nu_1(s)+\int\mathbb 1_{[s,1)}\,d\nu_2(s)$ con $\lvert\nu_1\rvert+\lvert\nu_2\rvert=V(f)$ (repartiendo cada salto en su parte izquierda y derecha); aplicar (7) dentro de la integral. $\square$

**Corolario 11 (RH en el espacio $BV$).** Con $E=BV[0,1)$, norma $\lvert\int f\rvert+V(f)$ (Banach, luego tonelado), y $L^\theta_x(f)=x^{-\theta}\sum_{n\le x}\mu(n)f(\{n\alpha\})$: el hiperplano $\{\int f=0\}$ está en $E_\theta$ para todo $\theta>\tfrac12$, con constante uniforme, sin hipótesis; y $\text{RH}\iff\mathbb 1\in E_\theta\ \forall\theta>\tfrac12\iff T_\theta$ es un tonel de $E$ para todo $\theta>\tfrac12$. Aquí $E_\theta=\{f\in E:\sup_{x\ge2}\lvert L^\theta_x(f)\rvert<\infty\}$ y $T_\theta=\{f\in E:\lvert L^\theta_x(f)\rvert\le1\ \forall x\ge2\}$. Para $\theta>\tfrac12$: $E_\theta=E$ si y solo si $M(x)=O(x^\theta)$.

La norma correcta para Möbius es la variación, no el supremo: con el supremo no hay tasa (Teorema 3), con la variación hay raíz cuadrada.

## 5. Escala por dimensión de la frontera

$\mathcal J^{(\kappa)}$: los $J\subset[0,1)$ tales que, para todo $m\ge1$, la frontera $\partial J$ toca a lo sumo $c_Jm^\kappa$ celdas $[i/m,(i+1)/m)$. Es un álgebra ($\partial(J\cup J')\subset\partial J\cup\partial J'$, y $J^c$ tiene la misma frontera), contenida en $\mathcal J$ si $\kappa<1$, creciente en $\kappa$; contiene los conjuntos finitos y las uniones finitas de intervalos ($\kappa=0$).

**Teorema 12 [DED].** Para casi todo $\alpha$, todo $\kappa\in[0,1)$ y todo $J\in\mathcal J^{(\kappa)}$:

$$\sum_{n\le x,\ \{n\alpha\}\in J}\mu(n)=\lvert J\rvert\,M(x)+O_{\alpha,c_J}\big(x^{(1+\kappa)/2}(\log x)^3\big).\tag{11}$$

*Prueba.* $m=\lceil x^{1/2}\rceil$. Una celda que no toca $\partial J$ está dentro de $J$ o fuera. Sea $J^-$ la unión de las celdas interiores: consta de a lo sumo $c_Jm^\kappa+1$ intervalos, y $J\setminus J^-$ está en la unión $F$ de las $\le c_Jm^\kappa$ celdas de frontera. Por (7), $\sum\mu\mathbb 1_{J^-}=\lvert J^-\rvert M(x)+O(m^\kappa x^{1/2}\log^3x)$. Por discrepancia (casi todo $\alpha$: $\#\{n\le x:\{n\alpha\}\in I\}=x\lvert I\rvert+O_\alpha(\log^2x)$ [LIT], Khinchin), $\#\{n\le x:\{n\alpha\}\in F\}\ll m^{\kappa-1}x+m^\kappa\log^2x$. Y $(\lvert J\rvert-\lvert J^-\rvert)\lvert M(x)\rvert\le c_Jm^{\kappa-1}x$. $\square$

El exponente de $J$ queda acotado por $\max(\Theta,\tfrac{1+\kappa}2)$: va de $\tfrac12$ ($\kappa=0$) a «sin tasa» ($\kappa=1$, Teorema 3). Si $(1+\kappa)/2$ es óptimo: abierto.

**Teorema 13 (umbral de Nikodým en el álgebra de Jordan) [DED].** Para todo $\kappa<1$ el álgebra $\mathcal J^{(\kappa)}$ no tiene (N). Tampoco la tiene $\mathcal J^{(<1)}=\bigcup_{\kappa<1}\mathcal J^{(\kappa)}$. En cambio $\mathcal J$ sí (Schachermayer).

*Prueba.* Fijar un $\alpha$ del Teorema 12. $d(A_J)=\lvert J\rvert$ es aditiva, luego

$$\tilde\nu_N(J)=N^{-\theta_N}\Big(\sum_{n\le N,\ \{n\alpha\}\in J}\mu(n)-\lvert J\rvert M(N)\Big)\tag{12}$$

es una medida finitamente aditiva acotada sobre $\mathcal J$. Con $\theta_N=\theta\in(\tfrac{1+\kappa}2,1)$ fijo, (11) da acotación puntual en $\mathcal J^{(\kappa)}$; con $\theta_N=1-(\log N)^{-1/2}$ ($N\ge2$), acotación puntual en $\mathcal J^{(<1)}$ (para $J\in\mathcal J^{(\kappa)}$, $N^{(1+\kappa)/2}\log^3N\le N^{\theta_N}$ desde un $N$ en adelante). Pero el conjunto finito $J_N=\{\{n\alpha\}:n\le N,\mu(n)=1\}\in\mathcal J^{(0)}$ da $\tilde\nu_N(J_N)\sim\frac3{\pi^2}N^{1-\theta_N}\to\infty$. $\square$

Lectura: la cadena creciente de álgebras $\mathcal J^{(1-1/m)}$ no tiene ningún miembro con (N), y su unión tampoco; (N) aparece solo al llegar a toda $\mathcal J$. Una prueba directa (sin Möbius) no la he buscado.

## 6. Los ideales de v4

**Proposición 14 [DED].** Si $R\subset\mathcal P(\mathbb N)$ es un anillo hereditario que contiene los finitos (los ideales $\mathcal Z$, $\mathcal Z\otimes\mathcal Z$, las sumas de Fubini de v4), toda medida $\lambda(A)=\sum_{n\in A,\,n\le N}a_n\mu(n)$ tiene en $R$ norma $\sum_{n\le N}\lvert a_n\rvert\mu^2(n)$. En esos anillos Möbius solo se ve a través de $\mu^2$: con (N), si $\sum_{n\in Z}a_n\mu(n)$ tiene sumas parciales acotadas para todo $Z\in R$, entonces $\sum\lvert a_n\rvert\mu^2(n)<\infty$.

Por tanto las álgebras útiles para Möbius no son hereditarias. Los ideales de v4 entran a través de bloques:

**Teorema 15 (bloques) [DED].** Sean $1=y_0<y_1<\dots$ enteros, $B_k=[y_k,y_{k+1})$, $\Delta_k=\sum_{n\in B_k}\mu(n)$, e $I$ un ideal propio en $\omega$ con (N) que contiene $\mathrm{Fin}$; algún bloque tiene al menos dos elementos. Entonces $\mathcal B_I=\{\bigcup_{k\in A}B_k:A\in I\cup I^*\}$ es un álgebra no hereditaria con (N)=(sN)=(wN) (Teorema `thm:val` de v4), y: si para cada $A\in I$

$$\sum_{k\in A,\ k<K}\Delta_k=O_A(y_K^\theta),\tag{13}$$

entonces

$$\sum_{k<K}\lvert\Delta_k\rvert=O(y_K^\theta).\tag{14}$$

*Prueba.* $\lambda_K(A)=y_K^{-\theta}\sum_{k\in A,k<K}\Delta_k$ son medidas en el anillo $I$, puntualmente acotadas por (13); su norma es $y_K^{-\theta}\sum_{k<K}\lvert\Delta_k\rvert$ porque $\mathrm{Fin}\subset I$. $\square$

Con $I=\mathcal Z$: la variación de $M$ a lo largo de los bloques queda controlada por las familias de bloques de densidad cero. Con $y_k=2^k$, RH implica (14) para todo $\theta>\tfrac12$; el recíproco no está probado ((14) solo controla $M$ en los puntos $2^K-1$). Que $\mathcal Z$ tiene (N): Drewnowski–Florencio–Paúl (de memoria, sin abrir); las secciones de densidad y de rangos de Borel de v4 siguen sin revisar por mí.

## 7. Búsqueda en la literatura

- Teoremas 7 y 9 (casi todo $\alpha$, raíz cuadrada): no encontrado. Lo que aparece son cotas uniformes en $\alpha$: Davenport $x(\log x)^{-A}$; condicionales de Hajela–Smith y Baker–Harman; Murty–Sankaranarayanan y arXiv:2504.06726 según el exponente de irracionalidad ($x^{4/5+\varepsilon}$). Dos búsquedas; evidencia débil de novedad. El ingrediente (Carleson–Hunt + Borel–Cantelli) es estándar.
- Teorema 3 y Teorema 13: no encontrado en dos búsquedas; no buscado más.

## 8. Abierto

1. Optimalidad de $(1+\kappa)/2$ en (11).
2. Si existe una subálgebra con (N) de $\mathcal A_\alpha$, sin conjuntos finitos, contenida en $\mathcal G_\theta$ módulo $\lvert J\rvert M(x)$ para algún $\theta<1$.
3. Prueba directa del Teorema 13 y versión (sN)/(wN).
4. Pasar de «casi todo $\alpha$» a un $\alpha$ explícito (pide controlar $C(k\alpha)$ para ese $\alpha$).

Recuento de rutas: [LIT]/[ADAPT] 4 (Teorema 1, Lema 6–Teorema 7, Teorema 9, Davenport); [DED] 9 (Lema 2, Cor. 4, Teor. 5, Lema 8, Cor. 10–11, Teor. 12, Teor. 13, Prop. 14, Teor. 15). Fuera del mapa conocido, hasta donde he buscado: Teorema 13 (umbral de Nikodým probado con sumas de Möbius) y Corolario 11.

## 9. Álgebra de capas (no hereditaria) y ley cero-uno

Símbolos nuevos: $I_k=[2^{-k-1},2^{-k})$, $k\ge0$ (capas); $k(n)$ el índice de la capa que contiene a $\{n\alpha\}$; $\lambda(A)=\sum_{k\in A}2^{-k-1}$ para $A\subset\omega$; $h(A)=\{n\ge1:k(n)\in A\}$; $\mathcal B_\alpha=\{h(A):A\subset\omega\}$.

$\{n\alpha\}\ne0$ para todo $n\ge1$, así que $k(n)$ está definido y $h$ es un isomorfismo de $\mathcal P(\omega)$ sobre $\mathcal B_\alpha$.

**Proposición 16 [DED].** $\mathcal B_\alpha$ es un álgebra de subconjuntos de $\mathbb N$, $\sigma$-completa, no hereditaria (todo elemento no vacío es infinito y tiene densidad $\lambda(A)>0$), con (N), (sN) y (wN) ([LIT] Nikodým–Grothendieck; Valdivia 1979; López-Pellicer 1997, Teorema 3.1, citados en v4). Es subálgebra de $\mathcal A_\alpha$: la frontera de $\bigcup_{k\in A}I_k$ está en $\{2^{-k}\}\cup\{0\}$.

**Teorema 17 (capas) [DED].** Para casi todo $\alpha$ existe $K_\alpha$ tal que, para todo $x\ge2$,

$$\sum_{k\ge0}\Big\lvert\sum_{n\le x,\ k(n)=k}\mu(n)-2^{-k-1}M(x)\Big\rvert\le K_\alpha\,x^{1/2}(\log x)^4.\tag{15}$$

En particular, uniformemente en $A\subset\omega$,

$$\sum_{n\le x,\ k(n)\in A}\mu(n)=\lambda(A)\,M(x)+O_\alpha\big(x^{1/2}(\log x)^4\big).\tag{16}$$

*Prueba.* Para casi todo $\alpha$, $\{n\alpha\}\ge\lVert n\alpha\rVert\ge c_\alpha/(n\log^2(n+1))$ (Khinchin), luego las capas con $k>k_0:=\log_2(x\log^2(x+1)/c_\alpha)$ no contienen ningún $n\le x$; su contribución a (15) es $\sum_{k>k_0}2^{-k-1}\lvert M(x)\rvert\le2^{-k_0}x\le c_\alpha$. Para $k\le k_0$ (son $\ll\log x$ capas) el Teorema 9 da $\le K_\alpha x^{1/2}\log^3x$ cada una. (16): sumar en $k\in A$. $\square$

**Corolario 18 (ley cero-uno).** Para casi todo $\alpha$ y todo $\theta>\tfrac12$: o bien $\sum_{n\le x,\,n\in B}\mu(n)=O(x^\theta)$ para todo $B\in\mathcal B_\alpha$, o bien para ningún $B\ne\varnothing$. La primera alternativa equivale a $M(x)=O(x^\theta)$. Así, RH equivale a que un solo $B\in\mathcal B_\alpha$ no vacío (cualquiera) tenga cota $O(x^{1/2+\varepsilon})$ para todo $\varepsilon$.

**Qué hace Nikodým aquí.** Nada adicional: (15) ya es la cota de norma de las medidas $\tilde\nu_x(B)=x^{-\theta}(\sum_{n\le x,n\in B}\mu(n)-d(B)M(x))$ sobre $\mathcal B_\alpha$, obtenida directamente porque la constante del Teorema 9 no depende del intervalo. Y para las medidas con $M$ dentro, la ley cero-uno no deja ningún conjunto con cota incondicional desde el que propagar.

**Lo que haría falta para que (N) trabaje sobre $M$.** Un conjunto de Nikodým $Q\subset\mathcal B$ (su envoltura lineal densa y tonelada en $\ell_0^\infty(\mathcal B)$; basta codimensión numerable y densidad) que no contenga a $\mathbb N$ en su envoltura lineal y con cota incondicional en cada elemento. En $\mathcal B_\alpha$ no existe por el Corolario 18. En el espacio de funciones, el hiperplano $\{\int f=0\}$ tiene la cota incondicional, pero es cerrado en la norma del supremo (núcleo de la densidad), luego no es denso. Abierto: un álgebra donde la densidad natural no sea una medida acotada sobre ella.

## 10. Uso de la ley cero-uno (sin Nikodým)

Símbolos nuevos: $q\ge1$ módulo; $M(x;q,a)=\sum_{n\le x,\ n\equiv a\,(q)}\mu(n)$; $\Theta_q=\sup\{\Re\rho:L(\rho,\chi)=0,\ \chi\bmod q\}$; $\mathfrak B_\alpha=\{\lfloor m\alpha\rfloor:m\ge1\}$ (sucesión de Beatty, $\alpha>1$); $\theta(B)=\inf\{\theta:\sum_{n\le x,n\in B}\mu(n)=O(x^\theta)\}$.

**Teorema 19 (progresiones × arcos) [ADAPT: misma prueba que el Teorema 9].** Para casi todo $\alpha$ y todo $q$ existe $K_{\alpha,q}$ tal que, para todo $a\bmod q$, todo intervalo $I\subset[0,1)$ y todo $x\ge2$,

$$\sum_{\substack{n\le x,\ n\equiv a\,(q)\\ \{n\alpha\}\in I}}\mu(n)=\lvert I\rvert\,M(x;q,a)+R,\qquad\lvert R\rvert\le K_{\alpha,q}\,x^{1/2}(\log x)^3.\tag{17}$$

*Prueba.* $\mathbb 1_{n\equiv a\,(q)}=\frac1q\sum_{b\bmod q}e(b(n-a)/q)$. En la prueba del Teorema 9, $S_x(k\alpha)$ pasa a ser $\frac1q\sum_be(-ab/q)S_x(k\alpha+b/q)$. El término $k=0$ da $\widehat{S^+}(0)M(x;q,a)$. Para $k\ne0$ se usa $D^{(b/q)}_H(\alpha)=\sum_{k\le H}C(k\alpha+b/q)/k$, con $\lVert D^{(b/q)}_H\rVert_2\le\sqrt B(1+\log H)$ porque $\alpha\mapsto k\alpha+b/q$ conserva la medida; Borel–Cantelli sobre el conjunto numerable de los $b/q$. El término de error (9) no cambia (se acota quitando la congruencia). $\square$

**Corolario 20 (espectro finito de exponentes).** Sea $B=\{n:\{n\alpha\}\in J_{n\bmod q}\}$ con $J_a$ uniones finitas de intervalos. Entonces

$$\sum_{n\le x,\ n\in B}\mu(n)=\sum_{a\bmod q}\lvert J_a\rvert\,M(x;q,a)+O\big(x^{1/2}(\log x)^3\big),\tag{18}$$

luego $\theta(B)\le\max(\tfrac12,\Theta_q)$ y $\max(\theta(B),\tfrac12)$ solo depende del vector de longitudes $(\lvert J_a\rvert)_a$, no de la posición de los arcos. La parte de rotación es transparente: todo el exponente lo pone la parte racional (los ceros de las $L(s,\chi)$ módulo $q$). GRH módulo $q$ equivale a $\theta(B)\le\tfrac12$ para todo $B$ de esta forma.

**Corolario 21 (Beatty).** Para casi todo $\alpha>1$:

$$\sum_{m\le y}\mu(\lfloor m\alpha\rfloor)=\frac1\alpha\,M(\alpha y)+O_\alpha\big(y^{1/2}(\log y)^3\big).\tag{19}$$

*Prueba.* $n\in\mathfrak B_\alpha\iff\{n/\alpha\}>1-1/\alpha$ (el intervalo $[n/\alpha,(n+1)/\alpha)$ contiene un entero); arco de longitud $1/\alpha$ para la rotación $1/\alpha$; $\alpha\mapsto1/\alpha$ conserva los conjuntos nulos. Teorema 9. Pasar de $m\le y$ a $n\le\alpha y$ cuesta $O(1)$ (a lo sumo un $m$ en $(y,y+1/\alpha)$). $\square$

**Corolario 22 (formas equivalentes de RH por cero-uno).** Para casi todo $\alpha$, son equivalentes a RH, cada una para todo $\varepsilon>0$:
(a) $\sum_{m\le y}\mu(\lfloor m\alpha\rfloor)=O(y^{1/2+\varepsilon})$ ($\alpha>1$);
(b) $\sum_{n\le x,\ \{n\alpha\}\in I}\mu(n)=O(x^{1/2+\varepsilon})$ para un arco $I$ con $\lvert I\rvert>0$;
(c) lo mismo para un $B\in\mathcal B_\alpha$ no vacío;
(d) $\sum_{n\le x}\mu(n)f(\{n\alpha\})=O(x^{1/2+\varepsilon})$ para una $f\in BV$ con $\int f\ne0$.

**Alcance.** La ley cero-uno traslada $M$ a cualquier conjunto de la clase con precisión $x^{1/2}(\log x)^3$; no acota $M$. Lo que aporta: (i) libertad de elegir el conjunto ($\alpha$ casi cualquiera, arco cualquiera, Beatty); (ii) que la obstrucción a la raíz cuadrada es puramente racional (Corolario 20). Para sacar una cota haría falta una restricción independiente sobre las sumas en algún $B$ incompatible con la proporcionalidad (16) cuando $M$ es grande; la identidad $\sum_k M^{(k\alpha)}_I(x/k)=\mathbb 1_I(\{\alpha\})$ (con $M^{(\beta)}_I(y)=\sum_{m\le y,\{m\beta\}\in I}\mu(m)$) es compatible con ella y no la da.

No buscado en la literatura: (19) para casi todo $\alpha$ (hay resultados sobre funciones multiplicativas en sucesiones de Beatty para $\alpha$ de tipo finito, con error mayor; de memoria, sin comprobar).

## 11. Pendientes cerrados

Símbolos nuevos: $\omega_0$ función con $\omega_0(m)\to\infty$ (tasa de frontera); $\mathcal J_{\omega_0}=\{J:\partial J$ toca $\le c_Jm/\omega_0(m)$ celdas $[i/m,(i+1)/m)$ para todo $m\}$; $\lambda_N$ medidas de pares de puntos, definidas en (22).

### 11.1 Literatura: el caso Beatty para casi todo $\alpha$ ya está publicado

[LIT] arXiv:1907.06050, «Metric results on summatory arithmetic functions on Beatty sets»: para toda $f:\mathbb N\to\mathbb C$ y casi todo $\alpha$,

$$\Big\lvert\sum_{m\le x,\ m\in\mathfrak B_\alpha}f(m)-\frac1\alpha\sum_{m\le x}f(m)\Big\rvert^2\ll_{f,\alpha,\varepsilon}(\log x)(\log\log x)^{3+\varepsilon}\sum_{m\le x}\lvert f(m)\rvert^2.\tag{20}$$

(Leído solo el resumen.) Con $f=\mu$ da el Corolario 21 con error $x^{1/2}(\log x)^{1/2}(\log\log x)^{3/2+\varepsilon}$, mejor que mi $(\log x)^3$. Por tanto el Corolario 21 y el Teorema 9 para un arco fijo no son nuevos. Lo que (20) no enuncia y sí está aquí: constante uniforme en todos los arcos a la vez (Teorema 9), variación acotada (Cor. 10), escala por frontera (Teor. 12), capas y ley cero-uno (§9), progresiones × arcos (Teor. 19). Si la uniformidad en el arco se deduce de la prueba de ese artículo: sin comprobar.

### 11.2 $\alpha$ explícito, sin «casi todo»

[LIT] arXiv:2312.17435, Teorema 1.4 (incondicional): si $(a,q)=1$ y $\lvert\beta-a/q\rvert\le q^{-2}$,

$$S_x(\beta)\ll_\varepsilon x^{4/5+\varepsilon}+\frac{x(\log x)^3}{q^{1/2}}+x^{1/2}q^{1/2}(\log x)^3.\tag{21}$$

**Teorema 23 [ADAPT].** Sea $\alpha$ mal aproximable ($\lVert q\alpha\rVert\ge c_\alpha/q$ para todo $q\ge1$; por ejemplo la razón áurea o $\sqrt2$). Para todo intervalo $I\subset[0,1)$, todo $x\ge2$ y todo $\varepsilon>0$:

$$\sum_{n\le x,\ \{n\alpha\}\in I}\mu(n)=\lvert I\rvert\,M(x)+O_{\alpha,\varepsilon}\big(x^{5/6+\varepsilon}\big).$$

*Prueba.* Sea $1\le k\le H$ y $Q=x^{1/2}$. Por Dirichlet hay $q\le Q$ con $\lVert qk\alpha\rVert\le1/Q$; reduciendo la fracción a $a'/q'$ con $q'\mid q$, $\lvert k\alpha-a'/q'\rvert\le1/(qQ)\le q'^{-2}$. Además $c_\alpha/(q'k)\le\lVert q'k\alpha\rVert\le1/Q$, luego $c_\alpha x^{1/2}/k\le q'\le x^{1/2}$. Por (21), $S_x(k\alpha)\ll x^{4/5+\varepsilon}+x^{3/4}k^{1/2}(\log x)^3$. En la prueba del Teorema 9, el término principal queda $\ll\sum_{k\le H}k^{-1}\lvert S_x(k\alpha)\rvert\ll x^{4/5+\varepsilon}\log H+x^{3/4}H^{1/2}\log^3x$, y el término de error (9) es $\ll x/H+\log(2H)$ (para $\alpha$ mal aproximable $\sum_{k\le H}1/\lVert k\alpha\rVert\ll H\log H$). Con $H=x^{1/6}$ todo es $\ll x^{5/6+\varepsilon}$. $\square$

Consecuencias, incondicionales y con $\alpha$ explícito: Beatty, $\sum_{m\le y}\mu(\lfloor m\alpha\rfloor)=\alpha^{-1}M(\alpha y)+O(y^{5/6+\varepsilon})$ para $\alpha>1$ con $1/\alpha$ mal aproximable (la razón áurea lo cumple); variación acotada con $V(f)x^{5/6+\varepsilon}$; ley cero-uno en $\mathcal B_\alpha$ para todo $\theta>5/6$ (con el recuento de capas de §9, que para $\alpha$ mal aproximable sigue siendo $\ll\log x$). No buscado si esto está publicado para $\mu$ en Beatty con $\alpha$ de tipo finito.

### 11.3 El Teorema 13 tiene prueba directa, sin Möbius, y es más general

**Teorema 24 [DED].** Para toda tasa $\omega_0\to\infty$ con $1\le\omega_0(m)\le m$, el álgebra $\mathcal J_{\omega_0}$ no tiene (N), y ninguna $\mathcal J_{\omega_0}$ es conjunto de Nikodým para $ba(\mathcal J)$. En cambio $\mathcal J=\bigcup_{\omega_0}\mathcal J_{\omega_0}$ tiene (N).

*Prueba.* Sea

$$\lambda_N=\frac{\omega_0(N)}{N}\sum_{i=0}^{N-1}\big(\delta_{(i+1/3)/N}-\delta_{(i+2/3)/N}\big).\tag{22}$$

Un $J$ separa el par $i$-ésimo solo si $\partial J$ toca la celda $[i/N,(i+1)/N)$; luego $\lvert\lambda_N(J)\rvert\le\frac{\omega_0(N)}N\cdot c_J\frac N{\omega_0(N)}=c_J$ para $J\in\mathcal J_{\omega_0}$. Por conexión, si $J$ contiene exactamente uno de los dos puntos del par, el segmento entre ellos contiene un punto de $\partial J$, que está en esa celda. El conjunto finito $F_N=\{(i+1/3)/N:i<N\}$ toca a lo sumo $N$ celdas para todo $m$, así que $F_N\in\mathcal J_{\omega_0}$ con $c_{F_N}=N$ (se usa $\omega_0(m)\le m$), y $\lambda_N(F_N)=\omega_0(N)\to\infty$. Como las $\lambda_N$ están en $ba(\mathcal J)$, esto prueba las dos afirmaciones. Que todo $J$ Jordan-medible está en alguna $\mathcal J_{\omega_0}$: el número $N_m$ de celdas que tocan $\partial J$ es $o(m)$ porque $\partial J$ es compacto de medida nula; tomar $\omega_0(m)=m/\max(N_m,1)$. (N) de $\mathcal J$: Schachermayer. $\square$

El Teorema 13 es el caso $\omega_0(m)=m^{1-\kappa}$. La prueba con medidas de Möbius de §5 queda como segunda prueba, no como la natural. Lectura: la propiedad de Nikodým del álgebra de Jordan es un fenómeno de «ninguna tasa uniforme», el mismo tipo que el Teorema 3.

### 11.4 Optimalidad de $(1+\kappa)/2$

No demostrada en ningún sentido. Cota inferior trivial para la clase: $x^\kappa$ (un $J$ con $\asymp x^\kappa$ puntos $\{n\alpha\}$, $\mu(n)=1$, a una sola escala). Heurística (cancelación en raíz cuadrada dentro de cada celda de $x/m$ puntos): el exponente verdadero sería $\max(\tfrac12,\kappa)$, por debajo de $(1+\kappa)/2$. Para probarlo haría falta la cota de arcos cortos $R_I(x)\ll(x\lvert I\rvert)^{1/2}x^\varepsilon$, uniforme en $I$; no la tengo.

### 11.5 Revisión de las pruebas de §§1–10

Repasadas una a una por mí en esta versión (casos frontera $x\in[2,4]$, $H=1$, $k<0$, capas vacías, conjuntos finitos en $\mathcal J^{(\kappa)}$). Un cambio de fondo: lo dicho en §5 y en el chat sobre el Teorema 13 como resultado que necesita Möbius queda corregido por 11.3. Además, 11.1 rebaja la novedad del Teorema 9 y del Corolario 21.

## 12. Correcciones tras la revisión independiente (v6)

Un revisor que no vio la redacción repasó los 24 enunciados. Ninguna prueba de la lista está rota. Cambios hechos:

1. Tras el Teorema 15: «(14) equivale a RH» era falso como estaba; solo vale RH ⟹ (14).
2. Corolario 22(b): el arco debe tener longitud positiva.
3. Corolario 20: lo que depende solo de las longitudes es $\max(\theta(B),\tfrac12)$.
4. Corolario 11: definidos $E_\theta$ y $T_\theta$; la equivalencia se enuncia para $\theta>\tfrac12$.
5. Teorema 15: añadidas las hipótesis «ideal propio» y «algún bloque con dos elementos» para que el álgebra no sea hereditaria.
6. Teorema 9: nota sobre extremos del intervalo y $H=1$. Teorema 13: $N\ge2$. Corolario 21: paso $m\le y\to n\le\alpha y$. Teorema 23: $\log(2H)$. Teorema 7: $\delta$ cuantificado.

Símbolos con más de un significado en esta nota (cada uno es local a su sección): $\omega$ (función de tasa en §2; conjunto de los naturales en §§6, 9); $I$ (intervalo en §§4, 10, 11; ideal en §6); $B$ (constante del Lema 6; conjunto de $\mathcal B_\alpha$ en §§9–10); $\lambda$ ($\lambda_K$ en el Teorema 15; $\lambda(A)$ en §9; $\lambda_N$ en (22)); $Q$ ($Q(x)$; $Q=x^{1/2}$ en el Teorema 23; conjunto de Nikodým en §9); $k$ (frecuencia de Fourier; índice de bloque; índice de capa); $K$ (constante $K_\alpha$; cota de bloques); $C$ ($C(\beta)$; constante del Teorema 5); $\lVert\cdot\rVert$ (distancia al entero más próximo; normas); $\alpha$ (en $[0,1)$ salvo en Beatty, donde $\alpha>1$). Símbolos usados y no listados en la tabla: $\delta>0$ (exponente del peso de $A_w$), $e(t)=e^{2\pi it}$, $H$ (grado de los polinomios de Selberg–Vaaler $S^\pm$), $d(\cdot)$ (densidad natural), $\mathcal G_\theta$ (Corolario 4), $L^\theta_x$ ((6) y Corolario 11).

No comprobado por el revisor ni por mí: las fuentes citadas no abiertas (Schachermayer, Valdivia 2013, López-Alfonso 2016, Drewnowski–Florencio–Paúl, el cuerpo de arXiv:1907.06050) y el Teorema `thm:val` de v4.
