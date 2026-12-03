---
id: net
title_en: Net
section: features/actions
source_url: https://bg3.wiki/wiki/Net
source_revision: 439961
source_lastmod: '2026-11-28T13:27:35Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Ranged unarmed attacks
- Actions
uids:
- Projectile_Net_Kuotoa
- Projectile_Net_Sahuagin
properties:
  Cost: Action
  Details:
  - Ranged Unarmed Attack Roll
  - 'Range: 8 m (27 ft)'
  - 'Recharge: Per combat'
---

# Net

**Net** is a class action available to [Kuo-Toa Hunters](../../creatures/kuo-toa-hunter.md) and [Sahuagin Hunters](../../creatures/sahuagin-hunter.md) which allows them to throw nets at their targets, possibly ensnaring them.

## Description

Throw a net to [Ensnare](../../conditions/ensnared-net.md) your target.

[Helping](help.md) the target frees them from the net.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - Ranged Unarmed [Attack Roll](../../core-rules/attacks.md)
  - Range: 8 m (27 ft)
  - Recharge: Per combat

## Technical details

UIDs

`Projectile_Net_Kuotoa`

`Projectile_Net_Sahuagin`

Spell flags

[IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Ensnared (Net)

**[Ensnared](../../conditions/ensnared-net.md)**

- Cannot move.
- [Attack Rolls](../../core-rules/attacks.md) against the affected entity have [Advantage](../../core-rules/advantage.md), while the entity's Attack Rolls and Dexterity [Saving Throws](../../core-rules/saving-throws.md) have [Disadvantage](../../core-rules/advantage.md).
- [Slashing](../../core-rules/damage-types/slashing.md) and [Fire](../../core-rules/damage-types/fire.md) damage remove the netting.

## How to learn

Used by creatures: [Kuo-Toa Hunter](../../creatures/kuo-toa-hunter.md) and [Sahuagin Hunter](../../creatures/sahuagin-hunter.md)
