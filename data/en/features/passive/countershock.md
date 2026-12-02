---
id: countershock
title_en: Countershock
section: features/passive
source_url: https://bg3.wiki/wiki/Countershock
source_revision: 432194
source_lastmod: '2026-11-28T13:26:24Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_ChargedLightning_Electrocute_Armor_Passive
---

# Countershock

**Countershock** is a passive feature that zaps enemies while they attack the user.

## Description

When the wearer takes damage while having [Lightning Charges](https://bg3.wiki/wiki/Lightning_Charges), the attacker must succeed a [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) or become [Shocked](https://bg3.wiki/wiki/Shocked).

## Technical details

UID

`MAG_ChargedLightning_Electrocute_Armor_Passive`

Property flags: Highlighted

Stats functor context: `OnDamaged`

## Condition: Shocked

**[Shocked](https://bg3.wiki/wiki/Shocked)**

Duration: 1 turn

[DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 14)

- Cannot take [Reactions](https://bg3.wiki/wiki/Resources#Reaction) and has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Ability Checks](https://bg3.wiki/wiki/Ability_Check) and [Saving Throws](https://bg3.wiki/wiki/Saving_Throws) using [Dexterity](https://bg3.wiki/wiki/Dexterity).

## How to learn

Granted by the equipment:

- [The Jolty Vest](https://bg3.wiki/wiki/The_Jolty_Vest)

## Bugs

- **Countershock** displays a saving throw in the combat log even when the wearer is without Lightning Charges, but [Shocked](https://bg3.wiki/wiki/Shocked) is not applied in this case.
