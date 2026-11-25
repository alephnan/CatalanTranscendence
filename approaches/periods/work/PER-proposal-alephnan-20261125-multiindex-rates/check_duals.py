"""Verify every saved obstruction using integer coefficients alone."""

import json
from math import comb, gcd, lcm
from pathlib import Path


def odd_part(n):
    return n // (n & -n)


def numerator(m, b, partial_sums):
    """Return P_b from a forward sum over partial alternating beta sums."""
    a = m - b
    weight = comb(2*a, a) * comb(2*b, b)
    weight_sum = weighted_moment = content = 0
    for k, moment in enumerate(partial_sums):
        weight_sum += weight
        weighted_moment += moment * weight
        content = gcd(content, weight)
        if k < m:
            top = weight * (m-k) * (2*a+2*k+1) * (2*b+2*k+1)
            weight, remainder = divmod(top, (k+1)*(2*k+1)**2)
            assert remainder == 0
    den = (weight_sum & -weight_sum) * odd_part(content)
    value, remainder = divmod(2*weighted_moment, den)
    assert remainder == 0 and value % 2 == 1
    return value


def mass(m, h):
    L = lcm(*range(1, 2*m, 2))
    partial_sums = [0]
    for j in range(m):
        term = (L // (2*j+1))**2
        partial_sums.append(partial_sums[-1] + (-term if j % 2 else term))
    half = L*L
    assert 0 < h < 2*half and h % 2 == 1
    total = 0
    for b in range((m+2)//3, m//2+1):
        r = h*numerator(m, b, partial_sums) % (2*half)
        total += min(r, 2*half-r)
    return total, half


def main():
    data = json.loads(Path(__file__).with_name("certificate.json").read_text())
    small = data["all_even_2_to_256_duals_m_h_bits"]
    assert [m for m, h, bits in small] == list(range(2, 257, 2))
    targets = {m: (h, bits, None) for m, h, bits in small}
    for row in data["affine_congruence_boxes"]:
        m = row["m"]
        h, bits = row["explicit_odd_dual"], row["certified_power_by_dual"]
        if m in targets:
            assert targets[m][:2] == (h, bits)
        targets[m] = (h, bits, row["dual_l1_residue_mass"])
    assert sorted(targets) == [*range(2, 257, 2), 384, 512, 1024]
    checked_profiles = 0
    for m, (h, bits, stored_mass) in targets.items():
        residue_mass, half_modulus = mass(m, h)
        assert bits >= m//8
        assert (residue_mass << bits) < half_modulus <= (residue_mass << (bits+1))
        assert stored_mass is None or stored_mass == residue_mass
        checked_profiles += m//2 - (m+2)//3 + 1
    print(f"Verified {len(targets)} integer dual certificates over {checked_profiles} columns.")


if __name__ == "__main__":
    main()
