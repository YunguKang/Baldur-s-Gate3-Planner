---
id: lathanders-light
title_en: Lathander's Light
section: features/passive
source_url: https://bg3.wiki/wiki/Lathander's_Light
source_revision: 432735
source_lastmod: '2026-11-28T13:24:14Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Passive features
- Toggleable passive features
uids:
- CRE_LathandersLight_Passive
properties:
  _: Toggleable
---

# Lathander's Light

**Lathander's Light** is a toggleable passive feature that sheds light and blinds select enemy types.

## Description

Sheds holy light in a 6 m (20 ft) radius. In combat, [fiends](../../races/fiend.md) and [undead](../../races/undead.md) standing in the light are [Blinded](../../conditions/blinded.md) if they fail a DC 14 Constitution throw.

## Properties

- **Details**

- Toggleable

## Technical details

UID

`CRE_LathandersLight_Passive`

Property flags: IsToggled, ToggledDefaultAddToHotbar, ToggledDefaultOn

## Condition: Lathander's Light

**[Lathander's Light](https://bg3.wiki/wiki/Lathander's_Light_(condition))**

Duration: Permanent

- Sheds holy light in a 6 m (20 ft) radius. In combat, [fiends](../../races/fiend.md) and [undead](../../races/undead.md) standing in the light are [Blinded](../../conditions/blinded.md), unless they succeed a [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md).

## How to learn

Granted by the weapons:

- [The Blood of Lathander](../../equipment/weapons/the-blood-of-lathander.md)

## Notes

- Unlike [Light](../../conditions/light-condition.md), the Lathander's Light condition works even when wielding a ranged weapon.
- The light emitted by Lathander's Light has the following properties:
  - It does not apply to allies, meaning you won't blind your own summoned undead.
  - It dispels the [Shadow Curse](https://bg3.wiki/wiki/Shadow_Curse_(condition)), removing the need to equip a [Torch](../../equipment/weapons/torch.md).
  - It enables effects that require the target be illuminated, such as applying the damage from the [Callous Glow Ring](../../equipment/rings/callous-glow-ring.md).
  - It *is* considered sunlight for the purpose of triggering [Sunlight Hypersensitivity](https://bg3.wiki/wiki/Sunlight_Hypersensitivity_(condition)) but *is not* for [Sunlight Sensitivity](https://bg3.wiki/wiki/Sunlight_Sensitivity).
  - It applies to neutral creatures (including neutral [Undead](../../races/undead.md)), potentially making them hostile.
