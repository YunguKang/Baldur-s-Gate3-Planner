---
id: clear-area
title_en: Clear Area
section: conditions
source_url: https://bg3.wiki/wiki/Clear_Area
source_revision: 442381
source_lastmod: '2026-11-28T13:54:27Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- SNEAKING_CLEAR
- OBSCURED
---

# Clear Area

> See [Obscurity](../core-rules/obscurity.md) for an explanation of the entire game mechanic.

**Clear Area**

- Hiding in an [unobscured](../core-rules/obscurity.md) area. Will be caught on sight.

## Technical details

UID

`SNEAKING_CLEAR`

[Stack ID](../core-rules/conditions.md): `OBSCURED`

[More properties](../core-rules/conditions.md): [DisableCombatlog](technical/status-properties-disablecombatlog.md), [DisableOverhead](technical/status-properties-disableoverhead.md)

## Sources of Clear Area

- [Hiding](../features/actions/hide.md) in an unobscured area.

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `OBSCURED`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| Clear Area | • Hiding in an [unobscured](../core-rules/obscurity.md) area. Will be caught on sight. |
| [Heavily Obscured](heavily-obscured.md) | • Hiding in a Heavily [Obscured](../core-rules/obscurity.md) area. Will go undetected unless they get too close to another creature. |
| [Lightly Obscured](lightly-obscured.md) | • Hiding in a Lightly [Obscured](../core-rules/obscurity.md) area. Has to make a [Stealth](../core-rules/skills/stealth.md) check when caught. |
| [Sneaking](sneaking.md) | • Hiding in an unobscured area. Will be caught on sight. |
