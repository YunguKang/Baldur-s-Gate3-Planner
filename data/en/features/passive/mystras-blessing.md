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

**Mystra's Blessing** is a passive feature which boosts the wielder's [Bless](../../spells/level-1/bless.md) spell.

## Description

Creatures you [Bless](../../spells/level-1/bless.md) also gain [Mystra's Blessing](../../conditions/mystras-blessing-staff-of-arcane-blessing.md) for an additional 1d4 bonus to spell attack rolls.*[See: Bugs]*

## Technical details

UID

`UND_Tower_StaffBlessMystra_Passive`

Stats functor context: `OnAttack`

## Condition: Mystra's Blessing (Staff of Arcane Blessing)

**[Mystra's Blessing](../../conditions/mystras-blessing-staff-of-arcane-blessing.md)**

Duration: 10 turns

- +1d4 to [Attack Rolls](../../core-rules/attacks.md) made with spells

## How to learn

Granted by the weapons:

- [Staff of Arcane Blessing](../../equipment/weapons/staff-of-arcane-blessing.md)

## Bugs

- The in-game description of this passive feature is not entirely correct, and reads as follows:

> *Bless grants an additional 1d4 to Saving Throws and Weapon Attack Rolls, and an additional 2d4 to Spell Attack Rolls.*

- Instead, creatures Blessed with the [Staff of Arcane Blessing](../../equipment/weapons/staff-of-arcane-blessing.md) gain two separate conditions:
  - The regular [Bless condition](../../conditions/bless-condition.md), which grants a 1d4 bonus to all saving throws and attack rolls.
  - The special [Mystra's Blessing condition](../../conditions/mystras-blessing-staff-of-arcane-blessing.md), which grants another 1d4 bonus, but only to spell attack rolls.

- Specifically, it is possible to lose the regular Bless condition (due to the caster losing [concentration](../../core-rules/concentration.md)) while retaining the Mystra's Blessing condition. In this case, the creature is left with a 1d4 bonus to spell attack rolls, but loses the other 1d4 bonuses, despite the tooltip of the condition claiming otherwise.

- Mystra's Blessing is only applied when Bless is cast using a level 1 or level 2 spell slot, in addition to the once-per-day version granted by the staff itself.
