---
id: multiattack-shadow-druid
title_en: Multiattack (Shadow Druid)
section: features/actions
source_url: https://bg3.wiki/wiki/Multiattack_(Shadow_Druid)
source_revision: 448719
source_lastmod: '2026-11-28T13:28:23Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Ranged weapon attacks
uids:
- Projectile_ExtraAttack
properties:
  Details:
  - Ranged Weapon Attack Roll
  - 'Range: 18 m (60 ft)'
  - 'Recharge: Per turn'
---

# Multiattack (Shadow Druid)

> This article is about the extra attack action used by some NPCs. For other uses, see [Multiattack (disambiguation)](https://bg3.wiki/wiki/Multiattack_(disambiguation)).

**Multiattack (Ranged)** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) that is used by several [Shadow Druids](../../lore/shadow-druids.md). It is a free attack that can be performed after making another attack, akin to [Extra Attack](../passive/extra-attack.md).

## Description

Make an additional ranged attack with your equipped weapon.

## Properties

DamageNormal weapon damage

- **Details**
  - Ranged Weapon [Attack Roll](../../core-rules/attacks.md)
  - Range: 18 m (60 ft)
  - Recharge: Per turn

## Technical details

UID

`Projectile_ExtraAttack`

Spell flags

CanDualWield, [HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [IsAttack](../../spells/technical/isattack-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## How to learn

Used by creatures: [Pinta](../../creatures/pinta.md) and [Olodan](../../creatures/olodan.md)

## Notes

- This seems to be an early implementation of [Extra Attack](../passive/extra-attack.md) since the name is `Projectile_ExtraAttack` and the action is a free attack usable only after performing another attack.
- This action is unusable except by the AI. If one the druids with this action is reanimated with [Animating Spores](animating-spores.md), it will be under direct control of the party. In this case, the attack will be unusable since it cannot target anything.
