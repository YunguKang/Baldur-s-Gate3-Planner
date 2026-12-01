---
id: force-conduit
title_en: Force Conduit
section: conditions
source_url: https://bg3.wiki/wiki/Force_Conduit
source_revision: 446748
source_lastmod: '2026-11-28T13:54:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No stack priority (temp)
- Damage Rider As Source
- Has tick type
- Has stack type
- Has status properties
- Bugs
- Conditions
- Sources of damage reduction
uids:
- MAG_ZOC_FORCE_CONDUIT
- MAG_ZOC_FORCE_CONDUIT
---

# Force Conduit

**Force Conduit**

- [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning), [Piercing](https://bg3.wiki/wiki/Piercing), and [Slashing](https://bg3.wiki/wiki/Slashing) damage against the affected entity is reduced by 1 per turn remaining.
- If the entity takes damage while it has 5 or more turns remaining, it deals 1d4 [Force](https://bg3.wiki/wiki/Force)[DRS](../core-rules/damage-mechanics.md) damage in a 6 m (20 ft) radius.
- Maximum Duration: 7 turns.

## Technical details

UID

`MAG_ZOC_FORCE_CONDUIT`

[Stack ID](https://bg3.wiki/wiki/Stack_ID): `MAG_ZOC_FORCE_CONDUIT`

[Loses duration](../core-rules/conditions.md): start of turn

[If already applied](../core-rules/conditions.md): add to duration

[More properties](https://bg3.wiki/wiki/Status_properties): [MultiplyEffectsByDuration](https://bg3.wiki/wiki/Status_properties/MultiplyEffectsByDuration)

## Notes

- The 1d4 [Force](https://bg3.wiki/wiki/Force) damage is only triggered after a melee attack deals damage high enough to surpass damage reductions and resistances.
- Force Conduit reduces physical damage received even via [Warding Bond](https://bg3.wiki/wiki/Warding_Bond), but it will not trigger the Force damage as it requires a melee attack.
- Like [Lightning Charges](https://bg3.wiki/wiki/Lightning_Charges), all the charges are consumed when the Force damage is triggered.

## Bugs

- The hidden technical condition which applies the force damage also triggers [Arcane Echomalefaction](https://bg3.wiki/wiki/Arcane_Echomalefaction) and [Coldbrim Chill](https://bg3.wiki/wiki/Coldbrim_Chill) against enemy targets.

## Sources of Force Conduit

- [Force Absorption](https://bg3.wiki/wiki/Force_Absorption)
- [Shield Conduit](https://bg3.wiki/wiki/Shield_Conduit)
- [Skinburster Force](https://bg3.wiki/wiki/Skinburster_Force)
