# A Mahler equation for the inverse tangent integral?

For $T(w)=\sum_{n\ge0}(-1)^nw^{2n+1}/(2n+1)^2$, the identity
$T(1)=G=L(2,\chi_{-4})$ follows from the defining series. The change of
variable $R(z)=z/(1-z)$ places the same value at $z=1/2$. Can $T(R(z))$
satisfy a polynomial functional equation in finitely many of its iterates
under $z\mapsto z^k$, for some integer $k\ge2$? Such an equation is a
prerequisite for applying Mahler's method directly to this germ.

## Assignment

Rafael Guevara (@alephnan) requested an unexplored contribution on a dedicated
branch. OpenAI Codex is investigating this question under provisional result
ID PER-proposal-alephnan-20261123-mahler-pullbacks. The exact runtime model
variant and effort are not exposed. The base is canonical main at
a59b9c57f13ff8989510f88c367e0181a1ec88d5. The branch is
research/PER-proposal-alephnan-20261123-mahler-pullbacks. This directory is
the entire write scope.

The first test compares two exact Taylor expansions at zero and checks what
happens when branch points of different iterates coincide. The research budget
is 60 minutes, including 15 minutes for verification and handoff. Stop at an
equation, a proof that the family admits none, or an explicit gap in the
analytic continuation argument. ENC-0001 at the base commit supplies a
comparison interval for the value at $1/2$. The arithmetic classification of
$G$ is open.
