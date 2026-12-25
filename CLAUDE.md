# CLAUDE.md

Instructions for Claude when it works in this repository. Read `README.md` for the vault structure and the Quartz setup.

## This vault is published

Every push to `main` builds this repository with Quartz and deploys it to `humberto.stein-shiromoto.net/recipes`. Treat each note as a public web page.

Never write any of these into a note here:

- A price, a purchase date or a supplier.
- A serial number, a part number or a warranty date.
- A licence key, an account number or a home address.
- The name of a person who is not a cited author or creator.

A brand and a model are allowed, because a recipe needs to say which tool it was cooked with.

## Branches

This repository uses trunk-based development. `main` is the trunk and the only long-lived branch.

- Commit to `main`. Do not open a branch for a note, a recipe or a fix.
- Use a short-lived branch only for a change that must not deploy half finished, for example a change to the Quartz configuration or to the deploy workflow. Merge it into `main` on the same day and delete it.
- Never rebase or force push `main`.
- A push to `main` deploys the site. Read the section above before each push.

`v4` is the one exception to the trunk. It is a long-lived branch that holds the Quartz publishing setup: Quartz 4.4.0 from `jackyzha0/quartz`, with the vault in `content/`. Keep it.

- Never delete `v4`, and never merge it into `main`. The two branches have unrelated histories, so a merge would put the whole generator into the vault root.
- Change `v4` only for the Quartz build. A recipe never goes there.
- `content/` on `v4` is a committed copy of the vault, last synced on 2024-12-27. It is a snapshot, not the source. The vault on `main` is the source.
- Local `v4` and `origin/v4` have fully diverged, at 1351 commits each way, because `git filter-repo` rewrote the local branch on 2026-12-04. Neither can fast-forward to the other. Ask before you reconcile them.

`dev` is dead. It was merged into `main` on 2026-12-24 and held nothing that `main` lacked. Do not merge from it again, and do not treat it as a staging branch.

## The Inventory mount

`Inventory` is a symlink to `~/Projects/inventory`, the vault of ownership cards. It is not part of this repository.

- Never commit anything under `Inventory`, and never remove its entry from `.gitignore` or the `--exclude='Inventory'` line in `.github/workflows/deploy.yml`. Both keep the cards out of the public build.
- Never copy a fact from a card into a note here, except the brand and the model.
- Ownership facts stay in the inventory repository. Cooking use, functions and settings stay here.
- Links go one way: a note here may link a card. Never add a link from a card to a recipe, because a card must use a relative Markdown link and the target is outside its repository.
- Link a card with a relative Markdown link to its file, for example `[Bosch oven](../Inventory/kitchen/<card file>.md)` from `Equipments/`. A card file name carries a nanoid, so read the exact name from the mount. Links written before the mount existed still use an alias wikilink, for example `[[HBA574EB3A]]`. Convert them with `python3 bin/wikilinks_to_markdown.py --write` on a machine where `Inventory` is mounted.
- `Inventory` is in the Obsidian Linter's `foldersToIgnore`. Keep it there: the Linter runs on file change and its rules rewrite frontmatter and headings, which breaks the card schema.
- Do not run `make public`. A local Quartz build follows symlinks and would publish the cards.

## Notes

- A new note gets the frontmatter of `_meta_/_templates_/Recipe.md`, or `Ingredient.md` under `Ingredients/`. Templater applies these on file creation.
- Use Markdown links with a path relative to the note, for example `[eggs](Ingredients/Egg.md)` from the vault root or `[eggs](../Ingredients/Egg.md)` from a subfolder. Write each space as `%20`. Link to the file, not to an alias. This is the Obsidian setting "New link format: Relative path to file" with "Use [[Wikilinks]]" off, and Quartz reads links with `markdownLinkResolution: relative`.
- Keep wikilinks only in frontmatter, because Obsidian properties do not recognise Markdown links.
- Write metadata as an inline Dataview field under the frontmatter, in the form `name:: value`. The vault uses `taste::`, `weight::`, `volume::`, `function::`, `techniques::`, `botanical_relatives::`, `related_ingredients::`, `source::` and `source_season::`. `README.md` says what each one holds. Frontmatter keeps `alias`, `season`, `tags` and `status`.
- Cite a book or another source that several notes share with a note under `Sources/`, and link it from each note with `source::`.
- Write a fact only when a source gives it. Say so when a source gives no quantity, no method or no safety limit, and set `status:: stub` or `status:: draft`.
- Keep every safety limit and warning that a source gives, and add the one it omits when it matters.

## Writing style

- Use ASD-STE100 Simplified Technical English. Use active voice and short sentences. Use one instruction for each sentence.
- Use Australian English, metric units and AUD.
- Do not restrict the line length.

## Commits

- Use a conventional commit message with a scope, for example `feat(recipes): add two Sichuan braises` or `docs(journal): record the inventory mount`.
- Update `journal/summary.md` and write a dated entry in `journal/` in the same change set.
- Add an entry to `CHANGELOG.md` for each change that a reader of the vault sees. A change to the build or to this file does not need one.
