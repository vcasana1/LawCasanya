# Valdivia_Nikodym: "Valdivia's question and webs of Nikodým sets"

Paper of Víctor Casaña-Giner (52 pages in v5). Not reviewed by an independent referee. Valdivia's question is not settled in ZFC.

| File | Content |
|---|---|
| `Valdivia_Nikodym_v5.{tex,txt,pdf}` | Latest version (2027-01-01) |
| `Valdivia_Nikodym_v4.{tex,txt,pdf}` | Version 4 |
| `Valdivia_Nikodym_v3.{tex,txt,pdf}` | Version 3 |
| `CorrectVCG_report_v4.txt`, `CorrectVCG_report_v5.txt` | Output of the CorrectVCG checker on v4 and v5 (0 ERROR) |
| `build/` | Programs that produced v4 from v3 and v5 from v4 |
| `../Casana-Giner_Valdivia_Nikodym-fuentes-verificadas.md` | Checked sources (in Spanish) |

Every `.tex` carries the CorrectVCG rules and checker after `\end{document}`. Compile with pdflatex, four passes (`pdfcomment` is required from v4 on).

## Versions

* v3 = v2 (the file received from the author, not in this repository) + "In 2013" in the abstract and the introduction + the proposition on the exceptional set of the CH algebra (Proposition 13.5 in v5).
* v4: corrections of the review of v2; one list of symbols (Section 2, right after the Introduction) instead of two notation tables; last section "Conclusions", then the bibliography; every symbol of the list has one meaning in the whole paper; Lemma 5.1 states and proves once that (N), (sN), (wN) pass to homomorphic images; Lemma 13.1 for subalgebras of arbitrary products; new Lemma 13.2 (disjoint humps); Propositions 21.3 and 22.3 stated as equivalences with explicit quantifiers; hover tooltips regenerated in the canonical format.
* v5: the remaining letter collisions (number of traces in Theorem 18.2, auxiliary integer in Lemma 14.1, radius in Theorem 22.2, reserved indices in Theorem 20.1, the supremum in Lemma 13.2, the bound in Theorem 18.2, the Hahn–Banach function in Lemma 11.3, the web of Theorem 16.4, the cover of Theorem 17.1(b), the sequences of Section 15); "Frolík" spelled correctly.

## build/

`patch_v2_to_v3.py` made v3. `run.py` applies `patches/a_front.py` … `patches/o_bib.py` to the body of v3 (lines addressed by their number in v3) and `build.py` writes the preamble and the tooltips: this gives v4. `run5.py` applies `patches/v5_fix.py` to v4 and `build5.py` gives v5. `inv.py`, `ctx.py`, `unit.py`, `forms.py`, `defs.py` are the inventories used to look for letter collisions. The paths inside the programs are those of the session in which they ran.
