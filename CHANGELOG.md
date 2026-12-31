# Changelog

This file records each change that a reader of the vault sees. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). The vault has no version number, so each entry carries its date. `journal/` holds the long record of how each change was made.

## 2026-12-31

### Added

- Three recipes for egg muffins: [Ham and Vegetable Egg Muffins](Ham%20and%20Vegetable%20Egg%20Muffins.md), [Ham and Cheddar Egg Muffins](Ham%20and%20Cheddar%20Egg%20Muffins.md) and [Cottage Cheese and Spinach Egg Muffins](Cottage%20Cheese%20and%20Spinach%20Egg%20Muffins.md). Each one suits a lunchbox.

## 2026-12-30

### Added

- A recipe for [Gorgonzola Toast with Salted Buttery Dates](Gorgonzola%20Toast%20with%20Salted%20Buttery%20Dates.md), from a video by @foodstories. It is a draft: the full recipe is for paid subscribers, so the quantities are from a similar recipe.
- [Citrus Matrix](Maps/Citrus%20Matrix.canvas), a canvas of 44 citrus fruits. It shows each fruit from sweet to sour and from supermarket staple to rare find, after a chart by @thewarkitchen. The fruits that have a note link to it.

## 2026-12-26

### Added

- A recipe for [Mapo Tofu with Pork](Mapo%20Tofu%20with%20Pork.md), a mild Cantonese version from Made With Lau. Two [Maps](Maps/Maps.md) link it: Umami Pantry, and Recipes by Cuisine.
- Recipes for the four Roman pastas: [Cacio e Pepe](Cacio%20e%20Pepe.md), [Pasta alla Gricia](Pasta%20alla%20Gricia.md), [Pasta all'Amatriciana](Pasta%20all'Amatriciana.md) and [Pasta alla Carbonara](Pasta%20alla%20Carbonara.md). Each one is a draft: the method is from a video, and the quantities are from GialloZafferano.
- [Roman Pastas](Maps/Roman%20Pastas.canvas), the first canvas of the vault. It shows which ingredient turns one pasta into the next. A [draw.io drawing](_attachments_/Roman%20Pastas.drawio.svg) shows the same picture, and draw.io can edit it.
- A source note for the video, [Basta avec la Carbonara](Sources/Basta%20avec%20la%20Carbonara.md).

## 2026-12-25

### Added

- Two equipment notes: [Vitamix Explorian E310](Equipments/Vitamix%20Explorian%20E310.md) and [Breville Kitchen Wizz 16](Equipments/Breville%20Kitchen%20Wizz%2016.md). [Blender](Equipments/Blender.md) lists both. Each one is a stub, because no source in this vault gives the settings or the safety limits.
- [Maps](Maps/Maps.md), with 13 maps of content. Each one follows an idea through the vault and says how the notes relate: technique, flavour, ingredient, dessert and cuisine. `Recipes.md`, `index.md` and `README.md` link to it.
- A recipe for [Salt and Pepper Tofu](Salt%20and%20Pepper%20Tofu.md), from Made With Lau. Two [Maps](Maps/Maps.md) link it: Crisp Crusts and Skins, and Recipes by Cuisine.
- A recipe for [Homemade Toum](Homemade%20Toum.md), a garlic dip made with frozen garlic.
- 609 notes from [The Flavor Bible](Sources/The%20Flavor%20Bible.md) (Dornenburg and Page, 2008). 475 are new and 134 merge into a note that already existed. Each one lists the flavour pairings of its entry in four groups, strongest first.
- `Cuisines/`, with one note for each world cuisine of that book.
- `Concepts/`, with the ideas behind the pairings: [Taste](Concepts/Taste.md), [Weight](Concepts/Weight.md), [Volume](Concepts/Volume.md) and [Flavour Affinity](Concepts/Flavour%20Affinity.md), plus the single tastes, the seasons and the kinds of dish.
- `Sources/`, with one note for each book that several notes cite.
- The inline fields `taste::`, `weight::`, `volume::`, `function::`, `techniques::`, `botanical_relatives::`, `source::` and `source_season::`. `README.md` says what each one holds.
- A folder note with a Waypoint block in `Ingredients/`, `Cuisines/` and `Concepts/`.

### Changed

- The site now uses the Tokyo Night palette. It opens in the dark palette whatever your device is set to, and the theme button in the sidebar still switches to the light palette and remembers your choice.
- `README.md` states that this is a trunk-based development repository with two branches: `main`, the trunk, and `v4`, the Quartz deployment branch.
- Twelve ingredient notes were empty files. They now hold a full note: `allspice`, `bacon`, `goat cheese`, `chives`, `Coffee`, `mustard`, `pork shoulder`, `rosemary`, `Sesame Seeds`, `tarragon`, `thyme` and `Tuna`.

### Removed

- `Ingredients/clove.md`, which held only an alias. `Ingredients/Cloves.md` carries the entry and lists `clove` as an alias.

## 2026-12-24

### Changed

- `main` is the trunk and the only long-lived branch. `dev` is dead and merged.
- `v4` holds the Quartz publishing setup. Never merge it into `main`.

## 2026-12-23

### Added

- A recipe for cheese sauce with homemade sodium citrate.

## 2026-12-05

### Added

- [Recipes](Recipes.md), a map of content that lists only the recipes.

### Changed

- Every wikilink in a note body is now a relative Markdown link. Frontmatter keeps wikilinks, because Obsidian properties do not read Markdown links.

## 2026-12-04

### Removed

- The video files and their Git LFS rules. A `.mp4` or a `.mov` is rejected on commit, and the embeds that pointed at the deleted files are gone.
