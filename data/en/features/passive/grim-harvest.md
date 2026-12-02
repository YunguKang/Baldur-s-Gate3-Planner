---
id: grim-harvest
title_en: Grim Harvest
section: features/passive
source_url: https://bg3.wiki/wiki/Grim_Harvest
source_revision: 442982
source_lastmod: '2026-11-28T13:22:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Class features
- Passive features
uids:
- GrimHarvest
---

# Grim Harvest

**Grim Harvest** is a [Necromancy School](https://bg3.wiki/wiki/Necromancy_School) Wizard passive feature. It allows the caster to regain hit points every time they kill a creature with a spell. The amount regained is based on the spell slot level used, and is increased if a Necromancy spell is used.

## Description

Once per turn, if you kill a creature with a spell, you regain [Hit Points](https://bg3.wiki/wiki/Hit_Points) equal to twice the [Spell Slot](https://bg3.wiki/wiki/Spells#Spell_Slots) level used - thrice if it's a Necromancy spell. [Undead](https://bg3.wiki/wiki/Undead) and [Constructs](https://bg3.wiki/wiki/Constructs) are unaffected.

## Technical details

UID

`GrimHarvest`

Property flags: Highlighted

Stats functor context: `OnDamage`

## How to learn

Classes:

- Class level 2: [Necromancy School](https://bg3.wiki/wiki/Necromancy_School)

Used by creatures:

- [Aelis Siryasius](https://bg3.wiki/wiki/Aelis_Siryasius), [Balthazar](https://bg3.wiki/wiki/Balthazar), [Gekh Coal](https://bg3.wiki/wiki/Gekh_Coal), [Intelligent Sentinel](https://bg3.wiki/wiki/Intelligent_Sentinel), [Lucretious](https://bg3.wiki/wiki/Lucretious), [Moorcombe](https://bg3.wiki/wiki/Moorcombe)

## Notes

- Damaging Necromancy wizard spells:
  - [Blight](https://bg3.wiki/wiki/Blight)
  - [Circle of Death](https://bg3.wiki/wiki/Circle_of_Death)
  - [Dethrone](https://bg3.wiki/wiki/Dethrone)
  - [Ray of Sickness](https://bg3.wiki/wiki/Ray_of_Sickness)
  - [Vampiric Touch](https://bg3.wiki/wiki/Vampiric_Touch)
- For [multiclass](https://bg3.wiki/wiki/Multiclass) characters, this passive works with [Necromancy](https://bg3.wiki/wiki/Necromancy) spells from other classes, such as [Inflict Wounds](https://bg3.wiki/wiki/Inflict_Wounds). It also works if [warlock](https://bg3.wiki/wiki/Warlock) spell slots are used.

## Bugs

- Despite the description, this feature triggers against undead and constructs.

## Brief preview

Once per turn, a kill with a spell heals for twice the level of spell slot used, or triple if it's a Necromancy spell
