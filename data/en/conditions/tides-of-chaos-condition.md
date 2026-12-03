---
id: tides-of-chaos-condition
title_en: Tides of Chaos (condition)
section: conditions
source_url: https://bg3.wiki/wiki/Tides_of_Chaos_(condition)
source_revision: 449071
source_lastmod: '2026-11-28T13:55:37Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Conditions without UIDs
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- No status properties (temp)
- Has status groups
- Bugs
- Conditions
uids:
- TIDES_OF_CHAOS_TECHNICAL
---

# Tides of Chaos (condition)

**Tides of Chaos**

- Increased chance of [Wild Magic](../features/passive/wild-magic-passive-feature.md) surge (to 50%).
- Lost immediately after casting a Level 1 or higher Spell and rolling a [Wild Magic](../features/passive/wild-magic-passive-feature.md) Check.

## Technical details

[Stack ID](../core-rules/conditions.md): `TIDES_OF_CHAOS_TECHNICAL`

[Status groups](../core-rules/status-groups.md): [SG_RemoveOnRespec](technical/sg-removeonrespec.md)

## Bugs

- When applied via [Tides of Chaos](../features/passive/tides-of-chaos.md), this condition is *not* removed on Long Rest despite the tooltip. This condition is correctly removed on Long Rest when applied via the Tides of Chaos reaction.

## Sources of Tides of Chaos

- [Tides of Chaos](../features/passive/tides-of-chaos.md)
