---
id: toxic-secretions
title_en: Toxic Secretions
section: features/passive
source_url: https://bg3.wiki/wiki/Toxic_Secretions
source_revision: 438264
source_lastmod: '2026-11-28T13:25:12Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive features
uids:
- HAG_KillerFrogReaction
---

# Toxic Secretions

**Toxic Secretions** is a passive feature which can cause [Madness](../../conditions/madness.md) in an enemy making a melee attack against the user.

## Description

When an enemy makes a melee attack against the frog, they need to succeed a [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md), or succumb to [Madness](../../conditions/madness.md) for two turns.

Mad creatures lose control of themselves and become hostile to everyone around them.

## Technical details

UID

`HAG_KillerFrogReaction`

Stats functor context: `OnAttacked`

## Condition: Madness

**[Madness](../../conditions/madness.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- [Hostile](../../core-rules/hostile.md) to everyone in the vicinity.

## How to learn

Used by creatures:

- [Addled Frog](../../creatures/addled-frog.md)
