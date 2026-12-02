---
id: synergetic-moments
title_en: Synergetic Moments
section: features/passive
source_url: https://bg3.wiki/wiki/Synergetic_Moments
source_revision: 433329
source_lastmod: '2026-11-28T13:24:35Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Gish_ArcaneSynergy_Circlet_Passive
properties:
  _: 'Recharge: Per attack'
---

# Synergetic Moments

**Synergetic Moments** is a passive feature that adds damage equal to your spellcasting ability after inflicting a condition.

## Description

When you inflict a condition, gain [Arcane Synergy](../../conditions/arcane-synergy.md) for 2 turns.*[See: Bugs]*

## Properties

- **Details**

- Recharge: Per attack

## Technical details

UID

`MAG_Gish_ArcaneSynergy_Circlet_Passive`

Property flags: OncePerAttack

Stats functor context: `OnStatusApply`

## Condition: Arcane Synergy

**[Arcane Synergy](../../conditions/arcane-synergy.md)**

Duration: 2 turns

- Weapon attacks deal additional damage equal to affected entity's [Spell Casting Ability Modifier](../../spells/spells.md).

## How to learn

Granted by the equipment:

- [Diadem of Arcane Synergy](../../equipment/headwear/diadem-of-arcane-synergy.md)

Used by creatures:

- [Jhe'rezath](https://bg3.wiki/wiki/Jhe'rezath)

## Bugs

- Synergetic Moments triggers under many circumstances even though it appears it should not, due to hidden technical conditions, such as when a ranged weapon attack misses, when [Sanctuary](../../spells/level-1/sanctuary.md) is cast near enemies, or when revealing an invisible enemy with [See Invisibility](../../spells/level-2/see-invisibility.md).
