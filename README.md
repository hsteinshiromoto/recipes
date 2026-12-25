# Recipes

This repository is a receipe book developed in [Obsidian](https://www.obsidian.md).

See [Recipes](Recipes.md) for a map of content that lists only the recipes. See [Maps](Maps/Maps.md) for the maps of content that follow one idea through the vault.

See [CHANGELOG.md](CHANGELOG.md) for what changed and when, and `journal/` for how each change was made.

## Folders

| Folder | What it holds |
| --- | --- |
| The vault root | The recipes, plus a few guides and articles. |
| `Ingredients/` | One note for each ingredient. Most carry a flavour pairing section from [The Flavor Bible](Sources/The%20Flavor%20Bible.md). |
| `Cuisines/` | One note for each world cuisine of that book. |
| `Concepts/` | The ideas behind the pairings: [Taste](Concepts/Taste.md), [Weight](Concepts/Weight.md), [Volume](Concepts/Volume.md) and [Flavour Affinity](Concepts/Flavour%20Affinity.md), plus the single tastes, the seasons and the kinds of dish. |
| `Maps/` | One map of content for each idea that joins several notes, for example a technique or an ingredient. [Maps](Maps/Maps.md) lists them and says how to add one. |
| `Equipments/` | One note for each piece of kitchen equipment. |
| `Sources/` | One note for each book or other source that several notes cite. |
| `Inventory/` | A symlink to the ownership cards. It is not part of this repository. See below. |

Each of `Ingredients/`, `Cuisines/` and `Concepts/` has a folder note with a Waypoint block that lists its notes.

## Fields

A note carries two kinds of metadata. YAML frontmatter holds `alias`, `season`, `tags` and `status`. Inline Dataview fields hold the rest, written as `name:: value` on their own line under the frontmatter.

| Field | What it holds |
| --- | --- |
| `taste::` | The tastes the source gives, for example `sweet, pungent`. |
| `weight::` | Where the ingredient sits on the light to heavy scale. See [Weight](Concepts/Weight.md). |
| `volume::` | How loud the flavour is, from quiet to very loud. See [Volume](Concepts/Volume.md). |
| `function::` | Whether the ingredient heats or cools the body. |
| `techniques::` | The cooking methods the source gives. |
| `botanical_relatives::` | The plants of the same family. |
| `related_ingredients::` | The links a cook adds by hand. |
| `source::` | A link to the note of the source, under `Sources/`. |
| `source_season::` | The season a source gives, when the note already had its own `season`. |

Only `alias`, `season` and `related_ingredients::` come from `_meta_/_templates_/Ingredient.md`. The other fields were added by the import of [The Flavor Bible](Sources/The%20Flavor%20Bible.md) and appear only where that book gives a value.

# Branches

This is a trunk-based development repository with two branches:

| Branch | Role |
| --- | --- |
| `main` | The trunk. It holds the vault. |
| `v4` | The Quartz deployment branch. |

Every push to `main` builds the site and deploys it, so each commit on `main` must be publishable.

Write a note, a recipe or a fix directly on `main`. Open a short-lived branch only for a change that must not deploy half finished, for example a change to the Quartz configuration or to the deploy workflow, then merge it into `main` on the same day and delete it.

Never rebase or force push `main`.

## The `v4` branch

`v4` is the Quartz deployment branch. It is the one long-lived branch beside the trunk, and it stays. It holds the Quartz publishing setup for this vault: Quartz 4.4.0 from [jackyzha0/quartz](https://github.com/jackyzha0/quartz), with `quartz.config.ts`, `quartz.layout.ts` and the vault in `content/`. Its history is unrelated to `main`, so the two branches never merge. Change `v4` only for the Quartz build, and never put a recipe there.

The copy of the vault in `content/` was last synced on 2024-12-27. It is a snapshot for the build, not the source. The vault on `main` is the source.

Local `v4` and `origin/v4` have fully diverged, at 1351 commits each way, because `git filter-repo` rewrote the local branch on 2026-12-04 to purge the video files. Neither branch can fast-forward to the other, and reconciling them needs a force push.

The GitHub Pages workflow on `main` does not build from this branch. It clones Quartz v5 from upstream on each run and copies the vault into `quartz-build/content/`. Use `v4` for a local build and as the record of the Quartz v4 setup.

## The `dev` branch

`dev` is dead. It was merged into `main` on 2026-12-24 and held no file that `main` lacked. Do not merge from it again, and do not use it as a staging branch.

# The kitchen inventory mount

`Inventory` is a symlink to `~/Projects/inventory`, the vault that holds the ownership card of each item in this house. It makes the 13 cards in `Inventory/kitchen/` readable from this vault, so an equipment note can link the exact appliance in this kitchen. Recreate it with:

```bash
ln -s /Users/hsteinshiromoto/Projects/inventory Inventory
```

Rules for the mount:

- Ownership facts stay in the inventory repository. Cooking use, functions and settings stay here.
- Links go one way, from a note here to a card. Never add a link from a card back to a recipe: a card must use a relative Markdown link, and the target is outside its repository.
- Link a card with a relative Markdown link to its file. A card file name carries a nanoid, so read the exact name from the mount. Older links that use an alias wikilink, for example `[[HBA574EB3A]]`, convert with `python3 bin/wikilinks_to_markdown.py --write` while the mount is present.
- The whole repository root is mounted, not `kitchen/` alone, because a card links its map of content and its manuals through `../`.

**This repository is published to `humberto.stein-shiromoto.net/recipes` on every push to `main`, and the cards hold purchase and warranty data.** Two guards keep the cards out of the build: `Inventory` is in `.gitignore`, so the CI checkout never contains it, and the rsync step of `.github/workflows/deploy.yml` excludes it as well. Keep both. A local Quartz build does follow symlinks, so do not run `make public`, whose `QUARTZ_PATH` no longer exists anyway.

Only a brand and a model may be written into a note here. Never a price, a serial number, a part number, a warranty date or a supplier.

The Obsidian Linter in this vault runs on save and on file change, and its rules rewrite frontmatter and headings. `Inventory` is listed in its `foldersToIgnore` so that it cannot rewrite a card. Keep it there.

# Links

Notes link each other with standard Markdown links, with a path relative to the linking note, for example `[eggs](Ingredients/Egg.md)`. Obsidian writes links in this form because `.obsidian/app.json` sets `"useMarkdownLinks": true` and `"newLinkFormat": "relative"`. The Waypoint plugin and obsidian.nvim (`.lazy.lua`) also write Markdown links. The deploy workflow sets `markdownLinkResolution: relative` in the Quartz configuration to match.

Frontmatter keeps wikilinks, because Obsidian properties do not recognise Markdown links.

`bin/wikilinks_to_markdown.py` converts any remaining wikilinks. Run it without `--write` to see what it would change.

# Installing Quartz

## Generating Static Site with Quartz

To see a full explanation on how to setup Quartz use [1](https://notes.nicolevanderhoeven.com/How+to+publish+Obsidian+notes+with+Quartz+on+GitHub+Pages) or [2](https://quartz.jzhao.xyz/).

### 1. Clone quartz into the `/home` folder:
```bash
git clone https://github.com/jackyzha0/quartz.git
```

### 2. CD into `/home/quartz` and run
```bash
npm i
```
to install node dependencies.

### 3. Initialize quartz with
```bash
npx quartz create
```

#### 3.1. You are then asked to choose between three different methods of initializing the content in your directory:
```
- Empty Quartz
- Copy an existing folder
- Symlink an existing folder
```
Select `Symlink an existing folder` and use the **full path** (i.e. `/home/recipes`) to the Obsidian vault.

#### 3.2. You should then see something like this:
```
Choose how Quartz should resolve links in your content. You can change this later in `quartz.config.yaml`.
- Treat links as absolute path
- Treat links as shortest path
- Treat links as relative paths
```
Select `Treat links as relative paths`, because this vault writes relative Markdown links.

### 4. Link the GitHub repository

#### 4.1. Remove the `origin` of the Quartz repository by using
```bash
git remote rm origin
```

#### 4.2. Add the link to this repository with
```bash
git remote add origin git@github.com:hsteinshiromoto/recipes.git
```
#### 4.3. Sync the changes with
```bash
npx quartz sync --no-pull
```
### 5. After all the changes have been done, sync them with
```bash
npx quartz sync
```
### 6. Serve locally with
```bash
npx quartz build --serve
```

## Updating Site with New Notes

1. In the folder `/workspace/quartz` run
```bash
npx quartz sync --no-pull
```
2. When the command finishes, run
```bash
npx quartz sync
```
