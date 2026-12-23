# (wN) y (sN) en extensiones de forcing tipo Laver — demostración v1

Fecha: 21-12-2026. Estado: demostración de sesión, repasada paso a paso; **sin revisión independiente**. Novedad: no encontrada en búsqueda web (indicio débil). No consultado: cap. 21 de Kąkol–Kubiś–López-Pellicer–Sobota (2024), doi:10.1007/978-3-031-76062-4_21.

## Enunciado

**Teorema.** Sean $\mathcal A\in V$ un álgebra de Boole σ-completa en $V$ y $\mathbb P\in V$ un forcing propio, con la propiedad de Laver, que conserva no magros los reales de $V$. Si $G$ es $\mathbb P$-genérico, en $V[G]$ el álgebra $\mathcal A$ tiene la propiedad web de Nikodým (wN) y, por tanto, la fuerte (sN).

Definiciones (conjunto de Nikodým, red, (sN), (wN)): Sobota–Żuchowski, arXiv:2510.19744, Def. 5.6–5.8.

Citado [LIT], de Sobota–Zdomskyy, Israel J. Math. 232 (2019) 501–529, doi:10.1007/s11856-019-1872-8, arXiv:1909.09387 (leído en arXiv v1):
- (C1) Teorema 5.3: en $V[G]$, $\mathcal A$ tiene (N).
- (C2) Lema 2.9: si $(C_k)$ es anticadena, $\mathcal H$ es una familia no numerable casi disjunta y $\bigvee_{k\in H}C_k$ existe para todo $H\in\mathcal H$, entonces para cada familia numerable de medidas hay $H_0\in\mathcal H$ con $\mu(\bigvee_{k\in H_0}C_k)=\sum_{k\in H_0}\mu(C_k)$ para todas ellas.
- (C3) Cor. 5.4 y 6.3: la clase contiene Sacks, Sacks lado a lado, Silver, Miller y sus iteraciones de soporte numerable de longitud $\omega_2$; en el modelo de Miller $\omega_1<\mathfrak d=\mathfrak c$.
- (C4) Dieudonné: un subespacio de codimensión finita de un espacio tonelado es tonelado.

## 1. Hechos de ZFC para un álgebra con (N)

$L=L(\mathcal A)$ es el espacio de funciones simples con la norma del supremo; $L'=\mathrm{ba}(\mathcal A)$. Sea $\{\Delta_\sigma:\sigma\in\omega^{<\omega}\}$ una red sin hebra de conjuntos de Nikodým.

**(H0)** $\Theta=\{\sigma:\Delta_{\sigma\restriction m}$ es de Nikodým para todo $m\le|\sigma|\}$ es un árbol bien fundado con $\emptyset\in\Theta$. Si $\sigma\in\Theta$, el conjunto $\{n:\sigma^\frown n\in\Theta\}$ es vacío ($\sigma$ *terminal*) o un segmento final de $\omega$ (los superconjuntos de conjuntos de Nikodým lo son).

**(H1)** Si $\sigma$ es terminal hay $n_\sigma$ tal que $\mathrm{span}\{\chi_C:C\in\Delta_{\sigma^\frown n}\}$ es denso en $L$ para $n\ge n_\sigma$. (Si no, hay $\mu_n\ne0$ nula en $\Delta_{\sigma^\frown n}$ con $\|\mu_n\|=n$, acotada puntualmente en $\Delta_\sigma$.) *Hojas*: $\Lambda=\{\sigma^\frown n:\sigma$ terminal, $n\ge n_\sigma\}$.

**(H2)** Para $\lambda\in\Lambda$ hay $c_\lambda:\Delta_\lambda\to[0,\infty)$ tal que
$$M_\lambda=\{\mu\in\mathrm{ba}(\mathcal A):|\mu(C)|\le c_\lambda(C)\ \forall C\in\Delta_\lambda\}$$
no está acotado en norma. Es absolutamente convexo y débil*-cerrado. *Profundidad*: para todo $\mathcal Q\subset\mathcal A$ finito, $M_\lambda\cap\mathcal Q^\circ$ no está acotado, con $\mathcal Q^\circ=\{\mu:|\mu(Q)|\le1\ \forall Q\in\mathcal Q\}$.
Dem.: sea $U=M_\lambda^\circ\subset L$. Si $M_\lambda\cap\mathcal Q^\circ=(U\cup\chi_{\mathcal Q})^\circ\subset\beta B_{L'}$, entonces $\beta^{-1}B_L\subset U+\mathrm{acx}(\chi_{\mathcal Q})$, luego $E_0=\mathrm{span}\,U$ tiene codimensión finita y es tonelado (C4); $U$ es tonel de $E_0$, así que $U\supset\delta B_{E_0}$; $E_0$ es denso (contiene el span de $\Delta_\lambda$), luego $M_\lambda=U^\circ\subset\delta^{-1}B_{L'}$. Contradicción.

**(H3)** $\lambda$ *vive en* $R\in\mathcal A$ si para todo $\mathcal Q$ finito $\sup\{|\mu(C)|:\mu\in M_\lambda\cap\mathcal Q^\circ,\ C\le R\}=\infty$. Vive en $1$; es monótono en $R$; si vive en $R=R_1\sqcup\dots\sqcup R_q$, vive en algún $R_i$ (tomar $\mathcal Q=\bigcup\mathcal Q_i$).

**(H4) Troceo.** Si $\lambda$ vive en $R$, $\mathcal Q$ es finito, $\alpha>0$ y $q\ge1$, hay $P_1,\dots,P_q\le R$ disjuntos dos a dos y $\nu_1,\dots,\nu_q\in M_\lambda$ con $\sum_{Q\in\mathcal Q}|\nu_a(Q)|\le1$ y $|\nu_a(P_a)|>\alpha$. (Tomar $\nu$ pequeña en $\mathcal Q\cup\{R'\}$ y $C\le R'$ con $|\nu(C)|$ grande; $C$ y $R'\setminus C$ son ambos grandes; $\lambda$ vive en uno; el otro es candidato; seguir en el primero.)

**(H5) Riqueza.** Por recursión en el rango de $\sigma\in\Theta$: $R$ es $\sigma$-*rico* si hay infinitos $n$ tales que, o bien $\sigma$ es terminal, $n\ge n_\sigma$ y $\sigma^\frown n$ vive en $R$, o bien $\sigma^\frown n\in\Theta$ y $R$ es $\sigma^\frown n$-rico. $1$ es $\sigma$-rico; monótono; propiedad de partición como en (H3).

*Ítem*: un elemento de $\Theta\cup\Lambda$; «se cumple en $R$» significa rico (si está en $\Theta$) o vive (si está en $\Lambda$).

## 2. Construcción en $V$

Se supone, hacia contradicción y pasando a $\mathbb P\restriction p$, que $1$ fuerza que hay una red sin hebra de Nikodým; se fijan nombres para la red, $\Theta$, $n_\sigma$, $M_\lambda$. Se fija $\pi:\omega\setminus\{0\}\to\omega$ con $\pi(k)<k$ y $J_i=\pi^{-1}(i)$ infinito para todo $i$.

**Etiqueta del nivel $k\ge1$:** $q_k\in\omega$; $A^k_l\in\mathcal A$ ($l<q_k$) disjuntos dos a dos; $N_k\in\omega$; nombres $\tilde\nu^k_l$ de medidas con $1\Vdash\|\tilde\nu^k_l\|<N_k$.

**Objetos canónicos** (nombres definidos solo con las etiquetas de los niveles $\le k$): $R_1=1$, $\iota_0=\emptyset$ (la raíz de $\Theta$). Para $k\ge1$:
- *descartes*: para cada ítem $\iota_i$, $i<k$, sea $l_k(i)$ el menor $l<q_k$ tal que $\iota_i$ se cumple en $A^k_l\wedge R_k$, si existe; $\kappa_k=\{l_k(i):i<k\}$;
- $R_{k+1}=R_k\setminus\bigvee\{A^k_l:l<q_k,\ l\notin\kappa_k\}$;
- si $\iota_{\pi(k)}\in\Theta$, $\iota_k$ es su hijo $\iota_{\pi(k)}{}^\frown n$ con $n$ mínimo que es un ítem, se cumple en $R_{k+1}$ y no está en $\{\iota_0,\dots,\iota_{k-1}\}$; en otro caso $\iota_k$ no existe.

Invariante (forzado por $1$, por las propiedades de partición): todos los ítems $\iota_0,\dots,\iota_k$ se cumplen en $R_{k+1}$.

*Conjuntos malos*: $e_{k,i,l}=\{l'<q_k:|\tilde\nu^i_l|(A^k_{l'})\ge2^{-k}\}$ para $i<k$, $l<q_i$; $b_k=\kappa_k\cup\bigcup e_{k,i,l}$. Entonces
$$|b_k|\le\beta_k:=k+2^k\sum_{i<k}q_iN_i .$$

**Árbol $T\subset\mathbb P^{<\omega}$ con etiquetas.** Dado $t\in T$ de longitud $n-1$ y $p\in\mathbb P$:
1. $s\le p$ decide $\kappa_k$ para $k<n$, y con ello $R_n=R^*\in\mathcal A$;
2. $q_n=(n+1)\beta_n+1$; sea $\mathbb F_{n-1}$ el álgebra finita generada por los $A^k_l$, $k<n$. Por (H4) hay nombres $\dot A_l,\dot\nu_l$ ($l<q_n$) tales que $s$ fuerza: $\dot A_l\le R^*$ disjuntos dos a dos y, **si $\iota_{\pi(n)}$ es una hoja $\lambda$**, $\dot\nu_l\in M_\lambda$, $\sum_{Q\in\mathrm{at}(\mathbb F_{n-1})}|\dot\nu_l(Q)|\le1$, $|\dot\nu_l(\dot A_l)|>n+1$;
3. $s'\le s$ decide $\dot A_l=A^n_l$ y una cota $\|\dot\nu_l\|<N_n$; $\tilde\nu^n_l=\dot\nu_l$ si $\|\dot\nu_l\|<N_n$, y $0$ si no.

Se pone $t^\frown s'\in T$ con esa etiqueta. Los sucesores de cada nodo son densos en $\mathbb P$.

## 3. En $V[G']$

Sean $\mathfrak N\prec H(\theta)$ numerable con todo lo anterior, $q_0$ condición $(\mathfrak N,\mathbb P)$-genérica y $G'\ni q_0$ genérico.

**Lema A** (refuerzo del Lema 4.2 de S–Z). Hay una rama $(p_n)\in V$ de $T\cap\mathfrak N$ tal que $I=\{n:p_{n-1}\in G'\}$ cumple $|I\cap J_i|=\omega$ para todo $i$.
Dem.: $X_{k,i}=\{$ramas con $p_n\notin G'$ para todo $n\ge k$ con $n+1\in J_i\}$ es cerrado; si las ramas de $V$ estuvieran en $\bigcup X_{k,i}$, algún $X_{k,i}$ contendría un abierto básico $U_t$; se alarga $t$ a $t'$ con $|t'|\ge k$, $|t'|+1\in J_i$, y la predensidad bajo $q_0$ de los sucesores en $\mathfrak N$ da $p\in G'$ con $t'^\frown p\in T$, contradicción.

**Lema B** (refuerzo del Lema 4.4). Hay $\mathcal H\subset[\omega]^\omega\cap V$ no numerable, casi disjunta, con $|H\cap I\cap J_i|=\omega$ para todo $H\in\mathcal H$ y todo $i$.
Dem.: por no magrez hay en $V$ particiones $J_i=\bigsqcup_nB^i_n$ con $|B^i_n\cap I|=\omega$. Con $\{D_\tau:\tau\in2^{<\omega}\}\in V$ ($D_\tau=D_{\tau0}\sqcup D_{\tau1}$ infinitos) y $x\in2^\omega\cap V$, sea $H^x_k=\bigcup\{B^i_n:i\in\omega,\ n\in D_{x\restriction k}\setminus D_{x\restriction(k+1)}\}$ y $g^x_i(k)=\min(I\cap J_i\cap H^x_k)$. El conjunto de $f$ con $f(k)\le g^x_i(k)$ para casi todo $k$, para algún $i$, es magro; se toma $f^x\in V$ fuera y $H^x=\bigcup_k(H^x_k\cap f^x(k))$.

A lo largo de la rama las etiquetas están en $V$. Para $n\in I$, como $p_{n-1}\in G'$ decidió bien los descartes:
- (α) $A^n_l\le R_n$ para todo $l<q_n$;
- (β) si $\iota_{\pi(n)}$ es una hoja $\lambda$: $\tilde\nu^n_l\in M_\lambda$, $\sum_{\mathrm{at}(\mathbb F_{n-1})}|\tilde\nu^n_l|\le1$, $|\tilde\nu^n_l(A^n_l)|>n+1$.

**Laver.** $k\mapsto b_k$ está en $\prod_k\{c\subset q_k:|c|\le\beta_k\}$; hay en $V$ un abanico $S$ con $|S(k)|\le k+1$ y $b_k\in S(k)$. Como $q_k>(k+1)\beta_k$, hay $(m_k)\in V$ con $m_k<q_k$, $m_k\notin\bigcup S(k)$; en particular $m_k\notin b_k$.

**Disjuntar.** $C_k=A^k_{m_k}\setminus\bigvee_{i<k}A^i_{m_i}$, sucesión en $V$, anticadena. Si $n\in I$, por (α) y $m_i\notin\kappa_i$ se tiene $C_n=A^n_{m_n}$.

**Unión.** Por Lema B y (C2) hay $H_0\in\mathcal H$ con σ-aditividad en $B=\bigvee_{k\in H_0}C_k\in\mathcal A$ para todas las $\tilde\nu^n_l$. Si $n\in I\cap H_0$ y $\iota_{\pi(n)}$ es una hoja $\lambda$, con $\nu=\tilde\nu^n_{m_n}$:
$$|\nu(B)|\ \ge\ |\nu(A^n_{m_n})|-\Big|\nu\Big(\bigvee_{k<n,\,k\in H_0}C_k\Big)\Big|-\sum_{k>n}|\nu|(A^k_{m_k})\ >\ (n+1)-1-\sum_{k>n}2^{-k}\ >\ n-1 .$$
(El segundo término es un elemento de $\mathbb F_{n-1}$; el tercero usa $m_k\notin e_{k,n,m_n}$.) Luego, para toda hoja designada $\lambda=\iota_i$,
$$\sup\{|\mu(B)|:\mu\in M_\lambda\}=\infty .$$

## 4. Contradicción

$S_B=\{\sigma:B\in\Delta_{\sigma\restriction m}\ \forall m\le|\sigma|\}$ es un árbol con $\emptyset\in S_B$ que contiene casi todos los hijos de cada uno de sus nodos. Cada nodo designado de $\Theta$ recibe infinitos hijos designados (uno nuevo en cada etapa $k$ con $\pi(k)$ igual a su índice). Bajando desde $\emptyset$ por nodos designados de $S_B$ se llega, por buena fundación, a un terminal designado $w\in S_B$, y a una hoja designada $\lambda=w^\frown n\in S_B$. Entonces $B\in\Delta_\lambda$ y $M_\lambda$ está acotado en $B$ por $c_\lambda(B)$. Contradicción. ∎

Caso (sN): $\Theta=\{\emptyset\}$, las hojas son los niveles del recubrimiento.

## 5. Notas

- El argumento no usa el punto de concentración de Nikodým; usa ítems con propiedad de partición y descartes canónicos (definidos en la extensión, no decididos nodo a nodo).
- Observación sobre arXiv:1909.09387v1: la condición (iv) de su Prop. 3.1 (los elementos no descartados forman anticadena) no se sigue de la construcción cuando las condiciones de una rama son incompatibles, porque cada nodo decide los descartes anteriores con su propia condición. Se repara como aquí (descartes canónicos, disjuntar al final, variaciones en los conjuntos malos, joroba respecto de los átomos de $\mathbb F_{n-1}$). No comprobado contra la versión de la revista; no afecta al enunciado (C1).
- No resuelve la pregunta de Valdivia. Queda abierto lo que preguntan Sobota–Zdomskyy, Topology Appl. 323 (2023) 108298, doi:10.1016/j.topol.2022.108298, arXiv:2105.12467, Preguntas 6.6 y 6.7: con ◇, ¿hay un álgebra con (N) y sin (sN)? ¿tiene (sN) su álgebra minimalmente generada?
- Sustituye a la fusión con candidatos para el modelo de Sacks (pieza 1), que no hace falta escribir.

## Estado al cierre de la sesión (21-12-2026) y pendientes

**Pregunta 6.6 de Sobota–Zdomskyy (con ◇, ¿(N) sin (sN)?): sin veredicto.** Lo que hay, todo [DED] de sesión y sin revisar:
- Diseño tanteado: bloques clopen disjuntos $U_d$, fila $d$ de medidas de Radon sin átomos soportadas en $U_d$, extensiones simples como en arXiv:2105.12467, Teorema 3.1.
- Condición necesaria: al añadir el supremo de una anticadena que converge a un punto, las filas que se desacotan están entre las ya desacotadas en los elementos de la anticadena, más la del bloque del punto partido. Para conservar el recubrimiento malo, cada sucesión anti-Nikodým adivinada debe matarse con jorobas de nivel acotado.
- Caso resuelto: si el punto de concentración está dentro de un bloque $d$, las jorobas se toman dentro del bloque y tienen nivel $\le d+1$.
- Caso abierto: punto de concentración en la corona (fuera de todos los bloques), con jorobas sobre trozos de bloques $d_n\to\infty$ donde la fila propia no está acotada. Hacen falta compañeros que compensen dentro del mismo átomo; con fibras finitas aparecen medidas de soporte finito que anulan la clase acotada y rompen (N).
- Diseño muerto: bloques $\wp(\omega)$ con filas tipo Rademacher. El límite por ultrafiltro de las filas normalizadas anula la clase acotada. En general las filas normalizadas deben tender a cero puntualmente en el álgebra del bloque.
- Alternativa si el caso abierto falla por razón estructural: intentar (sN) para el álgebra de su Teorema 3.1 (Pregunta 6.7).

**Referencias pendientes de incorporar a LIBRARY TOTAL cuando Doktor lo pida:** arXiv:1909.09387; arXiv:2105.12467; arXiv:2510.19744; Moltó, doi:10.1017/S0308210500015419; Sobota–Zdomskyy (Sacks), doi:10.1016/j.topol.2017.08.005; Ferrando–López-Alfonso–López-Pellicer, doi:10.2298/FIL1908409F; Ferrando–López-Pellicer, doi:10.1007/BF01446926; Drewnowski–Paúl (2000), eudml.org/doc/42434; López-Alfonso et al., doi:10.3390/math10152660.

**Verificaciones debidas:** revisión independiente de esta demostración; completitud $\Sigma^0_3$ usada para $\mathcal Z\otimes\mathcal Z$ (Kechris §23.A, citado de memoria); cap. 21 de Kąkol–Kubiś–López-Pellicer–Sobota (2024).

## Notación

$\mathbb P$ forcing; $G,G'$ genéricos; $\mathfrak N$ submodelo; $T$ árbol de condiciones, $t$ nodos, $p,s,s'$ condiciones; $\Delta_\sigma$ red; $\Theta$ árbol de nodos de Nikodým; $\Lambda$ hojas; $M_\lambda$ testigos; $\iota_i$ ítems; $\pi$, $J_i$ contabilidad; $q_k,A^k_l,N_k,\tilde\nu^k_l$ etiquetas; $R_k$ restos; $\kappa_k$ descartes; $e_{k,i,l},b_k$ conjuntos malos; $\beta_k$ cota; $\mathbb F_n$ álgebra finita; $I$ niveles con condición en $G'$; $S$ abanico de Laver; $m_k$ selección; $C_k$ anticadena final; $\mathcal H,H_0$ familia casi disjunta; $B$ elemento final; $S_B$ árbol de $B$.