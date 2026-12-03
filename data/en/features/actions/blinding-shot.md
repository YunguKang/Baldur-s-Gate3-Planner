---
id: blinding-shot
title_en: Blinding Shot
section: features/actions
source_url: https://bg3.wiki/wiki/Blinding_Shot
source_revision: 416565
source_lastmod: '2026-11-28T13:27:52Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Ranged weapon attacks
- Actions
- Sources of Piercing damage
uids:
- Projectile_MAG_WeaponAction_BlindingShot
properties:
  Cost: Action
  Damage: Normal weapon damage + Proficiency bonus Piercing
  Details:
  - Ranged Weapon Attack Roll
  - 'Range: Normal weapon range'
  - 'Recharge: Short rest'
---

# Blinding Shot

> Not to be confused with [Arcane Shot: Shadow Arrow](arcane-shot-shadow-arrow.md)

**Blinding Shot** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) granted by [Least Expected](../../equipment/weapons/least-expected.md).

## Description

Weave the lost magic of the children of Deep Duerra into your shot and possibly [Blind](../../conditions/blinded.md) your target.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage**: Normal weapon damage+ [Proficiency bonus](../../core-rules/proficiency.md) [Piercing](../../core-rules/damage-types/piercing.md)
- **Details**
  - Ranged Weapon [Attack Roll](../../core-rules/attacks.md)
  - Range: Normal weapon range
  - Recharge: [Short rest](../../core-rules/resting.md)

## Technical details

UID

`Projectile_MAG_WeaponAction_BlindingShot`

Spell flags

[HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), IsDefaultWeaponAction, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## Condition: Blinded

**[Blinded](../../conditions/blinded.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md) + 2)

- Has [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md). Range of attacks and spells reduced to 3 m (10 ft).
- Attack Rolls against Blinded creatures have [Advantage](../../core-rules/advantage.md).

## How to learn

Granted by items:

- [Least Expected](../../equipment/weapons/least-expected.md)
