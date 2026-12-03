---
id: carrions-explosive-cloudkill
title_en: Carrion's Explosive Cloudkill
section: spells/level-5
source_url: https://bg3.wiki/wiki/Carrion's_Explosive_Cloudkill
source_revision: 356011
source_lastmod: '2026-11-28T13:28:21Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 5 Spells
- Necromancy spells
- Dexterity saving throws
- Actions
- Sources of Slashing damage
- Sources of Poison damage
uids:
- Target_LOW_FatherCarrion_PutridExplosion
properties:
  Cost: Action
  'Damage: 9~54': 4d6 Slashing (Dexterity Saving Throw to halve) + 5d6 Poison (Per turn)
  Details:
  - 'DEX Save (On Save: Targets still take half damage.)'
  - 'Range: 18 m (60 ft)'
  - 'AoE: 3 m (10 ft) Radius'
  - 'Creates Area: Cloudkill'
  - 'Recharge: Per turn'
---

# Carrion's Explosive Cloudkill

**Carrion's Explosive Cloudkill** is a [level 5 necromancy spell](../spells.md). This spell allows spellcasters to cause an undead corpse to explode, dealing Poison damage to all creatures nearby. It cannot be learned by party members.

## Description

Force an undead corpse to explode, wounding nearby creatures and creating a large cloud that deals heavy [Poison](../../core-rules/damage-types/poison.md) damage to those lingering within it.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 9~54**: 4d6 [Slashing](../../core-rules/damage-types/slashing.md) ([Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throw](../../core-rules/saving-throws.md) to halve)+ 5d6 [Poison](../../core-rules/damage-types/poison.md) (Per turn)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) (On Save: Targets still take half damage.)
  - Range: 18 m (60 ft)
  - AoE: 3 m (10 ft) Radius
  - Creates Area: Cloudkill
  - Recharge: Per turn

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_LOW_FatherCarrion_PutridExplosion`

Spell flags

[HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsEnemySpell](../technical/isenemyspell-spell-flag.md)

## Area: Cloudkill

**[Cloudkill](../../core-rules/surfaces/cloudkill-cloud.md)**Duration: 10 turnsAoE: 3 m (10 ft) Radius Creatures who remain in the cloud take heavy poison damage. The cloud also heavily obscures what's in it. Type: [Cloud](../../core-rules/areas.md) Condition: Cloudkill **[Cloudkill](../../conditions/cloudkill-condition.md)**Duration: Whilst on surface • While it remains in the cloud, affected entity takes 5d8 [Poison](../../core-rules/damage-types/poison.md) damage every turn.

## How to learn

Used by creatures: [Mystic Carrion](../../creatures/mystic-carrion.md)

## Notes

On Tactician difficulty, the Cloudkill radius is increased to 6 m (20 ft).
