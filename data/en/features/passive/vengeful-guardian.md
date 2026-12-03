---
id: vengeful-guardian
title_en: Vengeful Guardian
section: features/passive
source_url: https://bg3.wiki/wiki/Vengeful_Guardian
source_revision: 433417
source_lastmod: '2026-11-28T13:22:33Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive features
uids:
- UND_AdamantineGolem_Aggro
---

# Vengeful Guardian

**Vengeful Guardian** is a passive feature of [Grym](../../creatures/grym.md), which causes it to always attack the last creature that struck it.

## Description

Grym always attacks the last creature that hit it if possible.

## Technical details

UID

`UND_AdamantineGolem_Aggro`

Property flags: Highlighted

Stats functor context: `OnDamaged`, `OnDamagedPrevented`

## Condition: Prime Target

**[Prime Target](../../conditions/prime-target.md)**

Duration: 1 turn

- You have drawn [Grym](../../creatures/grym.md)'s ire.
- Grym will attempt to attack this creature if possible.

## How to learn

Used by creatures:

- [Grym](../../creatures/grym.md)
