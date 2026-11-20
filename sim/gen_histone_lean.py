#!/usr/bin/env python3
"""G3.5 — generator of lean/MethylationHistone.lean (certificates by sympy).

    python3 sim/gen_histone_lean.py          # compares with the committed file
    python3 sim/gen_histone_lean.py --write  # rewrites it

The header comment and imports are read from the committed file; everything
from `namespace` on is generated. Lean checks every generated identity and
sign: this script is a convenience, not part of the trusted base.
"""
import sys
from pathlib import Path
LEAN = Path(__file__).resolve().parent.parent / "lean" / "MethylationHistone.lean"
import sympy as sp
from sympy import Rational as Q
m,u,x,X,y,Y=sp.symbols('m u x X y Y'); n=sp.Symbol("m'"); s=sp.Symbol('σ')
k1,k2,k3,k4,a,b,c,d=5243,360,2205,4014,14210,11520,8820,8820
N2=sp.expand((k2+b*m)*(1-m)-k4*m); D2=sp.expand(k2+(b+d)*m)
qA=sp.expand((k3*D2+c*N2)*((1-m)*D2-N2)-(k1+a*m)*N2*D2); ND=sp.expand(N2*D2)
F1=(k3+c*u)*(1-u-m)-(k1+s+a*m)*u
F2=(k2+b*m)*(1-u-m)-(k4+d*u)*m
assert sp.expand(F2-(N2-u*D2))==0
T=sp.expand(qA-s*ND)
beta,rem=sp.div(sp.expand(T-D2**2*F1),sp.expand(F2),u)
assert rem==0 and sp.expand(D2**2*F1+beta*F2-T)==0
def L(e):
    """sympy polynomial -> Lean real expression"""
    e=sp.expand(e); out=[]
    for term in sp.Add.make_args(e):
        cf,rest=term.as_coeff_Mul()
        cs=f"({cf.p}/{cf.q})" if cf.q!=1 else (f"({cf.p})" if cf.p<0 else f"{cf.p}")
        fs=[]
        for f in sp.Mul.make_args(rest):
            if f==1: continue
            bse,ex=f.as_base_exp()
            fs.append(f"{bse}" if ex==1 else f"{bse} ^ {ex}")
        out.append(" * ".join([cs]+fs))
    return " + ".join(out)
def bern1(P,lo,hi,deg=4):
    w=hi-lo
    Px=sp.Poly(sp.expand(P.subs(m,lo+x)),x)
    H=sp.expand(sum(cf*x**k*((x+X)/w)**(deg-k) for (k,),cf in Px.terms()))
    assert all(cf>0 for _,cf in sp.Poly(H,x,X).terms()) and len(sp.Poly(H,x,X).terms())==deg+1
    assert sp.expand(H.subs({x:m-lo,X:hi-m})-P)==0
    return H
P=sp.expand(500*ND-qA)
pieces=[(Q(0),Q(1,10)),(Q(1,10),Q(3,20)),(Q(3,20),Q(1,2))]
HB=[bern1(P,lo,hi) for lo,hi in pieces]
E_=sp.expand(qA*ND.subs(m,n)-qA.subs(m,n)*ND)
R=sp.expand(sp.cancel(E_/(m-n)))
lo,hi=Q(1,2),Q(167,250); w=hi-lo
Rs=sp.Poly(sp.expand(R.subs({m:lo+x,n:lo+y})),x,y)
HR=sp.expand(sum(cf*x**i*((x+X)/w)**(3-i)*y**j*((y+Y)/w)**(3-j) for (i,j),cf in Rs.terms()))
assert all(cf>0 for _,cf in sp.Poly(HR,x,X,y,Y).terms()) and len(sp.Poly(HR,x,X,y,Y).terms())==16
assert sp.expand((m-n)*HR.subs({x:m-lo,X:hi-m,y:n-lo,Y:hi-n})-E_)==0
assert sp.Poly(HR,x,X,y,Y).coeff_monomial(X**3*Y**3)>0

def cf(c_): return f"({c_.p}/{c_.q})" if c_.q!=1 else f"({c_.p})"
def bc(i):
    Pp=sp.Poly(HB[i],x,X); return [Pp.coeff_monomial(x**k*X**(4-k)) for k in range(5)]
def coeffs(i): return " ".join(cf(c_) for c_ in bc(i))
def expr(i):
    lo,hi=pieces[i]
    xs="m" if lo==0 else f"(m - {lo.p} / {lo.q})"; Xs=f"({hi.p} / {hi.q} - m)"
    b=[cf(c_) for c_ in bc(i)]
    return f"{b[0]} * {Xs} ^ 4 + {b[1]} * ({xs} * {Xs} ^ 3) + {b[2]} * ({xs} ^ 2 * {Xs} ^ 2) + {b[3]} * ({xs} ^ 3 * {Xs}) + {b[4]} * {xs} ^ 4"
LR_inst=L(HR.subs({x:sp.Symbol("(m - 1 / 2)"),X:sp.Symbol("(167 / 250 - m)"),y:sp.Symbol("(m' - 1 / 2)"),Y:sp.Symbol("(167 / 250 - m')")},simultaneous=True))
hdr=LEAN.read_text().split('\nnamespace ')[0]
body=f'''
namespace ElenchusEpi.Methylation

/-- du/dt. Standard rates k1 (u→h), k3 (h→u); collaborative a (u→h helped by m), c (h→u helped by u). -/
def F1 (k1 k3 a c u m : ℝ) : ℝ := (k3 + c * u) * (1 - u - m) - (k1 + a * m) * u

/-- dm/dt. Standard rates k2 (h→m), k4 (m→h); collaborative b (h→m helped by m), d (m→h helped by u). -/
def F2 (k2 k4 b d u m : ℝ) : ℝ := (k2 + b * m) * (1 - u - m) - (k4 + d * u) * m

/-- dm/dt = 0 reads u · D2(m) = N2(m); neither depends on the mark. -/
def N2 (m : ℝ) : ℝ := {L(N2)}
def D2 (m : ℝ) : ℝ := {L(D2)}
/-- At a steady state, QA(m) = σ · N2(m) · D2(m): the mark enters linearly. -/
def QA (m : ℝ) : ℝ := {L(qA)}

/-- Elimination of u. -/
theorem steady_mark (σ u m : ℝ)
    (e1 : F1 (5243 + σ) 2205 14210 8820 u m = 0)
    (e2 : F2 360 4014 11520 8820 u m = 0) :
    u * D2 m = N2 m ∧ QA m = σ * (N2 m * D2 m) := by
  unfold F1 at e1
  unfold F2 at e2
  unfold D2 N2 QA
  constructor
  · linear_combination (-1 : ℝ) * e2
  · linear_combination ({L(D2)}) ^ 2 * e1 + ({L(beta)}) * e2

/-- Positivity on a box, Bernstein form: all sixteen coefficients are positive. -/
theorem box_pos (x X y Y : ℝ) (hx : 0 ≤ x) (hX : 0 < X) (hy : 0 ≤ y) (hY : 0 < Y) :
    0 < {L(HR)} := by
  positivity

theorem piece_pos (b0 b1 b2 b3 b4 x X : ℝ) (h0 : 0 < b0) (h1 : 0 < b1) (h2 : 0 < b2) (h3 : 0 < b3)
    (h4 : 0 < b4) (hx : 0 < x) (hX : 0 ≤ X) :
    0 < b0 * X ^ 4 + b1 * (x * X ^ 3) + b2 * (x ^ 2 * X ^ 2) + b3 * (x ^ 3 * X) + b4 * x ^ 4 := by
  positivity

/-- With the mark at 500 or more, a steady state with u > 0 and 0 < m has m ≥ 1/2. -/
theorem high_only (σ u m : ℝ) (hσ : 500 ≤ σ) (hu : 0 < u) (hm : 0 < m)
    (e1 : F1 (5243 + σ) 2205 14210 8820 u m = 0)
    (e2 : F2 360 4014 11520 8820 u m = 0) : 1 / 2 ≤ m ∧ m < 167 / 250 := by
  obtain ⟨hN, hQ⟩ := steady_mark σ u m e1 e2
  have hD : 0 < D2 m := by unfold D2; positivity
  have hNpos : 0 < N2 m := by rw [← hN]; exact mul_pos hu hD
  have hND : 0 < N2 m * D2 m := mul_pos hNpos hD
  have hle : 500 * (N2 m * D2 m) - QA m ≤ 0 := by
    rw [hQ]; nlinarith [mul_nonneg (sub_nonneg.mpr hσ) hND.le]
  constructor
  · by_contra hlt
    have hlt : m < 1 / 2 := not_le.mp hlt
    by_cases c1 : m ≤ 1 / 10
    · have h := piece_pos {coeffs(0)} m (1 / 10 - m)
        (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num) hm (by linarith)
      have id : 500 * (N2 m * D2 m) - QA m = {expr(0)} := by
        unfold N2 D2 QA; ring
      linarith
    · have c1 : 1 / 10 < m := not_le.mp c1
      by_cases c2 : m ≤ 3 / 20
      · have h := piece_pos {coeffs(1)} (m - 1 / 10) (3 / 20 - m)
          (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by linarith) (by linarith)
        have id : 500 * (N2 m * D2 m) - QA m = {expr(1)} := by
          unfold N2 D2 QA; ring
        linarith
      · have c2 : 3 / 20 < m := not_le.mp c2
        have h := piece_pos {coeffs(2)} (m - 3 / 20) (1 / 2 - m)
          (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by linarith) (by linarith)
        have id : 500 * (N2 m * D2 m) - QA m = {expr(2)} := by
          unfold N2 D2 QA; ring
        linarith
  · by_contra hge
    have hge : 167 / 250 ≤ m := not_lt.mp hge
    unfold N2 at hNpos
    nlinarith [mul_nonneg (sub_nonneg.mpr hge) hm.le]

/-- For every σ ≥ 500, two steady states with u > 0 and m > 0 are equal. -/
theorem unique_high_mark (σ u m u' m' : ℝ) (hσ : 500 ≤ σ)
    (hu : 0 < u) (hm : 0 < m) (hu' : 0 < u') (hm' : 0 < m')
    (e1 : F1 (5243 + σ) 2205 14210 8820 u m = 0)
    (e2 : F2 360 4014 11520 8820 u m = 0)
    (e1' : F1 (5243 + σ) 2205 14210 8820 u' m' = 0)
    (e2' : F2 360 4014 11520 8820 u' m' = 0) : u = u' ∧ m = m' := by
  obtain ⟨hN, hQ⟩ := steady_mark σ u m e1 e2
  obtain ⟨hN', hQ'⟩ := steady_mark σ u' m' e1' e2'
  obtain ⟨hlo, hhi⟩ := high_only σ u m hσ hu hm e1 e2
  obtain ⟨hlo', hhi'⟩ := high_only σ u' m' hσ hu' hm' e1' e2'
  have hb := box_pos (m - 1 / 2) (167 / 250 - m) (m' - 1 / 2) (167 / 250 - m')
    (by linarith) (by linarith) (by linarith) (by linarith)
  have cross : QA m * (N2 m' * D2 m') - QA m' * (N2 m * D2 m) = 0 := by
    rw [hQ, hQ']; ring
  have id : (m - m') * ({LR_inst}) = QA m * (N2 m' * D2 m') - QA m' * (N2 m * D2 m) := by
    unfold N2 D2 QA; ring
  have hmm : m = m' := by
    rcases mul_eq_zero.mp (id.trans cross) with h | h
    · linarith
    · linarith
  subst hmm
  refine ⟨?_, rfl⟩
  have hD : 0 < D2 m := by unfold D2; positivity
  have h : (u - u') * D2 m = 0 := by linear_combination hN - hN'
  rcases mul_eq_zero.mp h with h | h
  · linarith
  · linarith

end ElenchusEpi.Methylation

#print axioms ElenchusEpi.Methylation.steady_mark
#print axioms ElenchusEpi.Methylation.box_pos
#print axioms ElenchusEpi.Methylation.piece_pos
#print axioms ElenchusEpi.Methylation.high_only
#print axioms ElenchusEpi.Methylation.unique_high_mark
'''

if "--write" in sys.argv:
    LEAN.write_text(hdr + body)
    print("written")
else:
    same = LEAN.read_text() == hdr + body
    print("generated text identical to the committed file" if same else "DIFFERENT from the committed file")
    sys.exit(0 if same else 1)
