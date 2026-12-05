---
id: lured
title_en: Lured
section: conditions
source_url: https://bg3.wiki/wiki/Lured
source_revision: 447021
source_lastmod: '2026-11-28T13:54:38Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack type (temp)
- Condition pages with honour properties
- Has status groups
- Has tick type
- Has stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- LURING_SONG
- LURING_SONG
---

# Lured

**Lured**

- The affected entity is attracted to a harpy's luring melody and uses its turn to move closer to the harpy, possibly provoking opportunity attacks from the other harpies.
- The affected entity must pass a [DC](../core-rules/dice-rolls.md) 13 [Wisdom](../core-rules/abilities/wisdom.md) [Saving Throw](../core-rules/saving-throws.md) at the start of their turn or remain lured.
- Taking damage or being [Shoved](../features/actions/shove.md) removes the condition.

[Charmed](technical/charmed-status-group.md)

### Honour mode

The DC for the wisdom save is 15 in Honour mode.

## Technical details

UID

`LURING_SONG`

[Stack ID](../core-rules/conditions.md): `LURING_SONG`

[Status groups](../core-rules/status-groups.md): [SG_Charmed](https://bg3.wiki/wiki/SG_Charmed), [SG_ScriptedPeaceBehaviour](technical/sg-scriptedpeacebehaviour.md)

[Loses duration](../core-rules/conditions.md): end of turn

[Stack priority](../core-rules/conditions.md): 1

[More properties](../core-rules/conditions.md): [BringIntoCombat](technical/status-properties-bringintocombat.md), [ForceOverhead](technical/status-properties-forceoverhead.md), [LoseControl](technical/status-properties-losecontrol.md), [OverheadOnTurn](technical/status-properties-overheadonturn.md), [TickingWithSource](technical/status-properties-tickingwithsource.md)

## Notes

- An affected party member is fully controlled by the game's AI, which may behave in unexpected ways.

## Sources of Lured

- [Luring Song](luring-song-condition.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `LURING_SONG`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| Lured | • The affected entity is attracted to a harpy's luring melody and uses its turn to move closer to the harpy, possibly provoking opportunity attacks from the other harpies.<br>• The affected entity must pass a [DC](../core-rules/dice-rolls.md) 13 [Wisdom](../core-rules/abilities/wisdom.md) [Saving Throw](../core-rules/saving-throws.md) at the start of their turn or remain lured.<br>• Taking damage or being [Shoved](../features/actions/shove.md) removes the condition. |
| [Luring Song](luring-song-condition.md) | • The affected entity must succeed a Wisdom [Saving Throw](../core-rules/saving-throws.md) every turn or is Lured by the Harpy's song.<br>• Success grants the [Resisted the Song](resisted-the-song.md) condition for 2 turns. |
| [Resisted the Song](resisted-the-song.md) | • The affected entity succeeded a [Saving Throw](../core-rules/saving-throws.md) against the harpy's [Luring Song](../features/actions/luring-song.md) and is immune to the effects for 2 turns. |
