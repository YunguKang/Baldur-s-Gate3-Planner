---
id: defensive-attack
title_en: Defensive Attack
section: features/passive
source_url: https://bg3.wiki/wiki/Defensive_Attack
source_revision: 432255
source_lastmod: '2026-11-28T13:23:33Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Passive item features
- Passive features
uids:
- MAG_Defender_DefensiveStance_Passive
- Interrupt_MAG_Defender_Weapon
---

# Defensive Attack

**Defensive Attack** is a passive feature/reaction that lets the wielder of [Defender Greataxe](../../equipment/weapons/defender-greataxe.md) temporarily sacrifice one [Enchantment](../../core-rules/enchantment.md) level from the axe to gain +1 bonus AC and saving throws. This choice is given when making the first attack with the axe in a round.

## Description

When making your first attack of the round, you can reduce this weapon's enchantment by 1 to increase your [Armour Class](../../core-rules/armour-class.md) and [Saving Throw](../../core-rules/saving-throws.md) bonus by 1.

## Technical details

UID

`MAG_Defender_DefensiveStance_Passive`

Stats functor context: `OnAttack`

## Reaction: Defensive Attack

Defensive Attack

At the start of a round, you can reduce the weapon's additional attack bonus by 1 to increase your [Armour Class](../../core-rules/armour-class.md) and [Saving Throws](../../core-rules/saving-throws.md) by 1.

- Recharge: Per turn
- Ask
- UID `Interrupt_MAG_Defender_Weapon`

## Condition: Defensive Stance

**[Defensive Stance](https://bg3.wiki/wiki/Defensive_Stance)**

Duration: 1 turn

- You have +1 bonus to [Armour Class](../../core-rules/armour-class.md) and [Saving Throws](../../core-rules/saving-throws.md).

## How to learn

Granted by the weapons:

- [Defender Greataxe](../../equipment/weapons/defender-greataxe.md)

## Notes

- This provided reaction is only triggered when making the first attack with [Defender Greataxe](../../equipment/weapons/defender-greataxe.md) in a round. Subsequent attacks do not give an opportunity to activate this action.
- The -1 penalty to attack rolls from Defensive Attack is applied to the attack that triggers the reaction. The confirmation prompt for the reaction shows the attack roll as well as AC of the target, so the weilder can decline the reaction if it would turn a hit into a miss.
