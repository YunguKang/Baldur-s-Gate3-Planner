---
id: staff-of-the-ram-passive-feature
title_en: Staff of the Ram (passive feature)
section: features/passive
source_url: https://bg3.wiki/wiki/Staff_of_the_Ram_(passive_feature)
source_revision: 433277
source_lastmod: '2026-11-28T13:24:00Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Passive features
uids:
- MAG_StaffOFRam_KnockStun_Passive
properties:
  _: 'Recharge: Per turn'
---

# Staff of the Ram (passive feature)

**Staff of the Ram** is a passive feature that knocks back and stuns targets.

## Description

Once per turn, the blow possibly knocks a foe back 2 m (7 ft) and [Stuns](https://bg3.wiki/wiki/Stunned) them. This has no effect on dragons or Huge creatures.

## Properties

- **Details**

- Recharge: Per turn

## Technical details

UID

`MAG_StaffOFRam_KnockStun_Passive`

Property flags: OncePerTurn

Stats functor context: `OnAttack`

## Condition: Stunned

**[Stunned](https://bg3.wiki/wiki/Stunned)**

Duration: 1 turn

[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 8)

- Affected creatures cannot move or take [Actions](https://bg3.wiki/wiki/Resources#Action), [Bonus Actions](https://bg3.wiki/wiki/Resources#Bonus_Action), or [Reactions](https://bg3.wiki/wiki/Resources#Reaction).
- Affected creatures automatically fail [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Removed by [Freedom of Movement](https://bg3.wiki/wiki/Freedom_of_Movement), [Greater Restoration](https://bg3.wiki/wiki/Greater_Restoration), [Unshackling Strike](https://bg3.wiki/wiki/Unshackling_Strike).
- Attack Rolls against affected creatures have [Advantage](https://bg3.wiki/wiki/Advantage).
- Breaks [Concentration](https://bg3.wiki/wiki/Concentration) of target when applied

## How to learn

Granted by the weapons:

- [Staff of the Ram](https://bg3.wiki/wiki/Staff_of_the_Ram)

## Notes

- Staff of the Ram does not actually require a hit to trigger, and displays a saving throw roll in the combat log after every attack (and many actions) made by the wielder of this weapon. Casting [Shillelagh](https://bg3.wiki/wiki/Shillelagh) while wielding it causes the effect to target the wielder, but it does nothing on a failed save.
