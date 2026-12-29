# Valdivia–Nikodým v4

Theorem 8.2, pp. 11–13, covers every countable multiplicative Borel level from three onwards. The unrestricted Valdivia problem remains open in this paper.

## Scope of the revision

The comparison with the source at faba8b26ebf54bd9f480a04f7ab7400fc1c32484 gives eight changed blocks. These cover the tooltips, abstract, introduction, symbol table, theorem statement, uniform argument, end of the product argument and bibliography. The original product constructions remain available after the uniform proof. The embedded checker is unchanged.

## Theorem 8.2, first internal check

* The new statement begins “For every 3 ≤ ξ < ω₁”. The rank is used directly in Lemma 8.1. No predecessor is needed.
* Equation (8.2) includes the threshold 1/2. Every block has even size, including the root. Both the image of a selected block and its complement meet that threshold. This proves the two reductions in (8.3).
* At m = 1 the partition has two cells. The sets at depths below m are removed before division. In (8.5) the first tail index is r + 2. Equality at the threshold is allowed. No charge is evaluated by an infinite sum.
* The nodes in (8.6) form an antichain, including the node 1 at n = 0. The sequence (8.7) is weak-star null, while its mass at the free ultrafilter is always −1.
* For (8.8) the exceptional set is a finite union for subadditivity. The shorter levels are finite and may be discarded.
* In (8.9) the open sets are unions of clopen sets, so all output bits are continuous. Countable intersections preserve the multiplicative class at successors of limits as well.
* Four pdfLaTeX passes. No undefined references, duplicate labels or overfull boxes. The checker reported zero errors and 15 warnings. The warnings include scope and symbol prompts from unchanged text, the EuDML entry, and three back-references split across lines. All 14 back-references are visible. This check is not independent peer review.

## Sources specific to the extension

* Das, Savaş and Ghosal (2011), doi:10.1016/j.aml.2011.03.036. The article abstract identifies ideal-lacunary statistical convergence. The precise threshold formulation was checked in the abstract of E. Savaş, https://bilten.smm.org.mk/index.php/bilten/article/view/1807. Here the sequences are indicators.
* Drewnowski and Paúl (2000), p. 486, and Sobota and Żuchowski, arXiv:2510.19744v2, §6.2, p. 39, report the strongly nonatomic submeasure criterion of Drewnowski, Florencio and Paúl. The main proof is direct.
* Filipów and Kwela, arXiv:2307.16017v1, p. 26, report the Calbrix branch construction. Lemma 8.1 includes a proof.
* López-Pellicer (1997), Theorem 3.1, p. 265, is the input to Theorem 3.5. The unchanged references are documented in the source registry under work/valdivia/.
