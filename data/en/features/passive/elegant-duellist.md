---
id: elegant-duellist
title_en: Elegant Duellist
section: features/passive
source_url: https://bg3.wiki/wiki/Elegant_Duellist
source_revision: 432485
source_lastmod: '2026-11-28T13:24:13Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Passive item features
- Passive features
uids:
- MAG_TheDueller_ImprovedDuelist_Passive
---

# Elegant Duellist

**Elegant Duellist** is a passive feature that increases your critical hit chance and reactivity.

## Description

While your off-hand is empty, you score a [Critical Hit](../../core-rules/critical-hit.md) when rolling a 19. Moreover, you gain an additional [Reaction](../../core-rules/resources.md) per turn.

## Technical details

UID

`MAG_TheDueller_ImprovedDuelist_Passive`

Boost context: `OnCreate`, `OnEquip`

Stats functor context: `OnDamage`

## Condition: Bleeding

**[Bleeding](../../conditions/bleeding.md)**

Duration: 3 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 15)

- Takes 2 [Slashing](../../core-rules/damage-types/slashing.md)[DRS](../../core-rules/damage-mechanics.md) damage at the start of each turn and has [Disadvantage](../../core-rules/advantage.md) on [Constitution](../../core-rules/abilities/constitution.md) [Saving Throws](../../core-rules/saving-throws.md).
- Removed by healing.

## How to learn

Granted by the weapons:

- [Duellist's Prerogative](../../equipment/weapons/duellists-prerogative.md)

## Notes

- Although not explicitly stated as with most other critical threshold reducing items, the critical hit reduction provided here stacks with all other sources (of increased critical hit range).
- This passive only applies [Bleeding](../../conditions/bleeding.md) to targets with the [Compelled to Duel](https://bg3.wiki/wiki/Compelled_to_Duel) condition, applied by [Challenge to Duel](../actions/challenge-to-duel.md) from [Duellist's Prerogative](../../equipment/weapons/duellists-prerogative.md).
