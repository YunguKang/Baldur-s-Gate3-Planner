---
id: infernal-stun
title_en: Infernal Stun
section: conditions
source_url: https://bg3.wiki/wiki/Infernal_Stun
source_revision: 443801
source_lastmod: '2026-11-28T13:55:28Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- No stack ID (temp)
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has tick type
- Has status properties
- Bugs
- Conditions
uids:
- LOW_RAPHAEL_STUNNED
---

# Infernal Stun

**Infernal Stun**

- This creature cannot move or act, and Raphael can [Soul Drain](../spells/level-6/soul-drain.md) it at will.

[Incapacitated](technical/incapacitated-status-group.md)

## Technical details

UID

`LOW_RAPHAEL_STUNNED`

[Status groups](../core-rules/status-groups.md): [SG_Incapacitated](technical/incapacitated-status-group.md), [SG_Paralyzed](technical/paralyzed-status-group.md)

[Loses duration](../core-rules/conditions.md): start of turn

[More properties](../core-rules/conditions.md): [OverheadOnTurn](technical/status-properties-overheadonturn.md)

## Notes

- Despite the name, Infernal Stun functions more like [Paralysed](paralysed.md) than it does [Stunned](stunned.md).
- The stun immunity from [Helm of Balduran](../equipment/headwear/helm-of-balduran.md) does not protect against Infernal Stun.
- Raphael is concentrating to keep this active, so it can be 'removed' by breaking his concentration.

## Bugs

- The tooltip states it requires a Dexterity saving throw, but it actually requires a Wisdom saving throw.

## Sources of Infernal Stun

- [Punish Divinity](../spells/level-6/punish-divinity.md)
