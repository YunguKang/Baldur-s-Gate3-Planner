---
id: berserk
title_en: Berserk
section: features/passive
source_url: https://bg3.wiki/wiki/Berserk
source_revision: 432117
source_lastmod: '2026-11-28T13:22:52Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Passive features
uids:
- SHA_FleshGolem_Berserk
- Interrupt_Berserk_FleshGolem
---

# Berserk

**Berserk** is a [Flesh](../../creatures/flesh.md) passive feature. This passive feature allows the entity to go [Berserk](../../conditions/berserk-condition.md) if its health diminishes.

## Description

This entity will go [Berserk](../../conditions/berserk-condition.md) if its health diminishes.

## Technical details

UID

`SHA_FleshGolem_Berserk`

Property flags: Highlighted

Stats functor context: `OnHealed`

## Reaction: Corpulent Rage

Corpulent Rage

As your health diminishes, let out a bone-quaking roar that pushes back anyone near you, and go [Berserk](../../conditions/berserk-condition.md).

- Targets: Self
- UID `Interrupt_Berserk_FleshGolem`

## How to learn

Used by creatures:

- [Flesh](../../creatures/flesh.md)

## Notes

- This reaction uses the class action [Corpulent Rage](../actions/corpulent-rage.md) when triggered.
- The reaction will not trigger if the user is [Blinded](../../conditions/technical/blinded-status-group.md).
