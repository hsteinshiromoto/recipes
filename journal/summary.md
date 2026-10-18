# Journal Summary

## Project: Recipes Vault

An Obsidian-based recipe collection with various international cuisines including Asian, Italian, Middle Eastern, Brazilian, and more. The project includes recipe markdown files, ingredient references, and equipment notes.

## Changes Log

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
