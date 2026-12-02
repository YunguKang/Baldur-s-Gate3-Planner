---
id: demonspirit-madness
title_en: Demonspirit Madness
section: conditions
source_url: https://bg3.wiki/wiki/Demonspirit_Madness
source_revision: 442605
source_lastmod: '2026-11-28T13:55:31Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Conditions without UIDs
- Has stack ID
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has tick type
- Has status properties
- Conditions
uids:
- MAG_ZHENTARIM_DEMONSPIRIT_MADNESS
---

# Demonspirit Madness

**Demonspirit Madness**

- Affected entity has been driven to a frenzy by magical madness. It will attack the nearest creature on its turn.
- At the end of each turn, the affected entity makes a [Wisdom](../core-rules/abilities/wisdom.md) [Saving Throw](../core-rules/saving-throws.md). On a successful save, the condition is removed.

[Charmed](../unsorted/charmed-status-group.md)

## Technical details

[Stack ID](../core-rules/conditions.md): `MAG_ZHENTARIM_DEMONSPIRIT_MADNESS`

[Status groups](https://bg3.wiki/wiki/Status_groups): [SG_Charmed](https://bg3.wiki/wiki/SG_Charmed), [SG_Condition](https://bg3.wiki/wiki/SG_Condition), [SG_Mad](https://bg3.wiki/wiki/SG_Mad)

[Loses duration](../core-rules/conditions.md): end of turn

[More properties](../core-rules/conditions.md): [BringIntoCombat](technical/status-properties-bringintocombat.md), [InitiateCombat](technical/status-properties-initiatecombat.md), [LoseControl](technical/status-properties-losecontrol.md), [OverheadOnTurn](technical/status-properties-overheadonturn.md)

## Notes

- An affected party member is fully controlled by the game's AI, which may behave in unexpected ways.
- The DC for the Saving Throw is the Spell Save DC of the character who applied it.

## Sources of Demonspirit Madness

- [Demonspirit](https://bg3.wiki/wiki/Demonspirit)
