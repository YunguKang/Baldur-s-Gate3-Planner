---
id: greater-toughness
title_en: Greater Toughness
section: conditions
source_url: https://bg3.wiki/wiki/Greater_Toughness
source_revision: 447389
source_lastmod: '2026-11-28T13:54:32Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- No stack ID (temp)
- No status groups (temp)
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Has status properties
- Conditions
uids:
- DEBRIS_THRESHOLD_GREATER
---

# Greater Toughness

> See also: [Sturdy](sturdy.md) and [Medium Toughness](medium-toughness.md)

**Greater Toughness**

- This material is extremely strong. Only a hit that deals at least **50** damage can damage it.

## Technical details

UID

`DEBRIS_THRESHOLD_GREATER`

[More properties](../core-rules/conditions.md): [DisableOverhead](technical/status-properties-disableoverhead.md), [IgnoreResting](technical/status-properties-ignoreresting.md)

## Sources of Greater Toughness

- Possessed by some [containers](https://bg3.wiki/wiki/Container), doors, and other environmental objects.

## Notes

- The damage threshold is evaluated for each individual hit. An attack with [Magic Missile](../spells/level-1/magic-missile.md) where each missile deals its maximum of 5 [force](../core-rules/damage-types/force.md) will never deal any damage to an object or creature with this condition, even if the sum total exceeds the threshold.
