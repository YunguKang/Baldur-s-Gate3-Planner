---
id: wild-magic-enchant-weapons
title_en: 'Wild Magic: Enchant Weapons'
section: features/actions
source_url: https://bg3.wiki/wiki/Wild_Magic:_Enchant_Weapons
source_revision: 439235
source_lastmod: '2026-11-28T13:21:56Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bugs
uids:
- Shout_WildMagic_Enchant
properties:
  Details: 'AoE: 6 m (20 ft) Radius'
---

# Wild Magic: Enchant Weapons

**Wild Magic: Enchant Weapons** is a [Wild Magic sorcerer](../../classes/subclasses/wild-magic-sorcerer-subclass.md) free action which is randomly used when triggered by a [Wild Magic](../passive/wild-magic-passive-feature.md) roll; it allows them to magically empower the weapon of every nearby creature, allowing each to make a single powerful strike.

## Description

Enchant the weapon of each creature within 6 m (20 ft). Their next attack*[See: Bugs]* is a [Critical Hit](../../core-rules/critical-hit.md) and deals an additional 1d4 [Force](../../core-rules/damage-types/force.md).

## Properties

- **Details**: AoE: 6 m (20 ft) Radius

## Technical details

UID

`Shout_WildMagic_Enchant`

## Condition: Wild Magic: Enchant Weapons

**[Wild Magic: Enchant Weapons](https://bg3.wiki/wiki/Wild_Magic:_Enchant_Weapons_(condition))**

Duration: Until [long rest](../../core-rules/resting.md)

- The next attack with this weapon is a [Critical Hit](../../core-rules/critical-hit.md) and deals an additional 1d4 [Force](../../core-rules/damage-types/force.md).

## How to learn

Classes:

- Class level 1: [Wild Magic (sorcerer subclass)](../../classes/subclasses/wild-magic-sorcerer-subclass.md)

## Notes

- If the character is dual wielding weapons, only the main hand is enchanted with additional 1d4 [Force](../../core-rules/damage-types/force.md). Similarly, if the character has melee weapons at hand, ranged weapons are not affected (and vice-versa).
- The character triggers the auto critical hit when attacking with the enchanted weapon at main hand.
- As the enchanted weapon attack is a guaranteed Critical Hit, the actual extra damage dealt is 2d4 [Force](../../core-rules/damage-types/force.md).

## Bugs

- As the additional 1d4 [Force](../../core-rules/damage-types/force.md) is applied to the *weapon* with long rest duration, if the weapon is moved to offhand or to a character who was not enchanted, attacking with this weapon is an auto critical hit, but the extra damage effect *does not expire* after a hit.
- If the enchanted character loses the condition (e.g. by dying), they can keep use the weapon with bonus until long rest.
