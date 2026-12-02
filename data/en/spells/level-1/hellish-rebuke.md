---
id: hellish-rebuke
title_en: Hellish Rebuke
section: spells/level-1
source_url: https://bg3.wiki/wiki/Hellish_Rebuke
source_revision: 446560
source_lastmod: '2026-11-28T13:22:03Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Spells
- Level 1 Spells
- Evocation spells
- Spells that gain benefits at higher levels
- Reactions
- Sources of Fire damage
- Bugs
uids:
- Target_HellishRebuke
- Interrupt_HellishRebuke
properties:
  Cost: Reaction + Level 1 Spell Slot
  'Damage: 2~20': 2d10 Fire (Dexterity Saving Throw to halve)
---

# Hellish Rebuke

> See also: [Infernal Legacy: Hellish Rebuke](https://bg3.wiki/wiki/Infernal_Legacy:_Hellish_Rebuke)

**Hellish Rebuke** is a [level 1 evocation spell](https://bg3.wiki/wiki/Spells). It allows spellcasters to surround a creature in hellfire that deals [Fire](https://bg3.wiki/wiki/Fire) damage as a [Reaction](https://bg3.wiki/wiki/Resources#Reaction) when taking damage from them.

## Description

React to your next attacker with flames that deal 2d10 [Fire](https://bg3.wiki/wiki/Fire) damage.

On a successful save, the target still takes half damage.

## Properties

- **Cost**: [Reaction](https://bg3.wiki/wiki/Resources#Reaction) + [Level 1 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Damage: 2~20**: 2d10 [Fire](https://bg3.wiki/wiki/Fire) ([Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) to halve)

## At higher levels

[Upcasting](https://bg3.wiki/wiki/Upcasting): Deals an additional 1d10 [Fire](https://bg3.wiki/wiki/Fire) damage per level.

## Technical details

UID

`Target_HellishRebuke`

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## Reaction: Hellish Rebuke

Hellish Rebuke (Reaction + Level 1 Spell Slot)

React to your next attacker with flames that deal 2d10 [Fire](https://bg3.wiki/wiki/Fire).

- Ask
- UID `Interrupt_HellishRebuke`

## How to learn

Classes:

- Class level 1: [Warlock](https://bg3.wiki/wiki/Warlock)
- Class level 3: [Oathbreaker](https://bg3.wiki/wiki/Oathbreaker)
- Class level 6: [College of Lore](https://bg3.wiki/wiki/College_of_Lore) (via [Magical Secrets](https://bg3.wiki/wiki/Magical_Secrets))
- Class level 10: [Bard](https://bg3.wiki/wiki/Bard) (via [Magical Secrets](https://bg3.wiki/wiki/Magical_Secrets))

Granted by feats: [Magic Initiate: Warlock](https://bg3.wiki/wiki/Magic_Initiate:_Warlock)

Used by creatures: [Fire Myrmidon](https://bg3.wiki/wiki/Fire_Myrmidon) and [Wild Shape: Fire Myrmidon](https://bg3.wiki/wiki/Wild_Shape:_Fire_Myrmidon)

## Notes

- [Asmodeus tieflings](https://bg3.wiki/wiki/Asmodeus_tiefling) receive a unique variant, [Infernal Legacy: Hellish Rebuke](https://bg3.wiki/wiki/Infernal_Legacy:_Hellish_Rebuke), which they can cast at the equivalent of level 2 once per [long rest](https://bg3.wiki/wiki/Long_rest) and does not cost a spell slot.
- A barbarian can cast this spell while using [Rage](https://bg3.wiki/wiki/Rage).
- A character who learns Hellish Rebuke as a warlock spell but has regular (non-warlock) spell slots may use regular spell slots over warlock spell slots.

## Bugs

- When upcast to spell slot level 5 or 6, the damage from Hellish Rebuke is reduced by [Evasion](https://bg3.wiki/wiki/Evasion), whereas the lower-level versions are not.
- There are multiple bugs involving how Hellish Rebuke displays when upcasting:
  - When upcast to spell slot level 3 or 4, Hellish Rebuke's *damage tooltip* states it only deals 2d10 [Fire](https://bg3.wiki/wiki/Fire) damage. The actual damage dealt is the correct amount for the spell slot level used.
  - When upcast to spell slot level 5 or 6, Hellish Rebuke's *description* states it only deals 2d10 [Fire](https://bg3.wiki/wiki/Fire) damage. The actual damage dealt is the correct amount for the spell slot level used.
