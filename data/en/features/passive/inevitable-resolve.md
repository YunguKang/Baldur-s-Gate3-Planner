---
id: inevitable-resolve
title_en: Inevitable Resolve
section: features/passive
source_url: https://bg3.wiki/wiki/Inevitable_Resolve
source_revision: 447793
source_lastmod: '2026-11-28T13:22:52Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive features
uids:
- LOW_Raphael_ArchfiendWill
---

# Inevitable Resolve

**Inevitable Resolve** is a unique [Raphael](../../creatures/raphael.md) passive feature that prevents him from being controlled or incapacitated.

## Description

Effects that control or incapacitate creatures only last 1 turn against this being of pure infernal ambition.

## Technical details

UID

`LOW_Raphael_ArchfiendWill`

Stats functor context: `OnStatusApplied`

## Condition: Inevitable Resolve

**[Inevitable Resolve](../../conditions/inevitable-resolve-condition.md)**

Duration: 1 turn

- Any effect controlling or incapacitating this creature will cease at the end of its next turn.

## How to learn

Used by creatures:

- [Raphael](../../creatures/raphael.md)

## Notes

- This affects *only* the following conditions:
  - Any from the status groups: [Dominated](https://bg3.wiki/wiki/Dominated_(status_group)), [Incapacitated](../../conditions/technical/incapacitated-status-group.md), and [Restrained](../../conditions/technical/restrained-status-group.md)
  - By name: [Hold Monster](../../conditions/hold-monster-condition.md), [Otto's Irresistible Dance](../../conditions/ottos-irresistible-dance-condition.md), [Seized By Planar Binding](../../conditions/seized-by-planar-binding.md), [Turned](../../conditions/turned.md)
- Conditions in the status group [Frightened](../../conditions/technical/frightened-status-group.md) are *not* affected, and the [Fearful](../../conditions/fearful.md) condition can produce effects similar to incapacitation

## Brief preview

Only affected by 1 turn by any controlling and incapacitating effect.
