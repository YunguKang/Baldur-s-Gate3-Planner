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

When the wearer deals spell damage while illuminated by a light source,*[See: Bugs]* they also inflict [Radiating Orb](https://bg3.wiki/wiki/Radiating_Orb) upon the target for 2 turns.

## Technical details

UID

`MAG_Radiant_RadiatingOrb_Ring_Passive`

Stats functor context: `OnDamage`

## Condition: Radiating Orb

**[Radiating Orb](https://bg3.wiki/wiki/Radiating_Orb)**

Duration: 2 turns

- Affected entity has **-1** to [Attack Rolls](https://bg3.wiki/wiki/Attack_Rolls) per remaining turn. It also sheds bright light in an area surrounding it.

- Reduce the duration by 2 each time the entity makes an attack.

## How to learn

Granted by the equipment:

- [Coruscation Ring](https://bg3.wiki/wiki/Coruscation_Ring)

## Notes

- Multi-hit spells like [Eldritch Blast](https://bg3.wiki/wiki/Eldritch_Blast), [Magic Missile](https://bg3.wiki/wiki/Magic_Missile), and [Scorching Ray](https://bg3.wiki/wiki/Scorching_Ray) apply the effect numerous times.
- [Booming Blade](https://bg3.wiki/wiki/Booming_Blade) is treated as spell damage and thus inflicts [Radiating Orb](https://bg3.wiki/wiki/Radiating_Orb).

## Bugs

- Arcane Radiance inflicts [Radiating Orb](https://bg3.wiki/wiki/Radiating_Orb) regardless of the wearer's light level.
- Arcane Radiance triggers multiple times per attack with spells that include multiple `DealDamage` functions, such as [Booming Blade](https://bg3.wiki/wiki/Booming_Blade) and the various [Smite](https://bg3.wiki/wiki/Smite) spells.
