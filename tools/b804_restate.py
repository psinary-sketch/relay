# -*- coding: utf-8 -*-
"""tools/b804_restate.py -- (R414)(4)(b), (c), (d), [T](3), [T](4), [T](5): THE CHAIN RESTATED OVER THE BUNDLE, one group per call, in the
clone of SIDE-explicit-formula on the act's branch push-b804-iface. The edit is the hypothesis and what follows from it ((4)(e)):
  R1  a binder of the pair `(ha : Q.a = 1) (hb : Q.b = 1)` becomes `(hShape : FamShape Q)`
  R2  the arrow form `(ha : Q.a = 1) → (hb : Q.b = 1) →` becomes `(hShape : FamShape Q) →`
  R2B the unnamed arrow form `Q.a = 1 → Q.b = 1 →` on a theorem's line becomes `FamShape Q →`, familyBody_of_a_one_b_one's excepted
      (b804 defect (c): the plan of step zero listed it and the tool's first commit left it out; mended forward)
  R3  a hand-on `ha hb` (one space or a line break between) becomes `hShape`
  R4  a call of a field lemma `<field> hShape` becomes `hShape.<field>` (the eight fields of FamLattice.lean and FamTheta.lean)
  R5  in a control file of [T](3), `rfl rfl` becomes `(famShape_of_a_one_b_one rfl rfl)`
  R6  FamFEPair.lean imports FamShape.lean in FamTheta.lean's place (FamShape imports FamTheta)
  R7  FamRealAxis.lean's famR_one_pos, its statement restated by R1, takes the bundle's last field as its proof
  R8  EF/FamMain.lean's last block: [T](4) familyBody_of_shape, the proof of v0.56 with the bundle in the pair's place, and [T](5)
      familyBody_of_a_one_b_one, its statement of v0.56 unaltered, by [T](4) at [T](2)
  HEAD each edited file's head comment takes one line saying its statements take the bundle since this act.
Each file is read from the kernel's HEAD (git show), so a run is the same however often it is made; `write` refuses where the working
file differs from HEAD's. No file outside the group, and none of FamLattice.lean, FamTheta.lean, Family.lean, FamShape.lean, is touched.

  control               the planted cases, printed
  dry <zq|ef>           the edits counted by rule and file, the residue printed whole; nothing written
  write <zq|ef>         the same, then each edited file written (UTF-8, LF, no BOM)
"""
import io
import os
import re
import subprocess
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
K = 'D:/SIDE-explicit-formula'
Z = 'SIDEExplicitFormula/Schema/ZQ/'
GROUPS = {'zq': [Z + f for f in ('FamFEPair.lean', 'FamCont.lean', 'FamRealAxis.lean', 'FamBound.lean', 'FamGrowth.lean', 'FamLogDeriv.lean',
                                 'FamZeros.lean', 'FamCount.lean', 'FamControl.lean', 'FamEdgeControl.lean', 'FamZerosControl.lean')],
          'ef': [Z + 'EF/' + f for f in ('FamXi.lean', 'FamLandau.lean', 'FamHeights.lean', 'FamContour.lean', 'FamLines.lean', 'FamFullLine.lean',
                                         'FamZeroSum.lean', 'FamMain.lean', 'FamXiControl.lean', 'FamCoeffControl.lean', 'FamWide.lean')]}
REFUSED = (Z + 'FamLattice.lean', Z + 'FamTheta.lean', Z + 'Family.lean', Z + 'FamShape.lean')
FIELDS = ('famQR_nonneg', 'fam_one_le_qR', 'famLattice_summable', 'famQN_cast', 'famHasSum_fiber', 'famR_term_summable', 'fam_summable',
          'famThetaU_inversion')
CONTROL_FILES = (Z + 'FamControl.lean', Z + 'FamEdgeControl.lean', Z + 'FamZerosControl.lean', Z + 'EF/FamXiControl.lean',
                 Z + 'EF/FamCoeffControl.lean')
NOTE = ('SINCE ACT b804 ((R414)(4)(e), [T](3)): the statements here take the bundle `FamShape Q` (FamShape.lean) in place of the pair of\n'
        'hypotheses that the coefficients a and b are 1; each proof is v0.56\'s with the bundle handed on where the pair was.\n')
NOTE_CONTROL = ('SINCE ACT b804 ((R414)(4)(e), [T](3)): the statements here stand at the form (1, 1, 6) through Tier 1\'s supply\n'
                'famShape_of_a_one_b_one (FamShape.lean), handed the two proofs by rfl where the pair was handed them.\n')
LB, RB = r"(?<![\w.'])", r"(?![\w'])"
R1 = re.compile(r'\(ha : Q\.a = 1\) \(hb : Q\.b = 1\)')
R2 = re.compile(r'\(ha : Q\.a = 1\) → \(hb : Q\.b = 1\) →')
R2B = re.compile(r'^(theorem (?!familyBody_of_a_one_b_one )[^\n]*?)Q\.a = 1 → Q\.b = 1 →', re.M)   # ### b804 defect (c): the unnamed arrow form on a theorem's line, [T](5)'s own excepted
R3 = re.compile(LB + r'ha(?: |\n[ \t]+)hb' + RB)
R4 = re.compile(LB + r'(' + '|'.join(FIELDS) + r') hShape' + RB)
R5 = re.compile(LB + r'rfl rfl' + RB)
IMPORT_OLD = 'import SIDEExplicitFormula.Schema.ZQ.FamTheta\n'
IMPORT_NEW = 'import SIDEExplicitFormula.Schema.ZQ.FamShape\n'
R7_OLD = '''theorem famR_one_pos {Q : BinForm} (hShape : FamShape Q) : 1 ≤ famR Q 1 := by
  rw [famR_eq_card hShape one_ne_zero]
  have hmem : ((1 : ℤ), (0 : ℤ)) ∈ famBoxF Q 1 := by
    norm_num [famBoxF, fam_eval hShape]
  have h : 0 < (famBoxF Q 1).card := Finset.card_pos.mpr ⟨_, hmem⟩
  omega
'''
R7_NEW = '''theorem famR_one_pos {Q : BinForm} (hShape : FamShape Q) : 1 ≤ famR Q 1 :=
  hShape.famR_one_pos
'''
R8_OLD = """/-- **[T](5) THE ACT'S ONE TARGET STATEMENT** ((R412)(4)(d)): for every form `Q` of Family.lean with `a = 1` and `b = 1`, that is every
`x² + xy + cy²` with `c ≥ 1`, the body of the family's statement holds: `famZqFn Q` with the configuration of FamZeros.lean at an edge
`3/2 + n` (`exists_famEdge_nat`), the continuation, the zeros, the count, and the coefficients `famC Q` with their series equal to
`−Z'/Z` on `Re s ≥ 3/2 + n` and the explicit formula [T](4). -/
theorem familyBody_of_a_one_b_one : (Q : BinForm) → Q.a = 1 → Q.b = 1 → FamilyBody Q := by
  intro Q hShape
  obtain ⟨n, hE⟩ := exists_famEdge_nat hShape
  unfold FamilyBody
  exact ⟨famZqFn Q hShape, famZeroConfig Q hShape hE, famZqFn_continuation hShape, famZeros_holds Q hShape hE,
    famCount_holds hShape n hE,
    fun _ => ⟨famC Q, ⟨_, famZqFn_logDeriv_of_edge hShape hE⟩, famZq_explicitFormula hShape n hE⟩⟩
"""
R8_NEW = """/-- **b804 [T](4) THE ACT'S ONE TARGET STATEMENT** ((R414)(4)(d)): for every form `Q` that meets the bundle `FamShape Q`
(FamShape.lean), the body of the family's statement holds: `famZqFn Q` with the configuration of FamZeros.lean at an edge `3/2 + n`
(`exists_famEdge_nat`), the continuation, the zeros, the count, and the coefficients `famC Q` with their series equal to `−Z'/Z` on
`Re s ≥ 3/2 + n` and the explicit formula. The proof is v0.56's proof of `familyBody_of_a_one_b_one` with the bundle in the pair's place.
A theorem with hypotheses on the form; at this act they are proved for the forms `x² + xy + cy²` alone ([T](2)). -/
theorem familyBody_of_shape : (Q : BinForm) → FamShape Q → FamilyBody Q := by
  intro Q hShape
  obtain ⟨n, hE⟩ := exists_famEdge_nat hShape
  unfold FamilyBody
  exact ⟨famZqFn Q hShape, famZeroConfig Q hShape hE, famZqFn_continuation hShape, famZeros_holds Q hShape hE,
    famCount_holds hShape n hE,
    fun _ => ⟨famC Q, ⟨_, famZqFn_logDeriv_of_edge hShape hE⟩, famZq_explicitFormula hShape n hE⟩⟩

/-- **[T](5) of b802, THE THEOREM OF TIER 1 AGAIN** ((R414)(4)(d), b804 [T](5)): for every form `Q` of Family.lean with `a = 1` and
`b = 1`, that is every `x² + xy + cy²` with `c ≥ 1`, the body of the family's statement holds; its statement v0.56's unaltered, now by
`familyBody_of_shape` at Tier 1's supply `famShape_of_a_one_b_one`. -/
theorem familyBody_of_a_one_b_one : (Q : BinForm) → Q.a = 1 → Q.b = 1 → FamilyBody Q :=
  fun Q ha hb => familyBody_of_shape Q (famShape_of_a_one_b_one ha hb)
"""
RESIDUE = re.compile(LB + r'(ha|hb)' + RB + r'|\.a = 1|\.b = 1|' + LB + r'rfl rfl' + RB)


def head_text(path):
    r = subprocess.run(['git', '-C', K, 'show', 'HEAD:' + path], capture_output=True)
    if r.returncode:
        sys.exit('### %s NOT READ AT HEAD -- nothing written' % path)
    t = r.stdout.decode('utf-8')
    if '\r' in t or t.startswith('\ufeff'):
        sys.exit('### %s AT HEAD CARRIES A CR OR A BOM -- nothing written' % path)
    return t


def pair_names():
    """the theorems of FamLattice.lean and FamTheta.lean that bind the pair, read at HEAD: a call of one left `<name> hShape` is residue."""
    out = []
    for f in ('FamLattice.lean', 'FamTheta.lean'):
        out += re.findall(r'^theorem (\S+) [^\n]*\(ha : Q\.a = 1\)', head_text(Z + f), re.M)
    return out


def restate(path, t, pnames=()):
    """(new text, counts by rule, residue lines). Pure in its arguments."""
    if path in REFUSED or not any(path in g for g in GROUPS.values()):
        raise ValueError('NOT OF THE LIST OF (4)(e) FOR THIS TOOL: %s' % path)
    n = {}
    t, n['R1'] = R1.subn('(hShape : FamShape Q)', t)
    t, n['R2'] = R2.subn('(hShape : FamShape Q) →', t)
    t, n['R2B'] = R2B.subn(lambda m: m.group(1) + 'FamShape Q →', t)
    t, n['R3'] = R3.subn('hShape', t)
    t, n['R4'] = R4.subn(lambda m: 'hShape.' + m.group(1), t)
    n['R5'] = 0
    if path in CONTROL_FILES:
        t, n['R5'] = R5.subn('(famShape_of_a_one_b_one rfl rfl)', t)
    n['R6'] = n['R7'] = n['R8'] = 0
    if path.endswith('/FamFEPair.lean'):
        if t.count(IMPORT_OLD) != 1:
            raise ValueError('R6: the import of FamTheta found %d times in %s' % (t.count(IMPORT_OLD), path))
        t, n['R6'] = t.replace(IMPORT_OLD, IMPORT_NEW), 1
    if path.endswith('/FamRealAxis.lean'):
        if t.count(R7_OLD) != 1:
            raise ValueError('R7: famR_one_pos as R1 and R3 leave it found %d times' % t.count(R7_OLD))
        t, n['R7'] = t.replace(R7_OLD, R7_NEW), 1
    if path.endswith('/EF/FamMain.lean'):
        if t.count(R8_OLD) != 1:
            raise ValueError('R8: the last block as R3 leaves it found %d times' % t.count(R8_OLD))
        t, n['R8'] = t.replace(R8_OLD, R8_NEW), 1
    n['HEAD'] = 0
    if sum(n.values()):
        i = t.find('\n-/\n')
        if not t.startswith('/-') or i < 0:
            raise ValueError('HEAD: no head comment closing `-/` in %s' % path)
        t, n['HEAD'] = t[:i + 1] + (NOTE_CONTROL if path in CONTROL_FILES else NOTE) + t[i + 1:], 1
    res = []
    for k, l in enumerate(t.split('\n'), 1):
        lc = l.replace('(famShape_of_a_one_b_one rfl rfl)', '')
        if RESIDUE.search(lc) or any(re.search(LB + re.escape(p) + r' hShape' + RB, l) for p in pnames):
            res.append((k, l))
    return t, n, res


def controls():
    out = []
    p, pc, pr, pm = Z + 'FamCont.lean', Z + 'FamControl.lean', Z + 'FamRealAxis.lean', Z + 'EF/FamMain.lean'

    def body(s):
        return '/-\nhead\n-/\n' + s

    def run(path, s, pn=()):
        return restate(path, body(s), pn)

    t, n, r = run(p, 'theorem x {Q : BinForm} (ha : Q.a = 1) (hb : Q.b = 1) : P := y ha hb\n')
    out.append(('R1 and R3 on one line', n['R1'] == 1 and n['R3'] == 1 and '(hShape : FamShape Q) : P := y hShape' in t and not r, n))
    t, n, r = run(p, 'theorem e : (Q : BinForm) → (ha : Q.a = 1) → (hb : Q.b = 1) → P := fun Q ha hb => z Q ha\n    hb\n')
    out.append(('R2, and R3 across a line break', n['R2'] == 1 and n['R3'] == 2 and 'fun Q hShape => z Q hShape\n' in t, n))
    t, n, r = run(p, 'theorem e : (Q : BinForm) → Q.a = 1 → Q.b = 1 → P :=\n  fun Q ha hb => z Q ha hb\n')
    out.append(('R2B, the unnamed arrow form on a theorem`s line', n['R2B'] == 1 and n['R3'] == 2 and
                'theorem e : (Q : BinForm) → FamShape Q → P :=\n  fun Q hShape => z Q hShape\n' in t and not r, n))
    t, n, r = run(p, '* `(Q : BinForm) → Q.a = 1 → Q.b = 1 → F`\ntheorem familyBody_of_a_one_b_one : (Q : BinForm) → Q.a = 1 → Q.b = 1 → F := x\n')
    out.append(('R2B not on a comment line nor on [T](5)`s statement, both left as residue', n['R2B'] == 0 and len(r) == 2, n))
    t, n, r = run(p, '  have h := ha hb\' x\n  exact hha hb\n')
    out.append(('R3 refused on hb\' and on hha, both left as residue', n['R3'] == 0 and len(r) == 2, (n, r)))
    t, n, r = run(p, '  exact (famLattice_summable ha hb (c := 1) h).congr (fun p => by simp only [famQN_cast ha hb])\n')
    out.append(('R4 after R3, a named argument and a simp lemma', n['R4'] == 2 and
                '(hShape.famLattice_summable (c := 1) h)' in t and '[hShape.famQN_cast]' in t, n))
    t, n, r = run(p, '  exact fam_summable_x ha hb\n')
    out.append(('R4 not on a longer name', n['R4'] == 0 and 'fam_summable_x hShape' in t, n))
    t, n, r = run(pc, 'theorem c : famZqFn control rfl rfl s = 1 := rfl\n')
    out.append(('R5 in a control file', n['R5'] == 1 and 'famZqFn control (famShape_of_a_one_b_one rfl rfl) s' in t and not r, n))
    t, n, r = run(p, 'theorem c : f rfl rfl := rfl\n')
    out.append(('R5 not outside a control file, left as residue', n['R5'] == 0 and len(r) == 1, n))
    t, n, r = run(p, '  rw [ha]\n')
    out.append(('a lone ha left as residue, and no head note on an unedited text', len(r) == 1 and n['HEAD'] == 0 and t == body('  rw [ha]\n'), r))
    t, n, r = run(p, '  exact famR_eq_card ha hb hk\n', ['famR_eq_card'])
    out.append(('a pair theorem of FamLattice.lean handed the bundle is residue', len(r) == 1, r))
    t, n, r = run(pr, R7_OLD.replace('(hShape : FamShape Q)', '(ha : Q.a = 1) (hb : Q.b = 1)').replace('hShape', 'ha hb'))
    out.append(('R7 on famR_one_pos as v0.56 has it', n['R7'] == 1 and R7_NEW in t and not r, n))
    m0 = R8_OLD.replace('intro Q hShape', 'intro Q ha hb').replace('hShape', 'ha hb')
    t, n, r = run(pm, m0)
    out.append(('R8 on the last block of FamMain.lean as v0.56 has it, its two residue lines the statement of [T](5) and its hand-on',
                n['R8'] == 1 and 'theorem familyBody_of_shape : (Q : BinForm) → FamShape Q → FamilyBody Q := by' in t
                and 'theorem familyBody_of_a_one_b_one : (Q : BinForm) → Q.a = 1 → Q.b = 1 → FamilyBody Q :=' in t and len(r) == 2, (n, r)))
    for bad in REFUSED + (Z + 'Zeros.lean', 'SIDEExplicitFormula/Main.lean'):
        try:
            restate(bad, body('x'))
            out.append(('refused: %s' % bad, False, 'read'))
        except ValueError as e:
            out.append(('refused: %s' % bad, 'NOT OF THE LIST' in str(e), str(e)[:60]))
    return out


def cmd_control():
    c = controls()
    for name, ok, det in c:
        print('  %s %s -- %s' % ('AS WANTED' if ok else '### NOT AS WANTED', name, str(det)[:160]))
    good = sum(1 for _n, ok, _d in c if ok)
    print('### ### **THE CONTROLS: CASES %d ; AS WANTED %d.**' % (len(c), good))
    return good == len(c)


def cmd_group(g, write):
    if g not in GROUPS:
        sys.exit('### NO GROUP %r (%s)' % (g, ' | '.join(GROUPS)))
    if not cmd_control():
        sys.exit('### THE CONTROLS NOT ALL AS WANTED -- nothing written')
    br = subprocess.run(['git', '-C', K, 'rev-parse', '--abbrev-ref', 'HEAD'], capture_output=True, text=True).stdout.strip()
    if br != 'push-b804-iface':
        sys.exit('### THE CLONE STANDS ON %r, NOT push-b804-iface -- nothing written' % br)
    pn = pair_names()
    print('  the pair theorems of FamLattice.lean and FamTheta.lean at HEAD: %d' % len(pn))
    plan, tot = [], {}
    for path in GROUPS[g]:
        old = head_text(path)
        new, n, res = restate(path, old, pn)
        for k, v in n.items():
            tot[k] = tot.get(k, 0) + v
        print('  %-44s %s ; lines %d -> %d ; residue %d' % (path[len(Z):], ' '.join('%s %d' % kv for kv in sorted(n.items())),
                                                                old.count('\n'), new.count('\n'), len(res)))
        for k, l in res:
            print('      residue :%d %s' % (k, l.strip()[:150]))
        if new != old:
            plan.append((path, old, new))
    print('### ### **GROUP %s: FILES %d ; EDITED %d ; %s.**' % (g, len(GROUPS[g]), len(plan), ' ; '.join('%s %d' % kv for kv in sorted(tot.items()))))
    if not write:
        print('DRY, NOTHING WRITTEN')
        return
    for path, old, _new in plan:
        with io.open(os.path.join(K, path), encoding='utf-8', newline='') as fh:
            if fh.read() != old:
                sys.exit('### THE WORKING FILE %s DIFFERS FROM HEAD`S -- nothing written' % path)
    for path, _old, new in plan:
        with io.open(os.path.join(K, path), 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(new)
        print('  written %s' % path)


def main(argv):
    if argv[:1] == ['control'] and len(argv) == 1:
        sys.exit(0 if cmd_control() else 1)
    if len(argv) == 2 and argv[0] in ('dry', 'write'):
        return cmd_group(argv[1], argv[0] == 'write')
    sys.exit(__doc__)


if __name__ == '__main__':
    main(sys.argv[1:])
