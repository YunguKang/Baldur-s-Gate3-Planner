---
id: defensive-duellist
title_en: Defensive Duellist
section: features/passive
source_url: https://bg3.wiki/wiki/Defensive_Duellist
source_revision: 438968
source_lastmod: '2026-11-28T13:22:07Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Bugs
- Passive features
uids:
- DefensiveDuelist
- Interrupt_DefensiveDuelist
properties:
  Details: 'Cost: Reaction'
---

# Defensive Duellist

**Defensive Duellist** is a [passive feature](https://bg3.wiki/wiki/Passive_feature)/reaction granted by the [feat](https://bg3.wiki/wiki/Feat) of the same name. If attacked while wielding a [Finesse](https://bg3.wiki/wiki/Finesse) weapon, a character can temporarily increase their [Armour Class](https://bg3.wiki/wiki/Armour_Class).

## Description

When attacked while wielding a [Finesse](https://bg3.wiki/wiki/Finesse) weapon you're [proficient](https://bg3.wiki/wiki/Proficient) with, you can use a [Reaction](https://bg3.wiki/wiki/Resources#Reaction) to add your [Proficiency Bonus](https://bg3.wiki/wiki/Proficiency_Bonus) to your [Armour Class](https://bg3.wiki/wiki/Armour_Class), possibly causing the attack to miss.

## Properties

- **Details**: Cost: [Reaction](https://bg3.wiki/wiki/Resources#Reaction)

## Technical details

UID

`DefensiveDuelist`

Property flags: Highlighted

## Reaction: Defensive Duellist

Defensive Duellist (Reaction)

When attacked with a melee attack, add your [Proficiency Bonus](https://bg3.wiki/wiki/Proficiency_Bonus) to your [Armour Class](https://bg3.wiki/wiki/Armour_Class), possibly causing attacks to miss.

Requires a [Finesse](https://bg3.wiki/wiki/Finesse) weapon you are [proficient](https://bg3.wiki/wiki/Proficient) in.

- Targets: Self
- UID `Interrupt_DefensiveDuelist`

## How to learn

Granted by the feats: [Defensive Duellist (feat)](https://bg3.wiki/wiki/Defensive_Duellist_(feat))

## Notes

- Though not explicitly stated, the weapon equipped in the *main hand* is required to have the [Finesse](https://bg3.wiki/wiki/Finesse) property.
- Defensive Duellist *only* triggers when it is capable of turning a melee attack hit into a miss.
- Defensive Duelist does not change the user's Armour Class. Instead, it subtracts the user's Proficiency Bonus from the enemy's attack roll.

## Bugs

- Unlike similar reactions (e.g., [Shield Master: Block](https://bg3.wiki/wiki/Shield_Master:_Block)), the icon for Defensive Duellist in the reactions tab does not "grey out" when the reaction is unavailable due to an incompatible main hand weapon.
