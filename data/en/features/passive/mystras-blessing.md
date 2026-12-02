---
id: mystras-blessing
title_en: Mystra's Blessing
section: features/passive
source_url: https://bg3.wiki/wiki/Mystra's_Blessing
source_revision: 438462
source_lastmod: '2026-11-28T13:23:32Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- UND_Tower_StaffBlessMystra_Passive
---

# Mystra's Blessing

**Mystra's Blessing** is a passive feature which boosts the wielder's [Bless](https://bg3.wiki/wiki/Bless) spell.

## Description

Creatures you [Bless](https://bg3.wiki/wiki/Bless) also gain [Mystra's Blessing](https://bg3.wiki/wiki/Mystra%27s_Blessing_(Staff_of_Arcane_Blessing)_(condition)) for an additional 1d4 bonus to spell attack rolls.*[See: Bugs]*

## Technical details

UID

`UND_Tower_StaffBlessMystra_Passive`

Stats functor context: `OnAttack`

## Condition: Mystra's Blessing (Staff of Arcane Blessing)

**[Mystra's Blessing](https://bg3.wiki/wiki/Mystra%27s_Blessing_(Staff_of_Arcane_Blessing))**

Duration: 10 turns

- +1d4 to [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll) made with spells

## How to learn

Granted by the weapons:

- [Staff of Arcane Blessing](https://bg3.wiki/wiki/Staff_of_Arcane_Blessing)

## Bugs

- The in-game description of this passive feature is not entirely correct, and reads as follows:

> *Bless grants an additional 1d4 to Saving Throws and Weapon Attack Rolls, and an additional 2d4 to Spell Attack Rolls.*

- Instead, creatures Blessed with the [Staff of Arcane Blessing](https://bg3.wiki/wiki/Staff_of_Arcane_Blessing) gain two separate conditions:
  - The regular [Bless condition](https://bg3.wiki/wiki/Bless_(condition)), which grants a 1d4 bonus to all saving throws and attack rolls.
  - The special [Mystra's Blessing condition](https://bg3.wiki/wiki/Mystra%27s_Blessing_(Staff_of_Arcane_Blessing)_(condition)), which grants another 1d4 bonus, but only to spell attack rolls.

- Specifically, it is possible to lose the regular Bless condition (due to the caster losing [concentration](https://bg3.wiki/wiki/Concentration)) while retaining the Mystra's Blessing condition. In this case, the creature is left with a 1d4 bonus to spell attack rolls, but loses the other 1d4 bonuses, despite the tooltip of the condition claiming otherwise.

- Mystra's Blessing is only applied when Bless is cast using a level 1 or level 2 spell slot, in addition to the once-per-day version granted by the staff itself.
