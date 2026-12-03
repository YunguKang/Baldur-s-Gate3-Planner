---
id: finger-of-death
title_en: Finger of Death
section: spells/level-7
source_url: https://bg3.wiki/wiki/Finger_of_Death
source_revision: 440325
source_lastmod: '2026-11-28T13:25:02Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 7 Spells
- Necromancy spells
- Constitution saving throws
- Actions
- Sources of Necrotic damage
uids:
- Projectile_FingerOfDeath_Apostle
properties:
  Cost: Action
  'Damage: 37~86': 7d8 + 30 Necrotic
  Details:
  - 'CON Save (Spell save DC) (On Save: Targets still take half damage.)'
  - 'Range: 30 m (100 ft)'
  - 'Recharge: Per turn'
---

# Finger of Death

**Finger of Death** is a [level 7 necromancy spell](../spells.md). It is only available to [Apostle of Myrkul](../../creatures/apostle-of-myrkul.md) after it consumes a [Necromite](../../creatures/necromite.md) and has the condition [Reaper's Rewards](../../conditions/reapers-rewards.md). It cannot be learned by party members.

## Description

Point at a foe to cause searing pain.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 37~86**: 7d8 + 30 [Necrotic](../../core-rules/damage-types/necrotic.md)
- **Details**
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) (On Save: Targets still take half damage.)
  - Range: 30 m (100 ft)
  - Recharge: Per turn

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Projectile_FingerOfDeath_Apostle`

Spell flags

[AddFallDamageOnLand](../technical/addfalldamageonland-spell-flag.md), DisplayDamageModifiers, [HasHighGroundRangeExtension](../technical/hashighgroundrangeextension-spell-flag.md), [HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md), [RangeIgnoreVerticalThreshold](../technical/rangeignoreverticalthreshold-spell-flag.md)

## How to learn

Used by creatures: [Apostle of Myrkul](../../creatures/apostle-of-myrkul.md)

## Notes

- As of Patch 6, this spell is no longer treated as a cantrip.
