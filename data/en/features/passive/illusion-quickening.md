---
id: illusion-quickening
title_en: Illusion Quickening
section: features/passive
source_url: https://bg3.wiki/wiki/Illusion_Quickening
source_revision: 432661
source_lastmod: '2026-11-28T13:25:20Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_ArcaneTrickster_Ring_Passive
---

# Illusion Quickening

**Illusion Quickening** is a passive feature that lets the wearer cast illusion or enchantment spells after making a weapon attack.

## Description

After hitting a creature with a weapon attack, you can cast [illusion](https://bg3.wiki/wiki/Illusion) or [enchantment](https://bg3.wiki/wiki/Enchantment_(school)) spells as a [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action).

## Technical details

UID

`MAG_ArcaneTrickster_Ring_Passive`

Stats functor context: `OnDamage`

## Condition: Quickening Incantation

**[Quickening Incantation](https://bg3.wiki/wiki/Quickening_Incantation)**

Duration: 1 turn

- You can cast [Illusion](https://bg3.wiki/wiki/Illusion) and [Enchantment](https://bg3.wiki/wiki/Enchantment_(school)) Spells as a bonus action.

## How to learn

Granted by the equipment:

- [Band of the Mystic Scoundrel](https://bg3.wiki/wiki/Band_of_the_Mystic_Scoundrel)

## Notes

- A character with Quickening Incantation condition cannot cast illusion or enchantment spells that turn as an action anymore, only as a bonus action.
  - Spells from other schools of magic may still be cast using their regular costs.
- The Quickening Incantation loses duration at the start of the turn, so an Opportunity Attack does not give a character this condition for their next turn.
- Illusion Quickening also works for illusion or enchantment spell scrolls, including [Disguise Kit](https://bg3.wiki/wiki/Disguise_Kit) which effectively counts as a [Disguise Self](https://bg3.wiki/wiki/Disguise_Self) scroll.

## Bugs

- Any weapon attack triggers Illusion Quickening, even against world items.
