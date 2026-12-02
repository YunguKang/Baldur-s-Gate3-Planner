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

When the wearer takes damage while having [Lightning Charges](../../conditions/lightning-charges.md), the attacker must succeed a [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throw](../../core-rules/saving-throws.md) or become [Shocked](../../conditions/shocked.md).

## Technical details

UID

`MAG_ChargedLightning_Electrocute_Armor_Passive`

Property flags: Highlighted

Stats functor context: `OnDamaged`

## Condition: Shocked

**[Shocked](../../conditions/shocked.md)**

Duration: 1 turn

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 14)

- Cannot take [Reactions](../../core-rules/resources.md) and has [Disadvantage](../../core-rules/advantage.md) on [Ability Checks](../../core-rules/abilities.md) and [Saving Throws](../../core-rules/saving-throws.md) using [Dexterity](../../core-rules/abilities/dexterity.md).

## How to learn

Granted by the equipment:

- [The Jolty Vest](../../equipment/armour/the-jolty-vest.md)

## Bugs

- **Countershock** displays a saving throw in the combat log even when the wearer is without Lightning Charges, but [Shocked](../../conditions/shocked.md) is not applied in this case.
