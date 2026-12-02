---
id: hail-of-thorns
title_en: Hail of Thorns
section: spells/level-1
source_url: https://bg3.wiki/wiki/Hail_of_Thorns
source_revision: 444760
source_lastmod: '2026-11-28T13:21:57Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Conjuration spells
- Spells that gain benefits at higher levels
- Dexterity saving throws
- Ranged weapon attacks
- Actions
- Bonus actions
- Sources of Piercing damage
- Bugs
uids:
- Projectile_HailOfThorns
properties:
  Cost: Action + Bonus Action + Level 1 Spell Slot
  'Damage: 1~10': Normal weapon damage + 1d10 Piercing (Dexterity Saving Throw to halve)
  Details:
  - 'Ranged Weapon Attack Roll (On Miss: Thorns still explode.)'
  - 'DEX Save (On Save: Targets still take half damage from the explosion.)'
  - 'Range: 18 m (60 ft)'
  - 'AoE: 2 m (7 ft) Radius'
---

# Hail of Thorns

**Hail of Thorns** is a [level 1 conjuration spell](../spells.md). It allows the caster to make a ranged attack which creates a [Piercing](../../core-rules/damage-types/piercing.md) damage explosion in addition to dealing normal weapon damage.

## Description

Shoot a volley of thorns. The thorns deal weapon damage to the target and then explode. The explosion deals an additional 1d10 [Piercing](../../core-rules/damage-types/piercing.md) damage to the target and surrounding creatures. On miss, the thorns still explode. On save, targets still take half damage from the explosion.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Bonus Action](../../core-rules/resources.md) + [Level 1 Spell Slot](../spells.md)
- **Damage: 1~10**: Normal weapon damage+ 1d10 [Piercing](../../core-rules/damage-types/piercing.md) ([Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throw](../../core-rules/saving-throws.md) to halve)
- **Details**
  - Ranged Weapon [Attack Roll](../../core-rules/attacks.md) (On Miss: Thorns still explode.)
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) (On Save: Targets still take half damage from the explosion.)
  - Range: 18 m (60 ft)
  - AoE: 2 m (7 ft) Radius

## At higher levels

- When the spell is cast at 2nd Level or higher, the addition AoE damage increases by 1d10 [Piercing](../../core-rules/damage-types/piercing.md) for each spell slot level above 1st.

## Technical details

UID

`Projectile_HailOfThorns`

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## How to learn

Classes:

- Class level 2: [Ranger](../../classes/ranger.md)

Granted by items:

- [Gloves of Hail of Thorns](https://bg3.wiki/wiki/Gloves_of_Hail_of_Thorns) (Recharge: [Short rest](../../core-rules/resting.md))

## Notes

- There are two rolls involved with this spell: a ranged weapon attack roll to determine if the weapon damage applies to the main target, and a Dexterity saving throw to determine if the explosion damage is halved.
- The hit chance shown in the preview when targeting the spell is for the saving throw rather than the attack roll.
- The attack roll does not appear in the combat log, but if it hits, then a second instance of damage appears in the combat log.
- Despite involving an attack roll and weapon damage, Hail of Thorns does not count as a weapon attack for many interactions, most notably [Extra Attack](../../features/passive/extra-attack.md).

## Bugs

- Since the primary roll of this ability is not a weapon attack roll, it does not benefit from certain bonus damage sources which check the attack roll type despite listing the additional damage on the tooltip. These include:
  - [Arcane Synergy](../../conditions/arcane-synergy.md)
  - [Gloves of Archery](https://bg3.wiki/wiki/Gloves_of_Archery)
  - [Hunter's Mark](hunters-mark.md)
  - [Sharpshooter: All In](../../features/passive/sharpshooter-all-in.md)
  - [Titanstring Bow](../../equipment/weapons/titanstring-bow.md)
- If the target fails the initial saving throw, the attack roll always succeeds.
- Due to a coding error, the UI fails to highlight the current spell slot level of Hail of Thorns when selecting it from the upcast options. Additionally, each option displays a bonus action icon instead of the spell slot icon.
