---
id: arcane-gate
title_en: Arcane Gate
section: spells/level-6
source_url: https://bg3.wiki/wiki/Arcane_Gate
source_revision: 404049
source_lastmod: '2026-11-28T13:23:53Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 6 Spells
- Conjuration spells
- Actions
- Teleportation actions
uids:
- Teleportation_ArcaneGate
properties:
  Cost: Action + Level 6 Spell Slot
  Details:
  - 'Range: 18 m (60 ft)'
  - 'Targets: 2 points within range of the caster'
  - Concentration
---

# Arcane Gate

**Arcane Gate** is a [level 6 conjuration spell](../spells.md). It creates two connected portals which allow creatures to freely teleport between them.

## Description

Create two linked teleportation portals within range. All creatures, including enemies, may travel between the two portals as a free action.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 6 Spell Slot](../spells.md)
- **Details**
  - Range: 18 m (60 ft)
  - Targets: 2 points within range of the caster
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Teleportation_ArcaneGate`

Spell flags

CannotTargetCharacter, CannotTargetItems, [HasHighGroundRangeExtension](../technical/hashighgroundrangeextension-spell-flag.md), [HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsConcentration](../technical/isconcentration-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md), [RangeIgnoreVerticalThreshold](../technical/rangeignoreverticalthreshold-spell-flag.md)

## How to learn

Classes:

- Class level 11: [Sorcerer](../../classes/sorcerer.md), [Warlock](../../classes/warlock.md), and [Wizard](../../classes/wizard.md)

Other ways to learn:

- There are no scrolls available for [wizards](../../classes/wizard.md) to [transcribe](../../core-rules/transcribing-scrolls.md) to their spellbooks.

## Notes

- The portals last 10 turns or until concentration is broken.
- The game's pathfinding automatically navigates through a portal if it is the shorter route.
- Using a portal is a free action and can be done an unlimited number of times per round.
