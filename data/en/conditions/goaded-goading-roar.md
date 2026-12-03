---
id: goaded-goading-roar
title_en: Goaded (Goading Roar)
section: conditions
source_url: https://bg3.wiki/wiki/Goaded_(Goading_Roar)
source_revision: 446800
source_lastmod: '2026-11-28T13:54:16Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Conditions without UIDs
- Has stack ID
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has tick type
- Has status properties
- Bugs
- Conditions
uids:
- TAUNTED
---

# Goaded (Goading Roar)

> "Goaded" redirects here. For the version using by Goading Attack actions, see [Goaded (Goading Attack)](goaded-goading-attack.md).

**Goaded**

- Must attack the goading creature, if possible.

## Technical details

[Stack ID](../core-rules/conditions.md): `TAUNTED`

[Status groups](../core-rules/status-groups.md): [SG_Taunted](technical/sg-taunted.md)

[Loses duration](../core-rules/conditions.md): end of turn

[More properties](../core-rules/conditions.md): [LoseControl](technical/status-properties-losecontrol.md), [LoseControlFriendly](technical/status-properties-losecontrolfriendly.md), [OverheadOnTurn](technical/status-properties-overheadonturn.md)

## Notes

- An affected party member is fully controlled by the game's AI, which may behave in unexpected ways.
- Goaded does not clear if the creature that inflicts it is killed. A goaded party member remains under the AI's control until it naturally expires.

## Bugs

- Despite being stated that the goaded enemy will attack the caster, the enemy's AI does not change at all and may not prioritize attacking the goading creature if they leave the attacking range.
- The tooltip for this condition states it has a Wisdom save, but no such on-turn saving throw exists.

## Sources of Goaded

- [Goading Blast](../features/actions/goading-blast.md)
- [Goading Roar](../features/actions/goading-roar.md)
