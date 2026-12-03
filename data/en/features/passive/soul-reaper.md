---
id: soul-reaper
title_en: Soul Reaper
section: features/passive
source_url: https://bg3.wiki/wiki/Soul_Reaper
source_revision: 437927
source_lastmod: '2026-11-28T13:23:03Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive features
uids:
- LOW_Raphael_Reaper
---

# Soul Reaper

**Soul Reaper** is a passive unique to [Raphael](../../creatures/raphael.md) which increases his lethality when he [downs](../../conditions/downed.md) a creature.

## Description

When Raphael reduces an enemy's hit points to 0, he [Severs](../../conditions/severed-soul.md) the soul from their body.

## Technical details

UID

`LOW_Raphael_Reaper`

Property flags: Highlighted

Stats functor context: `OnDamage`

## Condition: Severed Soul

**[Severed Soul](../../conditions/severed-soul.md)**

- With no soul to motivate it, the affected entity has [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md) and all [Ability Checks](../../core-rules/abilities.md) until [Restore Soul](../actions/restore-soul.md) is cast on a Soul Pillar or [Raphael](../../creatures/raphael.md).

## How to learn

Used by creatures:

- [Raphael](../../creatures/raphael.md)

## Notes

- As of [Patch #7](../../meta/patch-notes.md), this no longer applies to [Undead](../../races/undead.md) or [Constructs](../../creatures/construct.md), as they do not have souls. It also no longer applies to [Fiends](../../races/fiend.md), as they are entities whose souls and bodies are fused into a single unit of planar essence.

## Brief preview

[Severs](https://bg3.wiki/wiki/Severed_Soul_(condition)) the souls of enemies upon reducing their [HP](https://bg3.wiki/wiki/HP) to 0.
