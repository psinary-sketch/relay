b863 -- (R473)(2)(hw): THE READMEs TOOL SET FOR THIS ACT, EACH CHANGE OLD AND NEW (scratch setreadmes863.py)

## (hw) change 1: the repository list, SIDE-cosmo only
  OLD:
    BLOCKS = blocks()
    ALLOWED = tuple(b['repo'] for b in BLOCKS)
  NEW:
    REPOS = ('SIDE-cosmo',)   # ### b863 (R473)(2)(hw): the repository list of SIDE-cosmo only; every other name refused
    BLOCKS = [b for b in blocks() if b['repo'] in REPOS]
    if [b['repo'] for b in BLOCKS] != list(REPOS):
        sys.exit('### THE REPOSITORY LIST NOT FOUND IN THE OPENINGS FILE -- NOTHING SENT')
    ALLOWED = REPOS

## (hw) change 2: AGENTS.md counted among the files of notes
  OLD:
    AHEAD_OK = re.compile(r'^(README|LICEN[CS]E|COPYING|NOTES?)(\.[A-Za-z0-9]+)?$', re.I)
  NEW:
    AHEAD_OK = re.compile(r'^(README|LICEN[CS]E|COPYING|NOTES?|AGENTS)(\.[A-Za-z0-9]+)?$', re.I)   # ### b863 (R473)(2)(hw), (17)(a): AGENTS.md a file of notes

## (17)(c): the opening from b862`s openings file as b862 banked it (no file delivered beside (R473))
  OLD:
        src = rd('b863_openings.md')
  NEW:
        src = rd('b862_openings.md')   # ### b863: SIDE-cosmo`s opening is its block of data/b862_openings.md as b862 banked it

## (17)(c): README.md the one path; LICENSE STANDS
  OLD:
    PATHS = ('README.md', 'LICENSE')
  NEW:
    PATHS = ('README.md',)   # ### b863 (R473)(17)(c), (15): one commit whose diff holds README.md and no other path; LICENSE STANDS

## (17)(c): the commit`s words name the ruling and no person
  OLD:
    WORDS = 'The opening of the README and the licence file, by the ruling (R473)'
  NEW:
    WORDS = 'The opening of the README, by the ruling (R473)'

## (17)(a): the head beside b862`s stands row; another head is NOT PLACED
  OLD:
        elif bad:
            s['cause'] = 'HEAD AHEAD'
            s['bad_paths'] = bad
  NEW:
        elif bad:
            s['cause'] = 'HEAD AHEAD'
            s['bad_paths'] = bad
        elif head != B862_HEAD.get(k):
            s['cause'] = 'THE HEAD NOT AS b862 READ IT (%s)' % (B862_HEAD.get(k) or 'NONE')[:12]

## (17)(a): b862`s stands rows read for the head
  OLD:
    # ---------------------------------------------------------------- (17)(a)
  NEW:
    # ---------------------------------------------------------------- (17)(a)
    
    B862_HEAD = {r['repo']: r.get('head') for r in json.loads(rd('b862_stands.json'))['rows']}   # ### b863: the head b862 read for each kernel

## the footer of what stands counts the list, not eighteen
  OLD:
        L.append('### ### **WHAT STANDS: PUBLIC %d OF 18 ; THE TAG TO BE CUT FREE %d OF 18 ; AT THE WRITTEN TAG %d, AHEAD %d ; NOT PLACED, HEAD AHEAD %d ; STANDING FOR (17)(c) %d.**' % (
            n_pub, n_free, n_at, 18 - n_at, n_ahead_bad, n_ok))
  NEW:
        L.append('### ### **WHAT STANDS: PUBLIC %d OF %d ; THE TAG TO BE CUT FREE %d OF %d ; AT THE WRITTEN TAG %d, AHEAD %d ; NOT PLACED, HEAD AHEAD %d ; STANDING FOR (17)(c) %d.**' % (
            n_pub, len(rows), n_free, len(rows), n_at, len(rows) - n_at, n_ahead_bad, n_ok))

## one part
  OLD:
        if part not in (1, 2, 3):
            sys.exit('### THE PART IS 1, 2 OR 3')
  NEW:
        if part != 1:
            sys.exit('### THE PART IS 1 (one kernel at this act)')

## one part, its head line
  OLD:
    THE COMMITS AND THE TAGS, PART %d OF 3, KERNELS %d TO %d IN THE ORDER OF THE OPENINGS FILE
  NEW:
    THE COMMIT AND THE TAG, PART %d OF 1, KERNEL %d TO %d OF THE REPOSITORY LIST

## the join of the banks made
  OLD:
        parts = ['b863_stands.txt', 'b863_names.txt', 'b863_commits_1.txt', 'b863_commits_2.txt', 'b863_commits_3.txt', 'b863_readback.txt']
  NEW:
        parts = ['b863_stands.txt', 'b863_names.txt', 'b863_commits_1.txt', 'b863_readback.txt']

## the join reads part 1 alone
  OLD:
        for p in (1, 2, 3):
            rows += json.loads(rd('b863_commits_%d.json' % p))['rows']
  NEW:
        for p in (1,):
            rows += json.loads(rd('b863_commits_%d.json' % p))['rows']

## the head note
  OLD:
    """b863 (R473)(2)(ht) and (17): THE READMEs TOOL. The opening of each kernel's README and the licence file, one commit of two paths and
    one next tag in each of the eighteen kernels of the openings file (data/b863_openings.md), one kernel after another in the file's order.
  NEW:
    """b863 (R473)(2)(hw) and (17): THE READMEs TOOL, carried from b862 and set for this act: in SIDE-cosmo alone, the opening of its README
    (its block of data/b862_openings.md), one commit of README.md and no other path, and the tag v0.3.2; every other name refused.
### ### **CHANGES 13: THE TWO OF (2)(hw) (THE LIST OF SIDE-cosmo ONLY ; AGENTS.md A FILE OF NOTES) AND 11 THAT (17) SETS.**
