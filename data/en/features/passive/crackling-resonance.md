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

When the wearer deals damage with a ranged [Spell Attack](https://bg3.wiki/wiki/Spell_Attack), inflict 2 turns of [Reverberation](https://bg3.wiki/wiki/Reverberation) on the target(s).

## Properties

- **Details**

- Recharge: Per attack

## Technical details

UID

`MAG_Thunder_ReverberationOnRangeSpellDamage_Amulet_Passive`

Property flags: OncePerAttack

Stats functor context: `OnDamage`

## Condition: Reverberation

**[Reverberation](https://bg3.wiki/wiki/Reverberation)**

Duration: 2 turns

- Affected entity has a -1 penalty to [Strength](https://bg3.wiki/wiki/Strength), [Dexterity](https://bg3.wiki/wiki/Dexterity), and [Constitution](https://bg3.wiki/wiki/Constitution) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) per remaining turn.

- When the entity has 5 or more turns of Reverberation, it takes 1d4 [Thunder](https://bg3.wiki/wiki/Thunder)[DRS](https://bg3.wiki/wiki/Damage_rider_as_source) damage and must succeed a [DC](https://bg3.wiki/wiki/Dice_rolls#Save_DCs) 10 [Constitution](https://bg3.wiki/wiki/Constitution) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) or fall [Prone](https://bg3.wiki/wiki/Prone). The condition is removed afterward.

- Creatures [Immune](https://bg3.wiki/wiki/Damage_Types#Immunity) to [Thunder](https://bg3.wiki/wiki/Thunder) damage can't receive Reverberation.

## How to learn

Granted by the equipment:

- [Spineshudder Amulet](https://bg3.wiki/wiki/Spineshudder_Amulet)

## Notes

- There are non-obvious ways to apply spell attacks. The blasts from [Fungal Bamboozler](https://bg3.wiki/wiki/Fungal_Bamboozler), [Merregon Potion](https://bg3.wiki/wiki/Merregon_Potion), and [Noxious Spore Grenade](https://bg3.wiki/wiki/Noxious_Spore_Grenade) are examples which count as spell attacks.
