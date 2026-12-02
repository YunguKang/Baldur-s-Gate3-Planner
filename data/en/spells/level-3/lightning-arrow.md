---
id: lightning-arrow
title_en: Lightning Arrow
section: spells/level-3
source_url: https://bg3.wiki/wiki/Lightning_Arrow
source_revision: 444656
source_lastmod: '2026-11-28T13:24:24Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Transmutation spells
- Spells that gain benefits at higher levels
- Dexterity saving throws
- Ranged spell attacks
- Actions
- Sources of Lightning damage
- Bugs
uids:
- Projectile_LightningArrow
properties:
  Cost: Action + Level 3 Spell Slot
  'Damage: 6~48': 4d8 Lightning (Primary target only) + 2d8 Lightning (Dexterity Saving Throw to halve)
  Details:
  - 'Ranged Spell Attack Roll (On Miss: The area of effect damage still applies)'
  - 'DEX Save (Spell save DC) (On Save: Targets still take half damage from the area of effect.)'
  - 'Range: 18 m (60 ft)'
  - 'AoE: 3 m (10 ft) Radius'
---

# Lightning Arrow

> Not to be confused with [Arrow of Lightning](https://bg3.wiki/wiki/Arrow_of_Lightning)

**Lightning Arrow** is a [level 3 transmutation spell](https://bg3.wiki/wiki/Spells). It allows spellcasters to fire an arrow of electricity that bursts on impact, dealing additional Lightning damage to creatures in the vicinity.

## Description

After the arrow hits, smaller bolts snake out from the target towards nearby creatures.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 3 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Damage: 6~48**: 4d8 [Lightning](https://bg3.wiki/wiki/Lightning) (Primary target only)+ 2d8 [Lightning](https://bg3.wiki/wiki/Lightning) ([Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) to halve)
- **Details**
  - Ranged Spell [Attack Roll](https://bg3.wiki/wiki/Attack_Roll) (On Miss: The area of effect damage still applies)
  - [DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC)) (On Save: Targets still take half damage from the area of effect.)
  - Range: 18 m (60 ft)
  - AoE: 3 m (10 ft) Radius

## At higher levels

When the spell is cast at 4th level or higher, both the primary arrow damage and the burst damage increase by 1d8 [Lightning](https://bg3.wiki/wiki/Lightning) for each spell slot level above 3rd.

## Technical details

UID

`Projectile_LightningArrow`

Spell flags

[CanAreaDamageEvade](https://bg3.wiki/wiki/CanAreaDamageEvade_(spell_flag)), [HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## How to learn

Classes:

- Class level 9: [Ranger](https://bg3.wiki/wiki/Ranger)

Granted by items:

- [Hellfire Engine Crossbow](https://bg3.wiki/wiki/Hellfire_Engine_Crossbow) (Recharge: [Long rest](https://bg3.wiki/wiki/Long_rest))

## Notes

- There are two rolls involved with this spell: A spell [Attack Roll](https://bg3.wiki/wiki/Attack_Roll) to determine if the 4d8 [Lightning](https://bg3.wiki/wiki/Lightning) damage applies to the main target and a [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) to determine if the 2d8 [Lightning](https://bg3.wiki/wiki/Lightning) burst damage is halved.

## Bugs

- The hit chance shown in the preview when targeting the spell is for the saving throw rather than the attack roll.
- If the target fails the initial saving throw, the attack roll always succeeds.
- The attack roll is not shown in the combat log. If the attacker misses, there is no indication of why the primary 4d8 [Lightning](https://bg3.wiki/wiki/Lightning) damage was not applied.
