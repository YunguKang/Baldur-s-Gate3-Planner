---
id: isolated-prey
title_en: Isolated Prey
section: features/passive
source_url: https://bg3.wiki/wiki/Isolated_Prey
source_revision: 447321
source_lastmod: '2026-11-28T13:23:03Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Passive features
uids:
- LOW_Guildhall_IsolatedPrey
---

# Isolated Prey

**Isolated Prey** is passive feature gives a creature [Advantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md) against targets that do not have allies within 5m.

## Description

This creature has Advantage on Attack Rolls against targets that do not have allies within 5m.

## Technical details

UID

`LOW_Guildhall_IsolatedPrey`

Property flags: Highlighted

## How to learn

Used by creatures:

- [Nine-Fingers Keene](../../creatures/nine-fingers-keene.md)

## Bugs

- This feature is incorrectly coded, and instead of providing advantage against targets that do not have an ally within 5 m (17 ft) of themselves, it instead provides advantage against targets that do not have an ally of Nine-Fingers Keene within 1.5 m (5 ft) of themselves. This effectively provides Nine-Fingers Keene with advantage against all targets that are not currently engaged in melee combat with another creature.
