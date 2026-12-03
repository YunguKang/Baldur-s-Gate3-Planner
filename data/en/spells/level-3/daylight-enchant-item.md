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

**Daylight: Enchant Item** is a [level 3 evocation spell](https://bg3.wiki/wiki/Spells). This spell is a variant of the spell [Daylight](https://bg3.wiki/wiki/Daylight). This variant of the spell allows spellcasters to enchant an item to shine like the sun.

## Description

Enchant an item or weapon to shine with the light of the sun and dispel all darkness around it. Target must have a weapon in its main hand.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 3 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Details**
  - Range: 18 m (60 ft)
  - AoE: 15 m (50 ft) Radius

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_Daylight_Enchantment`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Daylight

**[Daylight](https://bg3.wiki/wiki/Daylight_(condition))**

Duration: 20 turns

[DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Shining with the light of the sun. Dispels [Darkness](https://bg3.wiki/wiki/Darkness_(cloud)) within a radius of 15 m (50 ft).
- The Enchant Item version of this spell requires the target creature have a [Weapon](https://bg3.wiki/wiki/Weapons) in their main hand.

## How to learn

This spell is a variation of:<br>[Daylight](https://bg3.wiki/wiki/Daylight)

## Notes

- Darkness clouds within range are only dispelled when this spell is initially cast on a target.
- Exposing [Sussur Blooms](https://bg3.wiki/wiki/Sussur_Bloom) to light from this spell will not cause them to wither while in the [Underdark](https://bg3.wiki/wiki/Underdark).

## Bugs

- Although the in-game descriptions of both this spell and the [spell container](https://bg3.wiki/wiki/Daylight) list a 20-turn limit for this variant, if applied to a character, the effect will be applied to their held main-hand weapon until [long rest](https://bg3.wiki/wiki/Long_rest) and will persist even if the caster is no longer in the active party.
- Although exposing [Duergar](https://bg3.wiki/wiki/Duergar), [Drow](https://bg3.wiki/wiki/Drow) and other NPCs to light within range from this spell does trigger [Sunlight Sensitivity](https://bg3.wiki/wiki/Sunlight_Sensitivity), it will not show any status effect for the player to see (e.g., as a passive or condition on their character sheets, if examined), yet one can check the combat logs to see the effects of [Disadvantage](https://bg3.wiki/wiki/Disadvantage) being applied.
- This spell cannot be cast on a non-allied creature due to a coding mistake, which would otherwise have required them to make a [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) with DC equal to the caster's [spell save DC](https://bg3.wiki/wiki/Spell_save_DC) to avoid the effect.
