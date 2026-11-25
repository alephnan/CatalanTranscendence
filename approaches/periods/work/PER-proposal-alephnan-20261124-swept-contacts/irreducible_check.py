"""Check finite constants in the irreducible-factor theorem by rational bounds."""
from fractions import Fraction as Q

# log(27/20)-log(7/2)/6 > 1/12 follows from exp(1/2) < 5/3.
# The sum for e through 1/4!, plus a 1/5! geometric tail of ratio 1/6, is < 25/9.
def verify():
    assert Q(65, 24) + Q(1, 120) * Q(6, 5) < Q(25, 9)
    assert Q(27, 20) ** 6 > Q(7, 2) * Q(5, 3)
    s, d = 2**144, 2
    log_two_upper = Q(7, 10)
    harmonic_upper = 1 + 144*log_two_upper
    num_monomials = (s+1)*(s+2)*(s+3)//6
    cost_upper = 64*(2*harmonic_upper+3*log_two_upper)+8*log_two_upper
    h_upper = 2*cost_upper / (num_monomials-8)
    h_lower = Q(2*64*2, num_monomials-8)
    assert h_lower > Q(1,2*s**4)
    V_upper = (4*144+6)*log_two_upper+2*harmonic_upper
    degree = max(2,d*s)
    E_upper = 2**41*(degree+1)*(1+(degree+1).bit_length()*log_two_upper)
    U_upper = d*(1+E_upper)
    gamma = Q(1,12)
    tau_lower = gamma / (8*(U_upper*V_upper+5*log_two_upper))
    t_lower = tau_lower / (32*s*(V_upper+2))
    assert 2*U_upper*h_upper < gamma/4
    assert 2*h_upper < tau_lower/(16*s)
    assert (tau_lower-t_lower)/(4*s)-t_lower/2 > 2*h_upper+V_upper*t_lower
    e_lower = 1 + int(t_lower/(4*h_upper))
    assert e_lower > 1
    print(f"s=2^144, d=2: each endpoint multiplicity >= {e_lower}; X-degree >= {2*d*e_lower}.")


if __name__ == "__main__":
    verify()
