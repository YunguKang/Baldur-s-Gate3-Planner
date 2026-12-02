---
id: radiant-shockwave
title_en: Radiant Shockwave
section: features/actions
source_url: https://bg3.wiki/wiki/Radiant_Shockwave
source_revision: 402797
source_lastmod: '2026-11-28T13:27:50Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
uids:
- Projectile_MAG_Radiant_RadiatingOrb_Explosion
properties:
  Details:
  - 'AoE: 3 m (10 ft) Radius'
  - 'Targets: All non-allied creatures in range'
---

# Radiant Shockwave

**Radiant Shockwave** is an action automatically triggered upon dealing [Radiant](https://bg3.wiki/wiki/Radiant) damage while wearing [Luminous Armour](https://bg3.wiki/wiki/Luminous_Armour). It spreads [Radiating Orb](https://bg3.wiki/wiki/Radiating_Orb) to all nearby enemies, disrupting their accuracy when making attacks.

## Description

Inflict [Radiating Orb](https://bg3.wiki/wiki/Radiating_Orb) in a 3 m (10 ft) radius.

## Properties

- **Details**
  - AoE: 3 m (10 ft) Radius
  - Targets: All non-allied creatures in range

## Technical details

UID

`Projectile_MAG_Radiant_RadiatingOrb_Explosion`

Spell flags

[IsTrap](https://bg3.wiki/wiki/IsTrap_(spell_flag))

## Condition: Radiating Orb

**[Radiating Orb](https://bg3.wiki/wiki/Radiating_Orb)**

Duration: 2 turns

- Affected entity has **-1** to [Attack Rolls](https://bg3.wiki/wiki/Attack_Rolls) per remaining turn. It also sheds bright light in an area surrounding it.

- Reduce the duration by 2 each time the entity makes an attack.

## How to learn

Granted by items:

- [Luminous Armour](https://bg3.wiki/wiki/Luminous_Armour)

## Notes

- If a spell which deals radiant damage is used, the Shockwave centre changes based on the type: for targeted spells like [Sacred Flame](https://bg3.wiki/wiki/Sacred_Flame) the centre is on the *target*, for aimed spells like [Sunbeam](https://bg3.wiki/wiki/Sunbeam) it is on the *cursor*, and for aura spells like [Radiance of the Dawn](https://bg3.wiki/wiki/Radiance_of_the_Dawn) it remains around the *caster*.
- Radiant Shockwave also affects neutral creatures.
