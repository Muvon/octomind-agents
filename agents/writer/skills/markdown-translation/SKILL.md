---
name: markdown-translation
title: "Markdown Translation: Keep name.xx.md Files in Sync"
description: "Translate Markdown documentation in a Git repo, check each name.xx.md against its source line by line, and find translations that went stale."
license: Apache-2.0
compatibility: "Requires: bash 3.2+, git and awk. macOS, Linux, or Git Bash on Windows."
capabilities: shell
rules:
  - match((?i)\b(translat\w*|locali[sz]\w*)\b) match((?i)(\.mdx?\b|\bmarkdown\b|\breadme\b|\b(docs|documentation)\b))
  - match((?i)\b(translat\w*|locali[sz]\w*)\b) match((?i)\b(stale|outdated|out of (date|sync)|in sync|sync|drift\w*|behind|align\w*|missing|track\w*)\b)
  - match((?i)\b[\w-]+\.[a-z]{2}(-[a-z]{2,4})?\.md\b) match((?i)\b(sync|stale|outdated|update|align\w*|match\w*|missing|check|lint|compare)\b)
  - semantic(check that our translated markdown files still match the English originals, 0.72)
  - semantic(update the translated docs after the source page changed, 0.72)
---

## Overview

A repository keeps each translation next to its source: `guide.md` is the original, `guide.de.md` and `guide.pt-BR.md` are its translations. Use this procedure to add a translation, update one after the source changed, or put existing translations under control. The result is a set of files that line up with their sources, plus a record of the source version each one was made from.

This covers the files and their tracking. Meaning, terminology, register and native fluency still need the usual translation review.

## Mental model

Three separate questions, each with its own answer:

| Question | Answered by |
|---|---|
| Is anything lost or broken? | `check`: a script compares structure, code and links |
| Is it based on the current source? | `status`: the recorded source version against the file on disk |
| Does it say the same thing, well? | Reading both files side by side |

A fluent translation can still lose a paragraph or a link. In a 2025 study of 50 READMEs translated from English to German by two models, quality scores were above 94%, yet manual review found damaged code, URLs or formatting in 16% of one model's files and 50% of the other's. So run the script on every file, and never take its pass as proof of meaning.

## Rules

### File layout

- One source, one file per language, same directory, same base name. The suffix is a BCP 47 tag: `de`, `pt-BR`, `zh-Hans`. Follow the suffixes the repository already uses.
- The body of a translation has the same lines as the source: line 40 of the body translates line 40 of the source body. Blank lines, list items, table rows and code lines stay in place. This makes a source diff point at the exact lines to change, and lets a reviewer read two files side by side.
- Write each paragraph on one line. Do not split or merge lines for length.
- Front matter may have extra keys in a translation, such as a machine-translation flag, so only bodies are compared.
- In a hard-wrapped repository, paragraphs cannot break at the same words in two languages. Keep the repository's wrapping and pass `--wrapped` to `check` and `stamp`, which then compare paragraph by paragraph. Reflowing the sources to one line per paragraph is a separate change for the user to decide.

### What changes and what stays

| Element | In the translation |
|---|---|
| Prose, headings, link text, image alt text, table text | Translate |
| Front matter | Translate reader-facing values such as title and description; keep keys, dates, slugs and flags |
| Code blocks and code spans | Keep. Comments may be translated. Sample prose in a `text` or `markdown` block may be translated |
| Links to other pages | Point to the same-language file when it exists (`faq.md` becomes `faq.de.md`), otherwise to the source |
| Links to a heading | Use the anchor the site really generates. GitHub derives it from the heading text, so `#set-up` breaks once the heading is translated. Where the renderer supports explicit heading ids, keep the source id |
| External links, image paths, placeholders, HTML tags | Keep |
| Facts, numbers, names, versions | Keep the value; format it for the locale |

Do not add explanations, or fix the source inside a translation. If the source is wrong, report it and change the source first.

### The script

The bundled `scripts/md-i18n.sh` does the mechanical work. Run it from inside the repository; paths can be a source, a translation or a directory.

| Command | Use |
|---|---|
| `md-i18n.sh check docs` | Compare translations with their sources; exit 1 on errors |
| `md-i18n.sh status --langs de,ru docs` | List stale, untracked, missing and orphan translations |
| `md-i18n.sh diff docs/guide.de.md` | Show what changed in the source since that translation was stamped |
| `md-i18n.sh stamp docs/guide.de.md` | Record that the translation matches the current source |

A structure error hides everything after it in that file: fix the first one and run `check` again. Warnings need a decision, not always an edit: a product list or a citation can be identical in both languages.

`stamp` writes `translations.lock` at the repository root: one line per translation with the Git blob id of its source. The id depends on the content only, so the source, the translation and the lock file can go in one commit, and rebases do not break it. `stamp` refuses a file that fails `check`. Leave the changes uncommitted unless the user asked for a commit.

### Add a translation

1. Read the source completely, then the language notes (below) and one or two existing translations in that language for terms and register.
2. Translate into the new file, line for line. For a long file work section by section, always ending on a complete section.
3. Run `check` on the file and fix the errors.
4. Read the translation against the source for meaning, then alone for fluency.
5. Run `stamp` on the file.

### Update after a source change

1. `status` lists the stale files; `diff` shows the source change behind each one.
2. Change only the lines the diff touches. Keep every other line exactly as it is, even where you would word it differently: earlier corrections live there, and a small diff is one a reviewer can read.
3. Apply additions, removals and changed facts in every language, or leave the others stale and say so.
4. Run `check`, read the changed lines against the source, then `stamp` only those files.

A source edit with no effect on meaning, such as a typo fix, still makes translations stale. Confirm from the diff that nothing needs changing, then stamp. Never stamp a file to silence `status` without reading its diff.

### Adopt an existing repository

1. Run `check` and fix or list what it finds. Expect real losses here.
2. Run `stamp --from-history .`. For each translation without a record it stores the source as it was when the translation was last committed, so `diff` works from the first day. This is an estimate: a translation committed with a half-finished update looks current.
3. Run `status` and work through the stale files, the most-read pages first.

### Keep it working

When the user wants the checks in the project, copy `md-i18n.sh` into the repository's scripts directory, so that contributors and CI run the same file. Then:

- Make `check` a required CI step: a broken translation should not merge.
- Run `status` as a report, not a gate. Otherwise nobody can fix the source without speaking every language.
- Add two lines to the contributor guide: where translations live, and which commands to run.

Keep short language notes in the repository when corrections start to repeat: for each language the form of address, agreed terms, terms left in English, and wordings a reviewer rejected with the replacement. When a reviewer corrects a term, add it to the notes and search the other files in that language for the rejected wording. Create the notes file only with the user's agreement.

## Examples

Source line changed from `Wait 10 seconds.` to `Wait 30 seconds.`:

- Bad: translate the page again from the start. The diff has 80 lines, and last month's corrections are gone.
- Good: change `Warten Sie 10 Sekunden.` to `Warten Sie 30 Sekunden.`, run `check`, stamp that file.

`check` reports `expected paragraph, found heading` at line 79, and the file is two lines shorter than its source:

- Bad: add two blank lines so the count matches.
- Good: open the source at the reported line, translate the missing paragraph, run `check` again.

## Checklist

- [ ] `check` passes for every changed file; each remaining warning was looked at.
- [ ] Changed lines were read against the source for meaning, numbers and negation.
- [ ] Untouched lines are unchanged in the diff.
- [ ] Only files that were brought up to date were stamped; the report mentions that `translations.lock` belongs to the same change.
- [ ] The report names languages still stale or missing, and says whether a native speaker reviewed the text.
