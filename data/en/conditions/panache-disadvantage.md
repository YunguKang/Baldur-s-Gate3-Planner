---
id: panache-disadvantage
title_en: 'Panache: Disadvantage'
section: conditions
source_url: https://bg3.wiki/wiki/Panache:_Disadvantage
source_revision: 444923
source_lastmod: '2026-11-28T13:56:58Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- No stack ID (temp)
- No status groups (temp)
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- No status properties (temp)
- Conditions
- Patch 8 content
uids:
- PANACHE
---

# Panache: Disadvantage

**Panache: Disadvantage**

- You have [Disadvantage](../core-rules/advantage.md) on [Attack Rolls](../core-rules/attacks.md) against all enemies except the caster of [Panache](../features/actions/panache.md). You are also unable to make [Opportunity Attacks](../features/passive/opportunity-attack.md) against enemies other than the caster.

## Technical details

UID

`PANACHE`

## Notes

- The condition is removed if the creature is attacked by anyone other than the source of it. I.e., anyone who is not the rogue who disadvantaged the creature.
- The flag [IsHarmful](../spells/technical/isharmful-spell-flag.md) is checked to determine this. Some spells may apply damage while lacking that flag, which causes Panache: Disadvantage not to be removed.

## Sources of Panache: Disadvantage

- [Panache](../features/actions/panache.md)
