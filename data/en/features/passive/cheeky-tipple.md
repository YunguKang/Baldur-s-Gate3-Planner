---
id: cheeky-tipple
title_en: Cheeky Tipple
section: features/passive
source_url: https://bg3.wiki/wiki/Cheeky_Tipple
source_revision: 432167
source_lastmod: '2026-11-28T13:27:13Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Class features
- Passive features
- Patch 8 content
uids:
- CheekyTipple
properties:
  _: 'Recharge: Long rest'
---

# Cheeky Tipple

**Cheeky Tipple** is a [Way of the Drunken Master](../../classes/subclasses/way-of-the-drunken-master.md) monk passive feature that prevents the effects of being intoxicated.

## Description

You are Immune to the negative effects of being [Drunk](../../conditions/drunk.md). Once per day, when you drink alcohol, you regain half your [Ki Points](../other/ki-point.md) (rounded down).

## Properties

- **Details**

- Recharge: [Long rest](../../core-rules/resting.md)

## Technical details

UID

`CheekyTipple`

Property flags: Highlighted, OncePerLongRest

Stats functor context: `OnConsumed`

## Condition: Drunk (Drunken Master)

**[Drunk](https://bg3.wiki/wiki/Drunk_(Drunken_Master))**

Duration: 5 turns

- Although drunk, you are immune to the negative effects of alcohol, thanks to your training in the [Way of the Drunken Master](../../classes/subclasses/way-of-the-drunken-master.md).

## How to learn

Classes:

- Class level 3: [Way of the Drunken Master](../../classes/subclasses/way-of-the-drunken-master.md)

## Notes

- When receiving any drunk condition such as [Alcohol](../../conditions/alcohol-condition.md), this passive will remove it and instead apply a special version of [Drunk](https://bg3.wiki/wiki/Drunk_(Drunken_Master)) for 5 turns. This duration does not depend on the duration of the initially applied drunk condition.
  - The extended duration of this harmless drunk effect is particularly useful for items like [Punch-Drunk Bastard](../../equipment/weapons/punch-drunk-bastard.md) and [Drunken Cloth](../../equipment/armour/drunken-cloth.md) which rely on being drunk. Normally [Alcohol](../../conditions/alcohol-condition.md) from consumables like [Wine](https://bg3.wiki/wiki/Wine) lasts only 2 turns while this feature extends it to 5 turns.
  - [Amulet of the Drunkard](../../equipment/amulets/amulet-of-the-drunkard.md) also extends the duration of this special drunk effect by 5 turns.

## Bugs

- Consuming Alcohol will place the Ki Point recovery feature on cooldown for the remainder of the day even if no Ki Points were recovered due to the Monk not having spent any yet.
