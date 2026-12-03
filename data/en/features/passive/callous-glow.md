---
id: callous-glow
title_en: Callous Glow
section: features/passive
source_url: https://bg3.wiki/wiki/Callous_Glow
source_revision: 432152
source_lastmod: '2026-11-28T13:22:51Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Radiant_DamageBonusOnIlluminatedTarget_Ring_Passive
---

# Callous Glow

**Callous Glow** is a passive feature that adds damage to targets that are illuminated.

## Description

The wearer deals an additional 2 points of [Radiant](../../core-rules/damage-types/radiant.md)*[See: Bugs]* damage against creatures that are illuminated.

## Technical details

UID

`MAG_Radiant_DamageBonusOnIlluminatedTarget_Ring_Passive`

Boost context: `OnCreate`

## How to learn

Granted by the equipment:

- [Callous Glow Ring](../../equipment/rings/callous-glow-ring.md)

## Notes

- The effect requires the target to be standing in a light level of [Clear Area](../../conditions/clear-area.md).
- Actions and spells that deal multiple instances of damage, like [Flurry of Blows](../actions/flurry-of-blows.md), [Magic Missile](../../spells/level-1/magic-missile.md), or [Scorching Ray](../../spells/level-2/scorching-ray.md), apply the additional damage to each instance.
- The 2 [Radiant](../../core-rules/damage-types/radiant.md) damage is added to almost all damage sources originating from the wearer.
  - Examples include [Phalar Aluve: Shriek](../actions/phalar-aluve-shriek.md), a [Void Bulb](../../items/consumables/void-bulb.md), [Electrified Water](../../core-rules/surfaces/electrified-water.md), and even self-damage from [Psionic Overload](../illithid-powers/psionic-overload.md).

## Bugs

- The in-game tooltip does not specify the damage type, but it is [Radiant](../../core-rules/damage-types/radiant.md) damage.
