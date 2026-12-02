---
id: heart-of-the-storm
title_en: Heart of the Storm
section: features/passive
source_url: https://bg3.wiki/wiki/Heart_of_the_Storm
source_revision: 432627
source_lastmod: '2026-11-28T13:22:32Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Bugs
- Class features
- Passive features
uids:
- HeartOfTheStorm
- Interrupt_HeartOfTheStorm_Lightning
- Interrupt_HeartOfTheStorm_Thunder
---

# Heart of the Storm

> Not to be confused with [Wrath of the Storm](wrath-of-the-storm.md)

**Heart of the Storm** is a set of two [Storm Sorcery](../../classes/subclasses/storm-sorcery.md) Sorcerer passive features that create a storm that deals half your Sorcerer level, rounded down, when you cast a lightning or thunder spell.

## Description

When you cast a [Spell](../../spells/spells.md) of Level 1 or higher that deals Lightning or Thunder damage, you cause a small, local storm. All enemies within 6 m (20 ft) take (Sorcerer Level / 2) [Lightning](../../core-rules/damage-types/lightning.md) or (Sorcerer Level / 2) [Thunder](../../core-rules/damage-types/thunder.md).

## Technical details

UID

`HeartOfTheStorm`

Property flags: Highlighted

## Reaction: Heart of the Storm: Lightning

Heart of the Storm: Lightning

When you cast a spell of Level 1 or higher that deals [Lightning](../../core-rules/damage-types/lightning.md) damage, you cause a small, local storm. All enemies within 6 m (20 ft) take (Sorcerer level / 2) [Lightning](../../core-rules/damage-types/lightning.md).

- UID `Interrupt_HeartOfTheStorm_Lightning`

## Reaction: Heart of the Storm: Thunder

Heart of the Storm: Thunder

When you cast a spell of Level 1 or higher that deals [Thunder](../../core-rules/damage-types/thunder.md) damage, you cause a small, local storm. All enemies within 6 m (20 ft) take (Sorcerer level / 2) [Thunder](../../core-rules/damage-types/thunder.md).

- UID `Interrupt_HeartOfTheStorm_Thunder`

## How to learn

Classes:

- Class level 6: [Storm Sorcery](../../classes/subclasses/storm-sorcery.md)

## Bugs

- Despite its tooltip stating otherwise, Heart of the Storm also activates on cantrips and spells that are flagged as Lightning/Thunder-type but do not deal damage.
