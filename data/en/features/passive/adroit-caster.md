---
id: adroit-caster
title_en: Adroit Caster
section: features/passive
source_url: https://bg3.wiki/wiki/Adroit_Caster
source_revision: 433510
source_lastmod: '2026-11-28T13:25:12Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Passive features
- Toggleable passive features
uids:
- MAG_Extended_Target_Cantrip_Passive
properties:
  _:
  - 'Recharge: Short rest'
  - Toggleable
---

# Adroit Caster

**Adroit Caster** is a toggleable passive feature. It allows the recipient to cast a cantrip at a second creature at the same time, once per short rest.

## Description

[Cantrips](https://bg3.wiki/wiki/Cantrip) targeting foes and allies can target an additional creature. The same target can be chosen twice. Usable once per short rest.

Cantrips require the targets to be close together, unless those cantrips are projectiles.

## Properties

- **Details**

- Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest)
- Toggleable

## Technical details

UID

`MAG_Extended_Target_Cantrip_Passive`

Property flags: IsToggled, OncePerShortRest, Temporary

Stats functor context: `OnCast`

Toggle off context: `OnCastResolved`

## Condition: Adroit Caster

**[Adroit Caster](https://bg3.wiki/wiki/Adroit_Caster_(condition))**

- [Cantrips](https://bg3.wiki/wiki/Cantrip) targeting foes and allies can target an additional creature. The same target can be chosen twice.

## How to learn

Granted by the equipment:

- [Gemini Gloves](https://bg3.wiki/wiki/Gemini_Gloves)

## Notes

- Adroit Caster stacks additively with [Metamagic: Twinned Spell](https://bg3.wiki/wiki/Metamagic:_Twinned_Spell), meaning that a total of three targets can be chosen if both effects are used jointly.
- [Eldritch Blast](https://bg3.wiki/wiki/Eldritch_Blast) gains only a single additional beam, so a level 10 warlock gets only 4 (3+1) beams.
- Cantrips which do not use projectiles are instead granted an area of effect; the nearest target to the primary target within this area is chosen to take the second attack.
  - For touch-range cantrips, such as [Shocking Grasp](https://bg3.wiki/wiki/Shocking_Grasp) and [Guidance](https://bg3.wiki/wiki/Guidance), the radius is 2 m (7 ft).
  - For non-projectile cantrips with a range greater than touch, such as [Sacred Flame](https://bg3.wiki/wiki/Sacred_Flame) and [Thorn Whip](https://bg3.wiki/wiki/Thorn_Whip), the radius is 6 m (20 ft).
  - When combined with Twinned Spell, this allows these cantrips to hit 4 creatures instead of the expected 3, as the area of effect version of the spell is cast twice.
- This effect does not stack with [Reaper](https://bg3.wiki/wiki/Reaper).
