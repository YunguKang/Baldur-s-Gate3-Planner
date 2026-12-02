---
id: illuminating-shot
title_en: Illuminating Shot
section: features/actions
source_url: https://bg3.wiki/wiki/Illuminating_Shot
source_revision: 373864
source_lastmod: '2026-11-28T13:27:20Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Ranged weapon attacks
- Bonus actions
- Sources of Piercing damage
- Bugs
uids:
- Projectile_MAG_Automaton_LightTagging_Shot
properties:
  Cost: Bonus Action
  'Damage: 1~4': 1d4 Piercing
  Details:
  - Ranged Weapon Attack Roll
  - 'Range: 18 m (60 ft)'
---

# Illuminating Shot

**Illuminating Shot** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) granted by [Fabricated Arbalest](https://bg3.wiki/wiki/Fabricated_Arbalest).

## Description

Fire a shimmering bolt that inflicts 1 turn of [Radiating Orb](https://bg3.wiki/wiki/Radiating_Orb) upon the target.

## Properties

- **Cost**: [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action)
- **Damage: 1~4**: 1d4 [Piercing](https://bg3.wiki/wiki/Piercing)
- **Details**
  - Ranged Weapon [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - Range: 18 m (60 ft)

## Technical details

UID

`Projectile_MAG_Automaton_LightTagging_Shot`

Spell flags

CanDualWield, [HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [IsAttack](https://bg3.wiki/wiki/IsAttack_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## Condition: Radiating Orb

**[Radiating Orb](https://bg3.wiki/wiki/Radiating_Orb)**

Duration: 1 turn

- Affected entity has **-1** to [Attack Rolls](https://bg3.wiki/wiki/Attack_Rolls) per remaining turn. It also sheds bright light in an area surrounding it.

- Reduce the duration by 2 each time the entity makes an attack.

## How to learn

Granted by items:

- [Fabricated Arbalest](https://bg3.wiki/wiki/Fabricated_Arbalest)

## Bugs

- The damage dealt is fixed to 1d4 [Piercing](https://bg3.wiki/wiki/Piercing) and does not benefit from most damage bonuses that would otherwise affect normal attacks.
  - This includes [Sharpshooter: All In](https://bg3.wiki/wiki/Sharpshooter:_All_In), which applies the accuracy penalty *without* adding the damage bonus.
