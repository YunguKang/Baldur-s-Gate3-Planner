---
id: noxious-fumes-acid-condition
title_en: Noxious Fumes (acid, condition)
section: conditions
source_url: https://bg3.wiki/wiki/Noxious_Fumes_(acid,_condition)
source_revision: 447186
source_lastmod: '2026-11-28T13:54:21Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No stack type (temp)
- No stack priority (temp)
- Damage Rider As Source
- Has tick type
- Has status properties
- Bugs
- Conditions
uids:
- MAG_ACID_NOXIOUS_FUMES
- MAG_ACID_NOXIOUS_FUMES
---

# Noxious Fumes (acid, condition)

> For the similar condition that deals [Poison](../core-rules/damage-types/poison.md) damage instead, see [Noxious Fumes](noxious-fumes-bibberbang-condition.md)

**Noxious Fumes**

- Hostile creatures in a radius of 3 m (10 ft) take 1d4 [Acid](../core-rules/damage-types/acid.md)[DRS](../core-rules/damage-mechanics.md) damage.

## Technical details

UID

`MAG_ACID_NOXIOUS_FUMES`

[Stack ID](../core-rules/conditions.md): `MAG_ACID_NOXIOUS_FUMES`

[Loses duration](../core-rules/conditions.md): start of turn

[More properties](../core-rules/conditions.md): [BringIntoCombat](technical/status-properties-bringintocombat.md), [InitiateCombat](technical/status-properties-initiatecombat.md)

## Notes

- **Noxious Fumes** *also* deals 1d4 [Acid](../core-rules/damage-types/acid.md) each turn to the creature that possesses the condition.

## Bugs

- [Poison](../core-rules/damage-types/poison.md) damage dealt to nearby creatures increases with the damage bonuses of the *affected creature* rather than the damage bonuses of the character who initially applied Noxious Fumes.

## Sources of Noxious Fumes

- [Adrip with Kereska's Acid](adrip-with-kereskas-acid.md)
- [Ichorous Corrosion](../features/passive/ichorous-corrosion.md)
