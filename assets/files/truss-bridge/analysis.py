"""Planar truss design study for ENGRD 2020.

Calculations use N, m, kg and Pa. Section catalog entries use US units.
Run this script to compare designs. Use --export only in a separate copy
of the project: report.py regenerates report files and drawings.
"""

import argparse
import csv
import itertools
import pathlib
from fractions import Fraction

import numpy as np
from scipy.linalg import solve

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = pathlib.Path(__file__).parent
IMG = ROOT / 'assets/images/truss-bridge'

# Material and bridge parameters (SI units).
E = 200e9       # steel elastic modulus, Pa
FY = 345e6      # steel yield stress, Pa
RHO = 7850.0    # steel density, kg/m^3
G = 9.81        # gravity, m/s^2
Q = 1250.0      # pedestrian pressure, N/m^2
ET = 11e9       # timber elastic modulus, Pa
RT = 500.0      # timber density, kg/m^3
W = 2.0         # bridge width, m
SPAN = 12.0     # bridge span, m
IN = 0.0254
LBFT = 0.45359237 / 0.3048

GROUPS = ['bottom chord', 'top chord', 'vertical', 'side diagonal',
          'floor beam', 'bottom tie', 'plan brace', 'cross brace']
COL = ['#236aa3', '#b54440', '#44816a', '#b28a31',
       '#7955a0', '#777777', '#c06b31', '#1696a0']

# AISC v16 tabulated US properties, transcribed from BuildRefs (W,A,Ix)
# and RodX (RHS Iy). Keys: (width, depth, nominal wall), inches.
# Values: nominal weight (lb/ft), design area (in^2), Ix and Iy (in^4).
DATA = {
 (1.5,1.5,.125):(2.20,.608,.188,.188),
 (1.5,1.5,.1875):(3.04,.845,.236,.236),
 (2,2,.125):(3.05,.84,.486,.486),
 (2,2,.1875):(4.32,1.19,.641,.641),
 (2,2,.25):(5.41,1.51,.747,.747),
 (2.5,2.5,.125):(3.90,1.07,.998,.998),
 (2.5,2.5,.1875):(5.59,1.54,1.35,1.35),
 (3,3,.125):(4.75,1.30,1.78,1.78),
 (3,3,.1875):(6.87,1.89,2.46,2.46),
 (4,4,.125):(6.46,1.77,4.40,4.40),
 (4,4,.1875):(9.42,2.58,6.21,6.21),
 (2,3,.125):(3.90,1.07,1.30,.693),
 (2,3,.1875):(5.59,1.54,1.77,.931),
 (2,4,.125):(4.75,1.30,2.65,.899),
 (2,4,.1875):(6.87,1.89,3.66,1.22),
 (3,4,.125):(5.61,1.54,3.52,2.27),
 (3,4,.1875):(8.15,2.24,4.93,3.16),
 (2,5,.125):(5.61,1.54,4.65,1.11),
 (3,6,.125):(7.31,2.,9.43,3.23),
}

SQ = [s for s in DATA if s[0] == s[1]]
BEAM = [s for s in DATA if s[0] != s[1]]
AUX = [(2, 2, .125)] * 3


def prop(section, design=True):
    """Return tabulated design area and moments of inertia in SI units."""
    _, area, ix, iy = DATA[section]
    return area * IN**2, ix * IN**4, iy * IN**4


def unitmass(section):
    return DATA[section][0] * LBFT


def secstr(section):
    def fmt(value):
        f = Fraction(value)
        whole, remainder = divmod(f.numerator, f.denominator)
        if not whole:
            return str(f)
        return str(whole) + ('-' + str(Fraction(remainder, f.denominator))
                             if remainder else '')
    return 'HSS ' + '×'.join(fmt(v) for v in (section[1], section[0], section[2]))


class Model:
    def __init__(self, n, h, kind='Pratt'):
        self.n = n
        self.h = h
        self.kind = kind
        self.dx = SPAN / n
        self.create_truss()
        self.build_equilibrium_matrix()
        self.create_auxiliary_members()

        # Deck tributary lengths: half a panel at each end.
        self.trib = np.full(n + 1, self.dx)
        self.trib[[0, -1]] *= .5

        # Unit downward force at each node, for determinate trusses.
        self.virtual = None
        if kind != 'X':
            self.virtual = np.array([
                self.Qinv @ np.eye(2 * len(self.xy))[:, 2*j+1]
                for j in range(len(self.xy))
            ])[:, :len(self.mem)]

    def create_truss(self):
        """Number bottom joints first, then top joints; retain member IDs."""
        n, h = self.n, self.h
        self.xy = np.array([(k * self.dx, z * h)
                            for z in range(2) for k in range(n+1)], float)
        self.names = [f'{"B" if z == 0 else "T"}{k}'
                      for z in range(2) for k in range(n+1)]
        members = []
        for k in range(n):
            members.append((k, k+1, 0))
            members.append((n+1+k, n+2+k, 1))
            desc = (k < n/2) == (self.kind != 'Howe')
            members.append((k+(n+1)*int(desc), k+1+(n+1)*int(not desc), 3))
            if self.kind == 'X':
                members.append((k+(n+1)*int(not desc), k+1+(n+1)*int(desc), 3))
        for k in range(n+1):
            members.append((k, n+1+k, 2))
        self.mem = np.array(members)
        self.a, self.b, self.g = self.mem.T
        vectors = self.xy[self.b] - self.xy[self.a]
        self.L = np.linalg.norm(vectors, axis=1)
        self.directions = vectors / self.L[:, None]

    def build_equilibrium_matrix(self):
        """Assemble member direction cosines and pin/roller reactions."""
        ndof = 2 * len(self.xy)
        self.B = np.zeros((len(self.mem), ndof))
        for i, (a, b, _) in enumerate(self.mem):
            self.B[i, 2*a:2*a+2] = -self.directions[i]
            self.B[i, 2*b:2*b+2] = self.directions[i]
        self.fix = np.array([0, 1, 2*self.n+1])
        self.free = np.setdiff1d(np.arange(ndof), self.fix)
        self.Bf = self.B[:, self.free]
        reactions = np.eye(ndof)[:, self.fix]
        self.Qmat = np.column_stack([-self.B.T, reactions])
        assert np.linalg.matrix_rank(self.Qmat) == len(self.Qmat)
        self.Qinv = np.linalg.inv(self.Qmat) if self.kind != 'X' else None

    def create_auxiliary_members(self):
        """Full-width members; endpoints are (side, planar joint)."""
        n = self.n
        self.aux = []
        for k in range(n+1):
            self.aux.append(((0, n+1+k), (1, n+1+k), 4))  # floor beam
            self.aux.append(((0, k), (1, k), 5))          # bottom tie
            self.aux.append(((0, k), (1, n+1+k), 7))      # cross braces
            self.aux.append(((0, n+1+k), (1, k), 7))
        for z in range(2):
            for k in range(n):
                a = z*(n+1)+k
                self.aux.append(((0, a), (1, a+1), 6))  # plan braces
                self.aux.append(((1, a), (0, a+1), 6))
        self.auxL = np.array([
            np.sqrt(np.sum((self.xy[a[1]]-self.xy[b[1]])**2) + W**2)
            for a, b, _ in self.aux
        ])
        self.auxG = np.array([group for _, _, group in self.aux])

    def calculate_self_weight(self, sec, deck):
        """Member mass = unit mass times length; distribute half to each end."""
        mass = np.array([unitmass(sec[g]) for g in self.g]) * self.L
        auxmass = np.array([unitmass(sec[g]) for g in self.auxG]) * self.auxL
        deck_mass = SPAN * W * deck * RT
        dead = np.zeros((2, len(self.xy)))
        np.add.at(dead[0], self.a, mass*G/2)
        np.add.at(dead[0], self.b, mass*G/2)
        dead[1] = dead[0]
        for (a, b, _), m in zip(self.aux, auxmass):
            dead[a] += m*G/2
            dead[b] += m*G/2
        dead[:, self.n+1:] += RT*G*deck*W*self.trib/2
        assert np.allclose(dead[0], dead[1])
        total_mass = 2*mass.sum() + auxmass.sum() + deck_mass
        return mass, auxmass, deck_mass, dead[0], total_mass

    def calculate_joint_loads(self, dead):
        """Transfer distributed pedestrian pressure to the deck joints."""
        live = np.zeros(len(self.xy))
        live[self.n+1:] = Q*W*self.trib/2
        p = np.zeros(2*len(self.xy))
        p[1::2] = -dead-live
        return live, p

    def solve_member_forces(self, A, p):
        """Joint equilibrium for determinate trusses; stiffness for X trusses."""
        axial_stiffness = E*A/self.L
        K = self.Bf.T @ (axial_stiffness[:, None]*self.Bf)
        u = np.zeros_like(p)
        u[self.free] = solve(K, p[self.free], assume_a='pos', check_finite=False)
        stiffness_forces = axial_stiffness*(self.B @ u)
        if self.Qinv is not None:
            f = self.Qinv @ (-p)
            N = f[:len(self.mem)]
            reac = f[len(self.mem):]
            virtual = self.virtual
        else:
            N = stiffness_forces
            reac = (self.B.T @ N-p)[self.fix]
            f = np.r_[N, reac]
            # All downward unit load cases, solved together.
            vp = -np.eye(len(p))[:, 1::2]
            vu = solve(K, vp[self.free], assume_a='pos', check_finite=False)
            virtual = (axial_stiffness[:, None]*(self.Bf @ vu)).T
        residual = np.max(np.abs(self.Qmat @ f+p))
        return N, reac, virtual, u, residual

    def calculate_member_checks(self, A, Ix, Iy, N):
        """Axial stress and compression capacity using the original HSS model."""
        Imin = np.minimum(Ix, Iy)
        Fe = np.pi**2*E*Imin/(A*self.L**2)  # K = 1 in the planar model
        Fcr = np.where(FY/Fe <= 2.25, FY*.658**(FY/Fe), .877*Fe)
        capacity = np.where(N < 0, np.minimum(Fcr, FY), FY)*A
        utilization = np.abs(N)/capacity
        stress = N/A
        fs = np.divide(1, utilization, out=np.full_like(utilization, np.inf),
                       where=utilization > 1e-12)
        return stress, capacity, Fe, Fcr, fs

    def calculate_deflection(self, A, N, virtual, u):
        """Unit-load virtual work: sum N_i*n_i*L_i/(E*A_i) at each joint."""
        delta = virtual @ (N*self.L/(E*A))
        # Cross-check with stiffness solution (downward positive).
        err = np.max(np.abs(delta+u[1::2]))
        forceerr = np.max(np.abs(N-(E*A/self.L)*(self.B @ u)))
        assert err < 1e-9 and forceerr < 1e-4
        return delta, err, forceerr

    def calculate_floor_beams(self, sec, deck, auxmass):
        """Simply supported transverse beams under tributary deck loading."""
        beam_indices = np.where(self.auxG == 4)[0]
        beam_mass = auxmass[beam_indices]
        _, h, t = np.array(sec[4])*IN
        t *= .93
        _, I, _ = prop(sec[4])
        w = (Q+RT*G*deck)*self.trib + beam_mass*G/W
        M = w*W**2/8
        V = w*W/2
        bending_stress = M*h/2/I
        shear_stress = V/(2*t*(h-2*t))
        deflection = 5*w*W**4/(384*E*I)
        fs = np.minimum(FY/bending_stress, .6*FY/shear_stress)
        return w, M, V, bending_stress, shear_stress, deflection, fs

    def calculate_deck(self, deck):
        """One-metre timber strip spanning between consecutive floor beams."""
        w = Q+RT*G*deck
        bending_stress = w*self.dx**2/8/(deck**2/6)
        shear_stress = 1.5*(w*self.dx/2)/deck
        deflection = 5*w*self.dx**4/(384*ET*(deck**3/12))
        fs = min(24e6/bending_stress, 4e6/shear_stress)
        return bending_stress, shear_stress, deflection, fs

    def calc(self, sec, deck, target=2.0):
        """Evaluate a candidate; retain the result keys used by report.py."""
        A, Ix, Iy = np.array([prop(sec[g]) for g in self.g]).T
        mass, auxmass, dm, dead, total = self.calculate_self_weight(sec, deck)
        live, p = self.calculate_joint_loads(dead)
        N, reac, virtual, u, resid = self.solve_member_forces(A, p)
        stress, cap, Fe, Fcr, fs = self.calculate_member_checks(A, Ix, Iy, N)
        delta, err, forceerr = self.calculate_deflection(A, N, virtual, u)
        w, M, V, bs, bv, bd, bfs = self.calculate_floor_beams(sec, deck, auxmass)
        sm, sv, du, tfs = self.calculate_deck(deck)

        # Conservative sum of component deflection maxima.
        bound = np.max(np.abs(delta)) + bd.max() + du
        minfs = min(fs.min(), bfs.min(), tfs)
        local = max((max(s[:2])-3*.93*s[2])/(.93*s[2]) for s in sec)
        localok = local <= 1.40*np.sqrt(E/FY)
        radius = np.sqrt(np.minimum(Ix, Iy)/A)
        slend = np.max(self.L/radius)
        compression = N < -1e-6
        compression_ok = np.all(self.L[compression]/radius[compression] <= 200)
        ok = (minfs >= target and bound <= .025 and localok
              and slend <= 300 and compression_ok)
        assert abs(2*(live.sum()+dead.sum())-(30000+total*G)) < 1e-6

        return dict(virtual=virtual, sec=sec, deck=deck, A=A, Ix=Ix, Iy=Iy,
                    mass=mass, auxmass=auxmass, dm=dm, total=total,
                    dead=dead, live=live, p=p, N=N, reac=reac, resid=resid,
                    stress=stress, cap=cap, Fe=Fe, Fcr=Fcr, fs=fs,
                    minfs=minfs, delta=delta, bound=bound, err=err,
                    forceerr=forceerr, beamw=w, beamM=M, beamV=V, bs=bs,
                    bv=bv, bd=bd, bfs=bfs, sm=sm, sv=sv, du=du, tfs=tfs,
                    slend=slend, local=local, ok=ok)


def search(model, target):
    """Greedy section search for a fixed topology, height and panel count."""
    best = None
    for deck in [.04, .05, .06]:
        sections = [(4, 4, .1875)]*4 + [(3, 4, .1875)] + AUX
        result = model.calc(sections, deck, target)
        if not result['ok']:
            continue
        for _ in range(3):
            changed = False
            for group in [4, 1, 2, 3, 0]:
                catalog = BEAM if group == 4 else SQ
                for section in sorted(catalog, key=unitmass):
                    candidate = sections.copy()
                    candidate[group] = section
                    trial = model.calc(candidate, deck, target)
                    if trial['ok'] and trial['total'] < result['total']-1e-6:
                        sections = candidate
                        result = trial
                        changed = True
                        break
            if not changed:
                break
        if best is None or result['total'] < best['total']:
            best = result
    return best


def compare_designs(verbose=True):
    # Search with FS >= 2.2 to retain a margin above the required 2.0.
    target = 2.2
    base = Model(6, 2.5)
    baseline = base.calc([(4, 4, .1875)]*4 + [(3, 4, .1875)] + AUX, .05, target)
    cases = [('Baseline', base, baseline)]
    for kind, n, h in itertools.product(['Pratt', 'Howe', 'X'],
                                         [4, 6, 8], [2., 2.5, 3.]):
        model = Model(n, h, kind)
        result = search(model, target)
        if result is not None:
            label = f'{kind}-{n}-{h:g}'
            cases.append((label, model, result))
            if verbose:
                print(label, round(result['total'], 2), round(result['minfs'], 3),
                      round(result['bound']*1000, 2), flush=True)
    selected = min((case for case in cases if case[2]['ok']),
                   key=lambda case: case[2]['total'])
    return cases, selected


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--export', action='store_true',
                        help='Regenerate files with report.py; use a separate project copy.')
    args = parser.parse_args()
    cases, (label, model, result) = compare_designs()
    print('FINAL', label, result['sec'], result['deck'], result['total'],
          result['minfs'], result['bound'], flush=True)
    if args.export:
        from report import export
        export(cases, label, model, result)


if __name__ == '__main__':
    main()
