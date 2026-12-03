---
id: septic
title_en: Septic
section: conditions
source_url: https://bg3.wiki/wiki/Septic
source_revision: 447805
source_lastmod: '2026-11-28T13:54:49Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has tick type
- Has status properties
- Conditions
uids:
- INFECTIOUS_BITE_WOLF
- INFECTIOUS_BITE_WOLF
---

# Septic

**Septic**

- Affected entity has its [Constitution](../core-rules/abilities/constitution.md) reduced by 1, and has [Disadvantage](../core-rules/advantage.md) on Constitution [Saving Throws](../core-rules/saving-throws.md)

[Diseased](technical/diseased-status-group.md)

## Technical details

UID

`INFECTIOUS_BITE_WOLF`

[Stack ID](../core-rules/conditions.md): `INFECTIOUS_BITE_WOLF`

[Status groups](../core-rules/status-groups.md): [SG_Disease](https://bg3.wiki/wiki/SG_Disease)

[Loses duration](../core-rules/conditions.md): end of turn

[More properties](../core-rules/conditions.md): [TickingWithSource](technical/status-properties-tickingwithsource.md)

## Notes

- Decreasing the [Constitution](../core-rules/abilities/constitution.md) of a creature with an even number in the stat effectively decreases its maximum [hit points](../core-rules/hit-points.md) by 1 per level that it has until the condition is removed. The removal of maximum hit points also removes any health that the creature had between their current and maximum hit points, allowing the [Infectious Bite (Wolf Companion)](../features/actions/infectious-bite-wolf-companion.md) to possibly do more damage than advertised.

## Sources of Septic

- [Infectious Bite (Wolf Companion)](../features/actions/infectious-bite-wolf-companion.md)
