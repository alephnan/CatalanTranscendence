"""Check Litsey v7 Proposition 2.2 using the six-cell rescaling, in Q."""
from fractions import Fraction as F
from geometry import TOTAL
from pathlib import Path
import argparse,json,sys


def certificate():
    d=53
    rho=F('278.376313578'); eta0=F('54.68745')
    # Leave a strict margin for the o(1) in log(E_p)/p^2.
    eta=F('54.69916'); exponent=F('269.73')
    omega=F(3,5); delta=F('0.00000029'); lam=exponent/rho
    gaps={
      'eta0_plus_gamma_minus_eta':eta0+TOTAL-eta,
      'lambda_minus_omega':lam-omega,
      'one_third_minus_delta':F(1,3)-delta,
      'degree_inequality_slack':(lam-omega)*(eta+2*d*(1-3*delta))-d,
      'prime_condition_slack':2*(omega-delta*(2*lam-omega))-1,
      'two_d_minus_eta':2*d-eta,
      'final_condition_slack':eta*lam-d-4*d*delta*lam,
    }
    assert all(x>0 for x in gaps.values())
    # At the limiting (eta,lambda,delta), only the final inequality is tight.
    # It becomes strict when lambda increases, followed by a small perturbation
    # of eta from below and delta from zero above.
    lim=d/(eta0+TOTAL)
    assert F(0)<omega<lim and 2*omega>1 and eta0+TOTAL<2*d
    assert (lim-omega)*(eta0+TOTAL+2*d)>d
    return dict(rho=str(rho),eta0=str(eta0),eta=str(eta),lambda_value=str(lam),
                omega=str(omega),delta=str(delta),explicit_exponent=str(exponent),
                positive_slacks={k:str(v) for k,v in gaps.items()},
                limiting_exponent=str(rho*lim),
                unrescaled_same_input_limiting_exponent=str(d*rho/eta0),
                predecessor_one_cell_same_input_limiting_exponent=str(d*rho/(eta0+F(11,1911))))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--emit',action='store_true'); cmd=parser.parse_args()
    if not __debug__: sys.exit('Use Python without -O: assertions are certificate checks.')
    text=json.dumps(certificate(),indent=2)+'\n'
    if cmd.emit: print(text,end='')
    else:
        assert text==(Path(__file__).parent/'measure.json').read_text()
        print('Matched all exact strict inequalities for the 269.73 scheme bound.')
