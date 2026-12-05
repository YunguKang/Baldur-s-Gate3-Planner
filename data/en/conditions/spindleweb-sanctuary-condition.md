---
id: spindleweb-sanctuary-condition
title_en: Spindleweb Sanctuary (condition)
section: conditions
source_url: https://bg3.wiki/wiki/Spindleweb_Sanctuary_(condition)
source_revision: 447904
source_lastmod: '2026-11-28T13:56:25Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack type (temp)
- No stack priority (temp)
- No status properties (temp)
- Has status groups
- Has tick type
- Conditions with shared stack IDs
- Conditions
uids:
- SCL_DRIDER_SANCTUARY_HARDCORE
- SANCTUARY
---

# Spindleweb Sanctuary (condition)

**Spindleweb Sanctuary**

- Affected entity can't be targeted by enemy attacks or spells. However, it can still take damage from spells that influence a larger area. If the affected entity attacks or harms another creature, the sanctuary will shatter, dealing 3d8 [Psychic](../core-rules/damage-types/psychic.md) to nearby creatures.

## Technical details

UID

`SCL_DRIDER_SANCTUARY_HARDCORE`

[Stack ID](../core-rules/conditions.md): `SANCTUARY`

[Status groups](../core-rules/status-groups.md): [SG_RemoveOnRespec](technical/sg-removeonrespec.md)

[Loses duration](../core-rules/conditions.md): end of turn

## Condition: Sanctuary Blocked

**[Sanctuary Blocked](sanctuary-blocked.md)**

- Affected entity can't receive [Sanctuary](sanctuary-condition.md)

## Sources of Spindleweb Sanctuary

- [Spindleweb Sanctuary](../spells/level-5/spindleweb-sanctuary.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `SANCTUARY`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Sanctuary](sanctuary-condition.md) | • Affected entity can't be targeted by enemy attacks or spells. However, it can still take damage from spells that influence a larger area. Condition ends if the affected entity attacks or harms another creature, and will receive [Sanctuary Blocked](sanctuary-blocked.md) for 1 turn. |
| [Sanctuary of Loss](sanctuary-of-loss-condition.md) | • The Nightbringer's dark arcana stops this entity being directly targeted by spells or attacks until it takes a harmful action.<br>• Areas of effect can still harm this entity.<br>• Viconia can still use [Heartwrench](../spells/level-4/heartwrench.md) and keep this protection. |
| Spindleweb Sanctuary | • Affected entity can't be targeted by enemy attacks or spells. However, it can still take damage from spells that influence a larger area. If the affected entity attacks or harms another creature, the sanctuary will shatter, dealing 3d8 [Psychic](../core-rules/damage-types/psychic.md) to nearby creatures. |
