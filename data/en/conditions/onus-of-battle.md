---
id: onus-of-battle
title_en: Onus of Battle
section: conditions
source_url: https://bg3.wiki/wiki/Onus_of_Battle
source_revision: 447540
source_lastmod: '2026-11-28T13:54:37Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack type (temp)
- Has status groups
- Has tick type
- Has stack priority
- Has status properties
- Conditions
uids:
- COMMANDERS_STRIKE_D8
- COMMANDERS_STRIKE_D10
- COMMANDERS_STRIKE
---

# Onus of Battle

**Onus of Battle**

- Affected entity can immediately use a [Reaction](../core-rules/resources.md) to make a weapon attack.

## Technical details

UIDs

`COMMANDERS_STRIKE_D8`

d8 version

`COMMANDERS_STRIKE_D10`

d10 version

[Stack ID](../core-rules/conditions.md): `COMMANDERS_STRIKE`

[Status groups](../core-rules/status-groups.md): [SG_RemoveOnRespec](technical/sg-removeonrespec.md)

[Loses duration](../core-rules/conditions.md): end of turn

[Stack priority](../core-rules/conditions.md): 20

[More properties](../core-rules/conditions.md): [ApplyToDead](technical/status-properties-applytodead.md), [DisableCombatlog](technical/status-properties-disablecombatlog.md)

## Grants:

- **[Commander's Strike (Attack)](../features/actions/commanders-strike-attack.md) (Reaction)**: Directed by your ally. Use your [Reaction](../core-rules/resources.md) to make a weapon attack with additional [Superiority Die](../features/other/superiority-die.md) damage.

## Notes

- On the affected entities turn, their weapon attacks will get a white glow and their cost will be changed to one [Reaction](../core-rules/resources.md) point.
  - Once one of them are used, they will go back to normal.

## Sources of Onus of Battle

- [Commander's Strike](../features/actions/commanders-strike.md)
