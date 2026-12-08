# -*- coding: utf-8 -*-
"""b787, (R397)(6): THE DISTANCE OF THE TRIVIUM VECTOR UNDER STAGE ERRORS, COMPUTED AFRESH, under the registration and order [T]
(data/b787_registration_trivium.txt, committed alone at relay 70fcf1ee before this script's run). Standard library and numpy alone.

THE OBJECTS ([T](2)). Coordinates 0 to 6 for n = -3 to 3; v = (i sqrt 3, i sqrt 2, i, 0, 1, sqrt 2, sqrt 3); v-hat = v / sqrt 12.
Blocks: B1 P = {0,1}, T = {2,3,4}, O = {5,6}; B2 T = {0,6}, P = {1,5}, O = {2,4}, centre {3}; B3 P = {1,5}, T = {0,4,6}, O = {2}, centre {3}.
Models: M1 E_A = exp(i delta H_A), H_A Hermitian on block A, drawn with a stated seed, E_AB = E_A E_B; M2 E_A zeroes block A, E_AB both;
M3 E_j zeroes coordinate j. The rank: of the Gram matrix of the states E v-hat, its singular values counted above 1e-9 times the largest.
The seat's readings (t1) to (t6) of the registration's own section govern the details [T] leaves to the instrument.

ORDER ((R397)(6), [T](3)): [C1] first, and a failure of [C1] stops the run there, the bank written with the stop; then [C2]; then
[P1] to [P4]; each prediction HELD or REFUTED by its falsifier.

  python -X utf8 -u tools/b787_trivium_ranks.py run     writes data/b787_trivium_ranks.txt (whole, once; refuses where it stands)
"""
import io
import os
import sys
import time

import numpy as np

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'b787_trivium_ranks.txt')
REL = 1e-9
DELTAS = (0.01, 0.1, 0.3, 0.5, 1.0)
SEEDS = tuple(range(20))
V = np.array([1j * np.sqrt(3), 1j * np.sqrt(2), 1j, 0, 1, np.sqrt(2), np.sqrt(3)], dtype=complex)
BLOCKS = {'B1': {'P': (0, 1), 'T': (2, 3, 4), 'O': (5, 6)},
          'B2': {'P': (1, 5), 'T': (0, 6), 'O': (2, 4)},
          'B3': {'P': (1, 5), 'T': (0, 4, 6), 'O': (2,)}}
STAGES = ('P', 'T', 'O')
PAIRS = (('P', 'T'), ('P', 'O'), ('T', 'O'))


def unit(x):
    return x / np.linalg.norm(x)


def rank_of(states):
    """(rank, singular values / largest): the Gram matrix G_ij = <s_i, s_j>, conjugate-linear in the first slot ((t1))."""
    S = np.column_stack(states)
    G = S.conj().T @ S
    sv = np.linalg.svd(G, compute_uv=False)
    rel = sv / sv[0]
    return int(np.sum(rel > REL)), rel


def margin(rel, r):
    """the least kept and the largest dropped singular value, each over the largest."""
    kept = rel[r - 1] if r >= 1 else float('nan')
    drop = rel[r] if r < len(rel) else 0.0
    return kept, drop


def m1_errors(blocks, delta, seed):
    """M1 ((t3)): one Hermitian draw per stage per seed, H_A = (X + X^*)/2 on A x A, X complex standard normal by default_rng(seed),
    the stages drawn in the order P, T, O; E_A = U diag(exp(i delta w)) U^* from H_A's eigendecomposition; E_AB = E_A E_B."""
    rng = np.random.default_rng(seed)
    E = {}
    for a in STAGES:
        idx = list(blocks[a])
        k = len(idx)
        X = rng.standard_normal((k, k)) + 1j * rng.standard_normal((k, k))
        H = (X + X.conj().T) / 2
        w, U = np.linalg.eigh(H)
        sub = U @ np.diag(np.exp(1j * delta * w)) @ U.conj().T
        M = np.eye(7, dtype=complex)
        M[np.ix_(idx, idx)] = sub
        E[a] = M
    for a, b in PAIRS:
        E[a + b] = E[a] @ E[b]
    return E


def m2_errors(blocks):
    E = {}
    for a in STAGES:
        M = np.eye(7, dtype=complex)
        for i in blocks[a]:
            M[i, i] = 0
        E[a] = M
    for a, b in PAIRS:
        E[a + b] = E[a] @ E[b]
    return E


def four_seven(E, vh):
    four = [vh] + [E[a] @ vh for a in STAGES]
    seven = four + [E[a + b] @ vh for a, b in PAIRS]
    return rank_of(four), rank_of(seven)


def main(argv):
    if argv != ['run']:
        raise SystemExit('usage: b787_trivium_ranks.py run')
    if os.path.exists(OUT):
        raise SystemExit('### data/b787_trivium_ranks.txt STANDS -- NOTHING WRITTEN')
    t0 = time.time()
    vh = unit(V)
    lines = ['b787 -- (R397)(6): THE DISTANCE OF THE TRIVIUM VECTOR UNDER STAGE ERRORS, COMPUTED AFRESH (tools/b787_trivium_ranks.py run, %s)'
             % time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), '',
             '### under data/b787_registration_trivium.txt (part 2`s [T], committed alone at relay 70fcf1ee before this run); numpy %s; the rank'
             % np.__version__,
             '### of the Gram matrix of the states, singular values counted above %g times the largest; beside each rank the least kept and' % REL,
             '### the largest dropped singular value over the largest (the margin). Seeds: numpy default_rng(seed), the stages drawn P, T, O.',
             '',
             '## WHAT THE SEAT HAD SEEN OF THESE RANKS BEFORE THIS RUN ((R397)(6); the registration`s own section): the figures [T](1) quotes from',
             '## the three papers, read in [T] alone; FINDINGS :6928 to :6948 at the papers` 84080af2. No rank of these states run by this seat before.',
             '']
    stop = False
    # [C1]
    lines.append('## [C1] M1, B3, delta = 0.3, seeds 0 to 4 ((t6)): the 4 x 4 rank 4 and the 7 x 7 rank 4, or stop')
    c1 = True
    for s in range(5):
        (r4, e4), (r7, e7) = four_seven(m1_errors(BLOCKS['B3'], 0.3, s), vh)
        k4, d4 = margin(e4, r4)
        k7, d7 = margin(e7, r7)
        ok = r4 == 4 and r7 == 4
        c1 = c1 and ok
        lines.append('  seed %d: 4 x 4 rank %d (kept %.2e, dropped %.2e) ; 7 x 7 rank %d (kept %.2e, dropped %.2e) -- %s'
                     % (s, r4, k4, d4, r7, k7, d7, 'AS [T] SAYS' if ok else 'NOT AS [T] SAYS'))
    lines.append('  ### [C1] %s' % ('HOLDS: the instrument reproduces the paper' if c1 else 'FAILS: STOP; nothing below is read ([T](3))'))
    lines.append('')
    if not c1:
        stop = True
    if not stop:
        # [C2]
        w = V.copy()
        for i in BLOCKS['B1']['O']:
            w[i] = 0
        (r4, e4), (r7, e7) = four_seven(m1_errors(BLOCKS['B1'], 0.3, 0), unit(w))
        k4, d4 = margin(e4, r4)
        c2 = r4 < 4
        lines += ['## [C2] v with B1`s block O = {5, 6} set to zero, renormalised, M1, B1, delta = 0.3, seed 0 ((t4)): the 4 x 4 rank below 4',
                  '  4 x 4 rank %d (kept %.2e, dropped %.2e) ; 7 x 7 rank %d -- ### [C2] %s' % (
                      r4, k4, d4, r7, 'HOLDS: the instrument returns a different verdict' if c2 else 'FAILS: the instrument cannot return another verdict'), '']
        # [P1]
        lines.append('## [P1] M1, each block choice, each delta of five, seeds 0 to 19: the seven states have rank 4 (and the four, rank 4)')
        p1_all = []
        p1_worst = {}
        for b in ('B1', 'B2', 'B3'):
            for d in DELTAS:
                r7s, r4s, kmin, dmax = [], [], 1.0, 0.0
                for s in SEEDS:
                    (r4, e4), (r7, e7) = four_seven(m1_errors(BLOCKS[b], d, s), vh)
                    k7, d7 = margin(e7, r7)
                    r7s.append(r7)
                    r4s.append(r4)
                    kmin = min(kmin, k7)
                    dmax = max(dmax, d7)
                p1_all += r7s
                lines.append('  %s delta %-4g: 7 x 7 ranks %s ; 4 x 4 ranks %s ; the least kept %.2e, the largest dropped %.2e'
                             % (b, d, ''.join(str(r) for r in r7s), ''.join(str(r) for r in r4s), kmin, dmax))
        p1 = all(r == 4 for r in p1_all)
        n7 = sum(1 for r in p1_all if r == 7)
        lines.append('  ### [P1] %s: %d of %d cases rank 4 ; rank 7 in %d' % ('HELD' if p1 else 'REFUTED', sum(1 for r in p1_all if r == 4), len(p1_all), n7))
        lines.append('')
        # [P2]
        lines.append('## [P2] M2, each block choice: the seven states have rank 3')
        p2 = True
        for b in ('B1', 'B2', 'B3'):
            (r4, e4), (r7, e7) = four_seven(m2_errors(BLOCKS[b]), vh)
            k7, d7 = margin(e7, r7)
            p2 = p2 and r7 == 3
            lines.append('  %s: 7 x 7 rank %d (kept %.2e, dropped %.2e) ; 4 x 4 rank %d' % (b, r7, k7, d7, r4))
        lines.append('  ### [P2] %s' % ('HELD' if p2 else 'REFUTED'))
        lines.append('')
        # [P3]
        Ej = []
        for j in range(7):
            M = np.eye(7, dtype=complex)
            M[j, j] = 0
            Ej.append(M)
        st = [vh] + [M @ vh for M in Ej]
        r8, e8 = rank_of(st)
        k8, d8 = margin(e8, r8)
        e3_id = bool(np.allclose(Ej[3] @ vh, vh, atol=0, rtol=0))
        p3 = r8 == 6 and e3_id
        lines += ['## [P3] M3: the eight states (identity and E_0 to E_6) have rank 6, E_3 acting as the identity on v',
                  '  rank %d (kept %.2e, dropped %.2e) ; E_3 v-hat == v-hat exactly: %s ; ### [P3] %s' % (r8, k8, d8, e3_id, 'HELD' if p3 else 'REFUTED'), '']
        # [P4]
        lines.append('## [P4] five vectors, complex standard normal by default_rng(101 to 105), coordinate 3 set to 0 ((t5)): the ranks of P1')
        lines.append('##      (delta 0.3, seeds 0 to 4, each block choice) and of P2 (each block choice) against v`s')
        ref = {}
        for b in ('B1', 'B2', 'B3'):
            ref[b] = ([four_seven(m1_errors(BLOCKS[b], 0.3, s), vh)[1][0] for s in range(5)], four_seven(m2_errors(BLOCKS[b]), vh)[1][0])
        p4 = True
        for sd in range(101, 106):
            rng = np.random.default_rng(sd)
            u = rng.standard_normal(7) + 1j * rng.standard_normal(7)
            u[3] = 0
            nz = all(any(abs(u[i]) > 0 for i in BLOCKS[b][a]) for b in BLOCKS for a in STAGES)
            uh = unit(u)
            row = []
            moved = False
            for b in ('B1', 'B2', 'B3'):
                r1 = [four_seven(m1_errors(BLOCKS[b], 0.3, s), uh)[1][0] for s in range(5)]
                r2 = four_seven(m2_errors(BLOCKS[b]), uh)[1][0]
                if r1 != ref[b][0] or r2 != ref[b][1]:
                    moved = True
                row.append('%s P1 %s P2 %d' % (b, ''.join(str(r) for r in r1), r2))
            p4 = p4 and not moved and nz
            lines.append('  seed %d: nonzero in every block %s ; %s -- %s' % (sd, nz, ' ; '.join(row), 'MOVED' if moved else 'NOT MOVED'))
        lines.append('  v itself: %s' % ' ; '.join('%s P1 %s P2 %d' % (b, ''.join(str(r) for r in ref[b][0]), ref[b][1]) for b in ('B1', 'B2', 'B3')))
        lines.append('  ### [P4] %s' % ('HELD: no rank moves under substitution' if p4 else 'REFUTED: a rank moves (the case printed)'))
        lines.append('')
        verdict = 'C1 HOLDS ; C2 %s ; P1 %s ; P2 %s ; P3 %s ; P4 %s' % ('HOLDS' if c2 else 'FAILS', 'HELD' if p1 else 'REFUTED', 'HELD' if p2 else 'REFUTED',
                                                                       'HELD' if p3 else 'REFUTED', 'HELD' if p4 else 'REFUTED')
    else:
        verdict = 'C1 FAILS -- STOPPED; P1 TO P4 NOT RUN'
    lines.append('### ### **THE TRIVIUM RANKS: %s ; %.1f s.**' % (verdict, time.time() - t0))
    text = '\n'.join(lines) + '\n'
    print(text, end='')
    with open(OUT + '.tmp', 'wb') as f:
        f.write(text.encode('utf-8'))
    os.replace(OUT + '.tmp', OUT)
    print('written data/b787_trivium_ranks.txt')


if __name__ == '__main__':
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    main(sys.argv[1:])
