b864 -- THE CARRY BY DIFF (tools/standing/carry.py): tools/b863_readmes.py -> tools/b864_readmes.py (2026-12-29T17:41:11Z)

### the substitution alone (b863 -> b864, b862 -> b863, R473 -> R474, R472 -> R473); 1068 lines, 44 changed
### SHIFTED PAST WHAT EXISTS: :23 b864_readmes; :307 b864_readmes; :482 b864_readmes; :759 b864_readmes; :877 b864_readmes; :921 b864_readmes; :976 b864_readmes; :1067 b864_readmes

### CITES SHIFTED TO A BANK ABSENT FROM THE TREE (v1.35.1, b755 (n)), each read against the act before any write: 0

### CITES THE SHIFT MOVED BY A LINE OR A LETTER (v1.38.11, (R374)(5) [K2]), OWN where onto this act`s own ferry or rows, each read against this act`s ruling before any run: 0 (OWN 0)

### THE DIFF OF THE SUBSTITUTION, FROM autojunk=False OPCODES:
  --- tools/b863_readmes.py
  +++ tools/b864_readmes.py
  @@ -1,2 +1,2 @@
  -"""b863 (R473)(2)(hw) and (17): THE READMEs TOOL, carried from b862 and set for this act: in SIDE-cosmo alone, the opening of its README
  -(its block of data/b862_openings.md), one commit of README.md and no other path, and the tag v0.3.2; every other name refused.
  +"""b864 (R474)(2)(hw) and (17): THE READMEs TOOL, carried from b863 and set for this act: in SIDE-cosmo alone, the opening of its README
  +(its block of data/b863_openings.md), one commit of README.md and no other path, and the tag v0.3.2; every other name refused.
  @@ -5,1 +5,1 @@
  -  search      the search of this tool by its syntax tree, before its run ((2)(ht)): data/b863_readmes_search.txt
  +  search      the search of this tool by its syntax tree, before its run ((2)(ht)): data/b864_readmes_search.txt
  @@ -8,2 +8,2 @@
  -  stands      (17)(a): what stands, read before anything is written: data/b863_stands.txt and .json
  -  names       (17)(b): each name an opening cites, read at the written tag, with its positive control: data/b863_names.txt and .json
  +  stands      (17)(a): what stands, read before anything is written: data/b864_stands.txt and .json
  +  names       (17)(b): each name an opening cites, read at the written tag, with its positive control: data/b864_names.txt and .json
  @@ -11,3 +11,3 @@
  -              set, one commit of the two paths, one push with no force, the annotated tag cut at it and pushed: data/b863_commits_N.txt
  -  readback    (17)(d): each README and licence file at the new tag read as a visitor reads, no credential: data/b863_readback.txt
  -  join        the whole: data/b863_readmes.txt
  +              set, one commit of the two paths, one push with no force, the annotated tag cut at it and pushed: data/b864_commits_N.txt
  +  readback    (17)(d): each README and licence file at the new tag read as a visitor reads, no credential: data/b864_readback.txt
  +  join        the whole: data/b864_readmes.txt
  @@ -23,1 +23,1 @@
  -  python -X utf8 -u tools/b863_readmes.py search|dry|stands|names|place N|readback|join
  +  python -X utf8 -u tools/b864_readmes.py search|dry|stands|names|place N|readback|join
  @@ -47,2 +47,2 @@
  -ACT = 'b863'
  -RULING = '(R473)'
  +ACT = 'b864'
  +RULING = '(R474)'
  @@ -50,2 +50,2 @@
  -PATHS = ('README.md',)   # ### b863 (R473)(17)(c), (15): one commit whose diff holds README.md and no other path; LICENSE STANDS
  -WORDS = 'The opening of the README, by the ruling (R473)'
  +PATHS = ('README.md',)   # ### b864 (R474)(17)(c), (15): one commit whose diff holds README.md and no other path; LICENSE STANDS
  +WORDS = 'The opening of the README, by the ruling (R474)'
  @@ -55,1 +55,1 @@
  -AHEAD_OK = re.compile(r'^(README|LICEN[CS]E|COPYING|NOTES?|AGENTS)(\.[A-Za-z0-9]+)?$', re.I)   # ### b863 (R473)(2)(hw), (17)(a): AGENTS.md a file of notes
  +AHEAD_OK = re.compile(r'^(README|LICEN[CS]E|COPYING|NOTES?|AGENTS)(\.[A-Za-z0-9]+)?$', re.I)   # ### b864 (R474)(2)(hw), (17)(a): AGENTS.md a file of notes
  @@ -88,1 +88,1 @@
  -    src = rd('b862_openings.md')   # ### b863: SIDE-cosmo`s opening is its block of data/b862_openings.md as b862 banked it
  +    src = rd('b863_openings.md')   # ### b864: SIDE-cosmo`s opening is its block of data/b863_openings.md as b863 banked it
  @@ -110,1 +110,1 @@
  -REPOS = ('SIDE-cosmo',)   # ### b863 (R473)(2)(hw): the repository list of SIDE-cosmo only; every other name refused
  +REPOS = ('SIDE-cosmo',)   # ### b864 (R474)(2)(hw): the repository list of SIDE-cosmo only; every other name refused
  @@ -187,1 +187,1 @@
  -    import b863_address_scan as AS
  +    import b864_address_scan as AS
  @@ -195,1 +195,1 @@
  -    import b863_address_scan as AS
  +    import b864_address_scan as AS
  @@ -246,1 +246,1 @@
  -B862_HEAD = {r['repo']: r.get('head') for r in json.loads(rd('b862_stands.json'))['rows']}   # ### b863: the head b862 read for each kernel
  +B862_HEAD = {r['repo']: r.get('head') for r in json.loads(rd('b863_stands.json'))['rows']}   # ### b864: the head b863 read for each kernel
  @@ -295,1 +295,1 @@
  -        s['cause'] = 'THE HEAD NOT AS b862 READ IT (%s)' % (B862_HEAD.get(k) or 'NONE')[:12]
  +        s['cause'] = 'THE HEAD NOT AS b863 READ IT (%s)' % (B862_HEAD.get(k) or 'NONE')[:12]
  @@ -307,1 +307,1 @@
  -    L = ['%s -- %s(17)(a): WHAT STANDS, READ BEFORE ANYTHING IS WRITTEN, ONE ROW A KERNEL IN THE ORDER OF THE OPENINGS FILE (tools/b863_readmes.py stands, %s)' % (ACT, RULING, now()), '',
  +    L = ['%s -- %s(17)(a): WHAT STANDS, READ BEFORE ANYTHING IS WRITTEN, ONE ROW A KERNEL IN THE ORDER OF THE OPENINGS FILE (tools/b864_readmes.py stands, %s)' % (ACT, RULING, now()), '',
  @@ -332,2 +332,2 @@
  -    write_bank('b863_stands.txt', NL.join(L) + NL)
  -    write_json('b863_stands.json', dict(at=now(), rows=rows))
  +    write_bank('b864_stands.txt', NL.join(L) + NL)
  +    write_json('b864_stands.json', dict(at=now(), rows=rows))
  @@ -477,1 +477,1 @@
  -    planted, _ = read_cite(b['repo'], b['written'], dict(c, name=c['name'] + '_planted_b863'), paths, '')
  +    planted, _ = read_cite(b['repo'], b['written'], dict(c, name=c['name'] + '_planted_b864'), paths, '')
  @@ -482,1 +482,1 @@
  -    L = ['%s -- %s(17)(b): EACH NAME AN OPENING CITES, READ AT THE WRITTEN TAG (tools/b863_readmes.py names, %s)' % (ACT, RULING, now()), '',
  +    L = ['%s -- %s(17)(b): EACH NAME AN OPENING CITES, READ AT THE WRITTEN TAG (tools/b864_readmes.py names, %s)' % (ACT, RULING, now()), '',
  @@ -519,2 +519,2 @@
  -    write_bank('b863_names.txt', NL.join(L) + NL)
  -    write_json('b863_names.json', dict(at=now(), rows=rows))
  +    write_bank('b864_names.txt', NL.join(L) + NL)
  +    write_json('b864_names.json', dict(at=now(), rows=rows))
  @@ -755,2 +755,2 @@
  -    st = {r['repo']: r for r in json.loads(rd('b863_stands.json'))['rows']}
  -    nm = {r['repo']: r for r in json.loads(rd('b863_names.json'))['rows']}
  +    st = {r['repo']: r for r in json.loads(rd('b864_stands.json'))['rows']}
  +    nm = {r['repo']: r for r in json.loads(rd('b864_names.json'))['rows']}
  @@ -759,1 +759,1 @@
  -    L = ['%s -- %s(17)(c): THE COMMIT AND THE TAG, PART %d OF 1, KERNEL %d TO %d OF THE REPOSITORY LIST (tools/b863_readmes.py place %d, %s)' % (
  +    L = ['%s -- %s(17)(c): THE COMMIT AND THE TAG, PART %d OF 1, KERNEL %d TO %d OF THE REPOSITORY LIST (tools/b864_readmes.py place %d, %s)' % (
  @@ -854,2 +854,2 @@
  -    write_bank('b863_commits_%d.txt' % part, NL.join(L) + NL)
  -    write_json('b863_commits_%d.json' % part, dict(at=now(), part=part, rows=rows))
  +    write_bank('b864_commits_%d.txt' % part, NL.join(L) + NL)
  +    write_json('b864_commits_%d.json' % part, dict(at=now(), part=part, rows=rows))
  @@ -873,1 +873,1 @@
  -        f = os.path.join(D, 'b863_commits_%d.json' % p)
  +        f = os.path.join(D, 'b864_commits_%d.json' % p)
  @@ -875,3 +875,3 @@
  -            rows += json.loads(rd('b863_commits_%d.json' % p))['rows']
  -    st = {r['repo']: r for r in json.loads(rd('b863_stands.json'))['rows']}
  -    L = ['%s -- %s(17)(d): THE READ BACK, AS A VISITOR READS, NOTHING OF THE SEAT`S SENT BUT THE REQUEST (tools/b863_readmes.py readback, %s)' % (ACT, RULING, now()), '',
  +            rows += json.loads(rd('b864_commits_%d.json' % p))['rows']
  +    st = {r['repo']: r for r in json.loads(rd('b864_stands.json'))['rows']}
  +    L = ['%s -- %s(17)(d): THE READ BACK, AS A VISITOR READS, NOTHING OF THE SEAT`S SENT BUT THE REQUEST (tools/b864_readmes.py readback, %s)' % (ACT, RULING, now()), '',
  @@ -916,1 +916,1 @@
  -    write_bank('b863_readback.txt', NL.join(L) + NL)
  +    write_bank('b864_readback.txt', NL.join(L) + NL)
  @@ -920,2 +920,2 @@
  -    parts = ['b863_stands.txt', 'b863_names.txt', 'b863_commits_1.txt', 'b863_readback.txt']
  -    L = ['%s -- %s(17): THE OPENINGS AND THE LICENCE FILES, THE WHOLE: THE BANKS OF (17)(a) TO (d) JOINED BY THEIR FOOTERS (tools/b863_readmes.py join, %s)' % (ACT, RULING, now()), '']
  +    parts = ['b864_stands.txt', 'b864_names.txt', 'b864_commits_1.txt', 'b864_readback.txt']
  +    L = ['%s -- %s(17): THE OPENINGS AND THE LICENCE FILES, THE WHOLE: THE BANKS OF (17)(a) TO (d) JOINED BY THEIR FOOTERS (tools/b864_readmes.py join, %s)' % (ACT, RULING, now()), '']
  @@ -930,1 +930,1 @@
  -        rows += json.loads(rd('b863_commits_%d.json' % p))['rows']
  +        rows += json.loads(rd('b864_commits_%d.json' % p))['rows']
  @@ -938,1 +938,1 @@
  -    write_bank('b863_readmes.txt', NL.join(L) + NL)
  +    write_bank('b864_readmes.txt', NL.join(L) + NL)
  @@ -976,1 +976,1 @@
  -    L = ['%s -- %s(2)(ht): THE SEARCH OF THE READMEs TOOL BY ITS SYNTAX TREE, BEFORE ITS RUN (%s ; tools/b863_readmes.py search ; the tool`s sha256 %s)' % (
  +    L = ['%s -- %s(2)(ht): THE SEARCH OF THE READMEs TOOL BY ITS SYNTAX TREE, BEFORE ITS RUN (%s ; tools/b864_readmes.py search ; the tool`s sha256 %s)' % (
  @@ -1053,1 +1053,1 @@
  -        write_bank(sys.argv[2] if len(sys.argv) > 2 and re.match(r'^b863_readmes_search_\d\.txt$', sys.argv[2]) else 'b863_readmes_search.txt', t)
  +        write_bank(sys.argv[2] if len(sys.argv) > 2 and re.match(r'^b864_readmes_search_\d\.txt$', sys.argv[2]) else 'b864_readmes_search.txt', t)
  @@ -1067,1 +1067,1 @@
  -        sys.exit('usage: b863_readmes.py search|dry|stands|names|place N|readback|join')
  +        sys.exit('usage: b864_readmes.py search|dry|stands|names|place N|readback|join')

### ### **CARRIED tools/b864_readmes.py ; LINES 1068 ; CHANGED 44 ; SHIFTED 8 (WRITTEN BY --shifted) ; CITES OF AN ABSENT BANK 0**
