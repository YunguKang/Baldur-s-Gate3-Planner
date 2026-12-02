---
id: fly-trap
title_en: Fly Trap
section: features/passive
source_url: https://bg3.wiki/wiki/Fly_Trap
source_revision: 432570
source_lastmod: '2026-11-28T13:23:45Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Passive features
uids:
- DEN_TunnelStaff_Passive
---

# Fly Trap

**Fly Trap** is a passive feature that can prevent a target from moving.

## Description

Chance to [Ensnare](../../conditions/ensnared-ensnaring-strike.md) target if it is not a plant or a beast.

## Technical details

UID

`DEN_TunnelStaff_Passive`

Stats functor context: `OnDamage`

## Condition: Ensnared (Ensnaring Strike)

**[Ensnared](../../conditions/ensnared-ensnaring-strike.md)**

Duration: 2 turns

[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 12)

- Cannot move and takes 1d6 [Piercing](../../core-rules/damage-types/piercing.md) damage per turn.
- [Attack Rolls](../../core-rules/attacks.md) against the creature have [Advantage](../../core-rules/advantage.md), while the creature's Attack Rolls and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md) have [Disadvantage](../../core-rules/advantage.md).
- Remove when [Helped](../actions/help.md).

## How to learn

Granted by the weapons:

- [Nature's Snare](../../equipment/weapons/natures-snare.md)

## Notes

- In addition to the combat round, [Ensnare](../../conditions/ensnared-ensnaring-strike.md) also loses a turn of duration at the beginning of the target's turn. Therefore, Fly Trap can prevent an opponent from moving for *one* turn at most.
- Piercing damage from Ensnare is applied each turn regardless of whether the save fails or succeeds.
- There are three different kinds saves:
  - The first is when the condition is applied. The DC for this is 12.
  - The second is at the beginning of the victim's first turn after receiving the condition. The DC for this is Spell save DC. The condition ends if save succeeds.
  - The third is at the beginning of the possible second turn, but this one is redundant, because the condition always ends at the start of the second round (see bugs below) regardless of whether the save fails or succeeds. The DC for this is Spell save DC.
- The [Sharpened Snare](sharpened-snare.md) passive feature from [Sharpened Snare Cuirass](../../equipment/armour/sharpened-snare-cuirass.md) affects the second and third save but not the first one.
