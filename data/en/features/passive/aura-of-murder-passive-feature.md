---
id: aura-of-murder-passive-feature
title_en: Aura of Murder (passive feature)
section: features/passive
source_url: https://bg3.wiki/wiki/Aura_of_Murder_(passive_feature)
source_revision: 432098
source_lastmod: '2026-11-28T13:23:24Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
- Toggleable passive features
uids:
- MAG_Bhaalist_Aura_Of_Murder_Passive
properties:
  _: Toggleable
---

# Aura of Murder (passive feature)

> See also: [Aura of Murder (disambiguation)](https://bg3.wiki/wiki/Aura_of_Murder_(disambiguation))

**Aura of Murder** is a toggleable passive feature. It creates an aura which makes enemies Vulnerable to Piercing damage.

## Description

Enemies within 3 m (10 ft) become [Vulnerable](../../core-rules/resistances.md) to [Piercing](../../core-rules/damage-types/piercing.md) damage, unless they are [Immune](../../core-rules/resistances.md) to it.

## Properties

- **Details**

- Toggleable

## Technical details

UID

`MAG_Bhaalist_Aura_Of_Murder_Passive`

Property flags: IsToggled, ToggledDefaultAddToHotbar, ToggledDefaultOn

## Condition: Aura of Murder (Bhaalist Armour)

**[Aura of Murder](https://bg3.wiki/wiki/Aura_of_Murder_(Bhaalist_Armour))**

Duration: Permanent

- Enemies within 3 m (10 ft) are [Vulnerable](../../core-rules/resistances.md) to Piercing damage, unless they are [Immune](../../core-rules/resistances.md) to it.

## How to learn

Granted by the equipment:

- [Bhaalist Armour](../../equipment/armour/bhaalist-armour.md)

## Notes

- In patch 8, the radius was increased from 2 m (7 ft) to 3 m (10 ft).
- It appears that partial piercing immunity, such as that possessed by [Cazador](../../creatures/cazador-szarr.md), inhibits the [Aura of Murder](https://bg3.wiki/wiki/Aura_of_Murder_(Bhaalist_Armour)) granted by this feature.[*verify*]

## Bugs

- It is possible for the Aura of Murder effect to disappear when travelling between the [Lower City](../../locations/lower-city.md) and [Rivington](../../locations/rivington.md); this can be remedied by toggling the effect off and on in the passives tab of the hotbar.
- Due to the way [resistances](../../core-rules/resistances.md) and immunities are handled, enemies resistant to Piercing damage only have their resistance removed (instead of being made vulnerable) by Aura of Murder. This effect does not stack with attacks that bypass piercing resistance, like those made while wearing the [Bonespike Gloves](https://bg3.wiki/wiki/Bonespike_Gloves).
