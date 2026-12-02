---
id: chilling-counter
title_en: Chilling Counter
section: features/passive
source_url: https://bg3.wiki/wiki/Chilling_Counter
source_revision: 432169
source_lastmod: '2026-11-28T13:23:33Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_FrostTalon_ChillingCounter_Passive
---

# Chilling Counter

**Chilling Counter** is a passive feature which chills a creature that misses you with an attack.

## Description

When a creature misses you with an attack, it receives [Chilled](https://bg3.wiki/wiki/Chilled) for 2 turns.*[See: Bugs]*

## Technical details

UID

`MAG_FrostTalon_ChillingCounter_Passive`

Stats functor context: `OnAttacked`

## Condition: Chilled

**[Chilled](https://bg3.wiki/wiki/Chilled)**

Duration: 2 turns

- Affected entity is [vulnerable](https://bg3.wiki/wiki/Vulnerable) to [Cold](https://bg3.wiki/wiki/Cold) damage and [resistant](https://bg3.wiki/wiki/Resistant) to [Fire](https://bg3.wiki/wiki/Fire) damage.
- Applying [Wet](https://bg3.wiki/wiki/Wet) to a chilled entity will make it [Frozen](https://bg3.wiki/wiki/Frozen) for Duration: 1 turn.

## How to learn

Granted by the weapons:

- [Cold Snap](https://bg3.wiki/wiki/Cold_Snap)

## Bugs

- The in-game description for Chilling Counter says there is a [DC](https://bg3.wiki/wiki/Dice_rolls#Save_DCs) 13 [Constitution](https://bg3.wiki/wiki/Constitution) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw), but in fact there is no saving throw to avoid the effect; chilled is applied on every missed attack.
