# Álgebra de Nikodým para Möbius y paso a espacios tonelados (v1, 30-12-2026)

Etiquetas: [LIT] literatura, [DED] deducido aquí, [ADAPT] método conocido sobre objeto nuevo.

## 0. Corrección a lo dicho antes en el chat

Dije que la propiedad de Nikodým (N) «no tiene por qué pasar a la imagen» del álgebra de Jordan. Es falso: (N), (sN) y (wN) pasan a toda imagen homomorfa. Es el argumento de imagen inversa del Lema `lem:join` de Casana-Giner_Valdivia_Nikodym_v4 (medidas compuestas con el homomorfismo; cubiertas y redes llevadas hacia atrás; sobreyectividad para la norma).

## 1. El álgebra

Sea $\alpha$ irracional, $\mathcal J$ el álgebra de subconjuntos Jordan-medibles de $[0,1]$ y

$$A_J=\{n\ge1:\ \{n\alpha\}\in J\},\qquad \mathcal A_\alpha=\{A_J:\ J\in\mathcal J\}.\tag{1}$$

$J\mapsto A_J$ es un homomorfismo booleano de $\mathcal J$ sobre $\mathcal A_\alpha$.

**Teorema 1.** $\mathcal A_\alpha$ tiene (N), (sN) y (wN). Por tanto $\ell^\infty_0(\mathcal A_\alpha)$ (funciones simples sobre $\mathcal A_\alpha$, norma del supremo) es tonelado, y no es completo.

*Prueba.* [LIT] $\mathcal J$ tiene (N): Schachermayer 1982, Dissertationes Math. 214, Prop. 3.2–3.3 (comprobado solo por citas secundarias: Sobota; Głodkowski–Widz). [LIT] $\mathcal J(K)$ tiene (sN): Valdivia 2013; (wN): López-Alfonso 2016 (de memoria, sin abrir). [DED] paso a la imagen: §0. $\square$

Variante en dimensión $d$: $\{n:(\{n\alpha_1\},\dots,\{n\alpha_d\})\in J\}$, $J\in\mathcal J([0,1]^d)$. Con $\alpha_1=1/q$ contiene las progresiones módulo $q$.

Hechos de $\mathcal A_\alpha$ [DED]: contiene todos los conjuntos finitos (un punto es Jordan-medible y $n\mapsto\{n\alpha\}$ es inyectiva); todo $A_J$ tiene densidad $|J|$. Si el conjunto de los libres de cuadrados pertenece a alguna de estas álgebras: sin comprobar.

Segunda álgebra, de v4: $\mathcal Z\cup\mathcal Z^*$ (densidad cero o uno) tiene (N)=(sN)=(wN) (Teorema `thm:val` de v4 + Drewnowski–Paúl). Leído v4 hasta la Prop. `prop:product`; las secciones de densidad y de rangos de Borel no las he revisado.

## 2. Las medidas de Möbius

$$\nu^{\omega}_N(A)=\frac{\omega(N)}{N}\sum_{n\le N,\ n\in A}\mu(n),\qquad A\in\mathcal A_\alpha,\tag{2}$$

con $\omega(N)=N^{1-\theta}$ o cualquier $\omega\to\infty$. $M(N)=N\,\nu_N(\mathbb N)/\omega(N)$.

**Lema 2 [DED].** $\sup_{A\in\mathcal A_\alpha}|\nu^\omega_N(A)|\ge \frac{\omega(N)}{N}\#\{n\le N:\mu(n)=1\}\sim\frac{3}{\pi^2}\omega(N)$.

*Prueba.* $J=\{\{n\alpha\}:n\le N,\mu(n)=1\}$ es finito, luego Jordan-medible, y $A_J\cap[1,N]=\{n\le N:\mu(n)=1\}$. El recuento sale de $Q(N)\sim6N/\pi^2$ y $M(N)=o(N)$. $\square$

**Teorema 3 (sin tasa).** Para todo $\alpha$ irracional y toda $\omega\to\infty$ existe $J\in\mathcal J$ con

$$\sum_{n\le N,\ \{n\alpha\}\in J}\mu(n)\ne O\!\big(N/\omega(N)\big),\tag{3}$$

mientras que para todo $J\in\mathcal J$ la suma es $o(N)$.

*Prueba.* (3): Teorema 1 + Lema 2 (una sucesión puntualmente acotada tendría normas acotadas). $o(N)$: [LIT] Davenport para intervalos + aproximación de $J$ por dentro y por fuera con uniones finitas de intervalos. $\square$

Nota: (3) también sale a mano [DED] con $J$ cerrado numerable (puntos $\{n\alpha\}$, $\mu(n)=1$, tomados en bloques y convergiendo a un punto). El teorema de Schachermayer no es imprescindible aquí.

**Corolario 4 [DED].** Para $\theta<1$, la clase $\mathcal G_\theta=\{A\in\mathcal A_\alpha:\sum_{n\le N,n\in A}\mu(n)=O_A(N^\theta)\}$ no es un conjunto de Nikodým para $ba(\mathcal A_\alpha)$. Con (sN): en toda cubierta creciente $\mathcal A_\alpha=\bigcup_mQ_m$ hay un $Q_m\not\subset\mathcal G_\theta$. $\mathcal G_\theta$ es cerrada por uniones disjuntas; es cerrada por complementos si y solo si $M(N)=O(N^\theta)$; no es cerrada por intersecciones.

**Teorema 5 (uniformidad) [DED].** Si $\mathcal B$ es un álgebra con (N), imagen o subálgebra, y $\mathcal B\subset\mathcal G_\theta$, entonces existe $C$ con

$$\sum_i\Big|\sum_{n\le N,\ n\in B_i}\mu(n)\Big|\le C\,N^\theta\tag{4}$$

para toda partición finita $\{B_i\}\subset\mathcal B$ y todo $N$, con $C$ independiente del número de piezas. En particular $\mathcal B$ no contiene los conjuntos finitos.

## 3. El espacio tonelado donde RH es una sola pertenencia

Para $\delta>0$ sea

$$A_w=\Big\{f(t)=\sum_{k\ne0}c_ke(kt):\ \|f\|_w=\sum_{k\ne0}|c_k|\,|k|^{1/2+\delta}<\infty\Big\},\qquad E=\mathbb C\mathbb 1\oplus A_w,\tag{5}$$

$$L^\theta_x(c_0+f)=x^{-\theta}\sum_{n\le x}\mu(n)\big(c_0+f(n\alpha)\big).\tag{6}$$

$E$ es de Banach, luego tonelado; cada $L^\theta_x$ es continuo.

**Teorema 6 [ADAPT: desigualdad maximal de Carleson–Hunt + Borel–Cantelli].** Para casi todo $\alpha$ existe $K_\alpha$ tal que, para toda $f\in A_w$ y todo $x\ge2$,

$$\Big|\sum_{n\le x}\mu(n)f(n\alpha)\Big|\le K_\alpha\,\|f\|_w\,x^{1/2}\log x.\tag{7}$$

*Prueba.* $S_x(\beta)=\sum_{n\le x}\mu(n)e(n\beta)$, $M_j=\max_{x\le2^j}|S_x|$. Carleson–Hunt: $\|M_j\|_{L^2}\le c\,2^{j/2}$. Con $C(\beta)=\sup_{x\ge2}|S_x(\beta)|/(x^{1/2}\log x)$ se tiene $\int_0^1C^2\le c'\sum_jj^{-2}=B$. Como $\beta\mapsto k\beta$ conserva la medida, $\mathrm{med}\{\alpha:C(k\alpha)>|k|^{1/2+\delta}\}\le B|k|^{-1-2\delta}$, sumable en $k\ne0$. Borel–Cantelli: para casi todo $\alpha$, $C(k\alpha)\le K_\alpha|k|^{1/2+\delta}$ para todo $k\ne0$. Entonces $\sum_{n\le x}\mu(n)f(n\alpha)=\sum_kc_kS_x(k\alpha)$ y se suma. $\square$

**Corolario 7.** Para esos $\alpha$ y todo $\theta>\tfrac12$: el hiperplano $A_w$ está en $E_\theta$ con constante uniforme, sin hipótesis; y

$$\text{RH}\iff\mathbb 1\in E_\theta\ \forall\theta>\tfrac12\iff T_\theta\text{ es un tonel de }E\ \forall\theta>\tfrac12\iff\sup_x\|L^\theta_x\|_{E'}<\infty\ \forall\theta>\tfrac12.\tag{8}$$

El único vector que falta es $\mathbb 1$.

## 4. Abierto

1. Entre $A_w$ (cota $x^{1/2}\log x$) y los indicadores de $\mathcal A_\alpha$ (sin tasa): qué subálgebras $\mathcal B$ con (N) caben en $\mathcal G_\theta$. Intervalos: por Vaaler sale $|I|M(x)+O(x^{2/3+\delta})$ para casi todo $\alpha$ (esbozo, sin escribir la prueba).
2. Lo mismo con $\mathcal Z\cup\mathcal Z^*$ y las sumas de Fubini de v4.
3. No he buscado en la literatura si el Teorema 6 o (3) están publicados.

Recuento de rutas: 3 [LIT]/[ADAPT] (Teorema 1, Davenport, Teorema 6), 4 [DED] (Lema 2, Corolario 4, Teorema 5, formulación (8)). La (8) y el Teorema 5 no los conozco en la literatura; no buscado.
