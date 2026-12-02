---
id: mobile-flourish-ranged
title_en: Mobile Flourish (Ranged)
section: features/actions
source_url: https://bg3.wiki/wiki/Mobile_Flourish_(Ranged)
source_revision: 421045
source_lastmod: '2026-11-28T13:25:20Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Ranged weapon attacks
- Actions
- Bardic Inspiration actions
- Actions that push or pull
uids:
- Projectile_BladeFlourish_Mobile
properties:
  Cost: Action
  Cost on hit: Bardic Inspiration
  'Damage: 1~6': Normal weapon damage + 1d6 Weapon
  Details:
  - Ranged Weapon Attack Roll
  - 'Range: Normal weapon range'
  - 'Pushes: 6 m (20 ft)'
---

# Mobile Flourish (Ranged)

> This article is about the ranged version of the action. For the melee version, see [Mobile Flourish (Melee)](mobile-flourish-melee.md).

**Mobile Flourish (Ranged)** is a [College of Swords](../../classes/subclasses/college-of-swords.md) Bard weapon action. This flourish manoeuvre allows the Bard to use a [Bardic Inspiration](../other/bardic-inspiration-resource.md) to deal extra damage to a target with a ranged weapon, sending them flying backwards. Afterwards, you can teleport next to them.

## Description

Thrust your weapon with enough force to push your target back 6 m (20 ft). Afterwards, you can [Teleport](https://bg3.wiki/wiki/Mobile_Flourish:_Teleport) to the target.

You must be wielding a ranged weapon.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Cost on hit**: [Bardic Inspiration](../other/bardic-inspiration-resource.md)
- **Damage: 1~6**: Normal weapon damage+ 1d6 [Weapon](../../equipment/weapons/weapons.md)
- **Details**
  - Ranged Weapon [Attack Roll](../../core-rules/attacks.md)
  - Range: Normal weapon range
  - Pushes: 6 m (20 ft)

## At higher levels

- At level 5 with [Improved Bardic Inspiration](../passive/improved-bardic-inspiration-passive-feature.md) the damage bonus increases to 1d8.
- At level 10 with [Improved Bardic Inspiration](../passive/improved-bardic-inspiration-passive-feature.md) the damage bonus increases to 1d10.

## Technical details

UID

`Projectile_BladeFlourish_Mobile`

Spell flags

[AddFallDamageOnLand](https://bg3.wiki/wiki/AddFallDamageOnLand_(spell_flag)), [HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## Grants:

- [Mobile Flourish: Teleport](https://bg3.wiki/wiki/Mobile_Flourish:_Teleport)

## Condition: Mobile Flourish Target

**[Mobile Flourish Target](https://bg3.wiki/wiki/Mobile_Flourish_Target_(condition))**

Duration: 1 turn

- Targeted by a bard's fluid attack. The bard can teleport next to the creature.

## Condition: Mobile Flourish

**[Mobile Flourish](https://bg3.wiki/wiki/Mobile_Flourish)**

Duration: 1 turn

- Can teleport to the target hit with [Mobile Flourish](mobile-flourish-melee.md).

## How to learn

Classes:

- Class level 3: [College of Swords](../../classes/subclasses/college-of-swords.md)
