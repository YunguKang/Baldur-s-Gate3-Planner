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

**Grim Harvest** is a [Necromancy School](../../classes/subclasses/necromancy-school.md) Wizard passive feature. It allows the caster to regain hit points every time they kill a creature with a spell. The amount regained is based on the spell slot level used, and is increased if a Necromancy spell is used.

## Description

Once per turn, if you kill a creature with a spell, you regain [Hit Points](../../core-rules/hit-points.md) equal to twice the [Spell Slot](../../spells/spells.md) level used - thrice if it's a Necromancy spell. [Undead](../../races/undead.md) and [Constructs](https://bg3.wiki/wiki/Constructs) are unaffected.

## Technical details

UID

`GrimHarvest`

Property flags: Highlighted

Stats functor context: `OnDamage`

## How to learn

Classes:

- Class level 2: [Necromancy School](../../classes/subclasses/necromancy-school.md)

Used by creatures:

- [Aelis Siryasius](../../creatures/aelis-siryasius.md), [Balthazar](../../creatures/balthazar.md), [Gekh Coal](../../creatures/gekh-coal.md), [Intelligent Sentinel](https://bg3.wiki/wiki/Intelligent_Sentinel), [Lucretious](https://bg3.wiki/wiki/Lucretious), [Moorcombe](https://bg3.wiki/wiki/Moorcombe)

## Notes

- Damaging Necromancy wizard spells:
  - [Blight](../../spells/level-4/blight.md)
  - [Circle of Death](../../spells/level-6/circle-of-death.md)
  - [Dethrone](../../spells/level-5/dethrone.md)
  - [Ray of Sickness](../../spells/level-1/ray-of-sickness.md)
  - [Vampiric Touch](../../spells/level-3/vampiric-touch.md)
- For [multiclass](../../classes/classes.md) characters, this passive works with [Necromancy](../../lists/necromancy.md) spells from other classes, such as [Inflict Wounds](../../spells/level-1/inflict-wounds.md). It also works if [warlock](../../classes/warlock.md) spell slots are used.

## Bugs

- Despite the description, this feature triggers against undead and constructs.

## Brief preview

Once per turn, a kill with a spell heals for twice the level of spell slot used, or triple if it's a Necromancy spell
