"""Portable quick replay; --full adds deterministic, memory-intensive finite checks."""
import argparse,csv,os,subprocess,sys
from pathlib import Path

HERE=Path(__file__).resolve().parent


def residual_checks():
    # Plain scalar arithmetic; no NumPy or BLAS and no data generator imports.
    prime=151
    for fname,want in [('residual-constant.csv',111),('residual-leading.csv',46)]:
        with (HERE/fname).open(encoding='ascii',newline='') as fp:
            a=[[int(x) for x in row] for row in csv.reader(fp)]
        assert len(a)==29 and all(len(r)==29 and all(0<=x<prime for x in r) for r in a)
        value=1
        for j in range(29):
            k=next(i for i in range(j,29) if a[i][j])
            if k!=j: a[j],a[k]=a[k],a[j]; value=-value
            value=value*a[j][j]%prime; iv=pow(a[j][j],-1,prime)
            for i in range(j+1,29):
                f=iv*a[i][j]%prime
                a[i]=[(x-f*y)%prime for x,y in zip(a[i],a[j])]
        assert value==want
    print('Matched the two supplied 29 x 29 residual determinants (not their source matrices).',flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--full',action='store_true',help='also recompute all original matrix witnesses')
    parser.add_argument('--lifts',action='store_true',help='also check all six cells at original-size specializations')
    args=parser.parse_args()
    if not __debug__: sys.exit('Use Python without -O: assertions are certificate checks.')
    env=os.environ.copy()
    # Do not oversubscribe desktops by default; honor a deliberate BLAS setting.
    env.setdefault('OPENBLAS_NUM_THREADS','4')
    jobs=[['geometry.py'],['measure.py'],['profiles.py']]
    if args.lifts or args.full: jobs.append(['lifts.py'])
    if args.full: jobs.extend([['generic.py'],['missing.py','--derive'],['local.py']])
    residual_checks()
    for job in jobs:
        print('Running:',*job,flush=True)
        subprocess.run([sys.executable,'-B',str(HERE/job[0])]+job[1:],env=env,check=True)
    print('All requested checks passed.',flush=True)
