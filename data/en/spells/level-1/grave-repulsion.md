---
id: grave-repulsion
title_en: Grave Repulsion
section: spells/level-1
source_url: https://bg3.wiki/wiki/Grave_Repulsion
source_revision: 318076
source_lastmod: '2026-11-28T13:28:54Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Evocation spells
- Constitution saving throws
- Sources of Necrotic damage
- Bugs
- Actions that push or pull
uids:
- Zone_LOW_OskarsBeloved_ObjectThunderwave
properties:
  Details:
  - 'CON Save (DC 15) (On Save: Targets take half damage; aren''t pushed away.)'
  - 'Melee: 1.5 m (5 ft)'
  - 'AoE: 5 m (17 ft) Cube'
  - 'Pushes: 8 m (27 ft)'
---

# Grave Repulsion

**Grave Repulsion** is a [level 1 evocation spell](../spells.md). This spell is automatically cast by [Cursed Skulls](../../world/cursed-skull.md) whenever a character moves close enough to it. It cannot be learned by party members.

## Description

Release an ectoplasmic pulse that knocks living creatures back 8 m (27 ft).

## Properties

Damage: 3~243d8 [Necrotic](../../core-rules/damage-types/necrotic.md) ([DC](../../core-rules/dice-rolls.md) 15 [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md) to halve)

- **Details**
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 15) (On Save: Targets take half damage; aren't pushed away.)
  - Melee: 1.5 m (5 ft)
  - AoE: 5 m (17 ft) Cube
  - Pushes: 8 m (27 ft)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Zone_LOW_OskarsBeloved_ObjectThunderwave`

Spell flags

[AddFallDamageOnLand](../technical/addfalldamageonland-spell-flag.md), [HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), ImmediateCast, [IsHarmful](../technical/isharmful-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## How to learn

Used by creatures: [Cursed Skull](../../world/cursed-skull.md)

## Bugs

- The tooltip incorrectly states targets are pushed back 15 m (50 ft) instead of 8 m (27 ft).
