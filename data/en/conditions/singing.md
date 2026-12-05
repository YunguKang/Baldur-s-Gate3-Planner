---
id: singing
title_en: Singing
section: conditions
source_url: https://bg3.wiki/wiki/Singing
source_revision: 447841
source_lastmod: '2026-11-28T13:55:06Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- Has status groups
- Has stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- LURING_SONG_AURA
- SILENCED
---

# Singing

**Singing**

- The harpy [Lures](luring-song-condition.md) nearby creatures with a magical melody.
- The song ends if she is incapacitated or loses concentration.

## Technical details

UID

`LURING_SONG_AURA`

[Stack ID](../core-rules/conditions.md): `SILENCED`

[Status groups](../core-rules/status-groups.md): [SG_DropForNonMutingDialog](technical/sg-dropfornonmutingdialog.md)

[Stack priority](../core-rules/conditions.md): 0

[More properties](../core-rules/conditions.md): [OverheadOnTurn](technical/status-properties-overheadonturn.md)

## Condition: Luring Song

**[Luring Song](luring-song-condition.md)**

Radius: 30 m (100 ft)

- The affected entity must succeed a Wisdom [Saving Throw](../core-rules/saving-throws.md) every turn or is [Lured](lured.md) by the Harpy's song.
- Success grants the [Resisted the Song](resisted-the-song.md) condition for 2 turns.

## Notes

- This condition also blocks usage of [Bonus Actions](../core-rules/resources.md), [Movement Speed](../core-rules/resources.md), and [Reactions](../core-rules/resources.md).

## Sources of Singing

- [Luring Song](../features/actions/luring-song.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `SILENCED`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Garrotted](garrotted.md) | • Affected entity is being strangled by a garrotte. It is [Silenced](silenced.md) and takes 3d6 [Bludgeoning](../core-rules/damage-types/bludgeoning.md) damage per turn.<br>• Both the entity and the garrotter can't move until the condition ends.<br>• If the entity and the garrotter are forcibly moved more than 5 m (17 ft) apart, this condition ends. |
| [Silenced](silenced.md) | • Creature can't speak or cast spells with a verbal component, and is immune to [Thunder](../core-rules/damage-types/thunder.md) damage. |
| Singing | • The harpy [Lures](luring-song-condition.md) nearby creatures with a magical melody.<br>• The song ends if she is incapacitated or loses concentration. |
