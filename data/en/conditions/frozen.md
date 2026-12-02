---
id: frozen
title_en: Frozen
section: conditions
source_url: https://bg3.wiki/wiki/Frozen
source_revision: 446759
source_lastmod: '2026-11-28T13:54:32Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- No stack ID (temp)
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Vulnerable to Bludgeoning
- Vulnerable to Thunder
- Vulnerable to Force
- Resistant to all Fire
- Has status groups
- Has status properties
- Conditions
uids:
- FROZEN
---

# Frozen

**Frozen**

- Affected entity is utterly enamelled in ice and is [Incapacitated](technical/incapacitated-status-group.md). If it is dealt Bludgeoning, Thunder, or Force damage, the ice shatters, ending the condition.
- Gains [Vulnerability](../core-rules/resistances.md) to [Bludgeoning](../core-rules/damage-types/bludgeoning.md), [Thunder](../core-rules/damage-types/thunder.md), and [Force](../core-rules/damage-types/force.md) damage.
- Gains [Resistance](../core-rules/resistances.md) to [Fire](../core-rules/damage-types/fire.md) damage.
- Gains immunity to [Burning](burning.md) and [Encrusted with Frost](encrusted-with-frost.md).

[Incapacitated](technical/incapacitated-status-group.md)

## Technical details

UID

`FROZEN`

[Status groups](https://bg3.wiki/wiki/Status_groups): [SG_Condition](https://bg3.wiki/wiki/SG_Condition), [SG_Incapacitated](technical/incapacitated-status-group.md)

[More properties](../core-rules/conditions.md): [InitiateCombat](technical/status-properties-initiatecombat.md), [OverheadOnTurn](technical/status-properties-overheadonturn.md)

## Notes

- Can be inflicted by making the target [Chilled](chilled.md) then [Wet](wet.md), replacing both conditions. Applying the conditions in the other order does not work.
- The vulnerabilities are not mentioned on the in-game tooltip.

## Sources of Frozen

- [Chilled](chilled.md)
- [Encrusted with Frost](encrusted-with-frost.md)
