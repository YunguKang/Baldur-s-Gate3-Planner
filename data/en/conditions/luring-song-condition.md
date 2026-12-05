---
id: luring-song-condition
title_en: Luring Song (condition)
section: conditions
source_url: https://bg3.wiki/wiki/Luring_Song_(condition)
source_revision: 447022
source_lastmod: '2026-11-28T13:54:49Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No stack type (temp)
- Has tick type
- Has stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- LURING_SONG_AURA_VICTIM
- LURING_SONG
---

# Luring Song (condition)

**Luring Song**

- The affected entity must succeed a Wisdom [Saving Throw](../core-rules/saving-throws.md) every turn or is [Lured](lured.md) by the Harpy's song.
- Success grants the [Resisted the Song](resisted-the-song.md) condition for 2 turns.

## Technical details

UID

`LURING_SONG_AURA_VICTIM`

[Stack ID](../core-rules/conditions.md): `LURING_SONG`

[Loses duration](../core-rules/conditions.md): start of turn

[Stack priority](../core-rules/conditions.md): 0

[More properties](../core-rules/conditions.md): [DisableCombatlog](technical/status-properties-disablecombatlog.md)

## Condition: Lured

**[Lured](lured.md)**

- The affected entity is attracted to a harpy's luring melody and uses its turn to move closer to the harpy, possibly provoking opportunity attacks from the other harpies.
- The affected entity must pass a [DC](../core-rules/dice-rolls.md) 13 [Wisdom](../core-rules/abilities/wisdom.md) [Saving Throw](../core-rules/saving-throws.md) at the start of their turn or remain lured.
- Taking damage or being [Shoved](../features/actions/shove.md) removes the condition.

## Condition: Resisted the Song

**[Resisted the Song](resisted-the-song.md)**

- The affected entity succeeded a [Saving Throw](../core-rules/saving-throws.md) against the harpy's [Luring Song](../features/actions/luring-song.md) and is immune to the effects for 2 turns.

## Sources of Luring Song

- [Singing](singing.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `LURING_SONG`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Lured](lured.md) | • The affected entity is attracted to a harpy's luring melody and uses its turn to move closer to the harpy, possibly provoking opportunity attacks from the other harpies.<br>• The affected entity must pass a [DC](../core-rules/dice-rolls.md) 13 [Wisdom](../core-rules/abilities/wisdom.md) [Saving Throw](../core-rules/saving-throws.md) at the start of their turn or remain lured.<br>• Taking damage or being [Shoved](../features/actions/shove.md) removes the condition. |
| Luring Song | • The affected entity must succeed a Wisdom [Saving Throw](../core-rules/saving-throws.md) every turn or is [Lured](lured.md) by the Harpy's song.<br>• Success grants the [Resisted the Song](resisted-the-song.md) condition for 2 turns. |
| [Resisted the Song](resisted-the-song.md) | • The affected entity succeeded a [Saving Throw](../core-rules/saving-throws.md) against the harpy's [Luring Song](../features/actions/luring-song.md) and is immune to the effects for 2 turns. |
