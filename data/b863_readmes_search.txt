b863 -- (R473)(2)(ht): THE SEARCH OF THE READMEs TOOL BY ITS SYNTAX TREE, BEFORE ITS RUN (2026-12-29T06:18:52Z ; tools/b863_readmes.py search ; the tool`s sha256 b4cb2869e17a2ee3)

## THE PLACES A COMMAND IS SENT: 1
  :140 in call() subprocess.run, its list built by its caller
## THE CALLS THROUGH call() AND git() AND gtext(), EACH BY ITS LITERAL WORDS
  :145 in git() the pass-through of git()
  :150 in gtext() the pass-through of gtext()
  :155 in blob() git cat-file ; its literal words ['<Name>', 'cat-file', 'blob', '<BinOp>'] ; AS WANTED
  :203 in remote_refs() git ls-remote ; its literal words ['<Name>', 'ls-remote', 'origin'] ; AS WANTED
  :219 in listing() gh repo list ; its literal words ['gh', 'repo', 'list', '<Name>', '--limit', '400', '--json', 'name,visibility,defaultBranchRef'] ; AS WANTED
  :251 in stand_of() git fetch ; its literal words ['<Name>', 'fetch', 'origin'] ; AS WANTED
  :268 in stand_of() git rev-parse ; its literal words ['<Name>', 'rev-parse', '<BinOp>'] ; AS WANTED
  :271 in stand_of() git rev-parse ; its literal words ['<Name>', 'rev-parse', '-q', '--verify', '<BinOp>'] ; AS WANTED
  :462 in names_of() git ls-tree ; its literal words ['<Name>', 'ls-tree', '-r', '--name-only', '<Subscript>'] ; AS WANTED
  :713 in make_commit() git ls-tree ; its literal words ['<Name>', 'ls-tree', '<Subscript>'] ; AS WANTED
  :724 in make_commit() git mktree ; its literal words ['<Name>', 'mktree'] ; AS WANTED
  :728 in make_commit() git commit-tree ; its literal words ['git', '-C', '<Call>', '-c', '<BinOp>', '-c', '<BinOp>', 'commit-tree', '<Name>', '-p', '<Subscript>', '-m', '<Name>'] ; AS WANTED
  :733 in make_commit() git diff-tree ; its literal words ['<Name>', 'diff-tree', '--no-commit-id', '--name-only', '-r', '<Subscript>', '<Name>'] ; AS WANTED
  :745 in prior() git log ; its literal words ['<Name>', 'log', '-1', '--format=%P%n%B', '<Name>'] ; AS WANTED
  :275 in stand_of() git rev-list ; its literal words ['<Name>', 'rev-list', '--count', '<BinOp>'] ; AS WANTED
  :277 in stand_of() git merge-base ; its literal words ['<Name>', 'merge-base', '--is-ancestor', '<Name>', '<Name>'] ; AS WANTED
  :279 in stand_of() git diff ; its literal words ['<Name>', 'diff', '--name-only', '<Name>', '<Name>'] ; AS WANTED
  :540 in licence_plan() git ls-tree ; its literal words ['<Name>', 'ls-tree', '--name-only', '<Name>'] ; AS WANTED
  :681 in dry() git rev-parse ; its literal words ['<Name>', 'rev-parse', 'refs/remotes/origin/main'] ; AS WANTED
  :709 in make_commit() git hash-object ; its literal words ['<Name>', 'hash-object', '-w', '--stdin'] ; AS WANTED
  :775 in place() git fetch ; its literal words ['<Name>', 'fetch', 'origin'] ; AS WANTED
  :819 in place() git rev-parse ; its literal words ['<Name>', 'rev-parse', '-q', '--verify', '<BinOp>'] ; AS WANTED
  :691 in dry() git mktree ; its literal words ['git', '-C', '<Call>', 'mktree'] ; AS WANTED
  :692 in dry() git commit-tree ; its literal words ['git', '-C', '<Call>', 'commit-tree', '<tree>', '-p', '<Subscript>', '-m', '<Name>'] ; AS WANTED
  :693 in dry() git push ; its literal words ['git', '-C', '<Call>', 'push', 'origin', '<commit>:refs/heads/main'] ; AS WANTED
  :694 in dry() git tag ; its literal words ['git', '-C', '<Call>', 'tag', '-a', '<Subscript>', '<commit>', '-m', '<Name>'] ; AS WANTED
  :695 in dry() git push ; its literal words ['git', '-C', '<Call>', 'push', 'origin', '<BinOp>'] ; AS WANTED
  :793 in place() git diff-tree ; its literal words ['<Name>', 'diff-tree', '--no-commit-id', '--name-only', '-r', '<Subscript>', '<Name>'] ; AS WANTED
  :804 in place() git push ; its literal words ['git', '-C', '<Call>', 'push', 'origin', '<BinOp>'] ; AS WANTED
  :821 in place() git tag ; its literal words ['git', '-C', '<Call>', '-c', '<BinOp>', '-c', '<BinOp>', 'tag', '-a', '<Subscript>', '<Name>', '-m', '<Name>'] ; AS WANTED
  :825 in place() git rev-parse ; its literal words ['<Name>', 'rev-parse', '<BinOp>'] ; AS WANTED
  :833 in place() git push ; its literal words ['git', '-C', '<Call>', 'push', 'origin', '<BinOp>'] ; AS WANTED
  :690 in dry() git hash-object ; its literal words ['git', '-C', '<Call>', 'hash-object', '--stdin'] ; AS WANTED
## THE WRITES SENT, BY THEIR FUNCTION: {'commit-tree': ['make_commit'], 'hash-object': ['make_commit'], 'mktree': ['make_commit'], 'push': ['place'], 'tag': ['place']}
  the writing calls of dry(), each with send False, printed and not sent: 6
## THE VISITOR`S REQUESTS (urllib Request): 1, each with its headers ["{'User-Agent': UA}"] and its method ["'GET'"]

## EACH ACTION (2)(ht) FORBIDS, SEARCHED IN EVERY STRING OF THE TOOL BUT THIS SEARCH`S OWN AND THE DOCSTRINGS
  a forced push                                 0 
  a tag moved or deleted                        0 
  a branch deleted                              0 
  a release                                     0 
  a dispatch                                    0 
  a setting or a visibility                     0 
  a call to Zenodo                              0 
  a credential                                  0 
  a write to the working tree or the index      4 :888 'commit' ; :907 'commit' ; :910 'commit' ; :933 'commit'

### ### **THE SEARCH OF THE READMEs TOOL BY ITS SYNTAX TREE: COMMANDS SENT IN 1 PLACE(S) ; CALLS 31 BY KIND {'git cat-file': 1, 'git ls-remote': 1, 'gh repo list': 1, 'git fetch': 2, 'git rev-parse': 5, 'git ls-tree': 3, 'git mktree': 2, 'git commit-tree': 2, 'git diff-tree': 2, 'git log': 1, 'git rev-list': 1, 'git merge-base': 1, 'git diff': 1, 'git hash-object': 2, 'git push': 4, 'git tag': 2}, NOT AS WANTED 0 ; A STRING THAT NAMES A FORBIDDEN ACTION 4.**
