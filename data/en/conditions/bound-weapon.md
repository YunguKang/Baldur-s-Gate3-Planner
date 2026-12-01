---
id: bound-weapon
title_en: Bound Weapon
section: conditions
source_url: https://bg3.wiki/wiki/Bound_Weapon
source_revision: 446313
source_lastmod: '2026-11-28T13:54:27Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- No status properties (temp)
- Has status groups
- Bugs
- Conditions
uids:
- WEAPON_BOND
- MAG_WEAPON_BOND
- MAG_THE_THORNS_WEAPON_BOND
- WEAPON_BOND
---

# Bound Weapon

**Bound Weapon**

- Ritually bound to its wielder.
- The weapon cannot be knocked out of the wielder's hand, and automatically returns to its wielder when [thrown](../features/actions/throw.md).

## Technical details

UIDs

`WEAPON_BOND`

`MAG_WEAPON_BOND`

`MAG_THE_THORNS_WEAPON_BOND`

[Stack ID](https://bg3.wiki/wiki/Stack_ID): `WEAPON_BOND`

[Status groups](https://bg3.wiki/wiki/Status_groups): [SG_RemoveOnRespec](https://bg3.wiki/wiki/SG_RemoveOnRespec)

## Bugs

- This condition lacks the `Attributed(InventoryBound)` code that is otherwise found on [Bind Pact Weapon](https://bg3.wiki/wiki/Bind_Pact_Weapon) and [Bind Hexed Weapon](https://bg3.wiki/wiki/Bind_Hexed_Weapon). Although this was (apparently) done to allow a bound weapon to be [Thrown](../unsorted/thrown.md), it also has the side effect of allowing an [Eldritch Knight](https://bg3.wiki/wiki/Eldritch_Knight) to give their bound weapon to any other character to use to the same effect. Thus, others can equip a bound weapon and use it as if they had bound it themselves, even if they are not an Eldritch Knight. For example, one can use an Eldritch Knight [Hireling](https://bg3.wiki/wiki/Hireling) to cast [Weapon Bond](https://bg3.wiki/wiki/Weapon_Bond) on a weapon, give it to another character, and then remove the hireling from the active party and / or dismiss them. In this way a bound weapon can be used by any party member – until the next [long rest](https://bg3.wiki/wiki/Long_rest).

## Sources of Bound Weapon

- [Bloodthirst](https://bg3.wiki/wiki/Bloodthirst)
- [Netherstone-Pommelled Bloodthirst](https://bg3.wiki/wiki/Netherstone-Pommelled_Bloodthirst)
- [Shield of Returning](https://bg3.wiki/wiki/Shield_of_Returning)
- [Woe](https://bg3.wiki/wiki/Woe)
- [Weapon Bond](https://bg3.wiki/wiki/Weapon_Bond)
