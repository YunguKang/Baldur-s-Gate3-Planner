---
id: ghastly-fume
title_en: Ghastly Fume
section: conditions
source_url: https://bg3.wiki/wiki/Ghastly_Fume
source_revision: 446776
source_lastmod: '2026-11-28T13:55:37Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack type (temp)
- No stack priority (temp)
- No status properties (temp)
- Has status groups
- Has tick type
- Conditions
uids:
- STENCH_GHAST
- STENCH_GHAST
---

# Ghastly Fume

**Ghastly Fume**

The affected entity's foul stench creates a pungent cloud that [Nauseates](nauseous.md) all creatures around it.

## Technical details

UID

`STENCH_GHAST`

[Stack ID](../core-rules/conditions.md): `STENCH_GHAST`

[Status groups](../core-rules/status-groups.md): [SG_RemoveOnRespec](technical/sg-removeonrespec.md)

[Loses duration](../core-rules/conditions.md): end of turn

## Area: Stinking Cloud

**[Stinking Cloud](../core-rules/surfaces/stinking-cloud-cloud.md)**Duration: 10 turns Creatures caught in this cloud might be prevented from taking actions due to its foul smell. Type: [Cloud](../core-rules/areas.md) Condition: Nauseous **[Nauseous](nauseous.md)**[CON](../core-rules/abilities/constitution.md) [Save](../core-rules/saving-throws.md) ([Spell save DC](../core-rules/dice-rolls.md)) • Can't take [Actions](../core-rules/resources.md)

## Notes

- This condition will be automatically removed from a creature if the [Wet](wet.md) condition is applied to it.

## Sources of Ghastly Fume

- [Stench](../features/actions/stench.md)
