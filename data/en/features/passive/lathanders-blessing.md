---
id: lathanders-blessing
title_en: Lathander's Blessing
section: features/passive
source_url: https://bg3.wiki/wiki/Lathander's_Blessing
source_revision: 432734
source_lastmod: '2026-11-28T13:24:14Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- CRE_LathandersBlessing_Passive
properties:
  _: 'Recharge: Long rest'
---

# Lathander's Blessing

**Lathander's Blessing** is a passive feature that protects the wielder should they fall in combat.

## Description

Once per [Long Rest](https://bg3.wiki/wiki/Long_Rest), when your hit points are reduced to 0, you regain 2d6 [Hit Points](https://bg3.wiki/wiki/Hit_points). Allies within 9 m (30 ft) also regain 1d6 [Hit Points](https://bg3.wiki/wiki/Hit_points).

## Properties

- **Details**

- Recharge: [Long rest](https://bg3.wiki/wiki/Long_rest)

## Technical details

UID

`CRE_LathandersBlessing_Passive`

Property flags: OncePerLongRest

Stats functor context: `OnDamaged`, `OnHealed`, `OnStatusApplied`

## How to learn

Granted by the weapons:

- [The Blood of Lathander](https://bg3.wiki/wiki/The_Blood_of_Lathander)

## Notes

- Lathander's Blessing does not activate if the wielder is not in the active party. For example, a companion who is left at [camp](https://bg3.wiki/wiki/Camp) and receives damage via [Warding Bond](https://bg3.wiki/wiki/Warding_Bond), which reduces their hit points to 0, does not cause the effect to trigger.
- Lathander's Blessing does not protect against being shoved, thrown, or otherwise forcibly displaced into chasms.

## Bugs

- Lathander's Blessing does not heal allies of the wielder, but rather only active party members nearby.
- Due to the way the healing is coded, the attacker who triggered Lathander's Blessing is considered to be the source of the healing. As a result, the healing does not trigger on-heal effects such as [Blessed Mercy](https://bg3.wiki/wiki/Blessed_Mercy) from [The Whispering Promise](https://bg3.wiki/wiki/The_Whispering_Promise) when equipped by the wielder.
- Due to an incorrectly set `TargetConditions` field, the additional 1d6 [Hit Points](https://bg3.wiki/wiki/Hit_points) affect the wielder in addition to the 2d6 [Hit Points](https://bg3.wiki/wiki/Hit_points).
- Due to a timing limitation caused by the method in which healing is applied, the wielder may not always receive all of the healing they are stated to have received in the combat log; they often receive only 1 [Hit Point](https://bg3.wiki/wiki/Hit_points) (from being stabilised) or 1d6 [Hit Points](https://bg3.wiki/wiki/Hit_points), rather than the expected 1d6+2d6 [Hit Points](https://bg3.wiki/wiki/Hit_points). It is also possible for the wielder to receive healing, yet still remain dead, showing their lootable corpse with remaining hitpoints.
- Due to a missing technical condition, `MAG_LATHANDERS_TRACKER`, resulting from The Blood of Lathander being spawned in-game via a `Local Item`, this passive's cooldown of once per long rest only refreshes *for the wielder* during a long rest. Equipping the weapon on another character who did not wield the weapon during a long rest does not allow the passive to trigger again. Additionally, Lathander's Blessing is not reset when consuming a [Potion of Angelic Slumber](https://bg3.wiki/wiki/Potion_of_Angelic_Slumber) or when affected by [Divine Intervention: Opulent Revival](https://bg3.wiki/wiki/Divine_Intervention:_Opulent_Revival).
