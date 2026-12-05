---
id: sanctuary-of-loss-condition
title_en: Sanctuary of Loss (condition)
section: conditions
source_url: https://bg3.wiki/wiki/Sanctuary_of_Loss_(condition)
source_revision: 447770
source_lastmod: '2026-11-28T13:55:59Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack type (temp)
- No status properties (temp)
- Honour mode
- Has status groups
- Has tick type
- Has stack priority
- Conditions with shared stack IDs
- Conditions
uids:
- LOW_VICONIA_DARKSANCTUARY
- SANCTUARY
---

# Sanctuary of Loss (condition)

This page is about content exclusive to [Honour mode](../core-rules/difficulty.md).

**Sanctuary of Loss**

- The Nightbringer's dark arcana stops this entity being directly targeted by spells or attacks until it takes a harmful action.
- Areas of effect can still harm this entity.
- Viconia can still use [Heartwrench](../spells/level-4/heartwrench.md) and keep this protection.

## Technical details

UID

`LOW_VICONIA_DARKSANCTUARY`

[Stack ID](../core-rules/conditions.md): `SANCTUARY`

[Status groups](../core-rules/status-groups.md): [SG_RemoveOnRespec](technical/sg-removeonrespec.md)

[Loses duration](../core-rules/conditions.md): start of turn

[Stack priority](../core-rules/conditions.md): 1

## Sources of Sanctuary of Loss

- [Sanctuary of Loss](../spells/level-1/sanctuary-of-loss.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `SANCTUARY`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Sanctuary](sanctuary-condition.md) | • Affected entity can't be targeted by enemy attacks or spells. However, it can still take damage from spells that influence a larger area. Condition ends if the affected entity attacks or harms another creature, and will receive [Sanctuary Blocked](sanctuary-blocked.md) for 1 turn. |
| Sanctuary of Loss | • The Nightbringer's dark arcana stops this entity being directly targeted by spells or attacks until it takes a harmful action.<br>• Areas of effect can still harm this entity.<br>• Viconia can still use [Heartwrench](../spells/level-4/heartwrench.md) and keep this protection. |
| [Spindleweb Sanctuary](spindleweb-sanctuary-condition.md) | • Affected entity can't be targeted by enemy attacks or spells. However, it can still take damage from spells that influence a larger area. If the affected entity attacks or harms another creature, the sanctuary will shatter, dealing 3d8 [Psychic](../core-rules/damage-types/psychic.md) to nearby creatures. |
