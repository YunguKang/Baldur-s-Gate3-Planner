---
id: forced-teleportation
title_en: Forced Teleportation
section: spells/level-5
source_url: https://bg3.wiki/wiki/Forced_Teleportation
source_revision: 437995
source_lastmod: '2026-11-28T13:28:23Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 5 Spells
- Enchantment spells
- Bonus actions
- Bugs
uids:
- Target_LOW_RitualCapture_Cazador
properties:
  Cost: Bonus Action
  Details:
  - 'Range: 18 m (60 ft)'
  - 'Recharge: Per turn'
---

# Forced Teleportation

**Forced Teleportation** is a [level 5 enchantment spell](../spells.md). This spell lets [Cazador](../../creatures/cazador-szarr.md) teleport one of his vampire spawn to start Black Mass Ritual. It cannot be learned by party members.

## Description

Cazador forcibly teleports one of his vampire spawn to a nearby location.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Details**
  - Range: 18 m (60 ft)
  - Recharge: Per turn

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_LOW_RitualCapture_Cazador`

Spell flags

[HasHighGroundRangeExtension](../technical/hashighgroundrangeextension-spell-flag.md), [HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## How to learn

Used by creatures: [Cazador](../../creatures/cazador-szarr.md)

## Notes

- Cazador can only target a [downed](../../conditions/downed.md) or dead [Astarion](../../creatures/astarion.md) with this spell.

## Bugs

- The tooltip of this spell erroneously states that it deals 3d8 [Necrotic](../../core-rules/damage-types/necrotic.md) damage, but it has no associated attack or damage roll. It only serves to mark Astarion as a target during the ritual, after which he is trapped and teleported to his ritual circle.
