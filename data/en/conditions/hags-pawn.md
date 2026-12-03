---
id: hags-pawn
title_en: Hag's Pawn
section: conditions
source_url: https://bg3.wiki/wiki/Hag's_Pawn
source_revision: 446820
source_lastmod: '2026-11-28T13:55:44Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has status properties
- Conditions
uids:
- HAG_MASK_CONTROLLED
- HAG_MASK_CONTROLLED_NPC
- HAG_MASK_CONTROLLED
---

# Hag's Pawn

**Hag's Pawn**

- Ethel has taken control. Condition lasts until mask is removed or spellcaster is dead.

## Technical details

UIDs

`HAG_MASK_CONTROLLED`

`HAG_MASK_CONTROLLED_NPC`

[Stack ID](../core-rules/conditions.md): `HAG_MASK_CONTROLLED`

[Status groups](../core-rules/status-groups.md): [SG_Possessed](https://bg3.wiki/wiki/SG_Possessed), [SG_ScriptedPeaceBehaviour](technical/sg-scriptedpeacebehaviour.md)

[More properties](../core-rules/conditions.md): [LoseControl](technical/status-properties-losecontrol.md)

## Notes

- An affected party member is fully controlled by the game's AI, which may behave in unexpected ways.
- Despite the tooltip description saying it lasts until mask removal or death, the condition can be suppressed each turn by a successful [DC](../core-rules/dice-rolls.md) 19 [Wisdom](../core-rules/abilities/wisdom.md) [Saving Throw](../core-rules/saving-throws.md)

## Sources of Hag's Pawn

- [Ephemeral Whispers](ephemeral-whispers.md)
