# Journal Summary

## Project: Recipes Vault

An Obsidian-based recipe collection with various international cuisines including Asian, Italian, Middle Eastern, Brazilian, and more. The project includes recipe markdown files, ingredient references, and equipment notes.

## Changes Log

### 2026-12-24: Merge `dev` into `main`
- A stalled merge of `dev` into `main` held **131 conflicts**. All were resolved with the `main` side, and the resolved tree is byte-identical to the commit before the merge.
- **`dev` holds no file that `main` lacks**, and `main` holds 172 that `dev` lacks. **113 conflicts were the link syntax alone**: `dev` keeps the old `[[wikilink]]` form that the 2026-12-05 conversion replaced. The other 18 were an older version of a file `main` has since improved.
- The `dev` side would have **removed the `Inventory` guard from `.gitignore` and from the Linter's `foldersToIgnore`**, and the inventory section of `README.md`. This vault is published, so the `main` side was the only safe choice.
- **The purged video blobs did not come back.** `HEAD..MERGE_HEAD` holds no blob above 5 MB and no video path, because the local `dev` was rewritten too. `.git` stays at 25 MB. `origin/dev` and `origin/v4` were not examined.
- `README.md` and `CLAUDE.md` now record the branching model: **trunk-based development with `main` as the trunk**. A short-lived branch is for a change that must not deploy half finished. `dev` is dead.
- **`v4` is the one long-lived exception and it stays.** It holds the Quartz publishing setup, Quartz 4.4.0 with 230 notes in `content/`, on a history unrelated to `main`. Never merge it into `main`. Two open points: the deploy workflow on `main` clones Quartz **v5** from upstream instead, and **local `v4` and `origin/v4` have fully diverged at 1351 commits each way** after the 2026-12-04 `filter-repo` rewrite.

### 2026-12-23: Cheese sauce with homemade sodium citrate
- New note `Cheese Sauce with Homemade Sodium Citrate.md`, from a YouTube Short by Adam Ragusea. Lemon juice and baking soda make the sodium citrate in the pan.
- The status is `draft`: the video gives no yield, no times, and no quantity for the butter and the seasoning.
- `Recipes.md` lists it in Sauces, Dressings and Aromatic Bases.

### 2026-12-05: A map of content for recipes only
- New note `Recipes.md` lists the **123 recipes** of the vault root in 13 sections, for example Breakfast, Soups, Chicken and Duck, Desserts and Baking, and Sauces, Dressings and Aromatic Bases. Each recipe is in one section only.
- **19 root notes are not in it**: guides, articles, techniques and project files, for example `Meat Temperature Guide`, `Asian Pantry Guide`, `Tenderising Mince Beef Using BiCarb Soda` and `Laoganma Crispy Chilli Oil` (a product, not a recipe).
- `index.md` and `README.md` link the new note. The MOC is maintained by hand: add each new recipe to one section.

### 2026-12-05: Standard Markdown links
- **2,646 wikilinks in 229 notes became relative Markdown links**, converted by `bin/wikilinks_to_markdown.py`. Alias links now point at the file that carries the alias. 2,622 links open a file; the other 21 point at 15 notes that never existed, as before.
- Obsidian writes Markdown links (`useMarkdownLinks`, `newLinkFormat: relative`), and so do Waypoint and obsidian.nvim. Quartz reads them with `markdownLinkResolution: relative`, set in the deploy workflow.
- The chef and shopping-assistant agents, `CLAUDE.md` and `README.md` now prescribe Markdown links. Frontmatter keeps wikilinks, because Obsidian properties need them.
- **15 inventory card links stay as alias wikilinks** until the script runs on a machine with the `Inventory` mount.

### 2026-12-04: Fix the rejected push and purge video from the history
- `git push` was rejected because `main` and `origin/main` had diverged: three remote commits (the Fresh Herb Falafel recipe and two ingredient notes) against four local ones. The LFS upload in the same command still succeeded, because LFS sends objects before git updates the ref.
- `git pull --rebase` stopped on the first replayed commit and left a detached `HEAD`, then `git rebase --abort` failed on eleven untracked files from `825395a`. Each was byte-identical to its blob, so moving them aside cleared the abort. **Likely cause: the LFS smudge filter with `filter.lfs.required=true`**, which stops a checkout part way. Signing was ruled out.
- A **merge replaced the rebase** because the two sides share no file path. One checkout instead of four, and no conflict.
- `git filter-repo` removed every `.mp4`, `.mov`, `.mkv`, `.webm`, `.m4v` and `.avi` file from all 282 commits. **Seven of them were plain git blobs, not LFS pointers**, holding 252 MB inside the history. `.git` fell from 2.0 GB to 23 MB. The 29 image attachments stay, and all 524 surviving files are byte-identical.
- **19 recipe notes embedded the videos by bare name**, as `![[Name.MP4]]`. A first search for `_attachments_` missed that form, because an Obsidian wikilink uses the shortest path. The embeds were deleted and each note keeps its `## References` credit.
- **A force push is still needed**, and `origin/dev` and `origin/v4` still carry the old history. While they exist GitHub keeps every video blob reachable, so the storage never drops and a later merge from them puts the blobs back. The remote LFS store keeps about 1.8 GB until GitHub Support purges it.

### 2026-12-04: The kitchen inventory appears in this vault
- `~/Projects/inventory` is mounted as `Inventory`, a symlink to its repository root. One copy of each card, nothing moved or copied. The root is mounted because a card links `../MOC%20-%20Kitchen.md` and `../_attachments_/manuals/...`.
- Two guards keep the cards off the public site: `Inventory` in `.gitignore`, so CI never checks it out, and `--exclude='Inventory'` in the deploy workflow's rsync. A local Quartz build follows symlinks, so leave the dead `make public` target alone.
- `Inventory` added to the Linter's `foldersToIgnore`. With `lintOnFileChange` on, `file-name-heading` and `insert-yaml-attributes` would have rewritten each card's schema.
- 9 `Equipments/` notes gained a `## Models` link, `oven.md` was written from empty, and 4 new notes cover the grinder, carbonator, microwave and meat injector. Links target card aliases, because the file names carry a nanoid.
- Ownership facts stay in the inventory repository, cooking use stays here, and links go one way only.

### 2026-11-18: Six notes from the media-ingest transcript backlog
- Triaged 81 machine transcripts held in `~/Projects/media-ingest`. Six were cooking content this vault lacks and became notes; six turned out to be recipes already here and were discarded; the rest went to the zettelkasten.
- New: `Picking Fresh Vegetables`, `Waterless Chicken Udon Soup`, `Chicken Bacon Ranch Protein Scoop`, `Cleaning Polymerised Residue From Sheet Pans`, `Chinese Umami Boosters`, and a `Vietnamese Noodle Soups Beyond Pho` stub.
- Two corrections written into the notes: the **capsicum lobe-count rule is a myth**, and the sheet-pan washing-soda paste **must not touch aluminium** — the clip carried no safety notes.
- **No note has a video embed.** The source clips were deleted rather than copied, by the user's choice. No clip gave quantities, so all six are `draft` or `stub`.

### 2026-10-18: Fix Quartz config override (wrong canonical domain)
- The deploy workflow's `sed` edits never matched Quartz v5's config (`pageTitle:` not `title:`, and unquoted values), so every deployed page advertised `quartz.jzhao.xyz` in `og:url`, `og:image`, `sitemap.xml`, and `CNAME`
- Replaced the `sed` calls with a guarded Node edit that sets `pageTitle`/`baseUrl` and disables the `cname` plugin
- Diagnosed the reported 404 separately: the vault is served under `/recipes/`, so root-level URLs hit the user site and 404

### 2026-10-18: Fix git push blocked by a 205 MB video
- GitHub rejected the push because `_attachments_/Air Fryer Gochujang Chicken.mp4` (205.15 MB) exceeded the 100 MB limit. The blob was in unpushed history only.
- Purged the blob without Git LFS. `git filter-repo` over-rewrote the history because of 85 stale `refs/replace/*` entries, so the rewrite was redone with `git filter-branch` scoped to `origin/main..main` to keep a fast-forward push.
- Removed the dangling `![[Air Fryer Gochujang Chicken.mp4]]` embed from `Air Fryer Gochujang Chicken.md`
- Pushed `52b1076..6c9a340`. `.git` shrank from 469 MB to 272 MB after gc.

### 2026-10-18: Cosori Rice Cooker manual notes
- Recovered text from the image-only `tmp/C1YckWhckOL.pdf` (Cosori 5.0-Litre rice cooker manual) using pymupdf + tesseract OCR
- Created `Equipments/Cosori/` with 14 notes: 1 index, 2 reference tables, 11 cooking-function sections from the "Cooking with your rice cooker" chapter
- Linked the new index from `Equipments/Rice Cooker.md`

### 2026-10-18: Transformed tmp/ media into vault notes
- Extracted content from 5 MP4 videos (whisper-cli transcription + tesseract OCR of frames) and 2 JPGs (tesseract OCR)
- Created 6 notes: 5 recipes (Fuet Tartare, Air Fryer Gochujang Chicken, Vietnamese Grilled Chicken Rice Bowl, Hash Brown Chicken Cutlets, Salmon Dashi Rice) and 1 guide (Pasta and Noodle Shapes)
- Added 8 ingredient stubs and 2 equipment stubs
- Moved all media from `tmp/` to `_attachments_/` named after each note

### 2026-02-26: Created Meal Planning Agent Pipeline
- Created 3 custom Claude Code agents in `.claude/agents/`:
  - `maitre.md` - Orchestrator that gathers user meal requirements and coordinates chef + shopping-assistant via Task tool
  - `chef.md` - Meal planner that inventories existing recipes, plans meals (weekly/single), creates new recipes following vault templates, saves plans to `plans/YYYY-WNN/meal-plan.md`
  - `shopping-assistant.md` - Price comparator using WebFetch against Aldi, Coles, Woolworths (with Frugl/Google fallbacks), produces split vs single supermarket shopping strategies, saves to `plans/YYYY-WNN/shopping-list.md`
- Pipeline: `/agents:maitre` runs the full flow automatically (maitre -> chef -> shopping-assistant)
- All agents follow vault conventions (wiki-links, YAML frontmatter, Dataview inline metadata, recipe/ingredient templates)
