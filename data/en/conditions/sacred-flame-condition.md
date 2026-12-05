---
id: sacred-flame-condition
title_en: Sacred Flame (condition)
section: conditions
source_url: https://bg3.wiki/wiki/Sacred_Flame_(condition)
source_revision: 447764
source_lastmod: '2026-11-28T13:57:04Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- No status properties (temp)
- Conditions without sources
- Has status groups
- Conditions with shared stack IDs
- Conditions
uids:
- WYR_COURAGEBRIGHT
- BRANDING_SMITE
---

# Sacred Flame (condition)

> Not to be confused with [Sacred Flame](../spells/level-0/sacred-flame.md)

**Sacred Flame**

- The affected entity sheds light in 1.5m radius. It cannot become [Invisible](invisible.md). Enemies are more likely to target this character during the trial.

## Technical details

UID

`WYR_COURAGEBRIGHT`

[Stack ID](../core-rules/conditions.md): `BRANDING_SMITE`

[Status groups](../core-rules/status-groups.md): [SG_Light](technical/sg-light.md)

## Notes

- This condition is inflicted only while undergoing the Trial of Courage in [The Wyrmway](../locations/the-wyrmway.md), after picking up the [Cemetery-Blue Torch](../equipment/weapons/cemetery-blue-torch.md)
- The condition lasts 4 turns, ending early if the battle is resolved or if the affected character is [downed](downed.md) or [killed](dead.md).

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `BRANDING_SMITE`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Branding Smite](branding-smite-condition.md) | • Cannot turn [Invisible](../core-rules/conditions.md). |
| Sacred Flame | • The affected entity sheds light in 1.5m radius. It cannot become [Invisible](invisible.md). Enemies are more likely to target this character during the trial. |
