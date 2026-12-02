---
id: turned
title_en: Turned
section: conditions
source_url: https://bg3.wiki/wiki/Turned
source_revision: 445582
source_lastmod: '2026-11-28T13:54:17Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Conditions without UIDs
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has status properties
- Conditions
uids:
- TURNED
---

# Turned

**Turned**

- A turned creature must spend its turns trying to move as far away from the creature which turned it as possible.
- It cannot willingly move to a space within 9 m (30 ft) of that creature.
- It also cannot take [Reactions](../core-rules/resources.md).
- For its [Actions](../core-rules/resources.md), it can use only the [Dash](../features/actions/dash.md) action or try to escape from an effect that prevents it from moving.
- **The condition ends upon taking damage.**

## Technical details

[Stack ID](../core-rules/conditions.md): `TURNED`

[Status groups](https://bg3.wiki/wiki/Status_groups): [SG_Condition](https://bg3.wiki/wiki/SG_Condition), [SG_Fleeing](technical/fleeing-status-group.md)

[More properties](../core-rules/conditions.md): [InitiateCombat](technical/status-properties-initiatecombat.md), [OverheadOnTurn](technical/status-properties-overheadonturn.md)

## Notes

- Turned only blocks the reaction resource from being used. It does not block other types of [Reactions](../core-rules/reactions.md).

## Sources of Turned

- [Sanctified Weapon](../features/passive/sanctified-weapon.md)
- [Turn the Faithless](../features/actions/turn-the-faithless.md)
- [Turn the Unholy](../features/actions/turn-the-unholy.md)
- [Turn Undead](../features/actions/turn-undead.md)
- [Sacred Munitions](../features/actions/sacred-munitions.md)
