---
id: blinding-ambush-ranged
title_en: Blinding Ambush (ranged)
section: features/actions
source_url: https://bg3.wiki/wiki/Blinding_Ambush_(ranged)
source_revision: 416564
source_lastmod: '2026-11-28T13:29:06Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Honour mode
- Weapon actions
- Ranged weapon attacks
- Sources of Radiant damage
- Reactions
- Legendary actions
uids:
- Projectile_SHA_Orthon_BlindingPursuit_Ranged
- Interrupt_SHA_Orthon_BlindingPursuit_Ranged
properties:
  Details:
  - 'Ranged Weapon Attack Roll (On Miss: Targets still take half damage)'
  - 'Range: 18 m (60 ft)'
  - 'Recharge: Per turn'
---

# Blinding Ambush (ranged)

This page is about content exclusive to [Honour mode](../../core-rules/difficulty.md).

**Blinding Ambush** is a [legendary action](../honour-mode/legendary-actions.md) used by [Yurgir](../../creatures/yurgir.md) when a target marked by [Watchful Hunt](watchful-hunt.md) attacks or casts a spell. It is a ranged attack that deals radiant damage and possibly blinds the marked target. Yurgir also has a [melee variant](blinding-ambush-melee.md) of this attack.

## Description

Try to [Blind](../../conditions/blinded.md) a [Hunted](../../conditions/hunted.md) creature before it attacks or casts a spell against you.

## Properties

Damage: 5~505d10 [Radiant](../../core-rules/damage-types/radiant.md)

- **Details**
  - Ranged Weapon [Attack Roll](../../core-rules/attacks.md) (On Miss: Targets still take half damage)
  - Range: 18 m (60 ft)
  - Recharge: Per turn

## Technical details

UIDs

`Projectile_SHA_Orthon_BlindingPursuit_Ranged`

Actual attack

`Interrupt_SHA_Orthon_BlindingPursuit_Ranged`

Reaction which triggers the attack

Spell flags

[HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), IsDefaultWeaponAction, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## Condition: Blinded

**[Blinded](../../conditions/blinded.md)**

Duration: 2 turns

- Has [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md). Range of attacks and spells reduced to 3 m (10 ft).
- Attack Rolls against Blinded creatures have [Advantage](../../core-rules/advantage.md).

## How to learn

Used by creatures: [Yurgir](../../creatures/yurgir.md)

## Notes

- Unlike the melee version, the ranged version has no save for the [Blinded](../../conditions/blinded.md) effect.
