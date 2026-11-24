"""Orthogonal author controls: dense coefficient vectors and direct rational powers."""
from collections import defaultdict
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations, product
import json
from math import comb, gcd, isqrt
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

import replay as R


def coefficients(L, D):
    """Support subsets and compositions of L, not sorted signed-unit recursion."""
    yield ((0,L),)
    for c in range(1,L):
        weight = L-c
        for m in range(1,min(D,weight)+1):
            for cuts in combinations(range(1,weight),m-1):
                sizes = tuple(b-a for a,b in zip((0,*cuts),(*cuts,weight)))
                for supp in combinations(range(1,D+1),m):
                    for signs in product((-1,1), repeat=m):
                        yield ((0,c), *zip(supp,(u*v for u,v in zip(sizes,signs))))


def signs(cs):
    return tuple(e*(1 if a>0 else -1) for e,a in cs[1:] for _ in range(abs(a)))


def digest(rows):
    return sha256(json.dumps(rows,separators=(",",":")).encode("ascii")).hexdigest()


def fresh_direct_table():
    # 210 moments, outward at 60 decimal places, then integer powers of the
    # rational endpoints. No fixed-grid power recurrence from replay.py here.
    l,h = R.enclosure(210)
    base = 10**60
    left = (l*base).__floor__()
    right = (h*base).__ceil__()
    p=q=den=1
    table = []
    for _ in range(547):
        table.append((R.F*p//den, -((-R.F*q)//den)))
        p *= left; q *= right; den *= base
    return table


class CoreTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.bin = Path(cls.temp.name)/("core.exe" if os.name=="nt" else "core")
        if os.environ.get("CORE_UBSAN")=="1":
            subprocess.run([os.environ.get("CXX","c++"), "-std=c++17","-O2",
                            "-fsanitize=undefined","-fno-sanitize-recover=all",
                            str(R.HERE/"core.cpp"),"-o",str(cls.bin)], check=True)
        else:
            R.compile_engine(cls.bin)

    @classmethod
    def tearDownClass(cls):
        cls.temp.cleanup()

    def compare(self, L, D, bounds, target, oracle):
        fine, coarse = R.power_tables(bounds,D)
        actual, ledger = R.scan(self.bin,L,D,fine,coarse,target,1)
        B = -((-target*R.S)//R.F) + L*max(h-l for l,h in coarse)
        owners = {}
        row_hits = defaultdict(list)
        for row in actual["shards"]:
            c, (lo,hi) = row["constant"],row["first_exponents"]
            for e in range(lo,hi+1):
                self.assertNotIn((c,e),owners)
                owners[c,e]=(c,lo,hi)
        expected, coarse_set = set(), set()
        count = 0
        for cs in coefficients(L,D):
            count += 1
            if oracle(cs):
                expected.add(cs)
            anchor = sum(a*coarse[e][0] for e,a in cs)
            if abs(anchor)<=B:
                self.assertGreater(len(cs),1) # controls use T<1
                coarse_set.add(cs)
                row_hits[owners[cs[0][1],cs[1][0]]].append(signs(cs))
        self.assertEqual(count,sum(comb(D,k)*comb(L-1,k)*2**k for k in range(min(D,L-1)+1)))
        self.assertEqual(coarse_set,{tuple(map(tuple,w["coefficients"])) for w in ledger})
        for row in actual["shards"]:
            bucket = sorted(row_hits[(row["constant"], *row["first_exponents"])])
            self.assertEqual(digest(bucket),row["coarse_sha256"])
            self.assertEqual(len(bucket),row["coarse_hits"])
        observed = {tuple(map(tuple,w["coefficients"])) for w in actual["fine_hits"]}
        self.assertEqual(observed,expected)
        return observed

    def rational(self, L, D, x, t=Q(0), widen=Q(0)):
        T=t*R.F
        self.assertEqual(T.denominator,1)
        # Give every e the SAME denominator and compare integers independently.
        numer, denom=x.numerator, x.denominator
        units=[numer**e*denom**(D-e) for e in range(D+1)]
        def oracle(cs):
            return abs(sum(a*units[e] for e,a in cs))*t.denominator <= t.numerator*denom**D
        return self.compare(L,D,(x-widen,x+widen),int(T),oracle)

    def test_rational_roots_and_full_small_core(self):
        for L in range(2,8):
            for x in (Q(1,2),Q(2,3),Q(3,4)):
                with self.subTest(L=L,x=x):
                    self.rational(L,5,x)
        # The full length-ten, degree-eight class: 598,417 normalized vectors.
        # Includes positive-first-nonconstant and repeated-coefficient cases.
        hits=self.rational(10,8,Q(1,2))
        self.assertTrue(hits)

    def test_cutoff_signs_nonprimitive_and_closed_band(self):
        self.assertIn(((0,1),(1,-2),(4,1),(5,-2)),self.rational(6,5,Q(1,2)))
        self.assertIn(((0,1),(1,1),(2,-6)),self.rational(8,3,Q(1,2)))
        self.assertIn(((0,2),(1,-4)),self.rational(6,2,Q(1,2)))
        self.assertIn(((0,1),(1,-1),(2,-1),(3,-1),(4,-1)),
                      self.rational(5,5,Q(1,2),Q(1,16)))
        self.assertIn(((0,1),(1,-2),(4,-1)),self.rational(4,5,Q(1,2),Q(1,16)))
        self.rational(6,5,Q(1,2),Q(0),Q(1,1<<57))

    def test_irrational_quadratic_control(self):
        # x=(-1+sqrt(5))/2. Reduce X^e modulo X^2+X-1 in Z[X].
        den=10**60
        m=isqrt(5*den*den)
        bounds=(Q(m-den,2*den),Q(m+1-den,2*den))
        v=[(1,0),(0,1)]
        for _ in range(5):
            a,b=v[-2]; c,d=v[-1]
            v.append((a-c,b-d))
        def is_zero(cs):
            return all(sum(k*v[e][i] for e,k in cs)==0 for i in range(2))
        for L in (3,4,6,7):
            hits=self.compare(L,6,bounds,0,is_zero)
            if L==3: self.assertIn(((0,1),(1,-1),(2,-1)),hits)

    def test_sorted_distinct_suffix_engine_with_collisions(self):
        # Change the alternate engine's compile-time dimensions only; 16
        # residue bins deliberately force collisions in its optional filter.
        L,D=6,6
        alt=Path(self.temp.name)/("alternate.exe" if os.name=="nt" else "alternate")
        flags=(["-fsanitize=undefined","-fno-sanitize-recover=all"]
               if os.environ.get("CORE_UBSAN")=="1" else [])
        subprocess.run([os.environ.get("CXX","c++"),"-O2","-std=c++17",*flags,
            f"-DCC_DEGREE={D}",f"-DCC_LENGTH={L}","-DCC_BITS=4",
            str(R.HERE/"crosscheck.cpp"),"-o",str(alt)],check=True)
        for x in (Q(1,2),Q(2,3)):
            anchors=[(10**17*x**e+Q(1,2)).__floor__() for e in range(D+1)]
            lines=subprocess.run([str(alt)],input="\n".join(map(str,anchors)),
                                  text=True,capture_output=True,check=True).stdout.splitlines()
            footer=lines.pop().split()
            self.assertEqual(footer[0],"END"); self.assertEqual(int(footer[-1]),len(lines))
            result=set()
            for line in lines:
                h=line.split()
                self.assertEqual(h[0],"H")
                result.add(tuple(zip(map(int,h[1::2]),map(int,h[2::2]))))
            self.assertEqual(len(result),len(lines))
            expected={cs for cs in coefficients(L,D) if abs(sum(a*anchors[e] for e,a in cs))<=10}
            self.assertEqual(result,expected)
            if x==Q(1,2): self.assertIn(((0,2),(1,-4)),result)

    def test_partition_fail_closed(self):
        ss=R.shard_list(10,441)
        for bad in (ss[1:],ss[:-1],ss+[ss[0]],ss+[(10,1,441)]):
            with self.assertRaises(ValueError):
                R.validate_partition(10,441,bad)
        broken = f"10 2 1 1 2 0\n{R.S} {R.S}\n5 6\n8 9\n"
        proc=subprocess.run([str(self.bin)],input=broken,text=True,capture_output=True)
        self.assertNotEqual(proc.returncode,0)
        self.assertNotIn("END ",proc.stdout)

    def test_independent_rational_powers_and_published_shards(self):
        direct=fresh_direct_table()
        fine, coarse=R.power_tables(R.enclosure(180),546)
        for e,((al,ah),(bl,bh),(cl,ch)) in enumerate(zip(direct,fine,coarse)):
            self.assertTrue(bl<=al<=ah<=bh,(e,"fine"))
            self.assertTrue(cl*R.F<=al*R.S<=ah*R.S<=ch*R.F,(e,"coarse"))
        cert=json.loads((R.HERE/"certificate.json").read_text(encoding="utf-8"))
        ledger=list(map(json.loads,(R.HERE/"survivors.jsonl").read_text(encoding="utf-8").splitlines()))
        self.assertEqual(digest(ledger),cert["survivor_ledger_sha256"])
        self.assertEqual(len(ledger),cert["survivor_rows"])
        self.assertEqual(len(set(tuple(map(tuple,w["coefficients"])) for w in ledger)),len(ledger))
        buckets=defaultdict(list); direct_ten=[]
        for w in ledger:
            cs=w["coefficients"]; n=w["length"]
            self.assertTrue(cs[0][0]==0 and cs[0][1]>0 and all(
                f>e and b!=0 for (e,_),(f,b) in zip(cs,cs[1:])))
            self.assertEqual(n,sum(abs(a) for _,a in cs))
            self.assertEqual(w["height"],max(abs(a) for _,a in cs))
            self.assertEqual(w["degree"],cs[-1][0])
            self.assertEqual(w["content"],gcd(*(a for _,a in cs)))
            lo=sum(k*direct[e][0 if k>0 else 1] for e,k in cs)
            hi=sum(k*direct[e][1 if k>0 else 0] for e,k in cs)
            rl,rh=map(int,w["value_numerators"])
            self.assertTrue(rl<=lo<=hi<=rh)
            if n==10:
                self.assertTrue(lo>0 or hi<0)
                direct_ten.append((max(-lo,hi),max(lo,-hi),w))
            buckets[n,cs[0][1],cs[1][0]].append(signs(cs))
        for summary in (cert["predecessor"],cert["length_ten"]):
            L,D=summary["length"],summary["degree_cap"]
            for c in range(1,L):
                spans=sorted(r["first_exponents"] for r in summary["shards"] if r["constant"]==c)
                self.assertEqual([e for a,b in spans for e in range(a,b+1)],list(range(1,D+1)))
            for r in summary["shards"]:
                a,b=r["first_exponents"]; c=r["constant"]
                bucket=sorted(t for e in range(a,b+1) for t in buckets[L,c,e])
                self.assertEqual(len(bucket),r["coarse_hits"])
                self.assertEqual(digest(bucket),r["coarse_sha256"])
        direct_ten.sort(key=lambda t:t[0])
        winner=direct_ten[0]
        self.assertEqual(winner[2],cert["isolation"]["winner"])
        self.assertLess(winner[0],min(t[1] for t in direct_ten[1:]))
        self.assertLess(winner[0]*R.S,R.F)
        self.assertLess(winner[0],int(cert["m9_lower_numerator"])-direct[442][1])
        self.assertLess(direct[546][1],winner[1])
        self.assertGreaterEqual(direct[545][1],winner[1])


if __name__=="__main__":
    unittest.main(verbosity=2)
