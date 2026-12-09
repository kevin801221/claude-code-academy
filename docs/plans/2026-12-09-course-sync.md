# Student course resources update

**Goal:** Connect the existing interactive academy to the current public student examples and downloadable kit, with practical prompts and verifiable outcomes.

**Architecture:** Keep the buildless HTML site and existing theme, learning-progress keys, demos and global search. Add one static, progressively enhanced `labs.html` page. Provide source links and repo-relative paths, then enhance with filtering, expandable instructions and prompt copying. Do not add accounts, frameworks or external services.

**Tech Stack:** HTML, CSS, vanilla JavaScript, Python standard-library checks, GitHub Pages.

## Implementation
1. Verify public student-kit download and exact README paths. Keep full autosearch-PRD and private ML source private; publish only already-public student lab links.
2. Add labs.html: download setup; five classroom questions; two extensions; Graphify, WorkshopFlow and AgenticRAG. Each lab gives prerequisites, working directory, steps, copyable prompt, outcome and relevant limitation.
3. Add a home-page lab resource section and contextual links from Memory, Agent Teams, demos and workflows. Add a footer link site-wide and update search-index.js, sitemap.xml and README.
4. Run repository integrity/JavaScript checks and validate source/download links. Test browser deep links, filters, copying and search; inspect narrow and wide layouts.
5. Review the diff, preserve existing progress and interactive content, update main through the verified personal SSH identity, then check the existing GitHub Pages deployment and live lab page.

## Scope
This update synchronizes course examples and access paths. It does not represent a complete audit of every pre-existing reference-table entry or model-version claim.

## Verification
- python3 scripts/check_site.py
- Local browser: index to labs; direct #visio, #retrieval, #prd and project anchors; filter/search/reset; copy prompt; global search; light/dark and narrow/wide screens.
- ZIP downloads with HTTP 200 and valid ZIP structure; listed student cases are present.
- Fresh main commit and GitHub Pages success; live new-page content matches the update.

## Completed pre-publication checks (2026-12-09)
- Offline checker: 12 HTML pages, 47 JavaScript blocks/files, 1,207 local references, 618 search entries; sitemap complete. `git diff --check` passed.
- All 13 linked source handbooks returned HTTP 200. The student ZIP downloaded successfully (12,680,486 bytes, 2,915 entries) and passed its ZIP CRC check.
- Browser checks passed for home-page entry cards, case filtering/search/reset, direct links, prompt copying, and global search. The same-fragment keyboard regression was fixed and retested: hidden Visio case → search → Enter restores all cases, opens Visio, and focuses its summary.
- Desktop and 390px mobile layouts were inspected in light/dark themes; no page-level horizontal overflow or browser console errors were observed.
- Independent review confirmed existing-page scripts were unchanged. Commands and expected outcomes were checked against public source materials; the ten labs were not all re-executed during this website update.
