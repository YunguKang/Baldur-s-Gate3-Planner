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

**Defensive Attack** is a passive feature/reaction that lets the wielder of [Defender Greataxe](https://bg3.wiki/wiki/Defender_Greataxe) temporarily sacrifice one [Enchantment](https://bg3.wiki/wiki/Enchantment) level from the axe to gain +1 bonus AC and saving throws. This choice is given when making the first attack with the axe in a round.

## Description

When making your first attack of the round, you can reduce this weapon's enchantment by 1 to increase your [Armour Class](https://bg3.wiki/wiki/Armour_Class) and [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) bonus by 1.

## Technical details

UID

`MAG_Defender_DefensiveStance_Passive`

Stats functor context: `OnAttack`

## Reaction: Defensive Attack

Defensive Attack

At the start of a round, you can reduce the weapon's additional attack bonus by 1 to increase your [Armour Class](https://bg3.wiki/wiki/Armour_Class) and [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) by 1.

- Recharge: Per turn
- Ask
- UID `Interrupt_MAG_Defender_Weapon`

## Condition: Defensive Stance

**[Defensive Stance](https://bg3.wiki/wiki/Defensive_Stance)**

Duration: 1 turn

- You have +1 bonus to [Armour Class](https://bg3.wiki/wiki/Armour_Class) and [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).

## How to learn

Granted by the weapons:

- [Defender Greataxe](https://bg3.wiki/wiki/Defender_Greataxe)

## Notes

- This provided reaction is only triggered when making the first attack with [Defender Greataxe](https://bg3.wiki/wiki/Defender_Greataxe) in a round. Subsequent attacks do not give an opportunity to activate this action.
- The -1 penalty to attack rolls from Defensive Attack is applied to the attack that triggers the reaction. The confirmation prompt for the reaction shows the attack roll as well as AC of the target, so the weilder can decline the reaction if it would turn a hit into a miss.
