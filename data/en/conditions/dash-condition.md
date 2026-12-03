---
id: dash-condition
title_en: Dash (condition)
section: conditions
source_url: https://bg3.wiki/wiki/Dash_(condition)
source_revision: 435037
source_lastmod: '2026-11-28T13:54:08Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No stack type (temp)
- No stack priority (temp)
- Has tick type
- Has status properties
- Conditions
uids:
- DASH
- DASH
---

# Dash (condition)

**Dash**

- [Movement Speed](../core-rules/resources.md) is doubled.

## Technical details

UID

`DASH`

[Stack ID](../core-rules/conditions.md): `DASH`

[Loses duration](../core-rules/conditions.md): end of turn

[More properties](../core-rules/conditions.md): [NonExtendable](technical/status-properties-nonextendable.md)

## Notes

- This condition cannot stack. However:
  - Dashing twice in a turn replaces this condition with `DASH_STACKED`, tripling a creature's base movement speed.
  - Dashing thrice in a turn replaces this condition with `DASH_STACKED_2`, quadrupling a creature's base movement speed.
  - Further dashes yield no additional benefits

## Sources of Dash

- [Cunning Action: Dash](../features/actions/cunning-action-dash.md)
- [Dash](../features/actions/dash.md)
- [Dash (bonus action)](../features/actions/dash-bonus-action.md)
- [Step of the Wind: Dash](../features/actions/step-of-the-wind-dash.md)
