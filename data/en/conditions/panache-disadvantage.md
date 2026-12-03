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

- You have [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll) against all enemies except the caster of [Panache](https://bg3.wiki/wiki/Panache). You are also unable to make [Opportunity Attacks](https://bg3.wiki/wiki/Opportunity_Attacks) against enemies other than the caster.

## Technical details

UID

`PANACHE`

## Notes

- The condition is removed if the creature is attacked by anyone other than the source of it. I.e., anyone who is not the rogue who disadvantaged the creature.
- The flag [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)) is checked to determine this. Some spells may apply damage while lacking that flag, which causes Panache: Disadvantage not to be removed.

## Sources of Panache: Disadvantage

- [Panache](https://bg3.wiki/wiki/Panache)
