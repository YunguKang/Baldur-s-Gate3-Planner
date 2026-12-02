---
id: ichorous-corrosion
title_en: Ichorous Corrosion
section: features/passive
source_url: https://bg3.wiki/wiki/Ichorous_Corrosion
source_revision: 445730
source_lastmod: '2026-11-28T13:26:06Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Acid_NoxiousFumes_Gloves_Passive
properties:
  _: 'Recharge: Per attack'
---

# Ichorous Corrosion

**Ichorous Corrosion** is a passive feature that applies noxious fumes on the user's targets when the user deals acid damage to them.

## Description

When the wearer deals [Acid](https://bg3.wiki/wiki/Acid) damage, they also inflict [Noxious Fumes](https://bg3.wiki/wiki/Noxious_Fumes_(acid,_condition)) on the target(s).

## Properties

- **Details**

- Recharge: Per attack

## Technical details

UID

`MAG_Acid_NoxiousFumes_Gloves_Passive`

Property flags: OncePerAttack

Stats functor context: `OnDamage`

## Condition: Noxious Fumes (acid, condition)

**[Noxious Fumes](https://bg3.wiki/wiki/Noxious_Fumes_(acid,_condition))**

Duration: 3 turns

[DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 13)

- Hostile creatures in a radius of 3 m (10 ft) take 1d4 [Acid](https://bg3.wiki/wiki/Acid)[DRS](https://bg3.wiki/wiki/Damage_rider_as_source) damage.

## How to learn

Granted by the equipment:

- [Ichorous Gloves](https://bg3.wiki/wiki/Ichorous_Gloves)

## Notes

- Ichorous Corrosion is not triggered by the [Acid](https://bg3.wiki/wiki/Acid) damage from [Fleshmelter Cloak](https://bg3.wiki/wiki/Fleshmelter_Cloak).

## Bugs

- Despite the description stating it affects *targets*, Ichorous Corrosion only applies once per turn and thus only affects one target.
  - It also does not mention that it only has a *chance* to apply Noxious Fumes.
