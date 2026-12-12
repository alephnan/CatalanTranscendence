"""Check the analytic and arithmetic certificates. No input or downloads."""

from fractions import Fraction as Q

from arithmetic import denominator
from cases import CASES
from curve import I, Trial
from weights import analyze, classify


def main():
    if not __debug__:
        raise RuntimeError("Run without Python optimization so assertions are checked.")
    assert [case.slope for case in CASES] == [Q(1, 48), Q(13, 144), Q(1, 16), Q(5, 48)]
    larger = set()
    for case in CASES:
        print(f"c=+/-{case.slope} weights={case.weights} rates={case.rates}/1000 trial={case.trial}/1000")
        bound, savings, large = denominator(case)
        for i, count, area in savings:
            print(f"  theta={i}/4 cells={count} savings={I(area).report()}")
        print(f"  Lambda={I(bound).report()}")
        decay, radius = Trial(case).verify()
        d, cap, rho, mu = case.limits
        assert bound < Q(cap) < Q(d) < decay.lo and radius.hi < Q(rho)
        gap = Q(d)-Q(cap)
        assert Q(rho) < Q(mu)*gap
        print(f"  D={d} cap={cap} rho={rho} gap={gap} mu<={mu}")
        if all(case.weights):
            larger |= classify(case, bound, large, decay)
    witnesses = [analyze(key)[2] for key in larger]
    assert (len(larger), witnesses.count(1), max(witnesses)) == (209, 13, 97)
    print(f"Larger block types={len(larger)} constant residuals={witnesses.count(1)} "
          f"largest witness prime={max(witnesses)}")


if __name__ == "__main__":
    main()
