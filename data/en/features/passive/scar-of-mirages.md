---
id: scar-of-mirages
title_en: Scar of Mirages
section: features/passive
source_url: https://bg3.wiki/wiki/Scar_of_Mirages
source_revision: 433071
source_lastmod: '2026-11-28T13:26:50Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Passive features
uids:
- Scar_Mirage_Gur
---

# Scar of Mirages

**Scar of Mirages** is a passive feature that may apply [Confused](../../conditions/confused.md) to their attacks.

## Description

This character's attacks may apply Confused if its hit points are less than 90%.

## Technical details

UID

`Scar_Mirage_Gur`

Property flags: Highlighted

Stats functor context: `OnAttack`

## Condition: Confused

**[Confused](../../conditions/confused.md)**

Duration: 2 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 14)

- Affected entity is [hostile](../../core-rules/hostile.md) to everyone, wanders around aimlessly, and occasionally skips turns in its stupor

## How to learn

Used by creatures:

- [Cassivora Dophir](../../creatures/cassivora-dophir.md), [Gur Hunter Warrior (Scimitar)](../../creatures/gur-hunter-warrior-scimitar.md)

## Bugs

- This passive can cause Cassivora Dophir to become Confused when she uses an action that targets herself, such as [Dash](../actions/dash.md), while her healthpoints are less than 90%.
- No saving throw is shown in the combat log for this feature.
