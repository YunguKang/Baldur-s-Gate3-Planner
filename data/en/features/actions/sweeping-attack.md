---
id: sweeping-attack
title_en: Sweeping Attack
section: features/actions
source_url: https://bg3.wiki/wiki/Sweeping_Attack
source_revision: 448893
source_lastmod: '2026-11-28T13:25:05Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Melee weapon attacks
- Actions
- Combat manoeuvres
- Bugs
uids:
- Zone_SweepingAttack
properties:
  Cost: Action + Superiority Die
  Damage: Superiority Die
  Details:
  - Melee Weapon Attack Roll
  - 'AoE: 2 m (7 ft) Cone'
  - 'Targets: All enemies and items in the cone'
---

# Sweeping Attack

**Sweeping Attack** is a class action using Superiority Dice available to [Battle Master](../../classes/subclasses/battle-master.md) Fighters.

## Description

Swing your weapon in a rapid, sweeping arc to attack multiple enemies at once. Roll your superiority die for damage.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Superiority Die](../other/superiority-die.md)
- **Damage**: [Superiority Die](https://bg3.wiki/wiki/Battlemaster#Superiority_dice)
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - AoE: 2 m (7 ft) Cone
  - Targets: All enemies and items in the cone

## At higher levels

At level 10 with [Improved Combat Superiority](../passive/improved-combat-superiority.md), the damage increases to 1d10.

## Technical details

UID

`Zone_SweepingAttack`

Spell flags

[IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## How to learn

Classes:

- Class level 3: [Battle Master](../../classes/subclasses/battle-master.md)

Granted by features:

- [Sweeping Attack](../passive/sweeping-attack-passive-feature.md)

## Notes

- Most normal damage bonuses do not apply to this attack, including the [weapon enchantment](../../core-rules/enchantment.md), [Strength](../../core-rules/abilities/strength.md) modifier, and [Great Weapon Master](../../feats/feats.md) damage (though the accuracy penalty is still applied). As a result, this action deals significantly less damage than similar attacks like [Tiger's Bloodlust](tigers-bloodlust.md), [Slashing Flourish](slashing-flourish-melee.md), or even the basic [Cleave](cleave.md).
- Unlike other manoeuvres, this action consumes the [Superiority Die](../other/superiority-die.md) even if all attacks miss.

## Bugs

- This action does not trigger [weapon functors](../../lists/list-of-weapons-with-weapon-functors.md).
