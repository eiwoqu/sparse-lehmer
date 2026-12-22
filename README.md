# Sharp Mahler measure bound through five nonzero terms

**Xuchen Zhang** · 22 December 2026 · Unreviewed preprint

The [paper](PAPER.md) concerns integer polynomials in one variable. Theorem 1 covers at most five nonzero terms in arbitrary degree and height. Proposition 2 verifies six terms through reduced degree 36, including all the known equality representatives listed there. Proposition 3 gives a necessary spacing condition for six terms in arbitrary degree. The unrestricted six-term bound and the general strong Lehmer problem are outside the conclusions of this paper.

Xuchen Zhang directed the project and coordinated the release. AI systems led the derivations, coding, checks and writing. This preprint has not been peer reviewed or formally verified. The equality examples occur in prior work. No priority claim is made.

## Reproduce the finite calculations

Use Python 3.12 with assertions enabled. No third-party packages, network or data downloads are needed. From the directory containing this file, run

~~~sh
python3 -I -S -B verify.py
~~~

Compare stdout with [expected.txt](expected.txt). On a system with a POSIX shell and `cmp` the comparison can be automated with

~~~sh
python3 -I -S -B verify.py > observed.txt && cmp expected.txt observed.txt
~~~

The program generates the parameter ranges from Sections 2 and 5, uses exact root squaring, and checks the equality representatives. It also verifies the rational isolating signs and the numerical comparison for Proposition 3. The analytic reductions in Sections 2–4 and 6 require mathematical review. The run covers 332,688 cases and normally takes seconds to minutes on one CPU core.

The original code in [verify.py](verify.py) is licensed under the [MIT License](LICENSE-CODE.txt). The paper and documentation are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Copyright © 2026 Xuchen Zhang.
