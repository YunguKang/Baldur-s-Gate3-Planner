---
id: crackling-resonance
title_en: Crackling Resonance
section: features/passive
source_url: https://bg3.wiki/wiki/Crackling_Resonance
source_revision: 432196
source_lastmod: '2026-11-28T13:24:53Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Passive item features
- Passive features
uids:
- MAG_Thunder_ReverberationOnRangeSpellDamage_Amulet_Passive
properties:
  _: 'Recharge: Per attack'
---

# Crackling Resonance

**Crackling Resonance** is a passive feature that inflicts reverberation on targets whenever you do a ranged spell attack.

## Description

When the wearer deals damage with a ranged [Spell Attack](../../core-rules/attacks.md), inflict 2 turns of [Reverberation](../../conditions/reverberation.md) on the target(s).

## Properties

- **Details**

- Recharge: Per attack

## Technical details

UID

`MAG_Thunder_ReverberationOnRangeSpellDamage_Amulet_Passive`

Property flags: OncePerAttack

Stats functor context: `OnDamage`

## Condition: Reverberation

**[Reverberation](../../conditions/reverberation.md)**

Duration: 2 turns

- Affected entity has a -1 penalty to [Strength](../../core-rules/abilities/strength.md), [Dexterity](../../core-rules/abilities/dexterity.md), and [Constitution](../../core-rules/abilities/constitution.md) [Saving Throws](../../core-rules/saving-throws.md) per remaining turn.

- When the entity has 5 or more turns of Reverberation, it takes 1d4 [Thunder](../../core-rules/damage-types/thunder.md)[DRS](../../core-rules/damage-mechanics.md) damage and must succeed a [DC](../../core-rules/dice-rolls.md) 10 [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md) or fall [Prone](../../conditions/prone.md). The condition is removed afterward.

- Creatures [Immune](../../core-rules/damage.md) to [Thunder](../../core-rules/damage-types/thunder.md) damage can't receive Reverberation.

## How to learn

Granted by the equipment:

- [Spineshudder Amulet](../../equipment/amulets/spineshudder-amulet.md)

## Notes

- There are non-obvious ways to apply spell attacks. The blasts from [Fungal Bamboozler](../../items/consumables/fungal-bamboozler.md), [Merregon Potion](../../items/consumables/merregon-potion.md), and [Noxious Spore Grenade](../../items/consumables/noxious-spore-grenade.md) are examples which count as spell attacks.
