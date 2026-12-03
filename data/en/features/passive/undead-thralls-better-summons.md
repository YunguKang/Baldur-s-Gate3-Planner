---
id: undead-thralls-better-summons
title_en: 'Undead Thralls: Better Summons'
section: features/passive
source_url: https://bg3.wiki/wiki/Undead_Thralls:_Better_Summons
source_revision: 433389
source_lastmod: '2026-11-28T13:22:46Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Class features
- Passive features
uids:
- UndeadThrall_BetterSummon
---

# Undead Thralls: Better Summons

**Undead Thralls: Better Summons** is a [Necromancy School](../../classes/subclasses/necromancy-school.md) Wizard passive feature that enhances the undead you raise with **Animate Dead**. They gain additional hit points and extra damage.

## Description

Creatures created with [Animate Dead](../../spells/level-3/animate-dead.md) have additional hit points equal to your wizard level, and your [Proficiency Bonus](../../core-rules/proficiency.md) is added to their damage.

## Technical details

UID

`UndeadThrall_BetterSummon`

Property flags: Highlighted

## How to learn

Classes:

- Class level 6: [Necromancy School](../../classes/subclasses/necromancy-school.md)

## Notes

- It is not stated in the description, but affected summons also use the summoner's proficiency bonus for their attack roll. This is useful for high-level wizards summoning lower level undead since their attack rolls benefit from the higher proficiency bonus.

## Bugs

- Due to a coding error, zombies summoned via [Animate Dead: Zombie Battalion](../../spells/level-4/animate-dead-zombie-battalion.md) and ghouls summoned via [Animate Dead: Ghoul](../../spells/level-5/animate-dead-ghoul.md) by a wizard with this feature, while affected by [Rejuvenating Miasma](../../conditions/rejuvenating-miasma.md), fail to spawn unless a corpse is targeted, wasting the spell slot used to cast Animate Dead.
