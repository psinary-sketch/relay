b864 -- (R474)(17): THE SEARCH OF THE READMEs TOOL BY ITS SYNTAX TREE, BEFORE ITS RUN (2026-12-29T18:20:00Z ; tools/b864_readmes.py search ; the tool`s sha256 b4001b2e827d1af3)

## THE PLACES A COMMAND IS SENT: 1
  :146 in call() subprocess.run
## THE CALLS THROUGH call() AND gtext(), EACH BY ITS LITERAL WORDS
  :151 in gtext() git <passed through> ; its literal words ['<passed through>'] ; AS WANTED
  :156 in blob() git cat-file ; its literal words ['cat-file', 'blob', '<BinOp>'] ; AS WANTED
  :199 in remote_refs() git ls-remote ; its literal words ['ls-remote', 'origin'] ; AS WANTED
  :249 in stand_of() git fetch ; its literal words ['fetch', 'origin'] ; AS WANTED
  :277 in stand_of() git rev-parse ; its literal words ['rev-parse', 'refs/remotes/origin/main'] ; AS WANTED
  :281 in stand_of() git rev-parse ; its literal words ['rev-parse', '-q', '--verify', '<BinOp>'] ; AS WANTED
  :402 in make_commit() git hash-object ; its literal words ['hash-object', '-w', '--stdin'] ; AS WANTED
  :406 in make_commit() git ls-tree ; its literal words ['ls-tree', '<Name>'] ; AS WANTED
  :421 in make_commit() git mktree ; its literal words ['mktree'] ; AS WANTED
  :425 in make_commit() git commit-tree ; its literal words ['-c', '<BinOp>', '-c', '<BinOp>', 'commit-tree', '<Name>', '-p', '<Name>', '-m', '<Name>'] ; AS WANTED
  :429 in make_commit() git diff-tree ; its literal words ['diff-tree', '--no-commit-id', '--name-only', '-r', '<Name>', '<Name>'] ; AS WANTED
  :441 in prior() git log ; its literal words ['log', '-1', '--format=%P%n%B', '<Name>'] ; AS WANTED
  :481 in place() git fetch ; its literal words ['fetch', 'origin'] ; AS WANTED
  :527 in place() git rev-parse ; its literal words ['rev-parse', '-q', '--verify', '<BinOp>'] ; AS WANTED
  :502 in place() git hash-object ; its literal words ['hash-object', '-w', '--stdin'] ; AS WANTED
  :503 in place() git commit-tree ; its literal words ['commit-tree', '<tree>', '-p', '<Subscript>', '-m', '<Name>'] ; AS WANTED
  :504 in place() git push ; its literal words ['push', 'origin', '<commit>:refs/heads/main'] ; AS WANTED
  :505 in place() git tag ; its literal words ['tag', '-a', '<Subscript>', '<commit>', '-m', '<Name>'] ; AS WANTED
  :506 in place() git push ; its literal words ['push', 'origin', '<BinOp>'] ; AS WANTED
  :518 in place() git push ; its literal words ['push', 'origin', '<BinOp>'] ; AS WANTED
  :529 in place() git tag ; its literal words ['-c', '<BinOp>', '-c', '<BinOp>', 'tag', '-a', '<Subscript>', '<Name>', '-m', '<Name>'] ; AS WANTED
  :534 in place() git rev-parse ; its literal words ['rev-parse', '<BinOp>'] ; AS WANTED
  :539 in place() git push ; its literal words ['push', 'origin', '<BinOp>'] ; AS WANTED

## THE FORBIDDEN WORDS: a force, a credential, Zenodo, a Lean file, a licence file or a workflow in any string of the tool, the search, the docstrings and the "no credential" phrases apart: 2 :395 '+ ' ; :394 '+ '

### ### **THE SEARCH OF THE READMEs TOOL BY ITS SYNTAX TREE: COMMANDS SENT IN 1 PLACE(S) ; CALLS 23 BY KIND {'<passed through>': 1, 'cat-file': 1, 'ls-remote': 1, 'fetch': 2, 'rev-parse': 4, 'hash-object': 2, 'ls-tree': 1, 'mktree': 1, 'commit-tree': 2, 'diff-tree': 1, 'log': 1, 'push': 4, 'tag': 2}, NOT AS WANTED 0 ; A FORBIDDEN WORD 2.**
