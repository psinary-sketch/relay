b863 -- THE CARRY BY DIFF (data/b709_rules.txt row (1)): tools/b862_readmes.py -> tools/b863_readmes.py (2026-12-29T06:10:40Z)

### the previous act`s tool carried by the act names` substitution alone (b862 -> b863, b861 -> b862, R472 -> R473, R471 -> R472); 1061 lines, 39 lines changed by the substitution; the seat reads
### the carried tool through the spans the previous act`s banks name for it (below) and this diff, by offset and limit, not whole.
### THE SPANS data/b862_tool_repairs.txt AND data/b862_repairdiff_readmes.txt NAME FOR THIS TOOL (the bank`s line ; the row or hunk header):
  NONE: no repair of this tool at b862; the seat reads this diff`s hunks alone

### CITES SHIFTED TO A BANK ABSENT FROM THE TREE (v1.35.1, b755 (n)), each read against the act before any write: 0

### CITES THE SHIFT MOVED BY A LINE OR A LETTER (v1.38.11, (R374)(5) [K2]), OWN where onto this act`s own ferry or rows, each read against this act`s ruling before any run: 0 (OWN 0)

### THE DIFF OF THE SUBSTITUTION, FROM autojunk=False OPCODES:
  --- tools/b862_readmes.py
  +++ tools/b863_readmes.py
  @@ -1,2 +1,2 @@
  -"""b862 (R472)(2)(ht) and (17): THE READMEs TOOL. The opening of each kernel's README and the licence file, one commit of two paths and
  -one next tag in each of the eighteen kernels of the openings file (data/b862_openings.md), one kernel after another in the file's order.
  +"""b863 (R473)(2)(ht) and (17): THE READMEs TOOL. The opening of each kernel's README and the licence file, one commit of two paths and
  +one next tag in each of the eighteen kernels of the openings file (data/b863_openings.md), one kernel after another in the file's order.
  @@ -5,1 +5,1 @@
  -  search      the search of this tool by its syntax tree, before its run ((2)(ht)): data/b862_readmes_search.txt
  +  search      the search of this tool by its syntax tree, before its run ((2)(ht)): data/b863_readmes_search.txt
  @@ -8,2 +8,2 @@
  -  stands      (17)(a): what stands, read before anything is written: data/b862_stands.txt and .json
  -  names       (17)(b): each name an opening cites, read at the written tag, with its positive control: data/b862_names.txt and .json
  +  stands      (17)(a): what stands, read before anything is written: data/b863_stands.txt and .json
  +  names       (17)(b): each name an opening cites, read at the written tag, with its positive control: data/b863_names.txt and .json
  @@ -11,3 +11,3 @@
  -              set, one commit of the two paths, one push with no force, the annotated tag cut at it and pushed: data/b862_commits_N.txt
  -  readback    (17)(d): each README and licence file at the new tag read as a visitor reads, no credential: data/b862_readback.txt
  -  join        the whole: data/b862_readmes.txt
  +              set, one commit of the two paths, one push with no force, the annotated tag cut at it and pushed: data/b863_commits_N.txt
  +  readback    (17)(d): each README and licence file at the new tag read as a visitor reads, no credential: data/b863_readback.txt
  +  join        the whole: data/b863_readmes.txt
  @@ -23,1 +23,1 @@
  -  python -X utf8 -u tools/b862_readmes.py search|dry|stands|names|place N|readback|join
  +  python -X utf8 -u tools/b863_readmes.py search|dry|stands|names|place N|readback|join
  @@ -47,2 +47,2 @@
  -ACT = 'b862'
  -RULING = '(R472)'
  +ACT = 'b863'
  +RULING = '(R473)'
  @@ -51,1 +51,1 @@
  -WORDS = 'The opening of the README and the licence file, by the ruling (R472)'
  +WORDS = 'The opening of the README and the licence file, by the ruling (R473)'
  @@ -88,1 +88,1 @@
  -    src = rd('b862_openings.md')
  +    src = rd('b863_openings.md')
  @@ -184,1 +184,1 @@
  -    import b862_address_scan as AS
  +    import b863_address_scan as AS
  @@ -192,1 +192,1 @@
  -    import b862_address_scan as AS
  +    import b863_address_scan as AS
  @@ -300,1 +300,1 @@
  -    L = ['%s -- %s(17)(a): WHAT STANDS, READ BEFORE ANYTHING IS WRITTEN, ONE ROW A KERNEL IN THE ORDER OF THE OPENINGS FILE (tools/b862_readmes.py stands, %s)' % (ACT, RULING, now()), '',
  +    L = ['%s -- %s(17)(a): WHAT STANDS, READ BEFORE ANYTHING IS WRITTEN, ONE ROW A KERNEL IN THE ORDER OF THE OPENINGS FILE (tools/b863_readmes.py stands, %s)' % (ACT, RULING, now()), '',
  @@ -325,2 +325,2 @@
  -    write_bank('b862_stands.txt', NL.join(L) + NL)
  -    write_json('b862_stands.json', dict(at=now(), rows=rows))
  +    write_bank('b863_stands.txt', NL.join(L) + NL)
  +    write_json('b863_stands.json', dict(at=now(), rows=rows))
  @@ -470,1 +470,1 @@
  -    planted, _ = read_cite(b['repo'], b['written'], dict(c, name=c['name'] + '_planted_b862'), paths, '')
  +    planted, _ = read_cite(b['repo'], b['written'], dict(c, name=c['name'] + '_planted_b863'), paths, '')
  @@ -475,1 +475,1 @@
  -    L = ['%s -- %s(17)(b): EACH NAME AN OPENING CITES, READ AT THE WRITTEN TAG (tools/b862_readmes.py names, %s)' % (ACT, RULING, now()), '',
  +    L = ['%s -- %s(17)(b): EACH NAME AN OPENING CITES, READ AT THE WRITTEN TAG (tools/b863_readmes.py names, %s)' % (ACT, RULING, now()), '',
  @@ -512,2 +512,2 @@
  -    write_bank('b862_names.txt', NL.join(L) + NL)
  -    write_json('b862_names.json', dict(at=now(), rows=rows))
  +    write_bank('b863_names.txt', NL.join(L) + NL)
  +    write_json('b863_names.json', dict(at=now(), rows=rows))
  @@ -748,2 +748,2 @@
  -    st = {r['repo']: r for r in json.loads(rd('b862_stands.json'))['rows']}
  -    nm = {r['repo']: r for r in json.loads(rd('b862_names.json'))['rows']}
  +    st = {r['repo']: r for r in json.loads(rd('b863_stands.json'))['rows']}
  +    nm = {r['repo']: r for r in json.loads(rd('b863_names.json'))['rows']}
  @@ -752,1 +752,1 @@
  -    L = ['%s -- %s(17)(c): THE COMMITS AND THE TAGS, PART %d OF 3, KERNELS %d TO %d IN THE ORDER OF THE OPENINGS FILE (tools/b862_readmes.py place %d, %s)' % (
  +    L = ['%s -- %s(17)(c): THE COMMITS AND THE TAGS, PART %d OF 3, KERNELS %d TO %d IN THE ORDER OF THE OPENINGS FILE (tools/b863_readmes.py place %d, %s)' % (
  @@ -847,2 +847,2 @@
  -    write_bank('b862_commits_%d.txt' % part, NL.join(L) + NL)
  -    write_json('b862_commits_%d.json' % part, dict(at=now(), part=part, rows=rows))
  +    write_bank('b863_commits_%d.txt' % part, NL.join(L) + NL)
  +    write_json('b863_commits_%d.json' % part, dict(at=now(), part=part, rows=rows))
  @@ -866,1 +866,1 @@
  -        f = os.path.join(D, 'b862_commits_%d.json' % p)
  +        f = os.path.join(D, 'b863_commits_%d.json' % p)
  @@ -868,3 +868,3 @@
  -            rows += json.loads(rd('b862_commits_%d.json' % p))['rows']
  -    st = {r['repo']: r for r in json.loads(rd('b862_stands.json'))['rows']}
  -    L = ['%s -- %s(17)(d): THE READ BACK, AS A VISITOR READS, NOTHING OF THE SEAT`S SENT BUT THE REQUEST (tools/b862_readmes.py readback, %s)' % (ACT, RULING, now()), '',
  +            rows += json.loads(rd('b863_commits_%d.json' % p))['rows']
  +    st = {r['repo']: r for r in json.loads(rd('b863_stands.json'))['rows']}
  +    L = ['%s -- %s(17)(d): THE READ BACK, AS A VISITOR READS, NOTHING OF THE SEAT`S SENT BUT THE REQUEST (tools/b863_readmes.py readback, %s)' % (ACT, RULING, now()), '',
  @@ -909,1 +909,1 @@
  -    write_bank('b862_readback.txt', NL.join(L) + NL)
  +    write_bank('b863_readback.txt', NL.join(L) + NL)
  @@ -913,2 +913,2 @@
  -    parts = ['b862_stands.txt', 'b862_names.txt', 'b862_commits_1.txt', 'b862_commits_2.txt', 'b862_commits_3.txt', 'b862_readback.txt']
  -    L = ['%s -- %s(17): THE OPENINGS AND THE LICENCE FILES, THE WHOLE: THE BANKS OF (17)(a) TO (d) JOINED BY THEIR FOOTERS (tools/b862_readmes.py join, %s)' % (ACT, RULING, now()), '']
  +    parts = ['b863_stands.txt', 'b863_names.txt', 'b863_commits_1.txt', 'b863_commits_2.txt', 'b863_commits_3.txt', 'b863_readback.txt']
  +    L = ['%s -- %s(17): THE OPENINGS AND THE LICENCE FILES, THE WHOLE: THE BANKS OF (17)(a) TO (d) JOINED BY THEIR FOOTERS (tools/b863_readmes.py join, %s)' % (ACT, RULING, now()), '']
  @@ -923,1 +923,1 @@
  -        rows += json.loads(rd('b862_commits_%d.json' % p))['rows']
  +        rows += json.loads(rd('b863_commits_%d.json' % p))['rows']
  @@ -931,1 +931,1 @@
  -    write_bank('b862_readmes.txt', NL.join(L) + NL)
  +    write_bank('b863_readmes.txt', NL.join(L) + NL)
  @@ -969,1 +969,1 @@
  -    L = ['%s -- %s(2)(ht): THE SEARCH OF THE READMEs TOOL BY ITS SYNTAX TREE, BEFORE ITS RUN (%s ; tools/b862_readmes.py search ; the tool`s sha256 %s)' % (
  +    L = ['%s -- %s(2)(ht): THE SEARCH OF THE READMEs TOOL BY ITS SYNTAX TREE, BEFORE ITS RUN (%s ; tools/b863_readmes.py search ; the tool`s sha256 %s)' % (
  @@ -1046,1 +1046,1 @@
  -        write_bank(sys.argv[2] if len(sys.argv) > 2 and re.match(r'^b862_readmes_search_\d\.txt$', sys.argv[2]) else 'b862_readmes_search.txt', t)
  +        write_bank(sys.argv[2] if len(sys.argv) > 2 and re.match(r'^b863_readmes_search_\d\.txt$', sys.argv[2]) else 'b863_readmes_search.txt', t)
  @@ -1060,1 +1060,1 @@
  -        sys.exit('usage: b862_readmes.py search|dry|stands|names|place N|readback|join')
  +        sys.exit('usage: b863_readmes.py search|dry|stands|names|place N|readback|join')

### ### **CARRIED tools/b863_readmes.py ; LINES 1061 ; CHANGED BY THE SUBSTITUTION 39 ; REPAIR SPANS AT b862 0 ; THE SEAT READS THE SPANS, NOT THE WHOLE.**
