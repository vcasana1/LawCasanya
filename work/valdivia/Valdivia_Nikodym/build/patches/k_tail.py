def apply(d):
    # --- Section 23: Conclusions
    d.rep(2297,2297,"\\section{Scope of the results}\\label{sec:scope}","\\section{Conclusions}\\label{sec:scope}")
    d.rep(2300,2300,"It leaves three distinct questions. Does ZFC alone give such a counterexample? Can one require minimal generation as in \\CGcite[Question~6.7]{SobotaZdomskyy2023}? Can an algebra itself have $\\sN$ without $\\wN$? The grid obstruction",
          "It leaves three questions open: whether ZFC alone gives such a counterexample, whether one can require minimal generation as in \\CGcite[Question~6.7]{SobotaZdomskyy2023}, and whether an algebra itself can have $\\sN$ without $\\wN$. The grid obstruction")
    # --- Lemma 4.1: homomorphic images stated and proved once
    d.rep(647,647,"$L_{\\mathfrak p}$ is an ideal. Also, $\\N$ passes to every principal ideal of $\\A$.",
          "Each of $\\N$, $\\sN$, $\\wN$ passes from a Boolean algebra to its homomorphic images. In particular $L_{\\mathfrak p}$ is an ideal, and $\\N$ passes to every principal ideal of $\\A$.")
    d.rep(650,650,"The onto map $c\\mapsto c\\wedge a$ from $\\A$ to $\\A\\res a$ preserves each property in the direction from domain to image. Pull covers or webs back by inverse image, and compose measures with the map. Surjectivity and \\CGeqref{eq:norm} give the required bound.",
          "An onto homomorphism of Boolean algebras preserves each property in the direction from domain to image. Pull covers or webs back by inverse image, and compose measures with the map. Surjectivity and \\CGeqref{eq:norm} give the required bound. This applies to the onto map $c\\mapsto c\\wedge a$ from $\\A$ to $\\A\\res a$.")
    d.rep(679,679,"By the inverse-image argument of Lemma~\\CGref{lem:join}, L\\'opez-Pellicer's theorem passes to $\\B$.","By Lemma~\\CGref{lem:join}, L\\'opez-Pellicer's theorem passes to $\\B$.")
    d.rep(1371,1371,"This product is a complete Boolean algebra. By L\\'opez-Pellicer's theorem \\CGcite[Theorem~3.1]{LopezPellicer1997} and the representation in the proof of Corollary~\\CGref{cor:sigmacomplete}, it has $\\wN$, hence $\\sN$.",
          "This product is a complete Boolean algebra, hence a homomorphic image of a $\\sigma$-algebra of sets by the Loomis--Sikorski theorem \\CGcite{Loomis1947}. By L\\'opez-Pellicer's theorem \\CGcite[Theorem~3.1]{LopezPellicer1997} and Lemma~\\CGref{lem:join}, it has $\\wN$, hence $\\sN$.")
    # --- old Section 10 (second notation section and second table) goes to the list of symbols
    for i in range(1089,1135): d.setline(i,None)
    d.rep(1729,1729,"have the meaning of Section~\\CGref{sec:notationB} with","have the meaning of Section~\\CGref{sec:symbols} with")
