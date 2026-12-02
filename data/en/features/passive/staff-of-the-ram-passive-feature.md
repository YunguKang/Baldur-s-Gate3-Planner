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

Once per turn, the blow possibly knocks a foe back 2 m (7 ft) and [Stuns](../../conditions/stunned.md) them. This has no effect on dragons or Huge creatures.

## Properties

- **Details**

- Recharge: Per turn

## Technical details

UID

`MAG_StaffOFRam_KnockStun_Passive`

Property flags: OncePerTurn

Stats functor context: `OnAttack`

## Condition: Stunned

**[Stunned](../../conditions/stunned.md)**

Duration: 1 turn

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 8)

- Affected creatures cannot move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md).
- Affected creatures automatically fail [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Removed by [Freedom of Movement](../../spells/level-4/freedom-of-movement.md), [Greater Restoration](../../spells/level-5/greater-restoration.md), [Unshackling Strike](../actions/unshackling-strike.md).
- Attack Rolls against affected creatures have [Advantage](../../core-rules/advantage.md).
- Breaks [Concentration](../../core-rules/concentration.md) of target when applied

## How to learn

Granted by the weapons:

- [Staff of the Ram](../../equipment/weapons/staff-of-the-ram.md)

## Notes

- Staff of the Ram does not actually require a hit to trigger, and displays a saving throw roll in the combat log after every attack (and many actions) made by the wielder of this weapon. Casting [Shillelagh](../../spells/level-0/shillelagh.md) while wielding it causes the effect to target the wielder, but it does nothing on a failed save.
