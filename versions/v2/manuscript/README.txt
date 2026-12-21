Semi-Baxter numbers for 14-2-3 avoiders
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.

Build the article with Tectonic 0.17.0 in this directory.

    tectonic --untrusted note.tex

All references are included in note.tex. Theorem 1 proves the full label
distribution. Corollary 4 derives the four equal avoidance counts.
Links in the article give the Lean statements for the block distribution,
label rule and first three counts.

An independent finite comparison uses Python 3.10 or newer.

    python3 check.py

For each size from zero through eight the script enumerates all permutations,
tests the four patterns directly and compares their avoidance counts with
the succession rule. At positive sizes it also compares every label count.
At size five it checks the three occurrences in 15234 and the upper bound
of two occurrences for 2-14-3. The last row has 17734 in each pattern column and 34 distinct labels.
