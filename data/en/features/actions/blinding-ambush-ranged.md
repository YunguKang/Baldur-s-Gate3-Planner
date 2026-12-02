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

This page is about content exclusive to [Honour mode](https://bg3.wiki/wiki/Honour_mode).

**Blinding Ambush** is a [legendary action](https://bg3.wiki/wiki/Legendary_action) used by [Yurgir](https://bg3.wiki/wiki/Yurgir) when a target marked by [Watchful Hunt](https://bg3.wiki/wiki/Watchful_Hunt) attacks or casts a spell. It is a ranged attack that deals radiant damage and possibly blinds the marked target. Yurgir also has a [melee variant](https://bg3.wiki/wiki/Blinding_Ambush_(melee)) of this attack.

## Description

Try to [Blind](https://bg3.wiki/wiki/Blinded) a [Hunted](https://bg3.wiki/wiki/Hunted) creature before it attacks or casts a spell against you.

## Properties

Damage: 5~505d10 [Radiant](https://bg3.wiki/wiki/Radiant)

- **Details**
  - Ranged Weapon [Attack Roll](https://bg3.wiki/wiki/Attack_Roll) (On Miss: Targets still take half damage)
  - Range: 18 m (60 ft)
  - Recharge: Per turn

## Technical details

UIDs

`Projectile_SHA_Orthon_BlindingPursuit_Ranged`

Actual attack

`Interrupt_SHA_Orthon_BlindingPursuit_Ranged`

Reaction which triggers the attack

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), IsDefaultWeaponAction, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## Condition: Blinded

**[Blinded](https://bg3.wiki/wiki/Blinded)**

Duration: 2 turns

- Has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll). Range of attacks and spells reduced to 3 m (10 ft).
- Attack Rolls against Blinded creatures have [Advantage](https://bg3.wiki/wiki/Advantage).

## How to learn

Used by creatures: [Yurgir](https://bg3.wiki/wiki/Yurgir)

## Notes

- Unlike the melee version, the ranged version has no save for the [Blinded](https://bg3.wiki/wiki/Blinded) effect.
