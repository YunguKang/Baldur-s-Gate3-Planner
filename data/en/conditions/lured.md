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
- The affected entity must pass a [DC](https://bg3.wiki/wiki/Dice_rolls#Save_DCs) 13 [Wisdom](https://bg3.wiki/wiki/Wisdom) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) at the start of their turn or remain lured.
- Taking damage or being [Shoved](https://bg3.wiki/wiki/Shove) removes the condition.

[Charmed](https://bg3.wiki/wiki/Charmed_(status_group))

### Honour mode

The DC for the wisdom save is 15 in Honour mode.

## Technical details

UID

`LURING_SONG`

[Stack ID](https://bg3.wiki/wiki/Stack_ID): `LURING_SONG`

[Status groups](https://bg3.wiki/wiki/Status_groups): [SG_Charmed](https://bg3.wiki/wiki/SG_Charmed), [SG_ScriptedPeaceBehaviour](https://bg3.wiki/wiki/SG_ScriptedPeaceBehaviour)

[Loses duration](https://bg3.wiki/wiki/Conditions#Duration): end of turn

[Stack priority](https://bg3.wiki/wiki/Stack_priority): 1

[More properties](https://bg3.wiki/wiki/Status_properties): [BringIntoCombat](https://bg3.wiki/wiki/Status_properties/BringIntoCombat), [ForceOverhead](https://bg3.wiki/wiki/Status_properties/ForceOverhead), [LoseControl](https://bg3.wiki/wiki/Status_properties/LoseControl), [OverheadOnTurn](https://bg3.wiki/wiki/Status_properties/OverheadOnTurn), [TickingWithSource](https://bg3.wiki/wiki/Status_properties/TickingWithSource)

## Notes

- An affected party member is fully controlled by the game's AI, which may behave in unexpected ways.

## Sources of Lured

- [Luring Song](https://bg3.wiki/wiki/Luring_Song_(condition))

## Conditions with the same stack ID

Conditions with the

stack ID

LURING_SONG

, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| Lured | • The affected entity is attracted to a harpy's luring melody and uses its turn to move closer to the harpy, possibly provoking opportunity attacks from the other harpies.<br>• The affected entity must pass a [DC](https://bg3.wiki/wiki/Dice_rolls#Save_DCs) 13 [Wisdom](https://bg3.wiki/wiki/Wisdom) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) at the start of their turn or remain lured.<br>• Taking damage or being [Shoved](https://bg3.wiki/wiki/Shove) removes the condition. |
| [Luring Song](https://bg3.wiki/wiki/Luring_Song_(condition)) | • The affected entity must succeed a Wisdom [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) every turn or is Lured by the Harpy's song.<br>• Success grants the [Resisted the Song](https://bg3.wiki/wiki/Resisted_the_Song) condition for 2 turns. |
| [Resisted the Song](https://bg3.wiki/wiki/Resisted_the_Song) | • The affected entity succeeded a [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) against the harpy's [Luring Song](https://bg3.wiki/wiki/Luring_Song) and is immune to the effects for 2 turns. |
