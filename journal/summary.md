# Journal Summary

## Project: Recipes Vault

An Obsidian-based recipe collection with various international cuisines including Asian, Italian, Middle Eastern, Brazilian, and more. The project includes recipe markdown files, ingredient references, and equipment notes.

## Changes Log

### 2026-12-31: Three egg muffin recipes
- `Ham and Vegetable Egg Muffins.md`, `Ham and Cheddar Egg Muffins.md` and `Cottage Cheese and Spinach Egg Muffins.md` are new. `Recipes.md` lists them under Breakfast. No map links them.
- No source gives a temperature for the centre, so each note adds the 71°C limit from FoodSafety.gov.

### 2026-12-30: Gorgonzola toast with buttery dates
- `Gorgonzola Toast with Salted Buttery Dates.md` is new, from a 10-second reel by @foodstories. `Recipes.md` lists it under Snacks and Starters. No map links it.
- The status is `draft`. The author's full recipe is behind a paywall, so the quantities and the frying time come from a similar toast by @matthewlud.

### 2026-12-30: The citrus matrix canvas
- `Maps/Citrus Matrix.canvas` is new, from a chart image by @thewarkitchen. It holds 44 fruit cards on two axes, and `Maps/Maps.md` lists it.
- The chart image is not in the repository, because this site is public and the drawings belong to their author.

### 2026-12-26: Mapo tofu with pork
- `Mapo Tofu with Pork.md` is new, from the Made With Lau web page, and it cites the video too. `Recipes.md` lists it under Beef, Lamb and Pork, and two maps link it.
- The source has no doubanjiang and no Sichuan peppercorn. The note says so. The video itself was not watched.

### 2026-12-26: The four Roman pastas and the first canvas
- `Cacio e Pepe.md`, `Pasta alla Gricia.md`, `Pasta all'Amatriciana.md` and `Pasta alla Carbonara.md` are new, with `Sources/Basta avec la Carbonara.md` for the video. All four are `draft`, because the video gives no quantities and GialloZafferano supplies them.
- `Maps/Roman Pastas.canvas` is the first canvas in the vault, and `_attachments_/Roman Pastas.drawio.svg` is the same drawing for draw.io. A change to one does not change the other.
- The video was read from still frames and captions only. The sound was not transcribed.

### 2026-12-25: Salt and pepper tofu
- `Salt and Pepper Tofu.md` is new, from the Made With Lau web page, and it cites the video too. `Recipes.md` lists it under Vegetables and Vegetarian, and two maps link it.
- The source gives no quantity for the dried chilli. The note says so. The video itself was not watched.

### 2026-12-25: Two appliances from the Personal repo
- `Equipments/Vitamix Explorian E310.md` and `Equipments/Breville Kitchen Wizz 16.md` are new, copied from `~/Personal/Home/` with every ownership fact removed. `Equipments/Blender.md` lists both.
- The source notes were almost entirely ownership data. Only the brand, the model and the kind of machine survived the strip, so both notes are `status: stub`.
- The Breville note links its inventory card. The Vitamix has none. Neither note references the two `Vitamix SN*.jpeg` files, which photograph the serial plate.

### 2026-12-25: Tokyo Night for the published site
- The deploy workflow now enables Quartz v5's `@quartz-themes/core` plugin with `theme: Tokyo Night` and `mode: both`, so the site renders in the Tokyo Night palette.
- Quartz v5 has no "default mode" setting, so a step after the build rewrites the one OS probe in `public/prescript-*.js`. First load is dark; the visitor's own choice still wins and still persists.
- **The `v4` branch does not build the site.** The live deploy clones Quartz v5 from upstream on every push. `v4` holds Quartz 4.4.0 and nothing deploys it. The entry below and `README.md` both call `v4` the Quartz deployment branch, and both are wrong.

### 2026-12-25: The two branches in the README
- The **Branches** section of `README.md` now opens with the model: trunk-based development with two branches, `main` (the trunk) and `v4` (the Quartz deployment branch). The deploy workflow is unchanged: it runs on `main` and clones Quartz v5 from upstream.

### 2026-12-25: Maps of content by idea
- New folder `Maps/` with the hub `Maps.md` and **13 maps**. `Recipes.md` stays the list by kind of dish. A map follows one idea, and a recipe can be in several maps or in none.
- No recipe changed. The maps link out, and Obsidian and Quartz show the backlinks.
- The maps record gaps and contradictions, for example a chicken breast temperature below the safe minimum in `Meat Temperature Guide`.

### 2026-12-25: Homemade toum
- `Homemade Toum.md` is new and `Recipes.md` lists it under Sauces, Dressings and Aromatic Bases. The status is `draft`, because the source gives no creator, yield or storage limit. The note adds a 4-day fridge limit for raw garlic in oil, from Ask Extension.

### 2026-12-25: The three documents
- `CHANGELOG.md` is new. It follows Keep a Changelog, and each entry carries a date because the vault has no version number. The journal stays the long record.
- `README.md` gains a **Fields** section that states what each inline field holds, and a line that points at the changelog.
- `CLAUDE.md` now requires an inline Dataview field for metadata, a note under `Sources/` for a shared source, and a changelog entry for each change a reader sees.

### 2026-12-25: The Flavor Bible becomes 609 notes
- Every A-to-Z entry of *The Flavor Bible* (Dornenburg and Page, 2008) that carries pairing content is now a note. **134 merged into an existing note, 475 are new**: 394 in `Ingredients/`, 54 in the new `Cuisines/`, 27 in the new `Concepts/`, and the source note in the new `Sources/`. The pairing sections hold about **19,175 Markdown links**, and **zero links are broken** against both the file system and an exact-case file list, because the deploy runs on Linux and this machine is not case-sensitive. Of the book's 615 headwords, six become no note: the chapter legend and five entries whose only content was quotation text.
- **The user chose the full verbatim copy** after being told that this vault deploys publicly and that a full copy reproduces the charts of a copyrighted book. The chef quotations and the dish lists are dropped: `CLAUDE.md` forbids naming a person who is not a cited author.
- **The typography is the data.** The book ranks a pairing by regular type, bold, BOLD CAPS or `*BOLD CAPS`. `pdftotext` loses it; `pdftohtml -xml` keeps it in the font id. Prose is told from a list item by the left margin, x=108 against x=151, and fonts 2 and 8 are the italic runs inside a line.
- **The quote sidebar shares the list column, so the left margin alone is not enough.** The book prints each list in alphabetical order, so a line that dips below the running order is imported text. That test removed about 500 lines, among them five restaurant names with their cities, which are the tails of dish attributions whose `— Chef Name,` head sat on the line above.
- **The tier lives in the name, not the whole line.** `PASTA, esp. gnocchi, ravioli` is a BOLD CAPS pairing with a regular qualifier. Testing the whole string graded it one tier too low. Found by comparing `Ingredients/Sage.md` against page 782 of the PDF.
- **A value that wraps onto the next line was truncated.** The attribute block now takes one continuation line, and only when the value looks unfinished. A pairing joins its continuation too, capped at two lines, because one bracket the book never closes would otherwise swallow the rest of the list.
- **A qualifier links to its compound note or to nothing.** The book writes `ham, Serrano` and `vinegar: champagne`. Linking the second word alone sent readers to a chilli and to a wine. The rule is now `<qualifier> <head>` or `<head> <qualifier>` must be a note, so `squash, winter` reaches `Winter Squash.md` and not the season. **The link text is always the book's own word**, never the vault file name.
- **A mechanical name match is not enough.** `Serrano.md` is a chilli and the book has both `CHILE PEPPERS, SERRANO` and `HAM, SERRANO`. A 49-line hand map resolves those and the Australian spellings (`BELL PEPPERS` to `Capsicum`, `YOGURT` to `Yoghurt`, `CHARD` to `Silverbeet`, `CHEESE, FETA` to `Fetta`).
- **A collision gate refuses to write a new note over an existing file name**, because macOS is case-insensitive. Zero collisions. Three alias warnings, all real distinct entries: `Cannellini Beans`, `Blue Cheese` and `Butternut Squash`.
- New inline fields on every enriched note: `taste::`, `weight::`, `volume::`, `function::`, `techniques::`, `botanical_relatives::`, `source::`, and `source_season::` where the note kept its own `season`. **No merged note lost a line.**
- **Twelve ingredient notes were empty files** and are now full notes. `clove.md` is merged into `Cloves.md`.
- **The Waypoint blocks are written by hand and will revert.** They hold relative Markdown links, as `CLAUDE.md` requires, but the Waypoint plugin writes `[[wikilinks]]` and will rewrite all three folder notes on its next run.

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
