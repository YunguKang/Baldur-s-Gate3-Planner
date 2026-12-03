---
id: animalistic-vitality
title_en: Animalistic Vitality
section: conditions
source_url: https://bg3.wiki/wiki/Animalistic_Vitality
source_revision: 445763
source_lastmod: '2026-11-28T13:54:49Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No stack type (temp)
- Has tick type
- Has stack priority
- Has status properties
- Bugs
- Conditions
uids:
- REGENERATION_SABERTOOTH
- REGENERATION_SABERTOOTH
---

# Animalistic Vitality

**Animalistic Vitality**

- Affected entity regains 2d8 [Hit Points](../core-rules/hit-points.md) of health every round when below 60 HP. It also receives an additional 3.5 m (12 ft) of movement speed. *[See: Bugs]*

## Technical details

UID

`REGENERATION_SABERTOOTH`

[Stack ID](../core-rules/conditions.md): `REGENERATION_SABERTOOTH`

[Loses duration](../core-rules/conditions.md): start of turn

[Stack priority](../core-rules/conditions.md): 0

[More properties](../core-rules/conditions.md): [DisableCombatlog](technical/status-properties-disablecombatlog.md), [ForceOverhead](technical/status-properties-forceoverhead.md), [TickingWithSource](technical/status-properties-tickingwithsource.md)

## Notes

- The healing doesn't activate unless you have less than 60 HP. At druid level 10 (when the Sabre-Toothed Tiger form receives an HP boost from 62 to 74), this passive will no longer fully heal you.

## Bugs

- The in-game description of this ability is inaccurate. The amount healed is actually 1d8 [Hit Points](../core-rules/hit-points.md) per round.
  - The healing applies outside of combat as well, even outside of turn-based mode. In real time, the healing will be applied every 6 seconds.

## Sources of Animalistic Vitality

- [Wild Shape: Sabre-Toothed Tiger](wild-shape-sabre-toothed-tiger-condition.md)

## Creatures with Animalistic Vitality

- [Sabre-Tooth Tiger](../creatures/sabre-tooth-tiger.md)
