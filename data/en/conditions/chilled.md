---
id: chilled
title_en: Chilled
section: conditions
source_url: https://bg3.wiki/wiki/Chilled
source_revision: 446352
source_lastmod: '2026-11-28T13:54:32Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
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
- CHILLED
- CHILLED
---

# Chilled

**Chilled**

- Affected entity is [vulnerable](../core-rules/resistances.md) to [Cold](../core-rules/damage-types/cold.md) damage and [resistant](../core-rules/resistances.md) to [Fire](../core-rules/damage-types/fire.md) damage.
- Applying [Wet](wet.md) to a chilled entity will make it [Frozen](frozen.md) for Duration: 1 turn.

## Technical details

UID

`CHILLED`

[Stack ID](../core-rules/conditions.md): `CHILLED`

[Status groups](https://bg3.wiki/wiki/Status_groups): [SG_Surface](https://bg3.wiki/wiki/SG_Surface)

[More properties](../core-rules/conditions.md): [DisableCombatlog](technical/status-properties-disablecombatlog.md), [DisableOverhead](technical/status-properties-disableoverhead.md), [InitiateCombat](technical/status-properties-initiatecombat.md)

## Condition: Frozen

**[Frozen](frozen.md)**

Duration: 1 turn

- Affected entity is utterly enamelled in ice and is [Incapacitated](technical/incapacitated-status-group.md). If it is dealt Bludgeoning, Thunder, or Force damage, the ice shatters, ending the condition.
- Gains [Vulnerability](../core-rules/resistances.md) to [Bludgeoning](../core-rules/damage-types/bludgeoning.md), [Thunder](../core-rules/damage-types/thunder.md), and [Force](../core-rules/damage-types/force.md) damage.
- Gains [Resistance](../core-rules/resistances.md) to [Fire](../core-rules/damage-types/fire.md) damage.
- Gains immunity to [Burning](burning.md) and [Encrusted with Frost](encrusted-with-frost.md).

## Notes

- The order of application of conditions matters. Chilling an already wet target will not freeze it. It must be chilled and then wet. However, applying wet to an already wet and chilled target will freeze it.
- The duration of the [Frozen](frozen.md) condition ticks down at the start of the affected creature's turn. With a duration of just 1 turn, this means the effect will *immediately* end at the start of the frozen creature's turn without disabling it for even a single turn.
  - When applied with [Encrusted with Frost](encrusted-with-frost.md), [Frozen](frozen.md) will instead last 2 turns (so effectively 1 full round), so it does not have this issue.

## Sources of Chilled

- [Chilling Counter](../features/passive/chilling-counter.md)
- [Elements of an Epoch](../features/passive/elements-of-an-epoch.md)
- [Insidious Cold](../features/passive/insidious-cold.md)
- [Cold Embrace](https://bg3.wiki/wiki/Cold_Embrace)
- [Icy Regurgitation](https://bg3.wiki/wiki/Icy_Regurgitation)
- [Slam (Water Elemental)](https://bg3.wiki/wiki/Slam_(Water_Elemental))
- [Hiemal Strike](../features/actions/hiemal-strike.md)
