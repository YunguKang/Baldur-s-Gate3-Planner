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

**Illuminating Shot** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) granted by [Fabricated Arbalest](../../equipment/weapons/fabricated-arbalest.md).

## Description

Fire a shimmering bolt that inflicts 1 turn of [Radiating Orb](../../conditions/radiating-orb.md) upon the target.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Damage: 1~4**: 1d4 [Piercing](../../core-rules/damage-types/piercing.md)
- **Details**
  - Ranged Weapon [Attack Roll](../../core-rules/attacks.md)
  - Range: 18 m (60 ft)

## Technical details

UID

`Projectile_MAG_Automaton_LightTagging_Shot`

Spell flags

CanDualWield, [HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [IsAttack](../../spells/technical/isattack-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## Condition: Radiating Orb

**[Radiating Orb](../../conditions/radiating-orb.md)**

Duration: 1 turn

- Affected entity has **-1** to [Attack Rolls](../../core-rules/attacks.md) per remaining turn. It also sheds bright light in an area surrounding it.

- Reduce the duration by 2 each time the entity makes an attack.

## How to learn

Granted by items:

- [Fabricated Arbalest](../../equipment/weapons/fabricated-arbalest.md)

## Bugs

- The damage dealt is fixed to 1d4 [Piercing](../../core-rules/damage-types/piercing.md) and does not benefit from most damage bonuses that would otherwise affect normal attacks.
  - This includes [Sharpshooter: All In](../passive/sharpshooter-all-in.md), which applies the accuracy penalty *without* adding the damage bonus.
