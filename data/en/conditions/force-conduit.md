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

- [Bludgeoning](../core-rules/damage-types/bludgeoning.md), [Piercing](../core-rules/damage-types/piercing.md), and [Slashing](../core-rules/damage-types/slashing.md) damage against the affected entity is reduced by 1 per turn remaining.
- If the entity takes damage while it has 5 or more turns remaining, it deals 1d4 [Force](../core-rules/damage-types/force.md)[DRS](../core-rules/damage-mechanics.md) damage in a 6 m (20 ft) radius.
- Maximum Duration: 7 turns.

## Technical details

UID

`MAG_ZOC_FORCE_CONDUIT`

[Stack ID](../core-rules/conditions.md): `MAG_ZOC_FORCE_CONDUIT`

[Loses duration](../core-rules/conditions.md): start of turn

[If already applied](../core-rules/conditions.md): add to duration

[More properties](../core-rules/conditions.md): [MultiplyEffectsByDuration](technical/status-properties-multiplyeffectsbyduration.md)

## Notes

- The 1d4 [Force](../core-rules/damage-types/force.md) damage is only triggered after a melee attack deals damage high enough to surpass damage reductions and resistances.
- Force Conduit reduces physical damage received even via [Warding Bond](../spells/level-2/warding-bond.md), but it will not trigger the Force damage as it requires a melee attack.
- Like [Lightning Charges](lightning-charges.md), all the charges are consumed when the Force damage is triggered.

## Bugs

- The hidden technical condition which applies the force damage also triggers [Arcane Echomalefaction](../features/passive/arcane-echomalefaction.md) and [Coldbrim Chill](../features/passive/coldbrim-chill.md) against enemy targets.

## Sources of Force Conduit

- [Force Absorption](../features/passive/force-absorption.md)
- [Shield Conduit](../features/passive/shield-conduit.md)
- [Skinburster Force](../features/passive/skinburster-force.md)
