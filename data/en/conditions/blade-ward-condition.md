---
id: blade-ward-condition
title_en: Blade Ward (condition)
section: conditions
source_url: https://bg3.wiki/wiki/Blade_Ward_(condition)
source_revision: 446260
source_lastmod: '2026-11-28T13:54:04Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- Has tick type
- Has stack type
- Has stack priority
- Has status properties
- Bugs
- Conditions
uids:
- BLADE_WARD
- MAG_BLADE_WARD
- MAG_MONK_MOUNTAIN_BLADE_WARD
- BLADE_WARD
---

# Blade Ward (condition)

**Blade Ward**

- Has [Resistance](https://bg3.wiki/wiki/Damage_Types#Resistance) against [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning), [Piercing](https://bg3.wiki/wiki/Piercing), and [Slashing](https://bg3.wiki/wiki/Slashing) damage.

## Technical details

UIDs

`BLADE_WARD`

`MAG_BLADE_WARD`

`MAG_MONK_MOUNTAIN_BLADE_WARD`

[Stack ID](https://bg3.wiki/wiki/Stack_ID): `BLADE_WARD`

[Loses duration](https://bg3.wiki/wiki/Conditions#Duration): end of turn

[If already applied](https://bg3.wiki/wiki/Conditions#Stack_type): do not apply

[Stack priority](https://bg3.wiki/wiki/Stack_priority): 10

[More properties](https://bg3.wiki/wiki/Status_properties): [ApplyToDead](https://bg3.wiki/wiki/Status_properties/ApplyToDead), [IgnoreResting](https://bg3.wiki/wiki/Status_properties/IgnoreResting)

## Bugs

- Resistance and vulnerability normally cancel each other out, but a character under **Blade Ward** is resistant to physical damage even if they would otherwise be vulnerable to it.
  - For example, a character with [Stricken With Flesh Rot](https://bg3.wiki/wiki/Stricken_With_Flesh_Rot) is vulnerable to all damage, but becomes resistant to physical damage instead while under Blade Ward, rather than the two effects cancelling out (for physical damage).
  - Similarly, a [skeleton](https://bg3.wiki/wiki/Skeleton), which is normally vulnerable to [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning) damage, becomes resistant to it instead while under Blade Ward, rather than the two effects cancelling out. Examining a skeleton like this, the UI states only the expected resistance [Slashing](https://bg3.wiki/wiki/Slashing) and [Piercing](https://bg3.wiki/wiki/Piercing).

## Sources of Blade Ward

- [Armour of Persistence](https://bg3.wiki/wiki/Armour_of_Persistence)
- [Aegis Palms](https://bg3.wiki/wiki/Aegis_Palms)
- [Helm's Protection](https://bg3.wiki/wiki/Helm%27s_Protection)
- [Mountainous Poise](https://bg3.wiki/wiki/Mountainous_Poise)
- [Blade Ward](https://bg3.wiki/wiki/Blade_Ward)
