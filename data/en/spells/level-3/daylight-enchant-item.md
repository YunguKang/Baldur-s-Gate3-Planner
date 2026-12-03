---
id: daylight-enchant-item
title_en: 'Daylight: Enchant Item'
section: spells/level-3
source_url: https://bg3.wiki/wiki/Daylight:_Enchant_Item
source_revision: 365859
source_lastmod: '2026-11-28T13:23:20Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Evocation spells
- Actions
- Bugs
uids:
- Target_Daylight_Enchantment
properties:
  Cost: Action + Level 3 Spell Slot
  Details:
  - 'Range: 18 m (60 ft)'
  - 'AoE: 15 m (50 ft) Radius'
---

# Daylight: Enchant Item

**Daylight: Enchant Item** is a [level 3 evocation spell](../spells.md). This spell is a variant of the spell [Daylight](daylight.md). This variant of the spell allows spellcasters to enchant an item to shine like the sun.

## Description

Enchant an item or weapon to shine with the light of the sun and dispel all darkness around it. Target must have a weapon in its main hand.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 3 Spell Slot](../spells.md)
- **Details**
  - Range: 18 m (60 ft)
  - AoE: 15 m (50 ft) Radius

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_Daylight_Enchantment`

Spell flags

[HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Condition: Daylight

**[Daylight](../../conditions/daylight-condition.md)**

Duration: 20 turns

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Shining with the light of the sun. Dispels [Darkness](../../core-rules/surfaces/darkness-cloud.md) within a radius of 15 m (50 ft).
- The Enchant Item version of this spell requires the target creature have a [Weapon](../../equipment/weapons/weapons.md) in their main hand.

## How to learn

This spell is a variation of:<br>[Daylight](daylight.md)

## Notes

- Darkness clouds within range are only dispelled when this spell is initially cast on a target.
- Exposing [Sussur Blooms](../../items/other/sussur-bloom.md) to light from this spell will not cause them to wither while in the [Underdark](../../locations/underdark.md).

## Bugs

- Although the in-game descriptions of both this spell and the [spell container](daylight.md) list a 20-turn limit for this variant, if applied to a character, the effect will be applied to their held main-hand weapon until [long rest](../../core-rules/resting.md) and will persist even if the caster is no longer in the active party.
- Although exposing [Duergar](../../races/dwarf.md), [Drow](../../races/drow.md) and other NPCs to light within range from this spell does trigger [Sunlight Sensitivity](../../features/passive/sunlight-sensitivity.md), it will not show any status effect for the player to see (e.g., as a passive or condition on their character sheets, if examined), yet one can check the combat logs to see the effects of [Disadvantage](../../core-rules/advantage.md) being applied.
- This spell cannot be cast on a non-allied creature due to a coding mistake, which would otherwise have required them to make a [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throw](../../core-rules/saving-throws.md) with DC equal to the caster's [spell save DC](../../core-rules/dice-rolls.md) to avoid the effect.
