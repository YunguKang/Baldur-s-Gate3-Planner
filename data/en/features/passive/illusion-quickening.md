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

After hitting a creature with a weapon attack, you can cast [illusion](../../lists/illusion.md) or [enchantment](../../lists/enchantment-school.md) spells as a [Bonus Action](../../core-rules/resources.md).

## Technical details

UID

`MAG_ArcaneTrickster_Ring_Passive`

Stats functor context: `OnDamage`

## Condition: Quickening Incantation

**[Quickening Incantation](../../conditions/quickening-incantation.md)**

Duration: 1 turn

- You can cast [Illusion](../../lists/illusion.md) and [Enchantment](../../lists/enchantment-school.md) Spells as a bonus action.

## How to learn

Granted by the equipment:

- [Band of the Mystic Scoundrel](../../equipment/rings/band-of-the-mystic-scoundrel.md)

## Notes

- A character with Quickening Incantation condition cannot cast illusion or enchantment spells that turn as an action anymore, only as a bonus action.
  - Spells from other schools of magic may still be cast using their regular costs.
- The Quickening Incantation loses duration at the start of the turn, so an Opportunity Attack does not give a character this condition for their next turn.
- Illusion Quickening also works for illusion or enchantment spell scrolls, including [Disguise Kit](../../items/consumables/disguise-kit.md) which effectively counts as a [Disguise Self](../../spells/level-1/disguise-self.md) scroll.

## Bugs

- Any weapon attack triggers Illusion Quickening, even against world items.
