---
id: disintegrate-trap
title_en: Disintegrate (trap)
section: features/actions
source_url: https://bg3.wiki/wiki/Disintegrate_(trap)
source_revision: 431472
source_lastmod: '2026-11-28T13:28:53Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Actions
- Sources of Force damage
uids:
- Projectile_Disintegrate_Trap
properties:
  Cost: Action + Level 6 Spell Slot
  'Damage: 50~100': 10d6 + 40 Force
  Details:
  - 'DEX Save (DC 15) (On Save: Damage is negated.)'
  - 'Range: 9 m (30 ft)'
---

# Disintegrate (trap)

**Disintegrate** is a special trap version of the standard [Disintegrate](../../spells/level-6/disintegrate.md) spell, triggered as a trap to disintegrate unsuspecting creatures.

## Description

If the target fails a Dexterity [Saving Throw](../../core-rules/saving-throws.md), and the spell reduces it to 0 hit points, it disintegrates into a crumbly ash.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 6 Spell Slot](../../spells/spells.md)
- **Damage: 50~100**: 10d6 + 40 [Force](../../core-rules/damage-types/force.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 15) (On Save: Damage is negated.)
  - Range: 9 m (30 ft)

## Technical details

UID

`Projectile_Disintegrate_Trap`

Spell flags

[HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../../spells/technical/hasverbalcomponent-spell-flag.md), ImmediateCast, [IsSpell](../../spells/technical/isspell-spell-flag.md), [IsTrap](../../spells/technical/istrap-spell-flag.md)

## How to learn

Other ways to learn:

- Triggered by the [Aspect of Athkatla](../../world/aspect-of-athkatla.md) statue in [Ramazith's Tower](../../locations/ramaziths-tower.md) if the party fails to disarm the Arcane Barrier.
