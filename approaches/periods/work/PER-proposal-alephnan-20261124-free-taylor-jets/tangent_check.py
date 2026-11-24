"""Replay the tangent norm example and strict parameter inequalities in tangent.md."""
from argparse import ArgumentParser
from fractions import Fraction as Q
from pathlib import Path

from replay import log_interval

HERE = Path(__file__).resolve().parent


def multiply(left, right):
    """Multiply jets through order two over Z[sqrt(2)], in the basis (1,sqrt(2))."""
    result = [[0, 0] for _ in range(3)]
    for i, (a, b) in enumerate(left):
        for j, (c, d) in enumerate(right[:3-i]):
            result[i+j][0] += a*c + 2*b*d
            result[i+j][1] += a*d + b*c
    return result


def norm_checks():
    # alpha=sqrt(2)/2, A=2X^2-1, P=A^2+3yA+5y^2+y^3.
    # Curvature is arbitrary. Four times the x-jet keeps the expansion integral.
    count = 0
    for t in range(-4, 5):
        for curvature in ((0, 0), (17, 0), (0, -5), (3, 11)):
            four_x = [(0, 2), (t, -2), curvature]
            eight_a = multiply(four_x, four_x)
            eight_a[0][0] -= 8
            sixty_four_p = multiply(eight_a, eight_a)
            for i in (1, 2):
                for k in (0, 1):
                    sixty_four_p[i][k] += 24 * eight_a[i-1][k]
            sixty_four_p[2][0] += 320
            assert sixty_four_p[:2] == [[0, 0], [0, 0]]
            a, b = sixty_four_p[2]
            assert [a, b] == [32*(t*t+6), -32*t]
            assert a*a-2*b*b == 32**2*(t**4+10*t*t+36)
            count += 1
    return count


def lower_units(value):
    """Round a certified positive lower bound down to units of 10^-8."""
    return (value.numerator * 10**8) // value.denominator


def parameter_checks():
    sqrt8_lo = Q(2828427, 10**6)
    assert sqrt8_lo**2 < 8
    gamma_lo = log_interval(3 + sqrt8_lo)[0]
    log2_hi = log_interval(2)[1]
    assert log2_hi < Q(7, 10)
    assert 2*gamma_lo-2*log2_hi > 2
    rows = []
    cases = (
        (171, Q(8, 5), Q(1787, 10000), 1, False),
        (387, Q(8, 5), Q(179, 2000), 2, False),
        (2**64, Q(2), 9*(1+64*Q(7, 10))/(2**64-1), 1024, True),
    )
    for s, lam, h, m, all_indices in cases:
        harmonic_hi = (1+64*log2_hi if all_indices else
                       sum((Q(1, i) for i in range(1, s+1)), Q(0)))
        cost_hi = (2*harmonic_hi*lam**2 + lam*log2_hi)/(s+1-lam)
        assert cost_hi < h
        d = 2
        degree = d*m
        limit_lo = lam*gamma_lo - 2*log2_hi
        if all_indices:
            required_hi = d*h*(1 + 2**40*degree*(1+log_interval(degree)[1]))
        else:
            required_hi = 2*d*h*degree
        margin = lower_units(limit_lo-required_hi)
        assert margin > 0
        # A relative margin keeps the large-degree count difference legible.
        relative = lower_units(1-cost_hi/h)
        assert relative > 0
        rows.append(f"s={s}, d={d}, m={m}, "
                    f"{'all sufficiently large n' if all_indices else 'common subsequence'}: "
                    f"1-cost/h >= {relative}/10^8, L-required >= {margin}/10^8.")
    return rows


def run():
    rows = [f"Quadratic tangent and norm checks: {norm_checks()}",
            "At alpha=sqrt(2)/2 the integral norm of twice the second tangent "
            "coefficient is T^4+10*T^2+36."]
    rows.extend(parameter_checks())
    return "\n".join(rows) + "\n"


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    output = run()
    if args.check:
        assert output == (HERE / "tangent-output.txt").read_text(encoding="utf-8")
        print("PASS: tangent norm and two conditional multiplicity criteria.")
    else:
        print(output, end="")
