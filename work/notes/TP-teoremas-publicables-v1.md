# TP: teoremas publicables por sí solos (v1, 20-12-2026)

Base: `Theorems_and_Proofs_v14.tex` del repositorio `vcasana1/Theorems_and_Proofs` (commit 58c4bdb; las etiquetas `v14` y `v16` apuntan a ese commit; no hay fichero v16 ni v18 en GitHub). Identificadores de la v14.

Alcance: de los 576 teoremas propios con prueba incluida se leyeron unos 125 enunciados. Las pruebas no se volvieron a comprobar en esta pasada. La novedad frente a la literatura no está comprobada salvo donde se indica. Los envíos en curso de Doktor no se tienen en cuenta para incluir o excluir.

Estado: INC = incondicional; EXT = con entradas externas citadas; RH = lleva estrella RH.

## A. Conteo de libres de cuadrados y signos de Möbius (cap. 7, 54)

| # | ID | Contenido | Estado | Paso que falta |
|---|---|---|---|---|
| 1 | U00318 | Q(n) mod q independiente de los patrones locales de libres de cuadrados | INC | novedad frente a Cellarosi–Sinai, Sarnak |
| 2 | U00398 | lo mismo con tasa (log log x / log x)^{1/2} | EXT | mejorar la tasa |
| 3 | U00395 | lo mismo en ventanas h ≥ 2x^ϑ, ϑ<1/5, con peso periódico | EXT | — |
| 4 | U00357, U00380 | espectro de Fourier–Bohr vacío, medida de Rajchman; extensión del odómetro de Mirsky por el cociclo de conteo, ergódica | INC | — |
| 5 | U00372 | el hueco tras un libre de cuadrados no correlaciona con su signo | INC | — |
| 6 | U00349 | un signo μ(n+j) es log-independiente de la escala M(n)/w(n), de e(θQ(n)), del patrón y de pesos casi periódicos; también para λ | EXT (Tao) | — |
| 7 | U00364, U00366 | número impar de signos log-independiente del patrón y del residuo; patrones de signos de longitud ≤3 dentro de patrones de libres de cuadrados con densidad d_P(b,r)/2^{|I|} | INC en el libro | comparar con Tao–Teräväinen y Matomäki–Radziwiłł–Tao |
| 8 | U00383 | característica de ventana c_θ(t) ≪ t^{-A} para todo A | EXT (Gorodetsky–Mangerel–Rodgers) | — |
| 9 | U00428 | cotas anti-balísticas de ocupación en intervalos cortos | EXT (Matomäki–Teräväinen) | — |
| 10 | U02661 | Chowla logarítmico de dos puntos en tiempo ordinal de libres de cuadrados | EXT (Tao) | — |
| 11 | U00251 | ley exacta de desfase de Cesàro, límite (C(2q,q)/4^q)^j con error explícito | INC | — |

## B. Producto de senos regularizado y C_g (cap. 11, 26, 71, 82)

| # | ID | Contenido | Estado | Paso que falta |
|---|---|---|---|---|
| 12 | U03240 | C_p² > 2 C_{p-1}C_{p+1}(π/2)^{d(p-1)+d(p+1)-6} en todo primo p≥5 | INC | — |
| 13 | U03239, U03245 | Δ²R(n) es una función divisor filtrada; R(n) como serie sobre d(m)−2 | INC | — |
| 14 | U03246 | transferencia de exponentes del problema del divisor a R(n) | EXT (Li–Yang) | — |
| 15 | U03248 | media cuadrática de R con constante ζ(3/2)⁴/(6ζ(3)) | EXT | R(n)=Ω(n^{1/4}) |
| 16 | U03253, U03254 | ley de paridad y espectro racional de R | INC | — |
| 17 | U03260 | Δ²H(n) es una ventana local de μ | INC | — |
| 18 | U03256, U03257 | curvatura media en primos (2.9386…), momentos y tamaño típico | EXT | — |
| 19 | U01094, U03019 | Σ_{k∤n} log|sin(πn/k)| = −C_g n + O(n^{1/3}log²n + d(n)log n); tramo k≤√n igual a −(log 2)√n | EXT | — |
| 20 | U01187 | cuatro series convergentes para C_g (ζ(2k), log, ζ'(2j), Λ(n)) | INC | — |
| 21 | U00575, U00579 | C_g como constante óptima del contraste de Ramsey térmico: p₀ < V₁ < (e^{C_g}/2)p₀ | INC | revista de física |
| 22 | U01121–U01125 | medida de Mahler con peso ψ'(1+x): valores en ciclotómicos, signo (−1)^{ω(m)+1} | INC | — |
| 23 | U01138, U01148, U01142 | A(s)≠0 para 0≤σ≤1, |t|≥9; regiones sin ceros de G y sin soluciones de G=A por la varianza | INC | — |
| 24 | U01724 | cotas Ω± de W(X) a escala X^{3/2} con residuo explícito | INC (usa L0023) | — |

## C. Log-seno y proceso seno (cap. 41)

| # | ID | Contenido | Estado | Paso que falta |
|---|---|---|---|---|
| 25 | U02239, U02241, U02243 | ∫ g K² = log 2; detector log-seno que separa el proceso seno del modelo de media retícula de Lagarias–Rodgers | INC | versión para ceros de ζ (hoy U02245, condicional) |

## D. Liouville (cap. 39, 42, 73, 88, 91)

| # | ID | Contenido | Estado | Paso que falta |
|---|---|---|---|---|
| 26 | U02184, U02196 | perfil microscópico racional de Σλ(n)λ(⌊e^u n⌋), incondicional con tasa (log X)^{-κ} | INC vía U02194 | — |
| 27 | U02186, U02188 | ventana de mayoría incondicional a la derecha de log m | INC | — |
| 28 | U02211 | niveles impares k≥3, media logarítmica → 0 | INC en el libro | — |
| 29 | U02260, U02263 | palabras de signos sobre la máscara de libres de cuadrados con energía convergente y excursiones n^α, 1/2<α<2/3 | INC | — |
| 30 | U03747 | realización ternaria determinista con soporte de μ, sumas O(√n), Chowla de orden dos y de orden impar | INC | — |
| 31 | U00482 | energía coerciva de una excursión negativa: A ≥ (H³−H)/3 | INC | — |
| 32 | U03076 | una excursión alta fuerza muchos retardos positivos | INC | — |
| 33 | U03710 | teorema espectral 3-ádico exacto (‖Δ_jη‖²=3^{1−j}) | INC | — |

## E. Aproximación de ceros corregida con primos (cap. 5, 52, 61, 66, 85)

| # | ID | Contenido | Estado | Paso que falta |
|---|---|---|---|---|
| 34 | U00136 | media cuadrática del defecto ordinal: (1/2π²)log(1/c), uniforme en c | EXT (Selberg–Fujii) | — |
| 35 | U02862 | colas exponenciales estiradas del defecto | INC en el libro | — |
| 36 | U02583, U02588 | segundo paso de Newton y todos los pasos: error cuadrático medio O(1)/log²T tras log*T+O(1) pasos | INC en el libro | — |
| 37 | U02867 | multiplicidad de los puntos corregidos | INC en el libro | — |
| 38 | U03469 | obstrucción de corte subpolinómico al cuarto momento | EXT (Fujii) | — |
| 39 | U03464 | obstrucción de cuarto momento a la saturación | INC | — |
| 40 | U03455 | fallo incondicional de la contención entre ceros vecinos | INC | — |
| 41 | U03459 | cuarto momento ≪T y Σ|taucm_k−γ_k|² ≪ T/log T, sin RH | EXT | — |
| 42 | U00168, U00179 | casi ortogonalidad de las potencias de primo en los puntos RvM: ‖G−I‖ ≪ T^{b−1}log T+(log T)^{-1/2} | INC | — |
| 43 | U00203 | primera fórmula de resonancia de productos: (1/π²L)log(c/(1−c)) | INC | — |
| 44 | U00213, U00224 | fracción de ceros simples en la recta ≥ 1−4E_T(F), con el 4 óptimo; certificado de partición de colisiones | INC | — |
| 45 | U02961, U02967, U03509 | varianza (1/2π²)log log T a corte fijo; covarianza negativa entre bandas consecutivas | INC en el libro | — |
| 46 | U03480 | separación uniforme de índices distantes | INC | — |

## F. Sistema ζ_RvM (cap. 84)

| # | ID | Contenido | Estado | Paso que falta |
|---|---|---|---|---|
| 47 | U03275, U03287 | sup |Σ e^{iuτ_k}| ≪ 1+log N; el centroide RvM converge con error (log N)²/N | INC | — |
| 48 | U03294 | π_RvM(x)−li(x) = O(√x(log log x)²/log x), sin hipótesis sobre ζ | INC | — |
| 49 | U03314, U03315, U03316 | constante de transición <0.97960; ζ_RvM no tiene serie de Dirichlet absolutamente convergente; M_RvM(x)=L+O(x^{1/2+ε}) | INC | — |

## G. Bases de Riesz, Hankel, matrices (cap. 19, 38, 46, 62, 74, 84)

| # | ID | Contenido | Estado | Paso que falta |
|---|---|---|---|---|
| 50 | U03447 | no hay (A₂) ni BMO para los ceros desplegados de ζ, sin RH | EXT | contrastar con Lyubarskii–Seip, Pavlov |
| 51 | U03442 (=U03130) | teorema de Avdonin con longitud de bloque variable | INC | contrastar con Avdonin–Ivanov |
| 52 | U02119, U02120 | ley del exponente de borde para determinantes de Hankel: log D_N/(N² log N) → −β | INC | comparar con asintótica conocida |
| 53 | U02104 | rango de desplazamiento ≤2 de las matrices de Li–Weil reflejadas | INC | — |
| 54 | U02139 | espectro exacto de los operadores de Jacobi infinitos, x_γ=(4γ²−1)/(4γ²+1) | RH | — |
| 55 | U02293, U02297, U02299, U02303, U02305 | matriz de superficie de Möbius: inversa exacta, Tr G_N^{-1}=2Στ(n)−τ(N)−2N+1, λ_max ≥ (4/π²+o(1))N²/log N, fórmula CRT de Q_N | INC | — |
| 56 | U00689, U00695 | fórmula explícita uniforme hasta N=o(√(T log T)) y positividad incondicional λ_min ≥ 1−(log L+C)/log T | INC | — |
| 57 | U00740, U00745 | transferencia de primos en norma de operador para conductores 2^J3^K ≤ X^A | EXT / INC en el libro | — |
| 58 | U02899, U02903 | umbral de Hilbert–Schmidt en Re s>1/2 y traza exacta C_P·P''(s+w) | INC | — |

## H. Turing–Jensen y varios (cap. 32, 93)

| # | ID | Contenido | Estado | Paso que falta |
|---|---|---|---|---|
| 59 | U03756 | cotas explícitas de N(T) y S(T) para todo T≥1, constante principal 0.08382 | EXT | — |
| 60 | U03758 | cota híbrida: constante principal por debajo de la barrera 0.0786252… de la familia de discos | EXT (cerco numérico U03780) | — |
| 61 | U01943, U01944 | raíz crítica: h_x = M(x)(log x)²/x·(1+O(1/log x)); h_x=0 ⇔ M(x)=0 para x grande | INC | — |

## Descartados como resultado nuevo

- U02916: equidistribución conjunta de (γ log p, γ log q), clásica (Landau, Hlawka).
- U03590: continuación meromorfa de la función de Cramér con polos en log p^m, de Cramér (1919).
- U02956: contracción L¹ de subniveles, elemental (fórmula de capas).
- U02942, U02940: certificados de Rouché/Taylor, elementales.
- U00288, U00110, U01033: clásicos o identidades inmediatas.
