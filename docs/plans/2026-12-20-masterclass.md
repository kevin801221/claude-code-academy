# Code review practice from Claude Code Masterclass

**Goal** Let a student find a missed bug and decide whether a new review rule is worth keeping.

**Design** Use one fictional enrollment incident across three short lessons in review.html. Connect the Dec 20 Eval Builder article, the Sep 9 intent.md workflow and the Oct 21 hook failure update to official documentation. Keep all sample data local and explicitly synthetic. Use the existing static HTML, CSS, browser JavaScript, theme and global search. No model calls or changes to stored progress.

## Implementation and checks

1. Start with the site checker and a browser test for the new routes, duplicate submission, recall and noise calculations, failure policy, clipboard, keyboard and narrow screens. Confirm the missing lesson fails before writing it.
2. Build review.html with direct links to the exercise, intent and hooks. Provide the local setup, cost and feature limits, a rule, interview prompt, isolated hook example and original sources. Test preset changes and reset behavior.
3. Connect the home page, demos.html, reference.html, exam.html, search-index.js, sitemap.xml and README.md. Preserve old hashes and the 20-question exam. Test the new questions and their review links, direct entry and offline navigation.
4. Run python3 scripts/check_site.py and git diff --check, inspect mobile and desktop in both themes and verify the public source links. Review the diff, verify the repository, SSH identity and upstream head, then publish via the existing main branch. Compare live HTML and search data with the commit.
