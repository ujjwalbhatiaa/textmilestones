# textmilestones

A dependency-free Python tool that locates word-count milestones in a plain-text draft. Set `--step 500` to see the line at which each 500-word block ends. This can help find rough breakpoints in a long draft without modifying the file.

```sh
python3 textmilestones.py draft.txt --step 500
python3 -m unittest -v
```

Each output row is `word count<TAB>line number`, starting at line 1. A line can appear more than once if it crosses several milestones. The tool reads UTF-8. Blank lines count toward line numbers. Words are runs of Unicode alphanumeric characters, with internal straight or curly apostrophes kept in the word. Hyphens and underscores split words. This is a simple counting rule, not language-specific tokenization.
