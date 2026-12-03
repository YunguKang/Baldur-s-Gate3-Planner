---
id: throw-damage-immunity
title_en: Throw Damage Immunity
section: features/passive
source_url: https://bg3.wiki/wiki/Throw_Damage_Immunity
source_revision: 433347
source_lastmod: '2026-11-28T13:26:54Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Passive features
uids:
- ImmuneToThrowDamage
---

# Throw Damage Immunity

**Throw Damage Immunity** is a passive feature exclusive to [Boo](../../creatures/boo.md) which prevents him from receiving any damage when thrown.

## Description

Creature is immune to being damaged by being thrown.

## Technical details

UID

`ImmuneToThrowDamage`

Property flags: Highlighted

## How to learn

Used by creatures:

- [Boo](../../creatures/boo.md)

## Bugs

- When thrown, characters receive one turn of a hidden technical condition `PRONE_AFTER_THROW` that is removed on taking damage, and when removed applies [Prone](../../conditions/prone.md) to the character. Normally, the damage taken from being thrown would trigger the removal of this technical condition and apply Prone, but this passive prevents that damage. Instead, the technical condition remains and ticks down at the start of the thrown character's turn, causing a delayed application of Prone.
