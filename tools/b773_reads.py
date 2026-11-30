# -*- coding: utf-8 -*-
"""tools/b773_reads.py -- b773, (R383)(5) [G8]: THE READS, with no build, no dispatch and no print: the four of entry (ax); those of
entries (ao), (ap) and (au); the reading of W-ORD-LI-WEIL-BRIDGE in entry (y); the read of W-ORD-B518-FLOAT in entry (ac). Each read
from a kernel's clone at the tag or branch named (git show, git grep, git ls-tree; no fetch), its lines banked.

Written by the Write tool and committed before its run (N2); its reads from tools/b773_errata.py (relay 6dfc99ed) and tools/b773_orders.py
(relay d94b3dcd), imported and not copied; the kernels' places from the worklist's constants, never spelled.

  g8 dry|write   THE WRITE: data/b773_reads.txt ((ax) [1] to [4], (ao), (ap), (au), and the read of W-ORD-B518-FLOAT);
                 data/b773_li_weil_reading.txt (the reading of W-ORD-LI-WEIL-BRIDGE); OPEN_TRAILS.md, one line for each of the two orders
                 at its end, after its read, no line above them changed; the [G8] section of data/b773_fact_items_read.txt and its json;
                 data/b773_lines_g8.txt and .json.

No PLACE-papers line is printed but the lines this tool appends and the lines read, through the screens; the identifiers and the account
are counted, never printed; no path of a clone is printed; no git write; nothing fetched; nothing built.
"""
import gzip
import json
import os
import re
import subprocess
import sys
from fractions import Fraction as Fr

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
D = os.path.join(RELAY, 'data')
sys.path.insert(0, T)
sys.path.insert(0, os.path.join(T, 'standing'))
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b773_worklist as K   # noqa: E402
import b773_errata as E     # noqa: E402
import b773_orders as O3    # noqa: E402

ACT, NL, PP = 'b773', '\n', K.PP
ENTRIES, ENTRIES_SHA = os.path.join(D, 'b773_entries.txt'), 'd55b0c906c4339f2'
OT, MONO = 'OPEN_TRAILS.md', 'day1/A_Place_to_Stand.md'
RBANK, LWBANK = os.path.join(D, 'b773_reads.txt'), os.path.join(D, 'b773_li_weil_reading.txt')
FBANK, FJSON = os.path.join(D, 'b773_fact_items_read.txt'), os.path.join(D, 'b773_fact_items_read.json')
LBANK, LJSON = os.path.join(D, 'b773_lines_g8.txt'), os.path.join(D, 'b773_lines_g8.json')
PP_BEFORE = '98ffc342'   # ### [G7]'s commit in the papers (step 32), the last of the worklist's PP_CHAIN
LEFT = 'W-ORD-ANNEX-D-SINGLE-ZERO'   # ### the order [G3] left out NOT AS NAMED: named in no appended line or bank
LW, B5 = 'W-ORD-LI-WEIL-BRIDGE', 'W-ORD-B518-FLOAT'
KREPO = {'SIDE-kernel': K.KERNEL_DIR, 'SIDE-explicit-formula': K.EF_DIR, 'SIDE-lv-conservation': K.LV_DIR,
         'SIDE-li-map': os.path.join(os.path.dirname(K.KERNEL_DIR.rstrip('/\\')), 'SIDE-li-map')}
MATHLIB_STORE = {'SIDE-kernel': os.path.join(K.KERNEL_DIR, '.lake', 'packages', 'mathlib'),
                 'SIDE-explicit-formula': os.path.join(K.EF_DIR, '.lake', 'packages', 'mathlib')}
# ### the refs named, and the commit each peels to in the clone (read 2026-11-30T16:36Z-17:32Z with no fetch)
REFS = [('SIDE-kernel', 'v1.8', '70aba3cd'), ('SIDE-explicit-formula', 'v0.46', 'ffefddc6'), ('SIDE-explicit-formula', 'main', 'ffefddc6'),
        ('SIDE-explicit-formula', 'push-b763-arith', 'ec14e9d9'), ('SIDE-lv-conservation', 'v0.14.0', 'cb0aea56'),
        ('SIDE-lv-conservation', 'v0.13.0', '8e3bc76c'), ('SIDE-lv-conservation', 'main', '305a87c9'),
        ('SIDE-lv-conservation', 'port-b707', 'cb0aea56'), ('SIDE-li-map', 'v0.1.1', '9e02bc00'), ('SIDE-li-map', 'main', '9e02bc00')]
ML_PIN = 'e960b84129b3caf423ecf0ea7409a8758a47012c'
ML_EF = 'de5ce8a9a66a4aa68a9bdbb35b63a06d34d9ca11'
ML_PF = 'Mathlib/NumberTheory/NumberField/ProductFormula.lean'
ML_RZ = 'Mathlib/NumberTheory/LSeries/RiemannZeta.lean'
# ### the declaration search of W-ORD-LI-WEIL-BRIDGE: a Li coefficient; the form's terms (the namespace LiWeil. is not the form)
LI_PRE, LI = 'liCoeff|LiCoeff', re.compile(r'liCoeff|LiCoeff')
FORM = re.compile(r'(?<!Li)(?<!LiWeil\.)Weil(?!\.)|weilTest|weilForm|poleTerm|primeTerm|archTerm|h2_sign|literatureRHS|arithSide')
CTL = re.compile(r'zqZeroConfig|\bcQ\b|primeTermQ|archTermQ|witnessK')   # ### the control's objects
CTL_LI = re.compile(r'[lL]iCoeff\w*\s*\(?\s*(?:\w+\.)*zqZeroConfig')     # ### the control's Li coefficient
CTL_FORM_PRE, CTL_FORM = 'primeTermQ|archTermQ|cQ|witnessK', re.compile(r'primeTermQ|archTermQ|\bcQ\b|witnessK')   # ### the control's form
PLANT = ('namespace P\n/- a block comment naming poleTerm and liCoeff -/\n'
         'theorem planted_rel (n : ℕ) : Wide.liCoeff zqZeroConfig n = (poleTerm k - Schema.primeTermQ cQ k + Schema.archTermQ k).re := by\n'
         '  sorry\ntheorem planted_ns : LiWeil.LiCoeff 1 = 0 := rfl\nend P\n')
KW = re.compile(r'^\s*(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|nonrec)\s+)*(theorem|lemma|def|abbrev|structure|instance)\s+([^\s:({\[]+)')


def kg(repo, *a):
    r = subprocess.run(['git', '-C', repo] + list(a), capture_output=True)
    return r.stdout.decode('utf-8', 'replace').replace('\r', ''), r.returncode


def kshow(k, rev, path):
    out, rc = kg(KREPO[k], 'show', '%s:%s' % (rev, path))
    return out.split(NL) if rc == 0 else None


def peel(k, rev):
    out, rc = kg(KREPO[k], 'rev-parse', '--short=8', rev + '^{commit}')
    return out.strip() if rc == 0 else None


def kfind(k, rev, word):
    """### each theorem, lemma or def of the short name at the rev: git grep -F for the word, the declaration matched here (no ERE escapes)"""
    out, _rc = kg(KREPO[k], 'grep', '-n', '-F', word, rev, '--', '*.lean')
    pat = re.compile(r'^\s*(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|nonrec)\s+)*(?:theorem|lemma|def)\s+%s(?![\w\'.])'
                     % re.escape(word))
    hits = []
    for x in out.split(NL):
        if x.strip():
            _r, f, n, txt = x.split(':', 3)
            if pat.match(txt):
                hits.append((f, int(n), txt.strip()))
    return hits


def refs_now():
    return {k: kg(KREPO[k], 'for-each-ref', '--format=%(refname) %(objectname)')[0] for k in KREPO}


def strip_comments(text):
    return re.sub(r'/-.*?-/', lambda m: NL * m.group(0).count(NL), text, flags=re.S)


def full_name(L, n, short):
    ns = []
    for s in strip_comments(NL.join(L)).split(NL)[:n - 1]:
        s = re.sub(r'--.*$', '', s)
        m = re.match(r'^\s*namespace\s+(\S+)', s)
        if m:
            ns.append(m.group(1))
        m = re.match(r'^\s*end\s+(\S+)', s)
        if m and ns and ns[-1] == m.group(1):
            ns.pop()
    return '.'.join(ns + [short]) if ns else '_root_.' + short


def decls(text):
    """### each declaration of a file's text: (line, kind, full name, statement from its keyword to the first := or where)"""
    L = strip_comments(text).split(NL)
    ns, out = [], []
    for i, raw in enumerate(L):
        s = re.sub(r'--.*$', '', raw)
        m = re.match(r'^\s*namespace\s+(\S+)', s)
        if m:
            ns.append(m.group(1))
        m = re.match(r'^\s*end\s+(\S+)', s)
        if m and ns and ns[-1] == m.group(1):
            ns.pop()
        m = KW.match(s)
        if m:
            body = []
            for j in range(i, min(len(L), i + 40)):
                t = re.sub(r'--.*$', '', L[j])
                cut = re.search(r':=|\bwhere\b', t)
                body.append(t[:cut.start()] if cut else t)
                if cut:
                    break
            out.append((i + 1, m.group(1), '.'.join(ns + [m.group(2)]), ' '.join(x.strip() for x in body)))
    return out


def search(k, rev, pre, ra, rb):
    out, _rc = kg(KREPO[k], 'grep', '-l', '-E', pre, rev, '--', '*.lean')
    files = [f.split(':', 1)[1] for f in out.split(NL) if f.strip()]
    n, hits = 0, []
    for f in files:
        ds = decls(NL.join(kshow(k, rev, f) or []))
        n += len(ds)
        hits += [dict(file=f, line=ln, kind=kd, name=nm, statement=st) for ln, kd, nm, st in ds if ra.search(st) and rb.search(st)]
    return files, n, hits


def g8(mode):
    from standing import orders as O
    with open(ENTRIES, 'rb') as f:
        eb = f.read()
    day = E.today()
    pp_head = E.git(PP, 'rev-parse', 'HEAD').strip()
    chain = list(K.PP_CHAIN)
    base_o = E.at_head(OT)
    src = E.source()
    refs0 = refs_now()
    rows = []

    def prow(group, item, where, path, ln, anchor):
        v, how, line = O3.read_one(src, item, where, path, ln, anchor, 's')
        rows.append(dict(group=group, item=item, where=where, rev=None, path=path, line=ln, anchor=anchor, verdict=v, how=how, line_text=line))
        return v

    def krow(group, item, k, rev, path, ln, anchor):
        L = kshow(k, rev, path)
        if L is None or not 1 <= ln <= len(L):
            v, line = 'NOT FOUND', None
        else:
            line = L[ln - 1]
            v = 'AGREES' if anchor in line else 'NOT AS NAMED'
        rows.append(dict(group=group, item=item, where=k, rev=rev, path=path, line=ln, anchor=anchor, verdict=v, how='exactly', line_text=line))
        return v
    # ### the refs
    peeled = [(k, r, want, peel(k, r)) for k, r, want in REFS]
    # ### (ax)[1]
    prow('ax1', 'entry', 'relay', 'data/b773_entries.txt', 103, '(ax) FOUR READS OF STATEMENTS AND REFS, with no build and no print')
    krow('ax1', 'premise', 'SIDE-kernel', 'v1.8', 'Bridge/ConservationBridge.lean', 21, 'def ConservationHypothesis : Prop :=')
    krow('ax1', 'premise', 'SIDE-kernel', 'v1.8', 'Bridge/ConservationBridge.lean', 22, '∀ (σ : ℝ), is_xi_zero σ →')
    krow('ax1', 'premise', 'SIDE-kernel', 'v1.8', 'Bridge/ConservationBridge.lean', 23, '∃ (p : Nat) (hp : Nat.Prime p),')
    krow('ax1', 'premise', 'SIDE-kernel', 'v1.8', 'Bridge/ConservationBridge.lean', 24, '(prime_as_real p hp) ^ (-σ) = (prime_as_real p hp) ^ (-(1 - σ))')
    krow('ax1', 'zero', 'SIDE-kernel', 'v1.8', 'Kernel/XiDef.lean', 1, 'import Mathlib.NumberTheory.LSeries.RiemannZeta')
    krow('ax1', 'zero', 'SIDE-kernel', 'v1.8', 'Kernel/XiDef.lean', 34, 'def is_xi_zero (sigma : Real) : Prop :=')
    krow('ax1', 'zero', 'SIDE-kernel', 'v1.8', 'Kernel/XiDef.lean', 35, 'Exists (fun t : Real =>')
    krow('ax1', 'zero', 'SIDE-kernel', 'v1.8', 'Kernel/XiDef.lean', 36, 'riemannZeta (⟨sigma, t⟩ : ℂ) = 0')
    krow('ax1', 'zero', 'SIDE-kernel', 'v1.8', 'Kernel/XiDef.lean', 37, '(⟨sigma, t⟩ : ℂ) = -2 * (↑n + 1)')
    krow('ax1', 'zero', 'SIDE-kernel', 'v1.8', 'Kernel/XiDef.lean', 38, '(⟨sigma, t⟩ : ℂ) ≠ 1)')
    krow('ax1', 'prime', 'SIDE-kernel', 'v1.8', 'Kernel/Voice1.lean', 8, 'def prime_as_real (p : Nat) (_ : Nat.Prime p) : Real := (p : Real)')
    krow('ax1', 'premise', 'SIDE-explicit-formula', 'v0.46', 'SIDEExplicitFormula/H2Bridge.lean', 33, 'def conservationHypothesis : Prop :=')
    krow('ax1', 'premise', 'SIDE-explicit-formula', 'v0.46', 'SIDEExplicitFormula/H2Bridge.lean', 34,
         'riemannZeta (⟨σ, t⟩ : ℂ) = 0 ∧ ¬ (∃ n : ℕ, (⟨σ, t⟩ : ℂ) = -2 * ((n : ℂ) + 1)) ∧ (⟨σ, t⟩ : ℂ) ≠ 1')
    krow('ax1', 'premise', 'SIDE-explicit-formula', 'v0.46', 'SIDEExplicitFormula/H2Bridge.lean', 35,
         '∃ p : ℕ, ∃ _ : Nat.Prime p, (p : ℝ) ^ (-σ) = (p : ℝ) ^ (-(1 - σ))')
    krow('ax1', 'note', 'SIDE-explicit-formula', 'v0.46', 'SIDEExplicitFormula/H2Bridge.lean', 10,
         'Lean v4.29.0-rc8 / Mathlib e960b84 against v4.33.0-rc2 / 51e6992')
    krow('ax1', 'note', 'SIDE-explicit-formula', 'v0.46', 'SIDEExplicitFormula/H2Bridge.lean', 11,
         'so the identity of this restatement with the deposited one is a statement-read, not a kernel fact')
    krow('ax1', 'pin', 'SIDE-kernel', 'v1.8', 'lake-manifest.json', 8, '"rev": "%s"' % ML_PIN)
    krow('ax1', 'pin', 'SIDE-kernel', 'v1.8', 'lake-manifest.json', 9, '"name": "mathlib"')
    krow('ax1', 'pin', 'SIDE-kernel', 'v1.8', 'lean-toolchain', 1, 'leanprover/lean4:v4.29.0-rc8')
    krow('ax1', 'pin', 'SIDE-explicit-formula', 'v0.46', 'lake-manifest.json', 10, '"rev": "%s"' % ML_EF)
    krow('ax1', 'pin', 'SIDE-explicit-formula', 'v0.46', 'lake-manifest.json', 11, '"name": "mathlib"')
    krow('ax1', 'pin', 'SIDE-explicit-formula', 'v0.46', 'lean-toolchain', 1, 'leanprover/lean4:v4.34.0-rc1')
    rz = {}
    for k, rev in (('SIDE-kernel', ML_PIN), ('SIDE-explicit-formula', ML_EF)):
        out, rc = kg(MATHLIB_STORE[k], 'show', '%s:%s' % (rev, ML_RZ))
        L = out.split(NL) if rc == 0 else []
        at = [i for i, l in enumerate(L) if re.search(r'\bdef riemannZeta(?![\w\'.])', l)]
        rz[k] = (rev[:12], (at[0] + 1) if at else None, NL.join(L[at[0]:at[0] + 3]) if at else None)
    local_zeta, _rc = kg(KREPO['SIDE-kernel'], 'grep', '-n', '-E', r'def riemannZeta|riemannZeta *:=', 'v1.8', '--', '*.lean')
    # ### (ax)[2]
    sep_full = [(f, n, full_name(kshow('SIDE-kernel', 'v1.8', f), n, 'structural_exhaustiveness_proved'))
                for f, n, _t in kfind('SIDE-kernel', 'v1.8', 'structural_exhaustiveness_proved')]
    krow('ax2', 'root', 'SIDE-kernel', 'v1.8', 'Bridge/TheBridgeComplete.lean', 249, 'theorem structural_exhaustiveness_proved :')
    krow('ax2', 'root', 'SIDE-kernel', 'v1.8', 'Bridge/TheBridgeComplete.lean', 250, 'StructuralExhaustiveness :=')
    krow('ax2', 'bridge', 'SIDE-kernel', 'v1.8', 'Bridge/ConservationBridge.lean', 7, 'namespace ConservationBridge')
    krow('ax2', 'bridge', 'SIDE-kernel', 'v1.8', 'Bridge/ConservationBridge.lean', 40, 'theorem structural_exhaustiveness_proved')
    krow('ax2', 'bridge', 'SIDE-kernel', 'v1.8', 'Bridge/ConservationBridge.lean', 41, '(h_cons : ConservationHypothesis) : StructuralExhaustiveness := by')
    krow('ax2', 'bridge', 'SIDE-kernel', 'v1.8', 'Bridge/ConservationBridge.lean', 51, 'end ConservationBridge')
    prow('ax2', 'monograph', 'pp', MONO, 1676, '_root_.structural_exhaustiveness_proved')
    # ### (ax)[3]
    cos_full = [(f, n, full_name(kshow('SIDE-kernel', 'v1.8', f), n, 'conservation_of_spectra'))
                for f, n, _t in kfind('SIDE-kernel', 'v1.8', 'conservation_of_spectra')]
    krow('ax3', 'rat', 'SIDE-kernel', 'v1.8', 'Kernel/ProductFormula_Rat.lean', 7, 'namespace ProductFormula')
    krow('ax3', 'rat', 'SIDE-kernel', 'v1.8', 'Kernel/ProductFormula_Rat.lean', 71, 'theorem conservation_of_spectra :')
    krow('ax3', 'rat', 'SIDE-kernel', 'v1.8', 'Kernel/ProductFormula_Rat.lean', 72, '∀ (s : Int), (1 : Rat) ^ s = 1 :=')
    krow('ax3', 'count', 'SIDE-kernel', 'v1.8', 'Kernel/StructuralCount.lean', 8, 'namespace techne_kernel_structural_count')
    krow('ax3', 'count', 'SIDE-kernel', 'v1.8', 'Kernel/StructuralCount.lean', 157, 'theorem conservation_of_spectra :')
    krow('ax3', 'count', 'SIDE-kernel', 'v1.8', 'Kernel/StructuralCount.lean', 158, 'Stage.count Stage.interface = 0 := rfl')
    krow('ax3', 'meta', 'SIDE-kernel', 'v1.8', 'MetaKernel.lean', 199, 'namespace SpectralSilence')
    krow('ax3', 'meta', 'SIDE-kernel', 'v1.8', 'MetaKernel.lean', 264, 'theorem conservation_of_spectra :')
    krow('ax3', 'meta', 'SIDE-kernel', 'v1.8', 'MetaKernel.lean', 265, 'product_formula.essential = true ∧')
    krow('ax3', 'meta', 'SIDE-kernel', 'v1.8', 'MetaKernel.lean', 301, 'end SpectralSilence')
    for n in (108, 804, 1586):
        prow('ax3', 'monograph', 'pp', MONO, n, 'conservation_of_spectra')
    # ### (ax)[4] and (au)
    prow('au', 'entry', 'relay', 'data/b773_entries.txt', 97, '(au) A READ AT THIS ACT, in [G8], as read (4) of entry (ax) words it')
    lv = KREPO['SIDE-lv-conservation']
    tags = [t for t in kg(lv, 'tag', '--list', '--sort=v:refname')[0].split(NL) if t]
    anc = [(t, peel('SIDE-lv-conservation', t), kg(lv, 'merge-base', '--is-ancestor', t + '^{commit}', 'main')[1] == 0) for t in tags]
    newest_on_main = [t for t, _c, a in anc if a][-1:] or ['none']
    holding = [x for x in kg(lv, 'branch', '-a', '--contains', 'v0.14.0^{commit}', '--format=%(refname:short)')[0].split(NL) if x]

    def leans(rev):
        return sorted(x for x in kg(lv, 'ls-tree', '-r', '--name-only', rev)[0].split(NL) if x.endswith('.lean'))
    at_tag, at_main, at_13 = leans('v0.14.0'), leans('main'), leans('v0.13.0')
    main_only, tag_only = sorted(set(at_main) - set(at_tag)), sorted(set(at_tag) - set(at_main))
    both = sorted(set(at_tag) & set(at_main))
    same_blob = [f for f in both if kg(lv, 'rev-parse', 'v0.14.0:' + f)[0].strip() == kg(lv, 'rev-parse', 'main:' + f)[0].strip()]
    # ### (ao)
    prow('ao', 'entry', 'relay', 'data/b773_entries.txt', 85, "A READ AT THIS ACT, in [G8], with no build: whether Mathlib at SIDE-kernel's pin "
         'holds the product formula for number fields (Mathlib/NumberTheory/NumberField/ProductFormula.lean)')
    st = MATHLIB_STORE['SIDE-kernel']
    held = kg(st, 'rev-parse', '--verify', '--quiet', ML_PIN + '^{commit}')[1] == 0
    pf = kg(st, 'show', '%s:%s' % (ML_PIN, ML_PF))
    pfl = pf[0].split(NL) if pf[1] == 0 else []
    pf_at = [(i + 1, l) for i, l in enumerate(pfl) if re.match(r'^theorem ', l)]
    pf_main = [(n, l) for n, l in pf_at if re.match(r'^theorem prod_abs_eq_one(?![\w\'.])', l)]
    pf_ns = [(i + 1, l) for i, l in enumerate(pfl) if re.match(r'^namespace ', l)]
    # ### (ap)
    prow('ap', 'entry', 'relay', 'data/b773_entries.txt', 87, '(ap) THREE NAMES CONFIRMED AT THEIR TAGS, a read at this act, in [G8]')
    AP = [('h2_sign_chi_iff_grh_chi', 'SIDE-explicit-formula', 'v0.46'), ('lam_add', 'SIDE-li-map', 'v0.1.1'),
          ('liCoeff_succ_eq_keiperSum', 'SIDE-explicit-formula', 'v0.46')]
    ap = []
    for nm, k, tag in AP:
        for f, n, txt in kfind(k, tag, nm):
            ap.append(dict(name=nm, kernel=k, tag=tag, commit=peel(k, tag), file=f, line=n, full=full_name(kshow(k, tag, f), n, nm), text=txt))
    krow('ap', 'chi', 'SIDE-explicit-formula', 'v0.46', 'SIDEExplicitFormula/Chi/CriterionConverse.lean', 270,
         'theorem h2_sign_chi_iff_grh_chi (χ : DirichletCharacter ℂ N) (hχ : χ.IsPrimitive) (h1 : χ ≠ 1) :')
    krow('ap', 'chi', 'SIDE-explicit-formula', 'v0.46', 'SIDEExplicitFormula/OnePageStatement.lean', 69,
         'theorem h2_sign_chi_iff_grh_chi {N : ℕ} [NeZero N] (χ : DirichletCharacter ℂ N) (hχ : χ.IsPrimitive) (h1 : χ ≠ 1) :')
    krow('ap', 'lam', 'SIDE-li-map', 'v0.1.1', 'LiLinearMap.lean', 55, "theorem lam_add (η η' : Nat → Int) (n : Nat) :")
    krow('ap', 'keiper', 'SIDE-explicit-formula', 'v0.46', 'SIDEExplicitFormula/KeiperFinite.lean', 33,
         'theorem liCoeff_succ_eq_keiperSum (n : ℕ) : LiWeil.LiCoeff (n + 1) = (keiperSum n).re := by')
    # ### W-ORD-LI-WEIL-BRIDGE
    prow('lw', 'entry', 'relay', 'data/b773_entries.txt', 53, 'TAKEN AT THIS ACT, in [G8], as a reading, with no build and no run: ControlFailureA '
         'and ControlFailureB, as the branch push-b763-arith of SIDE-explicit-formula declares them')
    prow('lw', 'order', 'pp', OT, 3548, LW)
    prow('lw', 'order', 'pp', OT, 19069, "ControlFailureB and ControlFailureA are read side by side with the kernel's declarations that relate "
         'the Li coefficients to the form')
    krow('lw', 'B', 'SIDE-explicit-formula', 'push-b763-arith', 'SIDEExplicitFormula/ControlFailureStatement.lean', 66, 'def ControlFailureB : Prop :=')
    krow('lw', 'B', 'SIDE-explicit-formula', 'push-b763-arith', 'SIDEExplicitFormula/ControlFailureStatement.lean', 67,
         'classK witnessK ∧ (∀ u : ℝ, witnessWidth < |u| → witnessK u = 0) ∧')
    krow('lw', 'B', 'SIDE-explicit-formula', 'push-b763-arith', 'SIDEExplicitFormula/ControlFailureStatement.lean', 68,
         '(poleTerm witnessK - Schema.primeTermQ Schema.ZQ.cQ witnessK + Schema.archTermQ witnessK).re < 0')
    krow('lw', 'A', 'SIDE-explicit-formula', 'push-b763-arith', 'SIDEExplicitFormula/ControlFailureStatement.lean', 71, 'def ControlFailureA (n : ℕ) : Prop :=')
    krow('lw', 'A', 'SIDE-explicit-formula', 'push-b763-arith', 'SIDEExplicitFormula/ControlFailureStatement.lean', 72,
         'Schema.Wide.liCoeff Schema.ZQ.zqZeroConfig n < 0')
    krow('lw', 'main', 'SIDE-explicit-formula', 'main', 'SIDEExplicitFormula/ControlFailureExists.lean', 23, 'def ControlFailureExists : Prop :=')
    krow('lw', 'main', 'SIDE-explicit-formula', 'main', 'SIDEExplicitFormula/Window/ArithNeg.lean', 31,
         'theorem controlFailureExists : B321.ControlFailureExists :=')
    krow('lw', 'navigator', 'SIDE-explicit-formula', 'main', 'SIDEExplicitFormula/Schema/LiCfg.lean', 32,
         'theorem liCoeff_eq_liCoeffCfg (n : ℕ) : LiWeil.LiCoeff n = liCoeffCfg zetaZeroConfig n := rfl')
    krow('lw', 'navigator', 'SIDE-explicit-formula', 'main', 'SIDEExplicitFormula/Schema/Wide/StripFree.lean', 312,
         'theorem c2_liCoeff_one_neg : liCoeff c2Config 1 < 0 := by')
    cf_main = kg(KREPO['SIDE-explicit-formula'], 'grep', '-n', '-E', 'ControlFailure[AB]([^A-Za-z0-9_]|$)', 'main', '--', '*.lean')[0]
    cf_main = [x for x in cf_main.split(NL) if x.strip()]
    s1 = search('SIDE-explicit-formula', 'main', LI_PRE, LI, FORM)            # ### a Li coefficient and the form
    s2 = search('SIDE-explicit-formula', 'main', 'zqZeroConfig', CTL_LI, CTL_LI)   # ### the control's Li coefficient
    s3 = search('SIDE-explicit-formula', 'main', 'zqZeroConfig', CTL_LI, FORM)     # ### the control's Li coefficient and the form
    s4 = search('SIDE-explicit-formula', 'main', CTL_FORM_PRE, CTL_FORM, LI)       # ### the control's form and a Li coefficient
    s2_form = [h for h in s2[2] if FORM.search(h['statement']) or CTL_FORM.search(h['statement'])]
    zeta_only = not any(CTL.search(h['statement']) for h in s1[2])
    pl = decls(PLANT)
    pl_s1 = [nm for _l, _k, nm, st in pl if LI.search(st) and FORM.search(st)]
    pl_s3 = [nm for _l, _k, nm, st in pl if CTL_LI.search(st) and FORM.search(st)]
    pl_s4 = [nm for _l, _k, nm, st in pl if CTL_FORM.search(st) and LI.search(st)]
    plant_ok = pl_s1 == ['P.planted_rel'] and pl_s3 == ['P.planted_rel'] and pl_s4 == ['P.planted_rel']
    lw_relation = bool(s3[2] or s4[2])
    # ### W-ORD-B518-FLOAT
    prow('b5', 'entry', 'relay', 'data/b773_entries.txt', 61, "W-ORD-B518-FLOAT (:15168; :18859), in [G8]: a read of the cause of b518's float "
         "figure in that act's tool and banks, with no run.")
    prow('b5', 'order', 'pp', OT, 15168, 'its cause (the float archimedean term, the float zero list) to be read at the reading act')
    prow('b5', 'order', 'pp', OT, 18859, "its trigger met: the act after b763's build reads the cause of the float figure")
    prow('b5', 'tool', 'relay', 'tools/b518_window.py', 97, "A = F.arch(Hb, F.U_BASE, F.KER[kz + '_base'])")
    prow('b5', 'tool', 'relay', 'tools/b518_window.py', 112, 'G = F.GQ')
    prow('b5', 'tool', 'relay', 'tools/b518_window.py', 113, 'zt = 2.0 * W.khat(G).real')
    prow('b5', 'tool', 'relay', 'tools/b518_window.py', 127, 'Z = Zon + float(np.sum(offterms))')
    prow('b5', 'tool', 'relay', 'tools/b518_window.py', 128, 'r = Z - (P - PR + A)')
    prow('b5', 'cell', 'relay', 'data/b518_cells.jsonl', 119, '"a": 14.106735979665885')
    prow('b5', 'cell', 'relay', 'data/b518_cells.jsonl', 119, '"Z": 681.322615776695')
    prow('b5', 'cell', 'relay', 'data/b518_cells.jsonl', 119, '"r": 6.821210263296962e-13, "B": 5.336591575378133e-08')
    prow('b5', 'report', 'relay', 'data/b518_report.txt', 125, '14.106736  +6.813226e+02')
    prow('b5', 'b694', 'relay', 'tools/b694_witness_terms.py', 52, "B518_A = '14.106736'")
    prow('b5', 'b694', 'relay', 'tools/b694_witness_terms.py', 535, "B518_G0 = '16.290216'")
    prow('b5', 'b694', 'relay', 'data/b694_witness_controls.txt', 24, 'S 681.32261344334 +- 3.64e-17')
    prow('b5', 'b694', 'relay', 'data/b694_witness_controls.txt', 25, 'Z - b518`s Z -2.333e-6 +- 1.02e-24')
    cells = [json.loads(x) for x in open(os.path.join(D, 'b518_cells.jsonl'), encoding='utf-8').read().split(NL) if x.strip()]
    c3 = cells[-3:]
    xs = [Fr(c['a']) for c in c3]
    ys = [Fr(c['q']['h2']) for c in c3]
    d01 = (ys[1] - ys[0]) / (xs[1] - xs[0])
    d12 = (ys[2] - ys[1]) / (xs[2] - xs[1])
    cc = (d12 - d01) / (xs[2] - xs[0])
    slope = d12 + cc * (xs[2] - xs[1])
    da = Fr('14.106736') - xs[2]
    pred = slope * da + cc * da * da
    S694 = Fr(re.search(r'S (\d+\.\d+) \+- ', open(os.path.join(D, 'b694_witness_controls.txt'), encoding='utf-8').read().split(NL)[23]).group(1))
    obs = S694 - Fr(c3[-1]['q']['h2'])
    obs_z = S694 - Fr(c3[-1]['q']['Z'])
    cq = c3[-1]['q']
    arith = Fr(cq['P']) - Fr(cq['PR']) + Fr(cq['A'])   # ### the arithmetic side, P - PR + A, from the cell's own three fields
    units = json.loads(gzip.open(os.path.join(D, 'b694_witness.json.gz'), 'rt', encoding='utf-8').read())['units']
    c2u = [u for u in units if u.get('route') == 'c2']
    c2s = c2u[0].get('seconds') if len(c2u) == 1 else None
    b5_ok = (abs(float(pred - obs)) < 1e-9 and abs(cq['r']) < cq['B'] and len(cells) == 119 and abs(float(xs[2]) - 14.106735979665885) < 1e-15
             and abs(float(arith - Fr(cq['h2']))) < 1e-9 and abs(float(Fr(cq['Z']) - arith) - cq['r']) < 1e-9)
    # ### the two OPEN_TRAILS lines
    LW_LINE = ('`%s` read at b773 under `(R383)`(5) [G8], entry (y)[2], with no build and no run (its row :3548, its step :19069): ControlFailureB '
               'and ControlFailureA, as the branch push-b763-arith of SIDE-explicit-formula (%s) declares them at '
               'SIDEExplicitFormula/ControlFailureStatement.lean :66 and :71, read beside the statements of its main (%s, the tag v0.46) that name '
               'both a Li coefficient and the form: no statement of main relates them (relay data/b773_li_weil_reading.txt, with the search it ran: '
               '%d statements of main name a Li coefficient and the form, none of them the control\'s; %d name the control\'s Li coefficient, none '
               'of them a form; none names the control\'s form beside a Li coefficient). The order stands with this line.'
               % (LW, 'ec14e9d9', 'ffefddc6', len(s1[2]), len(s2[2])))
    B5_LINE = ('`%s` CARRIED at b773 under `(R383)`(5) [G8], entry (ac), to a priced re-run (its entry :15168, its trigger :18859): the read of '
               'b518\'s tool and banks, with no run, finds b518\'s two sides agreeing at the cell (relay data/b518_cells.jsonl :119, r %.1e against '
               'B %.2e; tools/b518_window.py :127, :128), so the offset is neither the float archimedean term alone nor the float list of zeros '
               'alone, either of which would stand in r; b694\'s control C2 took the width 14.106736 as b518\'s report prints it '
               '(tools/b694_witness_terms.py :52), %.3e above the cell\'s %.15f, and b518\'s own last three cells give a change of %.4e for that '
               'step against the offset %.4e (relay data/b773_reads.txt). A read alone does not settle it: the re-run is C2 at the cell\'s own width '
               'in balls, its computation %s s at b694 (relay data/b694_witness.json.gz, the c2 unit).'
               % (B5, cq['r'], cq['B'], float(da), float(xs[2]), float(pred), float(obs), c2s))
    ot_app = [LW_LINE, B5_LINE]
    new_o = base_o + NL + (NL + NL).join(ot_app) + NL
    NO = new_o.split(NL)
    nb = len(base_o.split(NL)) - 1
    led = [dict(key='lw', order=LW, file=OT, line=NO.index(LW_LINE, nb) + 1, sha256=E.sha(LW_LINE)),
           dict(key='b5', order=B5, file=OT, line=NO.index(B5_LINE, nb) + 1, sha256=E.sha(B5_LINE))]
    refs1 = refs_now()

    def rowlines(group):
        out = []
        for r in rows:
            if r['group'] != group:
                continue
            where = r['where'] + (' at %s' % r['rev'] if r['rev'] else '')
            out.append('  [%s] %s | %s :%d | "%s" | %s, %s' % (r['item'], where, r['path'], r['line'], r['anchor'], r['verdict'], r['how']))
            if r['line_text'] is not None:
                n, _w = E.screened(r['line_text'])
                out.append('     THE LINE AS IT STANDS: %s' % ('<withheld: the screens flag it>' if n else r['line_text'].strip()[:400]))
        return out
    agree = {g: all(r['verdict'] == 'AGREES' for r in rows if r['group'] == g) for g in ('ax1', 'ax2', 'ax3', 'au', 'ao', 'ap', 'lw', 'b5')}
    rz_same = rz['SIDE-kernel'][2] is not None and rz['SIDE-kernel'][2] == rz['SIDE-explicit-formula'][2]
    # ### the reads bank
    R = ['%s -- (R383)(5) [G8]: THE READS WITH NO BUILD, NO DISPATCH AND NO PRINT, EACH FROM A KERNEL`S CLONE AT THE TAG OR BRANCH NAMED, ITS '
         'LINES BANKED: ENTRY (ax) [1] TO [4], ENTRIES (ao), (ap) AND (au), AND THE READ OF %s OF ENTRY (ac) (%s; the papers` HEAD %s)'
         % (ACT, B5, E.utc(), pp_head[:8]), '',
         '### each kernel read in its local clone by git show, git grep, git ls-tree and git merge-base, no fetch; the refs of each clone read before '
         'and after the reads, EQUAL %s; no lean process, no build, no print of axioms. Rows: [item] kernel at ref | file :line | "the anchor" | '
         'verdict, how; the line as it stands beneath.' % (refs0 == refs1), '', '## THE REFS NAMED: kernel | ref | the commit it peels to | as read']
    R += ['  %s | %s | %s | %s' % (k, r, got or 'NOT FOUND', 'AS READ' if got == want else 'NOT AS READ (%s read before)' % want)
          for k, r, want, got in peeled]
    R += ['', '## (ax)[1] WHETHER ConservationBridge.ConservationHypothesis (SIDE-kernel v1.8) AND SIDEExplicitFormula.B321.conservationHypothesis '
          '(SIDE-explicit-formula v0.46) STATE THE SAME PROPOSITION'] + rowlines('ax1')
    R += ['  Mathlib`s riemannZeta at the two pins: %s' % '; '.join('%s`s %s, :%s "%s"' % (k, v[0], v[1], (v[2] or 'NOT FOUND').replace(NL, ' / '))
                                                                  for k, v in rz.items()),
          '  the definition at the two pins %s ; a definition of riemannZeta of SIDE-kernel`s own at v1.8: %s' % (
              'THE SAME LINES' if rz_same else 'NOT THE SAME LINES', len([x for x in local_zeta.split(NL) if x.strip()]) or 'none'),
          '  THE READING, PART BY PART, the seat`s: (1) each is a statement for every real sigma; (2) each asks a real t with riemannZeta at '
          '<sigma, t> equal to 0, Mathlib`s function in both (SIDE-kernel through is_xi_zero, XiDef.lean :34 to :38); (3) each excludes the '
          'trivial zeros -2(n + 1), written `-2 * (↑n + 1)` and `-2 * ((n : ℂ) + 1)`, the coercion of a natural number into ℂ in both; (4) each '
          'excludes the pole 1; (5) each concludes a prime p with p^(-sigma) = p^(-(1 - sigma)) over the reals, SIDE-kernel through prime_as_real '
          '(Voice1.lean :8, defined as (p : Real)) and a named proof of primality, SIDE-explicit-formula with (p : ℝ) and an unnamed one. The '
          'differences are of notation alone (Exists and fun against ∃, /\\ against ∧, Not against ¬, sigma against σ, Real and Nat against ℝ '
          'and ℕ, a definition unfolded). The two kernels pin Mathlib at %s (Lean v4.29.0-rc8) and %s (Lean v4.34.0-rc1), and cannot import '
          'each other, so the identity is a statement-read and not a kernel fact, as H2Bridge.lean :9 to :11 says of itself; its :10 names the '
          'explicit-formula kernel`s pins of the comment`s writing (v4.33.0-rc2 / 51e6992), where v0.46`s manifest and toolchain read the pins '
          'above.' % (ML_PIN[:12], ML_EF[:12]),
          '  THE OUTCOME (entry (ax)[1]`s sentence): THE SAME, by the statement-read above: the monograph`s sentence that the premise implies the '
          'Hypothesis and is equivalent to it stands as keyed; that the two are one proposition is a reading of two statements at two Mathlib '
          'pins, not a statement compiled in either kernel.', '']
    R += ['## (ax)[2] THE TWO DECLARATIONS OF SIDE-kernel v1.8 NAMED structural_exhaustiveness_proved, EACH BY ITS FULL NAME'] + rowlines('ax2')
    R += ['  BY THE SEARCH (git grep at v1.8 of a theorem of that short name, the Lean files): %d ; %s' % (
        len(sep_full), '; '.join('%s :%d, %s' % x for x in sep_full)),
          '  THE OUTCOME: the monograph cites `_root_.structural_exhaustiveness_proved` at its :1676 (the line above); a print by the short name '
          'alone may resolve to either, so each is printed by its full name at the Lean act; no print is made here.', '']
    R += ['## (ax)[3] THE THREE DECLARATIONS OF SIDE-kernel v1.8 NAMED conservation_of_spectra, EACH BY ITS FULL NAME'] + rowlines('ax3')
    R += ['  BY THE SEARCH (git grep at v1.8, the Lean files): %d ; %s' % (len(cos_full), '; '.join('%s :%d, %s' % x for x in cos_full)),
          '  THE OUTCOME: no print is asked; the note is for the kernel`s README at the Lean act. The monograph`s file as pushed names the '
          'Rat statement at the lines above; entry (ax)[3] reads the monograph after its key L-164, which this act does not apply.', '']
    R += ['## (ax)[4] AND (au) SIDE-lv-conservation: THE TAG v0.14.0 AGAINST main'] + rowlines('au')
    R += ['  THE TAGS, each with its commit and whether it is an ancestor of main (%s):' % peel('SIDE-lv-conservation', 'main')]
    R += ['    %s %s %s' % (t, c, 'ON main' if a else 'NOT ON main') for t, c, a in anc]
    R += ['  the newest tag that is an ancestor of main: %s ; the branches that hold v0.14.0`s commit: %s' % (newest_on_main[0], ', '.join(holding)),
          '  THE LEAN FILES: at v0.14.0 %d ; at main %d ; at v0.13.0 %d ; at both v0.14.0 and main %d, of them byte-equal at the two %d' % (
              len(at_tag), len(at_main), len(at_13), len(both), len(same_blob)),
          '  AT main ALONE (%d):' % len(main_only)] + ['    ' + x for x in main_only]
    R += ['  AT v0.14.0 ALONE (%d):%s' % (len(tag_only), '' if tag_only else ' none')] + ['    ' + x for x in tag_only]
    R += ['  THE OUTCOME: the read agrees with entry (ax)[4] as written. Which tag the wave`s deposit of this kernel takes is put to the author '
          'with the closing; the sentence for each outcome goes to the table of pins of each paper that cites the kernel. The entry`s sentence '
          'that every name the monograph cites for this kernel stands at v0.14.0 is not read at this act; the list of declarations for the '
          'deposit`s act reads it.', '']
    R += ['## (ao) WHETHER MATHLIB AT SIDE-kernel`S PIN HOLDS THE PRODUCT FORMULA FOR NUMBER FIELDS'] + rowlines('ao')
    R += ['  the pin: SIDE-kernel v1.8 lake-manifest.json :8 (the row of (ax)[1] above), Mathlib %s ; SIDE-kernel`s package store of Mathlib '
          'holds the commit: %s ; %s at it: %s (%d lines)' % (ML_PIN[:12], held, ML_PF, 'PRESENT' if pfl else 'ABSENT', len(pfl) - 1 if pfl else 0)]
    R += ['  its namespace: %s' % '; '.join(':%d %s' % x for x in pf_ns)]
    R += ['  its theorems: %s' % '; '.join(':%d %s' % (n, l.strip()) for n, l in pf_at)]
    R += ['  THE OUTCOME (entry (ao)`s sentence): IT DOES, NumberField.prod_abs_eq_one at :%s: s-darkness for every number field is priced '
          'as one statement more, at the Lean act after this one ((R383)(6)); nothing is built here.' % (pf_main[0][0] if pf_main else 'NOT FOUND'), '']
    R += ['## (ap) THREE NAMES AT THEIR TAGS'] + rowlines('ap')
    R += ['  BY THE SEARCH (git grep at the tag, a theorem, lemma or def of the short name):']
    R += ['    %s | %s %s (%s) | %s :%d | %s | AT A TAG' % (x['name'], x['kernel'], x['tag'], x['commit'], x['file'], x['line'], x['full']) for x in ap]
    R += ['  THE OUTCOME: each of the three stands at a tag; h2_sign_chi_iff_grh_chi stands twice at v0.46, each printed by its full name above. '
          'The axiom prints at SIDE-kernel v1.8 and SIDE-explicit-formula v0.46 are owed to the Lean act.', '']
    R += ['## %s (ENTRY (ac)): THE CAUSE OF b518`S FLOAT FIGURE, READ IN THAT ACT`S TOOL AND BANKS, WITH NO RUN' % B5] + rowlines('b5')
    R += ['  THE READING, the seat`s: b518`s Z is the zero side alone (tools/b518_window.py :127, the on-line terms over the float list of zeros '
          'and the off-line terms), and r = Z - (P - PR + A) (:128) sets it against the arithmetic side, on which the float archimedean term A '
          'stands. At the cell (data/b518_cells.jsonl :119) Z %.12f and P - PR + A %.13f (its fields P, PR and A; its field h2 the same), r '
          '%.2e against B %.2e: the two sides agree with each other, so an offset in the float archimedean term alone, or in the float list of '
          'zeros alone, would stand in r, and does not. b694`s '
          'C2 (data/b694_witness_controls.txt :24, :25) reads S %.11f at the width 14.106736 (tools/b694_witness_terms.py :52, the width as '
          'data/b518_report.txt :125 prints it), where the cell`s width is %.15f; the step %.6e. The slope of b518`s own P - PR + A in the width '
          'at the cell, from its last three cells by the quadratic through them, %.6f per unit, curvature %.4f; the change it gives for the step '
          '%.6e; the offset (C2`s S less the cell`s P - PR + A) %.6e, (less the cell`s Z) %.6e; the two differ by %.1e.' % (
              cq['Z'], float(arith), cq['r'], cq['B'], float(S694), float(xs[2]), float(da), float(slope), float(2 * cc), float(pred), float(obs),
              float(obs_z), abs(float(pred - obs))),
          '  THE OUTCOME (entry (ac)`s sentence): the cause is found in neither the float archimedean term nor the float list of zeros; the read '
          'points to the width of C2`s re-read, by an estimate from banked figures, and a read alone does not settle it: the order is carried to '
          'a priced re-run, C2 at the cell`s own width %.15f in balls; its computation %s s at b694 (data/b694_witness.json.gz, the c2 unit), '
          'the tool around it b694`s own. Where the re-run meets b518`s figure within its B, C2`s line (data/b694_witness_controls.txt :25) '
          'reads an offset of the width and not of b518`s float figure; no bank is edited here.' % (float(xs[2]), c2s), '']
    R += ['### ### **[G8] THE READS: (ax)[1] THE SAME BY A STATEMENT-READ ; (ax)[2] TWO, %s ; (ax)[3] THREE, %s ; (ax)[4] AND (au) v0.14.0 NOT '
          'ON main, %d FILES AGAINST %d, THE NEWEST TAG ON main %s ; (ao) IT DOES ; (ap) %d DECLARATIONS AT THEIR TAGS ; %s CARRIED TO A PRICED '
          'RE-RUN.**' % (', '.join(x[2] for x in sep_full), ', '.join(x[2] for x in cos_full), len(at_tag), len(at_main), newest_on_main[0],
                          len(ap), B5)]
    rtext = NL.join(R) + NL
    # ### the LI-WEIL reading bank
    W = ['%s -- (R383)(5) [G8], ENTRY (y)[2]: THE READING OF %s, WITH NO BUILD AND NO RUN (%s; SIDE-explicit-formula`s main %s, its branch '
         'push-b763-arith %s; the papers` HEAD %s)' % (ACT, LW, E.utc(), peel('SIDE-explicit-formula', 'main'),
                                                       peel('SIDE-explicit-formula', 'push-b763-arith'), pp_head[:8]), '',
         '### the entry`s words: "ControlFailureA and ControlFailureB, as the branch push-b763-arith of SIDE-explicit-formula declares them, are read '
         'beside the statements of main that name both a Li coefficient and the form, which the seat lists by a search of main. THE SENTENCE FOR '
         'EACH OUTCOME: a relation found is stated in data/b773_li_weil_reading.txt with each name at its file and line, and the order is entered '
         'DISCHARGED; where none is found the bank reads \'no statement of main relates them\' with the search it ran, and the order stands with '
         'that line." (relay data/b773_entries.txt :53, entry (y)[2])', '', '## THE LINES READ'] + rowlines('lw')
    W += ['  ControlFailureA or ControlFailureB named on main (git grep, the Lean files): %d' % len(cf_main), '',
          '## THE SEARCH OF main (each declaration`s statement from its keyword to its first := or where, comments dropped)',
          '  [1] a Li coefficient (liCoeff, LiCoeff) and the form (Weil but not the namespace LiWeil., weilTest, weilForm, poleTerm, primeTerm, '
          'archTerm, h2_sign, literatureRHS, arithSide): files %d, declarations read %d, matching %d:' % (len(s1[0]), s1[1], len(s1[2]))]
    W += ['    %s :%d | %s %s | %s' % (h['file'], h['line'], h['kind'], h['name'], h['statement'][:420]) for h in s1[2]]
    W += ['  [2] the control`s Li coefficient (a Li coefficient of zqZeroConfig): files %d, declarations read %d, matching %d, of them naming '
          'the form or the control`s form %d:' % (len(s2[0]), s2[1], len(s2[2]), len(s2_form))]
    W += ['    %s :%d | %s %s | %s' % (h['file'], h['line'], h['kind'], h['name'], h['statement'][:420]) for h in s2[2]]
    W += ['  [3] the control`s Li coefficient and the form: files %d, declarations read %d, matching %d%s' % (
        len(s3[0]), s3[1], len(s3[2]), ':' if s3[2] else '')]
    W += ['    %s :%d | %s %s | %s' % (h['file'], h['line'], h['kind'], h['name'], h['statement'][:420]) for h in s3[2]]
    W += ['  [4] the control`s form (primeTermQ, archTermQ, cQ, witnessK) and a Li coefficient: files %d, declarations read %d, matching %d%s' % (
        len(s4[0]), s4[1], len(s4[2]), ':' if s4[2] else '')]
    W += ['    %s :%d | %s %s | %s' % (h['file'], h['line'], h['kind'], h['name'], h['statement'][:420]) for h in s4[2]]
    W += ['  THE MATCHER`S PLANTED DECLARATIONS: one naming the control`s Li coefficient and the control`s form, found by [1], [3] and [4] (%s, %s, '
          '%s); one naming LiWeil.LiCoeff alone, found by none; a block comment naming both, read by none: %s' % (
              pl_s1, pl_s3, pl_s4, 'AS WANTED' if plant_ok else 'NOT AS WANTED'),
          '', '## THE READING, the seat`s: the %d statements of [1] relate zeta`s Li coefficients to zeta`s own form; none names the control`s '
          'configuration or the control`s form. The %d of [2] concern the control`s Li coefficients alone (that their nonnegativity fails, or '
          'that it would place each zero of the configuration on the line) and name no form. main holds the existential form of B (ControlFailureExists, proved as controlFailureExists at '
          'Window/ArithNeg.lean :31); B at its named window and A stand on the branch alone. The navigator`s two lines (Schema/LiCfg.lean :32, '
          'Schema/Wide/StripFree.lean :312) read as named: two schemas, a configuration`s coefficient each.' % (len(s1[2]), len(s2[2])),
          '', '### ### **%s: NO STATEMENT OF MAIN RELATES THEM ; THE SEARCH [1] %d, NONE THE CONTROL`S ; [2] %d, NONE NAMING A FORM ; [3] %d ; [4] %d ; '
          'THE ORDER STANDS WITH ITS LINE.**' % (LW, len(s1[2]), len(s2[2]), len(s3[2]), len(s4[2])) if not lw_relation else
          '### ### **%s: A STATEMENT OF MAIN MAY RELATE THEM (THE SEARCH [3] %d, [4] %d): THE TOOL HOLDS FOR THE SEAT`S READ.**' % (
              LW, len(s3[2]), len(s4[2]))]
    wtext = NL.join(W) + NL
    # ### the controls
    ob = dict(O.read(base_o.split(NL)))
    oa = dict(O.read(new_o.split(NL)))
    moved = sorted(n for n in set(ob) | set(oa) if (ob.get(n) or {}).get('status') != (oa.get(n) or {}).get('status'))
    text = NL.join(ot_app)
    I = E.ids()
    allt = text + NL + rtext + NL + wtext
    idn = E.idcount(allt, I)
    scr, wr = E.screened(allt)
    ticks = [k + 1 for k, l in enumerate(ot_app) if l.count('`') % 2]
    once = all(base_o.count(x) == 0 and new_o.count(x) == 1 for x in ot_app)
    names = [sorted(set(re.findall(r'W-ORD-[A-Z0-9]+(?:-[A-Z0-9]+)*', x))) for x in ot_app]
    nag = sum(1 for r in rows if r['verdict'] == 'AGREES')
    ctl = [('the entries at their amended bytes (sha256 %s), LF' % ENTRIES_SHA, E.sha(eb)[:16] == ENTRIES_SHA and b'\r' not in eb),
           ('the papers` HEAD %s, [G7]`s commit %s the last of the worklist`s PP_CHAIN (%s) (N3: [G7] committed before [G8])' % (
               pp_head[:8], PP_BEFORE, chain[-1][1] if chain else 'none'), pp_head.startswith(PP_BEFORE) and bool(chain) and chain[-1][1] == PP_BEFORE),
           ('each ref named peels to the commit read before the tool (%d of %d)' % (sum(1 for _k, _r, w, g in peeled if g == w), len(peeled)),
            all(g == w for _k, _r, w, g in peeled)),
           ('each clone`s refs EQUAL before and after the reads (nothing fetched, nothing moved)', refs0 == refs1),
           ('the named lines read %d, AGREE %d (by group: %s)' % (len(rows), nag, ', '.join('%s %s' % (g, 'AGREE' if v else 'NOT ALL')
                                                                                        for g, v in agree.items())), nag == len(rows)),
           ('(ax)[2]: two declarations of the short name, the root namespace`s and ConservationBridge`s (%s)' % [x[2] for x in sep_full],
            sorted(x[2] for x in sep_full) == ['ConservationBridge.structural_exhaustiveness_proved', '_root_.structural_exhaustiveness_proved']),
           ('(ax)[3]: three declarations of the short name in three namespaces (%s)' % [x[2] for x in cos_full],
            len(cos_full) == 3 and len(set(x[2] for x in cos_full)) == 3),
           ('(ax)[4]: v0.14.0 not on main and held by port-b707, v0.13.0 the newest tag on main, %d files against %d, the two files named at main '
            'alone, none at the tag alone' % (len(at_tag), len(at_main)),
            not dict((t, a) for t, _c, a in anc).get('v0.14.0', True) and newest_on_main[0] == 'v0.13.0' and 'port-b707' in holding and
            len(at_tag) == 15 and len(at_main) == 30 and not tag_only and 'SIDELvConservation/ZeroActingPartial.lean' in main_only and
            'SIDELvConservation/ZeroActingPairing.lean' in main_only),
           ('(ao): the pin held in the store, the file present, NumberField.prod_abs_eq_one found', held and bool(pfl) and len(pf_main) == 1 and
            bool(pf_ns) and pf_ns[0][1].strip() == 'namespace NumberField'),
           ('(ap): each of the three names at its tag (%d declarations; %s)' % (len(ap), ', '.join(sorted(set(x['name'] for x in ap)))),
            sorted(set(x['name'] for x in ap)) == sorted(n for n, _k, _t in AP) and len(ap) == 4),
           ('%s: A and B on the branch, neither on main by name (%d); the planted declarations as wanted; [1] %d, none the control`s; [2] %d, '
            'none naming a form; [3] %d ; [4] %d' % (LW, len(cf_main), len(s1[2]), len(s2[2]), len(s3[2]), len(s4[2])),
            not cf_main and plant_ok and zeta_only and len(s1[2]) >= 1 and not s2_form and not lw_relation),
           ('%s: the estimate within 1e-9 of the offset (%.1e), b518`s r beneath its B at the cell, the cells 119, the c2 unit`s seconds read (%s)' % (
               B5, abs(float(pred - obs)), c2s), b5_ok and c2s is not None),
           ('each appended line names its own order and no other (%s)' % names, names == [[LW], [B5]]),
           ('the order [G3] left out named in no appended line or bank (%d)' % allt.count(LEFT), allt.count(LEFT) == 0),
           ('each appended line entered one time, absent at HEAD', once),
           ('no field left in the appended lines (%s)' % (sorted(set(E.FIELD.findall(text))) or 'none'), not E.FIELD.findall(text)),
           ('each appended line`s backticks paired (lines odd: %s)' % (ticks or 'none'), not ticks),
           ('OPEN_TRAILS` bytes at HEAD a prefix of the new bytes (no line moves); OPEN_TRAILS in the worklist`s PP_EDITED (N5)',
            new_o.startswith(base_o) and OT in K.PP_EDITED),
           ('the orders by tools/standing/orders.py`s rule: at HEAD %d, OPEN %d ; after the write %d, OPEN %d ; moved %d (%s) ; %s and %s OPEN' % (
               len(ob), sum(1 for o in ob.values() if o['status'] == 'OPEN'), len(oa), sum(1 for o in oa.values() if o['status'] == 'OPEN'),
               len(moved), ', '.join(moved) or 'none', LW, B5),
            not moved and set(oa) == set(ob) and (oa.get(LW) or {}).get('status') == 'OPEN' and (oa.get(B5) or {}).get('status') == 'OPEN'),
           ('the author`s identifiers, the account and a host`s address in the lines and the banks: %d (%d read, never printed)' % (idn, len(I)),
            idn == 0 and len(I) >= 4),
           ('the card`s screens over the lines and the banks: %d ; the [Q] word %s' % (scr, wr), scr == 0 and wr == 'READ')]
    ok = all(o for _w, o in ctl)
    P = ['', '## [G8] THE READS WITH NO BUILD, READ %s by tools/b773_reads.py g8; the papers` repository at HEAD %s' % (E.utc(), pp_head[:8]),
         '### kinds: s a phrase of the line (relay and kernels exactly; papers normalised); no fetch', '', '## THE CONTROLS']
    P += ['  %-160s %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    P += ['', '## THE ROWS: group | [item] where | file :line | "the anchor" | verdict, how']
    for r in rows:
        P.append('  (%s) [%s] %s%s | %s :%d | "%s" | %s, %s' % (r['group'], r['item'], r['where'], ' at %s' % r['rev'] if r['rev'] else '',
                                                              r['path'], r['line'], r['anchor'], r['verdict'], r['how']))
    P += ['', '## THE OUTCOMES: (ax)[1] the same, by a statement-read ; (ax)[2] and (ax)[3] each declaration by its full name ; (ax)[4] and (au) '
          'as entry (ax)[4] reads ; (ao) it does ; (ap) each at its tag ; %s no statement of main relates them, the order standing with its line '
          'at OPEN_TRAILS :%d ; %s carried to a priced re-run by its line at :%d' % (LW, led[0]['line'], B5, led[1]['line'])]
    P += ['', '### ### **[G8] THE NAMED LINES: READ %d ; AGREE %d ; NOT AS NAMED %d ; NOT FOUND %d ; READS 8 ; OPEN_TRAILS LINES %d ; THE ORDERS %d, '
          'OPEN %d, MOVED %d ; CONTROLS %d OF %d AS WANTED ; %s.**' % (
              len(rows), nag, sum(1 for r in rows if r['verdict'] == 'NOT AS NAMED'), sum(1 for r in rows if r['verdict'] == 'NOT FOUND'),
              len(ot_app), len(oa), sum(1 for o in oa.values() if o['status'] == 'OPEN'), len(moved), sum(1 for _w, o in ctl if o), len(ctl),
              ('WRITTEN' if mode == 'write' else 'DRY, NOTHING WRITTEN') if ok else 'HELD')]
    print(NL.join(P))
    print('')
    print('## THE APPENDED TEXT (OPEN_TRAILS)')
    for x in ot_app:
        print('    ' + x)
    print('')
    print('## THE READS BANK WHOLE')
    print(rtext)
    print('## THE LI-WEIL READING BANK WHOLE')
    print(wtext)
    if mode == 'dry':
        return 0 if ok else 1
    if not ok:
        E.die('A CONTROL NOT AS WANTED')
    for p in (RBANK, LWBANK, LBANK, LJSON):
        if os.path.exists(p):
            E.die('%s STANDS ALREADY' % os.path.basename(p))
    fb = open(FBANK, encoding='utf-8').read()
    fj = json.load(open(FJSON, encoding='utf-8'))
    if '## [G8] ' in fb or 'G8' in fj.get('groups', {}):
        E.die('THE READ BANK HOLDS A [G8] SECTION ALREADY')
    sect = NL.join(P) + NL
    if E.idcount(sect, I) or E.screened(sect)[0]:
        E.die('AN IDENTIFIER, THE ACCOUNT OR A SCREENED LINE IN THE BANK`S SECTION')
    E.put(os.path.join(PP, *OT.split('/')), new_o)
    with open(os.path.join(PP, *OT.split('/')), 'rb') as f:
        if f.read().decode('utf-8') != new_o:
            E.die('%s: THE WRITTEN FILE IS NOT THE COMPOSED BYTES (THE PAPERS` FILE WRITTEN; READ IT)' % OT)
    E.put(RBANK, rtext)
    E.put(LWBANK, wtext)
    E.put(FBANK, fb.rstrip(NL) + NL + sect)
    fj.setdefault('groups', {})['G8'] = dict(at=E.utc(), pp_head=pp_head, rows=rows, refs=[[k, r, w, g] for k, r, w, g in peeled],
                                             ax2=[list(x) for x in sep_full], ax3=[list(x) for x in cos_full],
                                             ax4=dict(tag=len(at_tag), main=len(at_main), main_only=main_only, tag_only=tag_only,
                                                      newest_on_main=newest_on_main[0]),
                                             ao=dict(pin=ML_PIN, held=held, present=bool(pfl), theorem=pf_main[0][0] if pf_main else None),
                                             ap=ap, lw=dict(s1=s1[2], s2=s2[2], s3=s3[2], s4=s4[2], relation=lw_relation),
                                             b5=dict(predicted=float(pred), offset=float(obs), step=float(da), c2_seconds=c2s),
                                             controls=[[w, o] for w, o in ctl])
    E.put(FJSON, json.dumps(fj, ensure_ascii=False, indent=1) + NL)
    LP = ['%s -- (R383)(5) [G8]: THE LINES APPENDED, EACH BY ITS FILE, LINE AND sha256 (%s; the papers` HEAD %s before the write)' % (
        ACT, E.utc(), pp_head[:8]), '', '## key | order | file | line | sha256 of the line']
    LP += ['  [%s] | %s | %s | :%d | %s' % (d['key'], d['order'], d['file'], d['line'], d['sha256'][:16]) for d in led]
    LP += ['', '## the banks: data/b773_reads.txt | %d lines | %s ; data/b773_li_weil_reading.txt | %d lines | %s' % (
        rtext.count(NL), E.sha(rtext)[:16], wtext.count(NL), E.sha(wtext)[:16])]
    LP += ['', '### ### **[G8]: OPEN_TRAILS %d TO %d LINES, sha256 %s ; LINES %d.**' % (nb, len(NO) - 1, E.sha(new_o)[:16], len(led))]
    E.put(LBANK, NL.join(LP) + NL)
    E.put(LJSON, json.dumps(dict(act=ACT, group='G8', at=E.utc(), pp_head=pp_head, lines=led, ot_sha256=E.sha(new_o),
                                 banks=dict(reads=E.sha(rtext), li_weil=E.sha(wtext))), ensure_ascii=False, indent=1) + NL)
    print(NL.join(LP))
    print('written OPEN_TRAILS.md in the papers` repository; data/b773_reads.txt; data/b773_li_weil_reading.txt; the [G8] section of '
          'data/b773_fact_items_read.txt and .json; data/b773_lines_g8.txt and .json')
    return 0


def main(argv):
    if len(argv) == 2 and argv[0] == 'g8' and argv[1] in ('dry', 'write'):
        return g8(argv[1])
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
