b863 -- (R473)(2)(ht): THE READMEs TOOL`S DRY RUN: FOR EACH KERNEL THE COMMIT AND THE TAG, NOTHING WRITTEN (2026-12-29T06:23:44Z)
  CALL (DRY, NOT SENT): git -C <the clones>\SIDE-cosmo hash-object --stdin
  CALL (DRY, NOT SENT): git -C <the clones>\SIDE-cosmo mktree
  CALL (DRY, NOT SENT): git -C <the clones>\SIDE-cosmo commit-tree <tree> -p a1847d66f35e -m "The opening of the README, by the ruling (R473)"
  CALL (DRY, NOT SENT): git -C <the clones>\SIDE-cosmo push origin <commit>:refs/heads/main
  CALL (DRY, NOT SENT): git -C <the clones>\SIDE-cosmo tag -a v0.3.2 <commit> -m "The opening of the README, by the ruling (R473)"
  CALL (DRY, NOT SENT): git -C <the clones>\SIDE-cosmo push origin refs/tags/v0.3.2
## 01 SIDE-cosmo
  the commit, on the default branch`s head a1847d66f35e, its paths ['README.md'], its words "The opening of the README, by the ruling (R473)"
  README.md: the opening, 15 lines (the scan of the opening: NO HIT) ; then a blank line, "## Build and history", a blank line and the present text
    the present README: 65 lines, its title line dropped, the rest kept from its line 2 (a blank line) to its end
    the change of the head line: NONE
    the composed README: 3226 bytes, sha256 151ca009b24a05a9
  LICENSE: STANDING ; the same bytes as SIDE-cosmo`s
  the tag v0.3.2, annotated, its words the same, cut at the commit and pushed
  (the remote`s head a1847d66f35e ; the clone`s fetched branch a1847d66f35e: EQUAL)
### ### **THE DRY RUN: WRITING CALLS PRINTED 6, SENT 0 ; READS SENT 7 (ls-remote, rev-parse, cat-file, ls-tree) ; NO OBJECT, NO REF AND NO BANK WRITTEN.**
