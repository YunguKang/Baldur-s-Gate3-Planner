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

While your off-hand is empty, you score a [Critical Hit](https://bg3.wiki/wiki/Critical_Hit) when rolling a 19. Moreover, you gain an additional [Reaction](https://bg3.wiki/wiki/Resources#Reaction) per turn.

## Technical details

UID

`MAG_TheDueller_ImprovedDuelist_Passive`

Boost context: `OnCreate`, `OnEquip`

Stats functor context: `OnDamage`

## Condition: Bleeding

**[Bleeding](https://bg3.wiki/wiki/Bleeding)**

Duration: 3 turns

[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 15)

- Takes 2 [Slashing](https://bg3.wiki/wiki/Slashing)[DRS](https://bg3.wiki/wiki/Damage_rider_as_source) damage at the start of each turn and has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Constitution](https://bg3.wiki/wiki/Constitution) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Removed by healing.

## How to learn

Granted by the weapons:

- [Duellist's Prerogative](https://bg3.wiki/wiki/Duellist%27s_Prerogative)

## Notes

- Although not explicitly stated as with most other critical threshold reducing items, the critical hit reduction provided here stacks with all other sources (of increased critical hit range).
- This passive only applies [Bleeding](https://bg3.wiki/wiki/Bleeding) to targets with the [Compelled to Duel](https://bg3.wiki/wiki/Compelled_to_Duel) condition, applied by [Challenge to Duel](https://bg3.wiki/wiki/Challenge_to_Duel) from [Duellist's Prerogative](https://bg3.wiki/wiki/Duellist%27s_Prerogative).
