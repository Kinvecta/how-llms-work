"""Recompute every worked answer in the Episode 1-13 worksheets, the summaries and the two review sheets.

Two checks run on every number:
  1. the arithmetic: each `ck(tag, computed, stated)` recomputes a number and compares it with the value
     the sheet states (MISMATCH if it is off by more than the tolerance);
  2. the files: each stated value must really appear in the sheet the tag names (MISSING if it does not),
     so a wrong number typed into a worksheet, summary or review sheet makes this script fail.
Tags name the sheet: "e7 p3" is Episode 7's worksheet, "e7 sum ..." (second word "sum") its summary.md, "r1"/"r2" the
review sheets docs/review-part-1.md and docs/review-part-2.md.

A Spanish edition (es/Episodio NN - .../worksheet.md, summary.md, and the review sheets named in tools/i18n/es.json
"docs_pages", es/repaso-parte-N.md) is checked the same way: every stated value must
appear in it too (MISSING ... (es)), and the numbers it prints must be the numbers the English sheet prints (NUMBERS).

Run from the repository root:  python3 tools/check_worksheets.py   (exit 1 on any MISMATCH, MISSING or NUMBERS)
Check a copy instead:           python3 tools/check_worksheets.py --root /path/to/copy"""
import json
import math
import re
import sys
from collections import Counter
from fractions import Fraction as F
from pathlib import Path

import numpy as np

ln, e = math.log, math.exp
bad = []
n = 0
stated_values = []          # (tag, stated) for the file check at the end
def ck(tag, got, stated, tol=0.0015):
    global n; n += 1
    stated_values.append((tag, stated))
    if abs(float(got) - float(stated)) > tol:
        bad.append(tag); print(f"MISMATCH {tag}: computed {got} stated {stated}")

# ---------- EP01 ----------
t1 = [0.35, .25, .15, .10, .05, .10]; ck("e1 p1a", sum(t1), 1); ck("e1 p1b", .75, sum(t1[:3]))
ck("e1 p3b", 7.6+6.5+5.4+5.2+4.8, 29.5); ck("e1 p3b rest", 100-29.5, 70.5)
ck("e1 p5a", .1*.4*.5*.5*.35, .0035, 1e-9); ck("e1 p6", 124e6*2/1e6, 248)
ck("e1 sum ppl-equiv", e(38.76), 1/1.5e-17, 1e16)   # sanity only
# ---------- EP02 ----------
d = np.dot; nm = np.linalg.norm
u, v, w = map(np.array, [(2,1,3),(1,4,0),(0,0,5)]); ck("e2 p1a", d(u,v), 6); ck("e2 p1b", d(v,w), 0)
p, q, r = map(np.array, [(1,2),(-2,1),(-1,-2)]); ck("e2 p2a", d(p,q), 0); ck("e2 p2b", d(p,r), -5)
ck("e2 p3", nm((3,4,0))+nm((2,2,1))+nm((1,1,1,1)), 5+3+2)
a, b = np.array((1,1,0)), np.array((0,1,1)); c = d(a,b)/nm(a)/nm(b)
ck("e2 p4b", c, .5); ck("e2 p4b ang", math.degrees(math.acos(c)), 60); ck("e2 p4c", 12*.5, 6)
ck("e2 p5 dot", d(4*a,b), 4); ck("e2 p5 cos", d(4*a,b)/nm(4*a)/nm(b), .5)
qq, A, B = map(np.array, [(1,1,0),(1,1,0),(6,0,6)]); ck("e2 p6a", d(qq,B), 6)
ck("e2 p6b", d(qq,B)/nm(qq)/nm(B), .5); ck("e2 p6b A", d(qq,A)/nm(qq)/nm(A), 1)
x, y = np.array((100,1,-1)), np.array((100,-1,1)); ck("e2 p7a", d(x,y)/nm(x)/nm(y), .9996, 5e-5)
ck("e2 p7b", -2/2, -1)
cat, mat = np.array((1,1,0)), np.array((1,0,0)); ck("e2 sum cos", d(cat,mat)/nm(cat), .71, .005)
# ---------- EP03 ----------
M = np.array
W = M([[2,0],[1,1]]); assert (W@[3,2] == [6,5]).all()
W = M([[1,2,0],[0,1,1]]); assert (W@[2,1,3] + [1,-1] == [5,3]).all()
A = M([[1,2,0],[0,1,3]]); B = M([[1,0],[2,1],[0,1]]); assert (A@B == [[5,2],[2,4]]).all()
S = M([[0,1],[1,0]]); D = M([[2,0],[0,1]]); assert (S@D == [[0,1],[2,0]]).all() and (D@S == [[0,2],[1,0]]).all()
assert (S@D@[3,5] == [5,6]).all() and (D@S@[3,5] == [10,3]).all()
W = M([[1,0,1],[2,1,0]]); U = M([[1,1,0],[0,2,1],[3,0,1]]); assert (U@W.T == [[1,3],[1,2],[4,6]]).all()
assert (U@W.T + [0,1] == [[1,4],[1,3],[4,7]]).all()
Wp = M([[1,3]]); assert (Wp@W == [[7,3,1]]).all(); assert (Wp@(W@[1,1,0]) == 10).all()
assert (Wp@(W@[1,1,0] + [0,1]) == 13).all()
W1 = M([[2,0],[0,2]]); W2 = M([[1,1],[0,1]]); assert (W2@W1 == [[2,2],[0,2]]).all() and (W2@W1@[1,3] == [8,6]).all()
A = M([[1,0,1],[0,2,0]]); B = M([[1,0],[0,1],[1,1]]); assert (A@B == [[2,1],[0,2]]).all()
W = M([[1,0,0],[0,2,1]]); assert (W@[1,1,0] + [0,1] == [1,3]).all(); assert (M([1,1])@W@[1,1,0] == 3)
assert (M([1,1])@W == [1,2,1]).all(); n += 20
# ---------- EP04 ----------
ck("e4 p1b", ln(.5)+ln(.2)+ln(.1), -4.605); sm = lambda h: np.exp(h)/np.exp(h).sum()
s = sm(np.array([0,0,1.])); ck("e4 p2", s[0], .212); ck("e4 p2c", s[2], .576)
ck("e4 p3", sm(np.array([2,0.]))[0], .881); ck("e4 p3s", sm(np.array([12,10.]))[1], .119)
ck("e4 p3 e12", e(12), 160000, 5000)
ck("e4 p4d bits", -ln(.1)/ln(2), 3.32, .005)
H = lambda ps: -sum(p_*ln(p_) for p_ in ps if p_ > 0)
ck("e4 p5a", H([.5,.25,.25]), 1.040); ck("e4 p5b", H([.5,.25,.25])/ln(2), 1.5)
ck("e4 p6c", 1/.01**(1/3), 4.64, .005); ck("e4 p6c avg", -ln(.01)/3, 1.535)
ck("e4 p7a", ln(6), 1.792); ck("e4 p7b", e(H([.5,.25,.25])), 2.83, .005)
ck("e4 p8a", H([.94,.02,.02,.02]), .293); ck("e4 p8 student", e(.293), 1.34, .005)
s = sm(np.array([0,1,2.])); ck("e4 sum softmax", s[0], .090); ck("e4 sum", s[2], .665)
ck("e4 sum A", H([.3,.2,.15,.35]), 1.335); ck("e4 sum B", H([.97,.01,.01,.01]), .17, .005)
ck("e4 sum on/the", 1/math.sqrt(.22*.45), 3.2, .05)
# ---------- EP05 ----------
ck("e5 p3c", -ln(.52), .654); ck("e5 p5", 4*8+4*2, 40)
def drop(p0, dz):
    R = (1-p0)/p0; p1 = 1/(1+R*e(-dz)); return -ln(p0)+ln(p1), p1
dd, p1 = drop(.4, .1); ck("e5 p7 +0.1 drop", dd, .059); ck("e5 p7 +0.1 p", p1, .424)
dd, p1 = drop(.4, 1); ck("e5 p7 +1 drop", dd, .477); ck("e5 p7 +1 p", p1, .644)
ck("e5 p7 +1 surpr", -ln(p1), .439); ck("e5 p8", -ln(.9), .105)
ck("e5 sum mat", -ln(.3), 1.204); ck("e5 sum +0.1", drop(.3,.1)[0], .069); ck("e5 sum +1", drop(.3,1)[0], .584)
# ---------- EP06 ----------
f6 = lambda z1, z2: z1**2 + 2*z2**2
ck("e6 p4a", f6(2.7,1.6), 12.41); ck("e6 p4b", f6(-3,-6), 81)
for eta, val in [(.05,12.41),(1,81),(.5,8),(.7,27.36),(.6,16.04),(25/82,1.76)]:
    ck(f"e6 f({eta})", f6(3-6*eta, 2-8*eta), val, .006)
ck("e6 p7b", math.degrees(math.acos(34/(10*math.sqrt(13)))), 19, .5)
fb = lambda eta: f6(1-2*eta, 1-4*eta); ck("e6 sum .1", fb(.1), 1.36); ck("e6 sum 1", fb(1), 19)
ck("e6 sum lim", 20/36, .556); ck("e6 sum best", fb(10/36), .222)
ck("e6 sum ang", math.degrees(math.acos(6/math.sqrt(40))), 18.4, .05)
# ---------- EP07 ----------
mse = lambda W, b, pts: np.mean([(y_-(W*u_+b))**2 for u_, y_ in pts])
P = [(1,1),(2,2),(3,6)]; ck("e7 p2", mse(2,-1,P), 2/3); ck("e7 p3", mse(2.5,-2,P), .5); ck("e7 p4", mse(2.5,-1.5,P), .75)
Wls, bls = np.polyfit([1,2,3],[1,2,6],1); ck("e7 LS W", Wls, 2.5); ck("e7 LS b", bls, -2)
ck("e7 p6b", (-ln(.25)-ln(.64))/2, .916); ck("e7 p6c", e(.916), 2.50, .005); ck("e7 p8", -ln(.6), .511)
P7 = [(1,2),(2,4),(3,5)]; ck("e7 sum A", mse(2,0,P7), 1/3); ck("e7 sum B", mse(1.5,2/3,P7), 1/18, 1e-6)
ck("e7 sum loss", (-ln(.3)-ln(.6))/2, .857); ck("e7 sum ppl", e((-ln(.3)-ln(.6))/2), 2.36, .005); ck("e7 sum .45", -ln(.45), .799)
# ---------- EP08 ----------
ck("e8 p1 M2", -ln(.4)/2, .458); ck("e8 p2c", -ln(.0625)/3, .924); ck("e8 p3", -ln(.2)/2, .805)
ck("e8 p5", .5**100, 7.9e-31, 1e-32)
c1 = .5*ln(2*math.pi); nll = lambda W, b, pts, tau=1: sum(.5*ln(2*math.pi*tau**2)+(y_-(W*u_+b))**2/(2*tau**2) for u_, y_ in pts)
ck("e8 p6A", nll(2,-1,P), 3.757); ck("e8 p6B", nll(2.5,-2,P), 3.507)
ck("e8 p7a", .5*ln(8*math.pi), 1.612); ck("e8 p7A", nll(2,-1,P,2), 5.086); ck("e8 p7B", nll(2.5,-2,P,2), 5.024)
ck("e8 sum r1", -ln(.18)/2, .857); ck("e8 sum A", nll(2,0,P7), 3.257); ck("e8 sum B", nll(1.5,2/3,P7), 2.840)
# ---------- EP09 ----------
def walk(kappa, eta, z, steps):
    out = []
    for _ in range(steps): z = z*(1-2*eta*kappa); out.append(z)
    return out
ck("e9 p1", walk(1,.2,2,3)[-1], .432); ck("e9 p2", walk(5,.15,4,3)[-1], -.5)
def first_in(fac, z0=1, tol=.01):
    k, z = 0, z0
    while abs(z) >= tol: z *= fac; k += 1
    return k
ck("e9 p4 .4", first_in(.2), 3); ck("e9 p4 .6", first_in(-.2), 3)
z = np.array([1.,1.]); h = lambda z: z[0]**2+3*z[1]**2
for i, val in enumerate([1.12, .4864]): z = z - .1*np.array([2*z[0], 6*z[1]]); ck(f"e9 p5 s{i+1}", h(z), val)
z = np.array([1.,1.])
for i, val in enumerate([1, .25, 1/16]): z = z - .25*np.array([2*z[0], 6*z[1]]); ck(f"e9 p6 s{i+1}", h(z), val)
z = np.array([1.,.5]); hs = []
for i in range(3): z = z - .4*np.array([2*z[0], 6*z[1]]); hs.append(h(z))
ck("e9 p7 s1", hs[0], 1.51); ck("e9 p7 s2", hs[1], 2.8828, 1e-4); ck("e9 p7 s3", hs[2], 5.65, .005)
ck("e9 sum .01", first_in(.98), 228); ck("e9 sum .25", first_in(.5), 7)
z = np.array([1.,1.]); hb = lambda z: z[0]**2+2*z[1]**2; hs = []
for i in range(11): z = z - .52*np.array([2*z[0], 4*z[1]]); hs.append(hb(z))
ck("e9 sum .52 s1", hs[0], 2.334); ck("e9 sum .52 s2", hs[1], 2.721)
assert all(hs[i+1] > hs[i] for i in range(10)), "e9 next ten up"
# ---------- EP10 ----------
def grads(W, b, pts):
    gW = [-2*u_*(y_-(W*u_+b)) for u_, y_ in pts]; gb = [-2*(y_-(W*u_+b)) for u_, y_ in pts]; return np.array([sum(gW), sum(gb)])
Q = [(1,2),(3,4)]; g = grads(1,0,Q); ck("e10 p2 sumW", g[0], -8); ck("e10 p2 sumb", g[1], -4)
ck("e10 p3", mse(1.4,.2,Q), .16); ck("e10 p4", mse(1.8,.4,Q), 1.64)
ck("e10 p5", np.var([1,3,5,7]), 5); ck("e10 p6", math.sqrt(1.25), 1.12, .005)
pairs = [(a_+b_)/2 for a_ in [1,3,5,7] for b_ in [1,3,5,7]]; ck("e10 p7b", np.mean(pairs), 4); ck("e10 p7c", np.var(pairs), 2.5)
assert Counter(pairs) == {1:1,2:2,3:3,4:4,5:3,6:2,7:1}
ck("e10 p8 tess", walk(50,.05,1,3)[-1], -64)
g = grads(2,0,P7); ck("e10 sum meanW", g[0]/3, 2); ck("e10 sum meanb", g[1]/3, 2/3)
W_, b_ = 2-.1*g[0]/3, 0-.1*g[1]/3; ck("e10 sum mean step", mse(W_,b_,P7), .133)
W_, b_ = 2-.1*g[0], 0-.1*g[1]; ck("e10 sum sum step", mse(W_,b_,P7), 1.2)
Hm = (2/3)*np.array([[14,6],[6,3]]); lim = 2/max(np.linalg.eigvalsh(Hm)); ck("e10 sum lim mean", lim, .18, .005); ck("e10 sum lim sum", lim/3, .06, .002)
ck("e10 sum var", np.var([0,0,6]), 8)
# ---------- EP11 ----------
def sad(z1, z2, eta, k, a=2):   # loss z1^2 - a z2^2
    for _ in range(k): z1, z2 = z1 - eta*2*z1, z2 + eta*2*a*z2
    return z1, z2
for k, val in [(1,.2492),(2,.0593)]:
    z1, z2 = sad(1,.01,.25,k); ck(f"e11 p2 s{k}", z1**2-2*z2**2, val, 1e-4)
ck("e11 p3", next(k for k in range(1,40) if sad(1,1e-4,.25,k)[1] > 1), 14)
for k, val in zip([0,1,2,3,4,6,9], [1,.25,.0625,.0156,.0039,.0002,-.0052]):
    z1, z2 = sad(1,1e-4,.25,k); ck(f"e11 p8 step{k}", z1**2-2*z2**2, val, 6e-5)
z1, z2 = sad(1,1e-4,.25,14); ck("e11 p8 s14", z1**2-2*z2**2, -5.37, .005)
L = lambda z: 3*z**4-8*z**3-18*z**2+135; dL = lambda z: 12*z**3-24*z**2-36*z
def gd(z, eta, dL_, n_=5000):
    for _ in range(n_): z -= eta*dL_(z)
    return z
ck("e11 p6 +.5", gd(.5,.01,dL), 3, 1e-6); ck("e11 p6 -.5", gd(-.5,.01,dL), -1, 1e-6); ck("e11 p7", gd(-2,.01,dL), -1, 1e-6)
ck("e11 p7 step", -2-.01*dL(-2), -.8); ck("e11 p5 L(-1)", L(-1), 128); ck("e11 p5 L(3)", L(3), 0)
for k in range(4,12):
    z1, z2 = sad(1,.001,.25,k,1); assert abs(z1**2-z2**2) < .01, k
z1, z2 = sad(1,.001,.25,3,1); assert abs(z1**2-z2**2) >= .01; z1, z2 = sad(1,.001,.25,12,1); assert abs(z1**2-z2**2) >= .01
ck("e11 sum s18", next(k for k in range(1,40) if sad(1,.001,.25,k,1)[1] > 1), 18)
z1, z2 = sad(1,.001,.25,18,1); ck("e11 sum loss18", z1**2-z2**2, -2.2, .05)
L2 = lambda z: 3*z**4+4*z**3-12*z**2+32; dL2 = lambda z: 12*z**3+12*z**2-24*z
ck("e11 sum h-2", L2(-2), 0); ck("e11 sum h0", L2(0), 32); ck("e11 sum h1", L2(1), 27)
# ---------- EP12 ----------
def ball(slope, eta, gam, z, k):
    v = 0; zs, vs = [], []
    for _ in range(k): v = gam*v + eta*slope(z); z = z - v; zs.append(z); vs.append(v)
    return zs, vs
_, vs = ball(lambda z: .003, .1, .5, 0, 3); ck("e12 p1", vs[2], .000525, 1e-9)
_, vs = ball(lambda z: .005, .02, .8, 0, 4); ck("e12 p2", vs[3]*1e4, 2.952, 1e-6)
def cover(slope, eta, gam, dist=1):
    v, z, k = 0., 0., 0
    while z < dist - 1e-12: v = gam*v + eta*slope; z += v; k += 1
    return k
ck("e12 p3", cover(.005,.02,.8), 2004, 0); ck("e12 sum 1009", cover(.001,.1,.9), 1009, 0)
zs, _ = ball(lambda z: F(2)*z, F(1,4), F(1,4), F(1), 4); assert zs == [F(1,2),F(1,8),F(-1,32),F(-7,128)], zs
zs, _ = ball(lambda z: -2*z, .1, .5, 1, 3); ck("e12 p5a", zs[2], 2.018, 1e-9)
zs, _ = ball(lambda z: 50*z, F(1,25), F(1,4), F(1), 4); assert zs == [-1,F(1,2),F(-1,8),F(-1,32)], zs
zs, _ = ball(lambda z: 2*z, .04, .25, 1, 2); ck("e12 p6b", zs[1], .8264, 1e-9)
zs, _ = ball(lambda z: F(2)*z, F(1,4), F(3,4), F(1), 4); assert zs == [F(1,2),F(-1,8),F(-17,32),F(-73,128)], zs
zs, _ = ball(lambda z: 2*z, .25, .5, 1, 3); assert zs == [.5,0,-.25]
def stay(zs, tol=.01):  # first step after which |z| stays < tol
    for i in range(len(zs)):
        if all(abs(x) < tol for x in zs[i:]): return i+1
ck("e12 sum ball13", stay(ball(lambda z: 2*z, .25, .5, 1, 200)[0]), 13, 0)
zs, _ = ball(lambda z: 2*z, .25, .9, 1, 4); ck("e12 sum g.9", zs[3], -.84, .005)
zs, _ = ball(lambda z: -2*z, .25, .9, .001, 30); ck("e12 sum saddle", next(i+1 for i, x in enumerate(zs) if x > 1), 11, 0)
# ---------- EP13 ----------
mix = np.array([4,2,1,1])/8
ce = lambda q: -(mix*np.log(q)).sum()
ck("e13 p1", ce(np.array([.5,.25,.125,.125])), 1.213); ck("e13 p2", ce(np.array([7/8,1/32,1/32,1/16])), 1.713)
ck("e13 p3a", np.mean((np.array([2,5,6])-13/3)**2), 26/9); ck("e13 p3b", mse(2,1/3,[(1,2),(2,5),(3,6)]), 2/9)
Wl, bl = np.polyfit([1,2,3],[2,5,6],1); ck("e13 LS", Wl+bl, 2+1/3)
# e13 p6 (early-stopping table) is checked below with the episode's slider model
ck("e13 p7b", min([3,4,5,6], key=lambda z: (z-6)**2+.5*z*z), 4, 0)
for lam, val in [(0,6),(2,2),(5,1),(11,.5)]: ck(f"e13 p7c {lam}", 6/(1+lam), val)
cq = np.polyfit([1,2,3],[2,4,5],2); ck("e13 sum curve miss", 8-np.polyval(cq,4), 3, 1e-9); ck("e13 sum lineB(4)", 8-(1.5*4+2/3), 4/3)

# ============ Problem 0, half-worked Problem 1, From earlier, For professionals, summaries, review sheets ============
S = math.sqrt
# EP01 P0 and professional
ck("e1 p0 prob", 7.6/100, .076, 1e-9); ck("e1 p0 count", .076*1000, 76, 1e-9); top = {"floor": 7.6, "bed": 6.5}; assert max(top, key=top.get) == "floor"
ck("e1 pro a", 70e9*2/1e9, 140, 1e-9); ck("e1 pro b", 70e9*1/1e9, 70, 1e-9); ck("e1 pro b left", 80-70, 10, 1e-9)
ck("e1 pro c", 70e9*.5/1e9, 35, 1e-9); ck("e1 pro c left", 80-35, 45, 1e-9)
ck("e1 p1 total", .35+.25+.15+.10+.05+.10, 1, 1e-9); ck("e1 p1 top3", .35+.25+.15, .75, 1e-9)
# EP02
cat, mat = np.array((1,1,0)), np.array((1,0,0))
ck("e2 p0 dot", d(cat,mat), 1); ck("e2 p0 norm", nm(cat), 1.41, .005); ck("e2 p0 cos", d(cat,mat)/nm(cat), .71, .005)
ck("e2 p0 angle", math.degrees(math.acos(d(cat,mat)/nm(cat))), 45, .01)
ck("e2 p1 uv partial", 2*1+1*4, 6, 0)
ck("e2 earlier", .2*.5*.25, .025, 1e-9)
qh, ch = np.array((1,1,0))/S(2), np.array((6,0,6))/(6*S(2)); ck("e2 pro dot", d(qh,ch), .5, 1e-9)
# EP03
W = np.array([[1,0,0],[0,2,1]]); assert (W@[1,1,0] == [1,2]).all(); assert (W@[1,1,0]+[0,1] == [1,3]).all()
r1, r2 = np.array((1,2,0)), np.array((0,1,1)); ck("e3 earlier dot", d(r1,r2), 2); ck("e3 earlier n1", nm(r1), 2.24, .005)
ck("e3 earlier n2", nm(r2), 1.41, .005); ck("e3 earlier cos", d(r1,r2)/nm(r1)/nm(r2), .63, .005)
ck("e3 earlier ang", math.degrees(math.acos(d(r1,r2)/nm(r1)/nm(r2))), 51, .5)
ck("e3 pro W", 3072*768, 2359296, 0); ck("e3 pro all", 3072*768+3072, 2362368, 0); ck("e3 pro MB", (3072*768+3072)*2/1e6, 4.7, .03)
# EP04
h = np.array([0,1,2.]); sm = np.exp(h)/np.exp(h).sum()
for g_, w_ in zip(sm, (.090,.245,.665)): ck("e4 p0 softmax", g_, w_, .0006)
ck("e4 p0 exps", sum(np.exp(h)), 11.107, .0006)
ck("e4 p1 prod", .5*.2*.1, .01, 1e-12); ck("e4 p1 logs", ln(.5)+ln(.2)+ln(.1), -4.605); ck("e4 p1 ln.01", ln(.01), -4.605)
Wl4 = np.array([[1,0],[0,1],[1,1]]); h4 = Wl4@np.array([1,2]); assert (h4 == [1,2,3]).all()
s4 = np.exp(h4)/np.exp(h4).sum()
for g_, w_ in zip(s4, (.090,.245,.665)): ck("e4 earlier softmax", g_, w_, .0006)
ck("e4 earlier total", sum(np.exp(h4)), 30.193, .002)
ck("e4 pro bits", 3.88/ln(2), 5.60, .01); ck("e4 pro ppl", e(3.88), 48.4, .1); ck("e4 pro ppl bits", 2**5.6, 48.5, .1)
# EP05
for st_, sl_ in [(1,7),(.1,6.1),(.01,6.01)]: ck(f"e5 p0 {st_}", ((3+st_)**2-9)/st_, sl_, 1e-6)
for st_, sl_ in [(1,9),(.1,8.1),(.01,8.01)]: ck(f"e5 p1 {st_}", ((4+st_)**2-16)/st_, sl_, 1e-6)
ck("e5 earlier a", -ln(.09), 2.408); ck("e5 earlier b", -1/.09, -11.1, .02); ck("e5 earlier slope .30", -1/.30, -3.33, .005); assert 3 < (1/.09)/(1/.30) < 3.5   # "about three times as steep"
ff = lambda z: (4*z)**2
ck("e5 pro fwd", (ff(1.01)-ff(1))/.01, 32.16, 1e-6); ck("e5 pro ctr", (ff(1.01)-ff(.99))/.02, 32.0, 1e-6)
# EP06
fb = lambda z: z[0]**2+2*z[1]**2
z = np.array([1,1.]); gr = np.array([2*z[0],4*z[1]]); ck("e6 p0 h", fb(z), 3); ck("e6 p0 len", nm(gr), 4.47, .005)
z2 = z-.1*gr; ck("e6 p0 z1", z2[0], .8, 1e-9); ck("e6 p0 z2", z2[1], .6, 1e-9); ck("e6 p0 new", fb(z2), 1.36, 1e-9)
z = np.array([3,2.]); gr = np.array([2*z[0],4*z[1]]); ck("e6 p1 h", fb(z), 17); ck("e6 p1 g2", gr[1], 8); ck("e6 p1 len", nm(gr), 10)
ck("e6 earlier g", 3*2, 6); ck("e6 earlier f'", 2*6, 12); ck("e6 earlier prod", 12*3, 36); ck("e6 earlier direct", 18*2, 36)
for (zz, ab, ac, bot, lim) in [((3,2), 100, 164, 25/82, 25/41), ((1,1), 20, 36, 5/18, 5/9)]:
    g_ = np.array([2*zz[0], 4*zz[1]]); ck("e6 pro A", g_[0]**2+g_[1]**2, ab); ck("e6 pro B", g_[0]**2+2*g_[1]**2, ac)
    ck("e6 pro bottom", ab/(2*ac), bot, 1e-9); ck("e6 pro limit", ab/ac, lim, 1e-9)
ck("e6 pro f(eta) const", fb((3,2)), 17)
# EP07
ck("e7 p0 a", -ln(.30), 1.204); ck("e7 p0 b", -ln(.60), .511); ck("e7 p0 loss", (-ln(.30)-ln(.60))/2, .857); ck("e7 p0 ppl", e(.857), 2.36, .005)
ck("e7 p0 ln6", ln(2)+ln(3), 1.792, .001)
ck("e7 p1", 2*4-1, 7, 0)
ck("e7 earlier a", (-ln(.2)-ln(.05))/2, 2.303); ck("e7 earlier ppl", e(2.303), 10, .01); ck("e7 earlier chk", 1/S(.2*.05), 10, 1e-9)
ck("e7 pro a", ln(50257), 10.825); ck("e7 pro b", e(10.825), 50257, 50); ck("e7 pro c", e(2.10), 8.17, .01)
ck("e7 sum ppl", e(.857), 2.36, .005); ck("e7 sum 0.45", -ln(.45), .799)
# EP08
ck("e8 p0 prod", .3*.6, .18, 1e-9); ck("e8 p0 r1", -ln(.18)/2, .857); ck("e8 p0 r1 raw", -ln(.18), 1.715); ck("e8 p0 r2", (-ln(.3)-ln(.6))/2, .857)
ck("e8 p1 m1", -ln(.25)/2, .693); ck("e8 p1 m2", -ln(.4)/2, .458); ck("e8 p1 m2b", (-ln(.8)-ln(.5))/2, .458); ck("e8 p1 s", -ln(.8), .223)
ln_ = lambda *ps: sum(-ln(p) for p in ps)/len(ps)
ck("e8 earlier mse", mse(2, 0, [(1,2),(2,3),(3,7)]), 2/3, 1e-9); ck("e8 earlier raw", sum(y_-2*u_ for u_, y_ in [(1,2),(2,3),(3,7)]), 0, 0)
ck("e8 pro a", 2000*-3.0, -6000, 0); ck("e8 pro c", 745/3.0, 248.3, .05)
assert e(-744) > 0 and e(-747) == 0.0     # the product first rounds to 0 at 249 tokens (249 x 3.0 = 747)
ck("e8 sum 2nd", ln_(.4,.5), .805); ck("e8 sum lik", .4*.5, .20, 1e-9); ck("e8 sum tau", .5*ln(2*math.pi), .919)
ck("e8 sum miss", .5*ln(2*math.pi)+.5, 1.419)
# EP09
fct = lambda eta, k: 1-2*eta*k
ck("e9 p0 factor", fct(.1,1), .8, 1e-12)
zz = 1.0
for st_, want in [(1,.8),(2,.64),(3,.512)]:
    zz *= .8; ck(f"e9 p0 step{st_}", zz, want, 1e-9)
zz = 2.0
for st_, want in [(1,1.2),(2,.72),(3,.432)]:
    zz *= fct(.2,1); ck(f"e9 p1 step{st_}", zz, want, 1e-9)
# e9 earlier: Ep6 bowl step
g = np.array([4,4.]); pt = np.array([2,1.])-.1*g; ck("e9 earlier x", pt[0], 1.6); ck("e9 earlier y", pt[1], .6)
ck("e9 earlier h0", 2**2+2*1**2, 6); ck("e9 earlier h1", pt[0]**2+2*pt[1]**2, 3.28); ck("e9 earlier fx", 2*(1-.2), 1.6); ck("e9 earlier fy", 1-.4, .6)
ck("e9 pro f1", 1-2/51, 49/51, 1e-12); ck("e9 pro f2", 1-100/51, -49/51, 1e-12); ck("e9 pro 0.961", 49/51, .961, .0006)
ck("e9 pro steps", math.floor(ln(.01)/ln(49/51))+1, 116, 0); ck("e9 pro 115", (49/51)**115, .0100, .0005); ck("e9 pro ln", ln(49/51), -.0400, .0002)
ck("e9 pro 3^4", (1/3)**4, .0123, .00005); ck("e9 pro 3^5", (1/3)**5, .0041, .00005)
# summary Ep9: step counts and bowl
ck("e9 sum 228", math.ceil(ln(.01)/ln(.98)), 228, 0); ck("e9 sum 7", math.ceil(ln(.01)/ln(.5)), 7, 0)
# EP10
dots = [(1,2),(2,4),(3,5)]; Wb = (2, 0)
errs = [y-(Wb[0]*x+Wb[1]) for x, y in dots]; assert errs == [0,0,-1]
sw = [-2*x*er for (x, y), er in zip(dots, errs)]; sb = [-2*er for er in errs]
ck("e10 p0 sW", sw[2], 6, 0); ck("e10 p0 sb", sb[2], 2, 0); ck("e10 p0 mean W", sum(sw)/3, 2); ck("e10 p0 mean b", sum(sb)/3, 2/3)
ck("e10 p0 sum W", sum(sw), 6); ck("e10 p0 sum b", sum(sb), 2)
Wn = 2-.1*sum(sw)/3; bn = 0-.1*sum(sb)/3; ck("e10 p0 W", Wn, 1.8, 1e-9); ck("e10 p0 b", bn, -.067, .0005)
ms = [y-(Wn*x+bn) for x, y in dots]
for m_, w_ in zip(ms, (.267,.467,-.333)): ck("e10 p0 miss", m_, w_, .0006)
for m_, w_ in zip(ms, (.071,.218,.111)): ck("e10 p0 sq", m_**2, w_, .0006)
ck("e10 p0 loss", np.mean(np.square(ms)), .133, .0006)
ck("e10 p1 height", 1*2+1, 3, 0); ck("e10 p1 err", 5-3, 2, 0); ck("e10 p1 sW", -2*2*2, -8, 0); ck("e10 p1 sb", -2*2, -4, 0)
zz = 2.0
for st_, want in [(1,.8),(2,.32),(3,.128)]:
    zz *= fct(.3,1); ck(f"e10 earlier step{st_}", zz, want, 1e-9)
ck("e10 earlier f", fct(.3,1), .4, 1e-12)
ck("e10 pro N", 32*1000, 32000, 0); ck("e10 pro eta", .001/32000, 3.125e-8, 1e-15); ck("e10 pro mean", 32000*.001, 32, 1e-9)
ck("e10 p5 var", 5/4, 1.25, 1e-12); ck("e10 p5 miss", S(1.25), 1.12, .005); ck("e10 p5 half", S(1.25), S(5)/2, 1e-9)
# EP11
fs = lambda eta: (1-2*eta, 1+2*eta)
ck("e11 p0 f1", fs(.25)[0], .5, 1e-12); ck("e11 p0 f2", fs(.25)[1], 1.5, 1e-12)
ck("e11 p0 s1", .001*1.5, .0015, 1e-12); ck("e11 p0 s2", .001*1.5**2, .00225, 1e-12)
ck("e11 p0 6 steps", 1.5**6, 11.4, .05)
ck("e11 p0 17", .001*1.5**17, .985, .0005); ck("e11 p0 18", .001*1.5**18, 1.478, .0005)
k = next(i for i in range(1,100) if .001*1.5**i > 1); ck("e11 p0 steps", k, 18, 0)
ck("e11 sum loss", .5**36*0 + (.5**18)**2-(.001*1.5**18)**2, -2.2, .05)
ck("e11 p1 a", 2*3, 6, 0); ck("e11 p1 b", -4*1, -4, 0); ck("e11 p1 c", 2*.5, 1, 0)
ck("e11 earlier range", 1/4, .25, 0); ck("e11 earlier f", 1-2*.3*4, -1.4, 1e-12)
zz = 1.0
for st_, want in [(1,-1.4),(2,1.96),(3,-2.744)]:
    zz *= -1.4; ck(f"e11 earlier step{st_}", zz, want, 1e-9)
ck("e11 pro lnr", ln(1e6), 13.82, .005); ck("e11 pro ln1.5", ln(1.5), .405, .0005)
ck("e11 pro k", ln(1e6)/ln(1.5), 34.1, .05); ck("e11 pro first", math.floor(ln(1e6)/ln(1.5))+1, 35, 0)
assert 1e-6*1.5**34 < 1 < 1e-6*1.5**35
# EP12
ck("e12 p0 push", .1*.001, .0001, 1e-12)
v_ = 0; vs = []
for _ in range(3): v_ = .9*v_+1; vs.append(v_)
for g_, w_ in zip(vs, (1,1.9,2.71)): ck("e12 p0 v", g_, w_, 1e-9)
ck("e12 p0 top", 1/(1-.9), 10, 1e-9); ck("e12 p0 chk", .9*10+1, 10, 1e-12)
ck("e12 p1 push", .1*.003, .0003, 1e-12); v_ = 0; vs = []
for _ in range(3): v_ = .5*v_+3; vs.append(v_)
for g_, w_ in zip(vs, (3,4.5,5.25)): ck("e12 p1 v", g_, w_, 1e-9)
ck("e12 p1 top", 3/.5, 6, 1e-9)
ck("e12 earlier step", .05*.002, .0001, 1e-12); ck("e12 earlier n", 1/(.05*.002), 10000, 1e-6); ck("e12 earlier half", 1/(.025*.002), 20000, 1e-6)
ck("e12 pro top", 1/(1-.99), 100, 1e-9); ck("e12 pro 100", .99**100, .366, .0005); ck("e12 pro frac", 1-.99**100, .634, .0006)
ck("e12 pro ln.1", ln(.1), -2.303, .0005); ck("e12 pro ln.99", ln(.99), -.01005, .00001)
ck("e12 pro n", ln(.1)/ln(.99), 229.1, .05); ck("e12 pro first", math.ceil(ln(.1)/ln(.99)), 230, 0)
vg = [F(0)]; 
for _ in range(3): vg.append(F(3,4)*vg[-1]+1)
assert vg[1:] == [F(1), F(7,4), F(37,16)]
# EP13
ck("e13 p0 slope at 1", 2*1-4+2*1, 0, 0); ck("e13 p0 slope at 2", 2*2-4+2*2, 4, 0)
zb = 4/(4)  # 4z - 4 = 0
ck("e13 p0 lam1", 2/(1+1), 1, 1e-12); ck("e13 p0 lam9", 2/(1+9), .2, 1e-12)
ck("e13 p1 sofa", -ln(1/8), 2.079); ck("e13 p1 mat", 4*-ln(1/2), 2.772); ck("e13 p1 floor", 2*-ln(1/4), 2.772); ck("e13 p1 sofa4", 1*-ln(1/8), 2.079)
ck("e13 p1 total", 4*-ln(1/2)+2*-ln(1/4)+1*-ln(1/8)+1*-ln(1/8), 9.702, .004)
ck("e13 earlier a", (-ln(.4)-ln(.1))/2, 1.6095, .001); ck("e13 earlier .916", -ln(.4), .916); ck("e13 earlier 2.303", -ln(.1), 2.303)
ck("e13 earlier ppl", e((-ln(.4)-ln(.1))/2), 5.0, .001); ck("e13 earlier chk", 1/S(.4*.1), 5, 1e-9)
ck("e13 pro keep", 1-2*.1*1, .8, 1e-12); ck("e13 pro 10", .8**10, .107, .0005)
zs_ = 3.0; ck("e13 pro settle", .8*zs_-.1*(2*zs_-12), zs_, 1e-12); ck("e13 pro formula", 6/(1+1), 3, 1e-12)
ck("e13 sum 4/3", 8-(1.5*4+2/3), 4/3, 1e-9)
# ---------- review sheets ----------
# Part I
sm = np.exp([0,1,1.]); sm = sm/sm.sum(); ck("r1 p6 a", sm[0], .155, .0006); ck("r1 p6 b", sm[2], .422, .0006); ck("r1 p6 sum", sum(np.exp([0,1,1.])), 6.436, .001)
assert abs((np.exp([5,6,6.])/np.exp([5,6,6.]).sum())[2] - sm[2]) < 1e-12      # adding 5 changes nothing
uu, vv = np.array((3,0,4)), np.array((0,0,2)); ck("r1 p1 dot", d(uu,vv), 8); ck("r1 p1 cos", d(uu,vv)/nm(uu)/nm(vv), .8, 1e-12)
ck("r1 p1 ang", math.degrees(math.acos(.8)), 36.9, .05); ck("r1 p1 cos10", d(uu,10*vv)/nm(uu)/nm(10*vv), .8, 1e-12); ck("r1 p1 dot10", d(uu,10*vv), 80)
A_, B_ = np.array([[1,2],[0,1]]), np.array([[2,0],[1,3]]); assert (A_@B_ == [[4,6],[1,3]]).all() and (B_@A_ == [[2,4],[1,5]]).all()
ck("r1 p2 s1", -ln(1/2), .693); ck("r1 p2 s3", -ln(1/8), 2.079); ck("r1 p2 mean", (-ln(1/2)-ln(1/4)-ln(1/8))/3, 1.386); ck("r1 p2 ppl", e((-ln(1/2)-ln(1/4)-ln(1/8))/3), 4, 1e-9)
ck("r1 p2 chk", 1/((1/64)**(1/3)), 4, 1e-9)
ck("r1 p5 secant", (2.1**3-8)/.1, 12.61, 1e-6); ck("r1 p5 exact", 3*2**2, 12, 0)
ck("r1 p8 inner", 1**2+2, 3); ck("r1 p8 outer", 3*3**2, 27); ck("r1 p8", 27*2, 54)
ck("r1 p4", .2*.5*.5*.1*.4, .002, 1e-12)
gg = np.array([6*1, 2*2.]); ck("r1 p7 len", nm(gg), 7.21, .005); ck("r1 p7 slope", gg[1], 4)
pp = np.array([1,2.])-.1*gg; ck("r1 p7 x", pp[0], .4, 1e-9); ck("r1 p7 y", pp[1], 1.6, 1e-9)
ck("r1 p7 h0", 3*1+4, 7); ck("r1 p7 h1", 3*pp[0]**2+pp[1]**2, 3.04, 1e-9)
g9 = np.array([-2,-18.]); dd = np.array([-1,-1.]); c9 = d(g9,dd)/nm(g9)/nm(dd); ck("r1 p9 dot", d(g9,dd), 20); ck("r1 p9 n", nm(g9), 18.11, .005)
ck("r1 p9 cos", c9, .781, .0006); ck("r1 p9 ang", math.degrees(math.acos(c9)), 38.7, .05)
# Part II
ck("r2 p3", np.mean((np.array([1,3,4])-1.5*np.array([1,2,3]))**2), 1/6, 1e-9)
ck("r2 p6 lik", .5*.2, .1, 1e-12); ck("r2 p6 r1", -ln(.1)/2, 1.151); ck("r2 p6 r2", (-ln(.5)-ln(.2))/2, 1.151); ck("r2 p6 s2", -ln(.2), 1.609)
ck("r2 p6 ppl", e(1.1513), 3.16, .005); ck("r2 p6 chk", 1/S(.1), 3.16, .005)
ck("r2 p1 f", fct(.2,3), -.2, 1e-12); zz = 1.0
for st_, want in [(1,-.2),(2,.04),(3,-.008)]:
    zz *= -.2; ck(f"r2 p1 s{st_}", zz, want, 1e-12)
ck("r2 p1 lim", 1/3, .333, .0005)
ck("r2 p5 a", 4*.05, .2, 1e-12); ck("r2 p5 b", .05/4, .0125, 1e-12)
ck("r2 p7 f1", 1-2*.1, .8, 1e-12); ck("r2 p7 f2", 1+6*.1, 1.6, 1e-12); ck("r2 p7 ln100", ln(100), 4.605, .0005); ck("r2 p7 ln1.6", ln(1.6), .470, .0005)
ck("r2 p7 k", ln(100)/ln(1.6), 9.8, .05); k = next(i for i in range(1,100) if .01*1.6**i > 1); ck("r2 p7 step", k, 10, 0)
for g_, w_ in zip([F(1), F(3,4)*1+1, F(3,4)*F(7,4)+1], (1, F(7,4), F(37,16))): ck("r2 p4 v", g_, w_, 1e-12)
ck("r2 p4 top", 1/(1-.75), 4, 1e-12)
ck("r2 p2 train", (1000-100)*.8, 720, 0); ck("r2 p2 val", (1000-100)*.2, 180, 0)
ck("r2 p8 bottom", 4/(1+3), 1, 1e-12); ck("r2 p8 slope", 2*1-8+6*1, 0, 0)
zz = np.array([1,.1]); hs = []
for _ in range(3):
    zz = zz*np.array([1-2*.3, 1-8*.3]); hs.append(zz[0]**2+4*zz[1]**2)
ck("r2 p9 h0", 1+4*.1**2, 1.04, 1e-9)
for g_, w_ in zip(hs, (.2384,.1793,.3053)): ck("r2 p9 h", g_, w_, .00006)
ck("r2 p9 f2", 1-8*.3, -1.4, 1e-12); ck("r2 p9 lim", 1/4, .25, 0)
print(f"{n} checks, {len(bad)} mismatches: {bad}")

# ---------- EP13 p6 redo: the episode's "slider" model (only mat's score moves; others keep their ratio) ----------
bad2 = []
st = [(0.200,1.609,1.436),(0.272,1.303,1.330),(0.349,1.052,1.261),(0.426,0.852,1.224),(0.498,0.698,1.213),
      (0.560,0.580,1.220),(0.613,0.489,1.239),(0.658,0.418,1.266),(0.695,0.363,1.296)]
z_, rest = 0.0, np.array([.4,.2,.2])        # mat's score; others' weights fixed
Rw = rest.sum(); z_ = ln(.2*Rw/(1-.2))
for s_ in range(9):
    pm = e(z_)/(e(z_)+Rw); pr = np.concatenate([[pm], (1-pm)*rest/Rw])
    for got, want, nm_ in [(pm, st[s_][0], 'p'), (-ln(pm), st[s_][1], 'tr'), (ce(pr), st[s_][2], 'va')]:
        if abs(got-want) > 6e-4: bad2.append(f"s{s_}{nm_}"); print(f"MISMATCH e13 p6 slider s{s_} {nm_}: {got:.4f} vs {want}")
    z_ -= .5*(-(1-pm))
print("e13 p6 slider model mismatches:", bad2)
for row in st:                 # the table itself is a stated value in the Episode 13 worksheet
    for v in row: stated_values.append(("e13 p6 table", v))

# ---------- the files: every stated value must appear in the sheet its tag names ----------
ROOT = Path(sys.argv[sys.argv.index("--root") + 1]) if "--root" in sys.argv else Path(__file__).resolve().parent.parent
SKIP = {"e1 sum ppl-equiv", "e4 p3 e12"}   # sanity checks on numbers that are not printed as such
SUP = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻", "0123456789-")

def sheet(tag):
    if tag.startswith("r1"): return ROOT / "docs" / "review-part-1.md"
    if tag.startswith("r2"): return ROOT / "docs" / "review-part-2.md"
    ep = int(re.match(r"e(\d+)", tag).group(1))
    folder = next(ROOT.glob(f"Episode {ep:02d} - *"))
    return folder / ("summary.md" if tag.split()[1] == "sum" else "worksheet.md")

def es_sheet(path):
    """The Spanish edition of an English episode sheet (es/Episodio NN - .../same name) or review sheet
    (tools/i18n/es.json "docs_pages"), or None."""
    m = re.match(r"Episode (\d+) - ", path.parent.name)
    if not m:
        pages = json.loads((ROOT / "tools" / "i18n" / "es.json").read_text(encoding="utf-8")).get("docs_pages", {})
        es = pages.get(path.relative_to(ROOT).as_posix())
        return ROOT / es if es and (ROOT / es).exists() else None
    folder = next(iter(sorted((ROOT / "es").glob(f"Episodio {m.group(1)} - *"))), None)
    return folder / path.name if folder and (folder / path.name).exists() else None

def numbers_in(path, links=True):
    """Every number written in a sheet, as (value, half of its last printed digit). links=False leaves out the
    targets of markdown links (URLs), whose digits are not numbers the reader sees."""
    s = path.read_text(encoding="utf-8").replace("\u2212", "-").replace("**", "")
    if not links:
        s = re.sub(r"\]\([^)\s]*\)", "]", s)
    if "/es/" in path.as_posix():   # a two-episode topic is "…, 1 de 2" in Spanish where English says "…, Part 1"
        s = re.sub(r"(?<=, )([12]) de 2\b", r"\1", s)
    s = re.sub(r"(\d+(?:\.\d+)?) × 10([⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+)", lambda m: m.group(1) + "e" + m.group(2).translate(SUP), s)
    s = re.sub(r"(?<=\d),(?=\d{3}\b)", "", s)
    out = []
    for m in re.finditer(r"-?\d+/\d+(?!\d|\.\d)", s):
        a, b = m.group().split("/")
        if int(b): out.append((int(a) / int(b), 1e-9, 9))
    for m in re.finditer(r"-?\d+(\.\d+)?(e-?\d+)?", s):
        dec = len(m.group(1)) - 1 if m.group(1) else 0
        exp = int(m.group(2)[1:]) if m.group(2) else 0
        out.append((float(m.group()), 0.5 * 10.0 ** (exp - dec) + 1e-12, sig(m.group().split("e")[0], integer=not m.group(1))))
    return out

def sig(text, integer=False):
    """Significant digits written: "0.0045" has 2, "248" has 3, "160000" has 2, "0" has 1."""
    d = text.lstrip("-").replace(".", "").lstrip("0")
    if integer: d = d.rstrip("0")
    return max(len(d), 1)

def needed(x):
    """Significant digits a stated value needs, at most 3 (2/3 needs 0.667; 0.0035 needs 2)."""
    if x == int(x): return sig(str(int(abs(x))), integer=True)
    return min(sig(format(abs(x), ".6g").split("e")[0]), 3)

cache, missing, linked, lookups = {}, [], 0, 0
for tag, stated in stated_values:
    if tag in SKIP: continue
    path = sheet(tag)
    linked += 1
    for where, pth in (("", path), (" (es)", es_sheet(path))):
        if pth is None: continue
        if pth not in cache: cache[pth] = numbers_in(pth)
        s = float(stated); lookups += 1
        if not any(abs(v - s) < half and digits >= needed(s) for v, half, digits in cache[pth]):
            missing.append(tag + where); print(f"MISSING {tag}{where}: {stated} is not written in {pth.relative_to(ROOT)}")
print(f"{linked} stated values looked up in {len(cache)} sheets ({lookups} lookups, English and Spanish), {len(missing)} missing: {missing}")

# ---------- a Spanish sheet prints exactly the numbers its English sheet prints ----------
diffs = []
for en in sorted({sheet(t) for t, _ in stated_values if t not in SKIP}):
    es = es_sheet(en)
    if es is None: continue
    a, b = (Counter(round(v, 9) for v, _, _ in numbers_in(x, links=False)) for x in (en, es))
    if a != b:
        diffs.append(es); print(f"NUMBERS {es.relative_to(ROOT)}: only in English {sorted((a - b).elements())}, only in Spanish {sorted((b - a).elements())}")
print(f"{len(diffs)} Spanish sheet(s) whose numbers differ from the English")
if bad or bad2 or missing or diffs: sys.exit(1)
