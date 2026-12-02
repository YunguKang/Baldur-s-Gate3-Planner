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

When you inflict a condition, gain [Arcane Synergy](https://bg3.wiki/wiki/Arcane_Synergy) for 2 turns.*[See: Bugs]*

## Properties

- **Details**

- Recharge: Per attack

## Technical details

UID

`MAG_Gish_ArcaneSynergy_Circlet_Passive`

Property flags: OncePerAttack

Stats functor context: `OnStatusApply`

## Condition: Arcane Synergy

**[Arcane Synergy](https://bg3.wiki/wiki/Arcane_Synergy)**

Duration: 2 turns

- Weapon attacks deal additional damage equal to affected entity's [Spell Casting Ability Modifier](https://bg3.wiki/wiki/Spells#Spellcasting_Ability_and_Proficiency).

## How to learn

Granted by the equipment:

- [Diadem of Arcane Synergy](https://bg3.wiki/wiki/Diadem_of_Arcane_Synergy)

Used by creatures:

- [Jhe'rezath](https://bg3.wiki/wiki/Jhe%27rezath)

## Bugs

- Synergetic Moments triggers under many circumstances even though it appears it should not, due to hidden technical conditions, such as when a ranged weapon attack misses, when [Sanctuary](https://bg3.wiki/wiki/Sanctuary) is cast near enemies, or when revealing an invisible enemy with [See Invisibility](https://bg3.wiki/wiki/See_Invisibility).
