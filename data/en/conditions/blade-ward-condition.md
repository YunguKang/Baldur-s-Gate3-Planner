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

- Has [Resistance](../core-rules/damage.md) against [Bludgeoning](../core-rules/damage-types/bludgeoning.md), [Piercing](../core-rules/damage-types/piercing.md), and [Slashing](../core-rules/damage-types/slashing.md) damage.

## Technical details

UIDs

`BLADE_WARD`

`MAG_BLADE_WARD`

`MAG_MONK_MOUNTAIN_BLADE_WARD`

[Stack ID](../core-rules/conditions.md): `BLADE_WARD`

[Loses duration](../core-rules/conditions.md): end of turn

[If already applied](../core-rules/conditions.md): do not apply

[Stack priority](../core-rules/conditions.md): 10

[More properties](../core-rules/conditions.md): [ApplyToDead](technical/status-properties-applytodead.md), [IgnoreResting](technical/status-properties-ignoreresting.md)

## Bugs

- Resistance and vulnerability normally cancel each other out, but a character under **Blade Ward** is resistant to physical damage even if they would otherwise be vulnerable to it.
  - For example, a character with [Stricken With Flesh Rot](https://bg3.wiki/wiki/Stricken_With_Flesh_Rot) is vulnerable to all damage, but becomes resistant to physical damage instead while under Blade Ward, rather than the two effects cancelling out (for physical damage).
  - Similarly, a [skeleton](../races/skeleton.md), which is normally vulnerable to [Bludgeoning](../core-rules/damage-types/bludgeoning.md) damage, becomes resistant to it instead while under Blade Ward, rather than the two effects cancelling out. Examining a skeleton like this, the UI states only the expected resistance [Slashing](../core-rules/damage-types/slashing.md) and [Piercing](../core-rules/damage-types/piercing.md).

## Sources of Blade Ward

- [Armour of Persistence](../equipment/armour/armour-of-persistence.md)
- [Aegis Palms](https://bg3.wiki/wiki/Aegis_Palms)
- [Helm's Protection](https://bg3.wiki/wiki/Helm's_Protection)
- [Mountainous Poise](../features/passive/mountainous-poise.md)
- [Blade Ward](../spells/level-0/blade-ward.md)
