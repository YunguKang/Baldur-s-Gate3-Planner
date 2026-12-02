---
id: arcane-radiance
title_en: Arcane Radiance
section: features/passive
source_url: https://bg3.wiki/wiki/Arcane_Radiance
source_revision: 433690
source_lastmod: '2026-11-28T13:25:11Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Radiant_RadiatingOrb_Ring_Passive
---

# Arcane Radiance

**Arcane Radiance** is a passive feature that debuffs a target hit by spell damage while illuminated.

## Description

When the wearer deals spell damage while illuminated by a light source,*[See: Bugs]* they also inflict [Radiating Orb](../../conditions/radiating-orb.md) upon the target for 2 turns.

## Technical details

UID

`MAG_Radiant_RadiatingOrb_Ring_Passive`

Stats functor context: `OnDamage`

## Condition: Radiating Orb

**[Radiating Orb](../../conditions/radiating-orb.md)**

Duration: 2 turns

- Affected entity has **-1** to [Attack Rolls](../../core-rules/attacks.md) per remaining turn. It also sheds bright light in an area surrounding it.

- Reduce the duration by 2 each time the entity makes an attack.

## How to learn

Granted by the equipment:

- [Coruscation Ring](../../equipment/rings/coruscation-ring.md)

## Notes

- Multi-hit spells like [Eldritch Blast](../../spells/level-0/eldritch-blast.md), [Magic Missile](../../spells/level-1/magic-missile.md), and [Scorching Ray](../../spells/level-2/scorching-ray.md) apply the effect numerous times.
- [Booming Blade](../../spells/level-0/booming-blade.md) is treated as spell damage and thus inflicts [Radiating Orb](../../conditions/radiating-orb.md).

## Bugs

- Arcane Radiance inflicts [Radiating Orb](../../conditions/radiating-orb.md) regardless of the wearer's light level.
- Arcane Radiance triggers multiple times per attack with spells that include multiple `DealDamage` functions, such as [Booming Blade](../../spells/level-0/booming-blade.md) and the various [Smite](../../spells/other/smite.md) spells.
