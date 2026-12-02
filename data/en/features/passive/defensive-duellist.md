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

**Defensive Duellist** is a [passive feature](../../core-rules/passive-feature.md)/reaction granted by the [feat](../../feats/feats.md) of the same name. If attacked while wielding a [Finesse](../../equipment/weapon-properties/finesse.md) weapon, a character can temporarily increase their [Armour Class](../../core-rules/armour-class.md).

## Description

When attacked while wielding a [Finesse](../../equipment/weapon-properties/finesse.md) weapon you're [proficient](../../core-rules/proficiency.md) with, you can use a [Reaction](../../core-rules/resources.md) to add your [Proficiency Bonus](../../core-rules/proficiency.md) to your [Armour Class](../../core-rules/armour-class.md), possibly causing the attack to miss.

## Properties

- **Details**: Cost: [Reaction](../../core-rules/resources.md)

## Technical details

UID

`DefensiveDuelist`

Property flags: Highlighted

## Reaction: Defensive Duellist

Defensive Duellist (Reaction)

When attacked with a melee attack, add your [Proficiency Bonus](../../core-rules/proficiency.md) to your [Armour Class](../../core-rules/armour-class.md), possibly causing attacks to miss.

Requires a [Finesse](../../equipment/weapon-properties/finesse.md) weapon you are [proficient](../../core-rules/proficiency.md) in.

- Targets: Self
- UID `Interrupt_DefensiveDuelist`

## How to learn

Granted by the feats: [Defensive Duellist (feat)](https://bg3.wiki/wiki/Defensive_Duellist_(feat))

## Notes

- Though not explicitly stated, the weapon equipped in the *main hand* is required to have the [Finesse](../../equipment/weapon-properties/finesse.md) property.
- Defensive Duellist *only* triggers when it is capable of turning a melee attack hit into a miss.
- Defensive Duelist does not change the user's Armour Class. Instead, it subtracts the user's Proficiency Bonus from the enemy's attack roll.

## Bugs

- Unlike similar reactions (e.g., [Shield Master: Block](shield-master-block.md)), the icon for Defensive Duellist in the reactions tab does not "grey out" when the reaction is unavailable due to an incompatible main hand weapon.
