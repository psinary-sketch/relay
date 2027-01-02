# -*- coding: utf-8 -*-
"""b874_seven_table.py -- THE TOOL THAT DRAWS THE TABLE OF THE SEVEN FIELDS, (R484)(6)(c), this act's own by (2)(jd), written with a planted
control and committed before its run.

  python -X utf8 -I -u tools/b874_seven_table.py control      the planted controls alone; nothing written
  python -X utf8 -I -u tools/b874_seven_table.py dry          the table printed; nothing written
  python -X utf8 -I -u tools/b874_seven_table.py write        the table written to data/b874_seven_conditions.txt

THE ROWS, as (6)(c) orders them: one for each of the seven conditions in the archive's order; one for the window bound; one for the last step;
one for the abstract theorem on the pole shape; one for the main term. In each, the archive's text at the pin with its file and line, taken from
data/b874_archive_statements.txt and from nowhere else; this kernel's text with its file and line at the commit to be tagged, read by git show
from SIDE-explicit-formula; and the word SAME or DIFFERS for the two.
THE COMPARISON sets aside binder names and the notation of the neighbourhood filter, and nothing else:
  - whitespace is collapsed;
  - the binder names of the row's declared map are renamed, whole-word (printed in the row);
  - `nhdsWithin X {X}ᶜ` is read as `𝓝[≠] X`;
  - the declaration's own name is not compared: the rows compare the condition, the bound, the step, the theorem's statement and the
    definition's body, each from after the declared name; both names are printed.
  Any other spelling, a namespace among them (Ioi against Set.Ioi, cexp against Complex.exp), reads DIFFERS, and both texts stand whole.
AT THE CONTROL, for each of the seven: COMPILED AT THE CONTROL with the declaration, its file and its line, where the declaration's statement
equals the kernel's field with g, Φ and Z put as gRampQ, PhiQ and zqPosZeros (by the same comparison) AND its name is printed in the axioms
file of dispatch 5 (run 53240873418) on the standard three or fewer; else NOT COMPILED AT THIS ACT. Rows counted by word at the foot.
The bank says of no statement what its grade is. Refuses where this file differs from its blob at the relay's HEAD.
"""
import hashlib
import io
import os
import re
import subprocess
import sys
import time

NL = '\n'
ROOT = 'D:/relay'
KROOT = 'D:/SIDE-explicit-formula'
SELF = 'tools/b874_seven_table.py'
BANK = 'data/b874_seven_conditions.txt'
ARCH = 'data/b874_archive_statements.txt'
COMMIT = '0f6485686f43a7eb8df14fc5e4fa1a93eb6acc7c'
LS = 'SIDEExplicitFormula/Schema/ZQ/LastStep/'
NS = 'SIDEExplicitFormula.Schema.ZQ.LastStep.'
AXIOMS = 'D:/b874-runs/ef-53240873418/build-module-53240873418/axioms.txt'
STANDARD = {'propext', 'Classical.choice', 'Quot.sound'}
FIELDS = ('meas', 'growth', 'laplace', 'pos', 'diff', 'iso', 'pole')
# ### the declarations at the control, one for each field where this act compiled one; laplace's group (4)(e) was not begun
AT_CONTROL = {'meas': ('gRampQ_measurable', 'Ramp.lean'), 'growth': ('gRampQ_growth', 'Ramp.lean'), 'laplace': None,
              'pos': ('zqPosZeros_pos', 'PoleSide.lean'), 'diff': ('PhiQ_diff', 'PoleSide.lean'), 'iso': ('zqPosZeros_iso', 'PoleSide.lean'),
              'pole': ('PhiQ_pole', 'PoleSide.lean')}
PUT = {'g': 'gRampQ', 'Φ': 'PhiQ', 'Z': 'zqPosZeros'}
HEADRE = re.compile(r"^'(.+?)' (depends on axioms: \[(.*)|does not depend on any axioms)\s*$")


def utc():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def _git(root, *a):
    return subprocess.run(['git', '-C', root] + list(a), capture_output=True)


def committed():
    here = open(os.path.join(ROOT, *SELF.split('/')), 'rb').read()
    r = _git(ROOT, 'show', 'HEAD:' + SELF)
    if r.returncode != 0 or r.stdout.replace(b'\r', b'') != here.replace(b'\r', b''):
        sys.exit('### %s DIFFERS FROM ITS BLOB AT THE RELAY`S HEAD, OR IS NOT COMMITTED -- NOTHING RUN' % SELF)
    return _git(ROOT, 'rev-parse', '--short=8', 'HEAD').stdout.decode().strip(), hashlib.sha256(here).hexdigest()


# ---------------------------------------------------------------- pure readers

def norm(text, binders=None):
    """the comparison's one normal form: whitespace collapsed, binders renamed whole-word, nhdsWithin X {X}ᶜ read as 𝓝[≠] X. Pure."""
    t = ' '.join(text.split())
    t = re.sub(r'nhdsWithin (\S+) \{\1\}ᶜ', r'𝓝[≠] \1', t)
    for a, b in sorted((binders or {}).items(), key=lambda kv: -len(kv[0])):
        t = re.sub(r'(?<![\w.₀-₉\'])' + re.escape(a) + r'(?![\w₀-₉\'])', b, t)
    return t


def same(a, b, binders=None):
    return norm(a, binders) == norm(b)


def arch_sections(text):
    """{name: (kind, file, line, [text lines])} from the archive bank's `## <kind> <name> (...): <file> :<line> ;` sections. Pure."""
    out, cur = {}, None
    for l in text.replace('\r', '').split(NL):
        m = re.match(r'^## (structure|def|theorem) (\S+) \([^)]*\): (\S+) :(\d+) ;', l)
        if m:
            cur = m.group(2)
            out[cur] = (m.group(1), m.group(3), int(m.group(4)), [])
            continue
        if cur is None:
            continue
        if l.startswith('   -- THE SAME AT THE HEAD') or l.startswith('   -- ') or l.startswith('## ') or not l.strip():
            cur = None if (l.startswith('## ') or not l.strip()) else cur
            continue
        out[cur][3].append(l)
    return out


def decl(lines, name):
    """(line number, a theorem's text from its keyword to its `:=` excluded, or a structure's or a definition's whole to its first blank
    line). Pure."""
    for i, l in enumerate(lines):
        if re.match(r'^(structure|def|theorem|noncomputable def) ' + re.escape(name) + r'(\s|$)', l):
            buf = []
            for x in lines[i:]:
                if not l.startswith('theorem'):
                    if not x.strip():
                        break
                    buf.append(x)
                    continue
                if ':=' in x:
                    buf.append(x[:x.index(':=')].rstrip())
                    break
                buf.append(x)
            return i + 1, NL.join(buf)
    return None, None


def after_name(text, name):
    """the text after the declared name (the name itself not compared). Pure."""
    i = text.index(name) + len(name)
    return text[i:]


def fields(struct_text):
    """{field: (offset of its first line in the text, its text whole)} of a structure's field lines (two spaces, a name, ` : `). Pure."""
    L = struct_text.split(NL)
    out, cur = {}, None
    for k, l in enumerate(L):
        m = re.match(r'^  (\w+) : (.*)$', l)
        if m:
            cur = m.group(1)
            out[cur] = [k, m.group(2)]
        elif cur and l.startswith('    '):
            out[cur][1] += ' ' + l.strip()
    return {f: (k, t) for f, (k, t) in out.items()}


def statement_of(theorem_text, name):
    """a theorem's statement: the text after its name and its first ` : ` at depth zero. Pure."""
    t = after_name(theorem_text, name)
    d = 0
    for i, ch in enumerate(t):
        if ch in '([{⟨':
            d += 1
        elif ch in ')]}⟩':
            d -= 1
        elif ch == ':' and d == 0 and t[i - 1:i] == ' ' and t[i + 1:i + 2] == ' ':
            return t[i + 1:].strip()
    return None


def parse_axioms(text):
    """{name: axioms tuple} of an axioms file, a wrapped entry read whole. Pure."""
    L = text.replace('\r', '').split(NL)
    out, i = {}, 0
    while i < len(L):
        m = HEADRE.match(L[i])
        if not m:
            i += 1
            continue
        if m.group(2).startswith('does not depend'):
            out[m.group(1)] = ()
        else:
            body = m.group(3)
            while not body.rstrip().endswith(']') and i + 1 < len(L) and L[i + 1].startswith(' '):
                i += 1
                body += ' ' + L[i].strip()
            out[m.group(1)] = tuple(x.strip() for x in body.rstrip().rstrip(']').split(',') if x.strip())
        i += 1
    return out


# ---------------------------------------------------------------- the planted controls

def controls():
    C = []
    a = 'growth : ∃ C : ℝ, ∀ u : ℝ, 0 ≤ u → |g u| ≤ C * Real.exp (2 * u)'
    C.append(('a text beside itself SAME', same(a, a)))
    C.append(('a text with one symbol changed (2 * u to 3 * u) DIFFERS', not same(a, a.replace('2 * u', '3 * u'))))
    C.append(('a binder renamed under the declared map (E for g) SAME', same(a.replace('|g u|', '|E u|'), a, {'E': 'g'})))
    C.append(('a binder renamed with no map DIFFERS', not same(a.replace('|g u|', '|E u|'), a)))
    C.append(('the renaming whole-word: gRampQ not touched by the map g to X', norm('|gRampQ u|', {'g': 'X'}) == '|gRampQ u|'))
    C.append(('the neighbourhood filter spelled nhdsWithin z {z}ᶜ read as 𝓝[≠] z SAME',
              same('∀ᶠ w in nhdsWithin z {z}ᶜ, w ∉ Z', '∀ᶠ w in 𝓝[≠] z, w ∉ Z')))
    C.append(('a namespace spelling (Ioi against Set.Ioi) DIFFERS, the rule not widened', not same('∫ u in Ioi (0 : ℝ), g u', '∫ u in Set.Ioi (0 : ℝ), g u')))
    C.append(('whitespace and a wrapped line SAME', same('∃ h : ℂ → ℂ,\n    AnalyticAt ℂ h ρ', '∃ h : ℂ → ℂ, AnalyticAt ℂ h ρ')))
    st = ['structure P (g : ℝ → ℝ) : Prop where', '  meas : Measurable g', '  pole : ∀ ρ ∈ Z, ∃ c : ℂ,', '    c ≠ 0', '', 'theorem t (x : ℕ) : x = x := rfl']
    k, t = decl(st, 'P')
    f = fields(t)
    C.append(('a planted structure read: two fields, a continuation line joined', k == 1 and set(f) == {'meas', 'pole'} and f['pole'][1] == '∀ ρ ∈ Z, ∃ c : ℂ, c ≠ 0'))
    k2, t2 = decl(st, 't')
    C.append(('a planted theorem read to its := and its statement after the name', k2 == 6 and statement_of(t2, 't') == 'x = x'))
    dd = ['def W (g : ℝ → ℝ) : Prop :=', '  ∀ u, g u ≤ 1', '', 'def V : ℕ := 0']
    C.append(('a planted definition read whole, its body after := kept', decl(dd, 'W') == (1, 'def W (g : ℝ → ℝ) : Prop :=\n  ∀ u, g u ≤ 1')))
    C.append(('a name absent read as absent', decl(st, 'missing') == (None, None)))
    ax = parse_axioms("'A.x' depends on axioms: [propext,\n Classical.choice, Quot.sound]\n'A.y' does not depend on any axioms\n")
    C.append(('a wrapped axioms entry read whole; an entry with none read as none', ax == {'A.x': ('propext', 'Classical.choice', 'Quot.sound'), 'A.y': ()}))
    fake = '## structure Q (the four): a/b.lean :3 ; x\nstructure Q : Prop where\n  meas : Measurable g\n   -- THE SAME AT THE HEAD (y)\n\n'
    s = arch_sections(fake)
    C.append(('a planted archive section read with its file and line and its text alone', s == {'Q': ('structure', 'a/b.lean', 3, ['structure Q : Prop where', '  meas : Measurable g'])}))
    return C


# ---------------------------------------------------------------- the rows

def kfile(name):
    r = _git(KROOT, 'show', COMMIT + ':' + LS + name)
    if r.returncode != 0:
        sys.exit('### %s NOT READ AT %s -- NOTHING WRITTEN' % (name, COMMIT[:8]))
    return r.stdout.decode('utf-8').replace('\r', '').split(NL)


def rows():
    A = arch_sections(io.open(os.path.join(ROOT, *ARCH.split('/')), encoding='utf-8').read())
    cond, pshape, ramp, pside = kfile('Conditions.lean'), kfile('PoleShape.lean'), kfile('Ramp.lean'), kfile('PoleSide.lean')
    files = {'Conditions.lean': cond, 'PoleShape.lean': pshape, 'Ramp.lean': ramp, 'PoleSide.lean': pside}
    axp = AXIOMS
    AX = parse_axioms(io.open(axp, encoding='utf-8').read()) if os.path.exists(axp) else None
    if AX is None:
        sys.exit('### THE AXIOMS FILE OF DISPATCH 5 NOT FOUND -- NOTHING WRITTEN')
    R = []
    _k, _f, aline, atext = A['PoleData']
    af = fields(NL.join(atext))
    kline, ktext = decl(cond, 'LastStepConditions')
    kf = fields(ktext)
    for f in FIELDS:
        if f not in af or f not in kf:
            sys.exit('### THE FIELD %s NOT READ ON BOTH SIDES -- NOTHING WRITTEN' % f)
        a_at, k_at = aline + af[f][0], kline + kf[f][0]
        word = 'SAME' if same(kf[f][1], af[f][1]) else 'DIFFERS'
        ctl = AT_CONTROL[f]
        if ctl is None:
            at = ('NOT COMPILED AT THIS ACT', 'no declaration of this act states it at the control (group (4)(e) not begun)')
        else:
            n, fn = ctl
            dl, dt = decl(files[fn], n)
            st = statement_of(dt, n) if dt else None
            want = norm(kf[f][1], PUT)
            eq = st is not None and norm(st) == want
            ax = AX.get(NS + n)
            ok_ax = ax is not None and set(ax) <= STANDARD
            at = ('COMPILED AT THE CONTROL' if eq and ok_ax else 'NOT COMPILED AT THIS ACT',
                  '%s, %s%s :%s ; its statement the field at g, Φ, Z = gRampQ, PhiQ, zqPosZeros: %s ; printed at run 53240873418 on [%s]' % (
                      n, LS, fn, dl, 'EQUAL' if eq else 'NOT EQUAL', ', '.join(ax) if ax is not None else 'NOT PRINTED'))
        R.append(dict(row='the condition ' + f, a_file=_f, a_line=a_at, a_text=af[f][1], k_file=LS + 'Conditions.lean', k_line=k_at,
                      k_text=kf[f][1], binders={}, word=word, at=at))
    for label, an, kn, kfn, binders in (('the window bound', 'WindowHypU', 'WindowBound', 'Conditions.lean', {}),
                                        ('the last step', 'landau_window', 'ArchiveLastStep', 'Conditions.lean', {}),
                                        ('the abstract theorem on the pole shape', 'poleData_abstract', 'entire_pole_shape', 'PoleShape.lean', {'E': 'g', 'hE': 'hg'}),
                                        ('the main term', 'G', 'GRampQ', 'Ramp.lean', {})):
        _k2, af2, al2, at2 = A[an]
        at2t = NL.join(at2)
        kl2, kt2 = decl(files[kfn], kn)
        if kt2 is None:
            sys.exit('### %s NOT READ -- NOTHING WRITTEN' % kn)
        word = 'SAME' if same(after_name(kt2, kn), after_name(at2t, an), binders) else 'DIFFERS'
        R.append(dict(row=label, a_file=af2, a_line=al2, a_text=at2t, a_name=an, k_file=LS + kfn, k_line=kl2, k_text=kt2, k_name=kn,
                      binders=binders, word=word, at=None))
    return R


STAND_IN = ('  WHAT STANDS IN THE PLACES, read from the two texts above and from LogDeriv.lean: in the place of the von Mangoldt function Λ n of the\n'
            '  archive`s ramp (CharFamily.lean :10 at the pin, data/b874_archive_statements.txt :50 to :52) stands cQ n, the control`s coefficient\n'
            '  (SIDEExplicitFormula/Schema/ZQ/LogDeriv.lean :63), in rampQ (Ramp.lean :69); in the place of Euler`s constant\n'
            '  Real.eulerMascheroniConstant stands kappaQ, the real part of E′/E(1) at E = −aE (Ramp.lean :63).')


def lines(R, commit, sha):
    L = ['b874 -- THE TABLE OF THE SEVEN FIELDS, (R484)(6)(c), DRAWN BY ITS TOOL (%s)' % utc(), '',
         '### by %s, sha256 %s, committed at relay %s before its run; the archive`s text from %s alone (the pin 3c2640f of the public' % (SELF, sha[:16], commit, ARCH),
         '### mirror, each the same at its head); this kernel`s from SIDE-explicit-formula at %s, the commit to be tagged, by git show; the control`s' % COMMIT[:8],
         '### prints from the axioms file of dispatch 5 (run 53240873418). THE COMPARISON sets aside binder names and the notation of the neighbourhood',
         '### filter and nothing else; the declared name is not compared. The bank says of no statement what its grade is.',
         '### IT REPLACES the table the seat drew by hand at step 28 (relay 956a7898), which was not drawn by a tool and used words (6)(c) does not',
         '### give: defect (b) of data/b874_defects.txt.', '']
    for r in R:
        L.append('## %s -- %s' % (r['row'].upper(), r['word']) + ((' ; AT THE CONTROL: %s' % r['at'][0]) if r['at'] else ''))
        L.append('  THE ARCHIVE AT THE PIN: %s :%s%s' % (r['a_file'], r['a_line'], (' (%s)' % r['a_name']) if r.get('a_name') else ''))
        L += ['    ' + x for x in r['a_text'].split(NL)]
        L.append('  THIS KERNEL AT %s: %s :%s%s' % (COMMIT[:8], r['k_file'], r['k_line'], (' (%s)' % r['k_name']) if r.get('k_name') else ''))
        L += ['    ' + x for x in r['k_text'].split(NL)]
        if r['binders']:
            L.append('  THE BINDERS SET ASIDE: ' + ', '.join('%s for %s' % (a, b) for a, b in r['binders'].items()))
        if r['at']:
            L.append('  AT THE CONTROL: %s -- %s' % r['at'])
        if r['row'] == 'the main term':
            L.append(STAND_IN)
        L.append('')
    words = {}
    for r in R:
        words[r['word']] = words.get(r['word'], 0) + 1
    atw = {}
    for r in R:
        if r['at']:
            atw[r['at'][0]] = atw.get(r['at'][0], 0) + 1
    L.append('### ### **THE ROWS %d ; SAME %d ; DIFFERS %d ; OF THE SEVEN AT THE CONTROL: COMPILED AT THE CONTROL %d, NOT COMPILED AT THIS ACT %d.**' % (
        len(R), words.get('SAME', 0), words.get('DIFFERS', 0), atw.get('COMPILED AT THE CONTROL', 0), atw.get('NOT COMPILED AT THIS ACT', 0)))
    return L


def main():
    a = sys.argv[1:]
    if a not in (['control'], ['dry'], ['write']):
        sys.exit(__doc__)
    commit, sha = committed()
    C = controls()
    for w, ok in C:
        print('  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w))
    good = sum(1 for _w, ok in C if ok)
    print('### CONTROLS %d OF %d AS WANTED' % (good, len(C)))
    if good != len(C):
        sys.exit('### A CONTROL NOT AS WANTED -- NOTHING WRITTEN')
    if a == ['control']:
        return
    L = lines(rows(), commit, sha) + ['', '### THE CONTROLS OF THE TOOL: %d OF %d AS WANTED' % (good, len(C))]
    t = NL.join(L) + NL
    print(t)
    if a == ['write']:
        p = os.path.join(ROOT, *BANK.split('/'))
        with open(p + '.part', 'w', encoding='utf-8', newline='') as fh:
            fh.write(t)
        os.replace(p + '.part', p)
        print('WROTE', BANK, len(L), 'lines')
    else:
        print('DRY, NOTHING WRITTEN')


if __name__ == '__main__':
    main()
