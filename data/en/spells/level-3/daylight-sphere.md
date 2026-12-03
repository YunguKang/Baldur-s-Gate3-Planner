---
id: daylight-sphere
title_en: 'Daylight: Sphere'
section: spells/level-3
source_url: https://bg3.wiki/wiki/Daylight:_Sphere
source_revision: 360321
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
- Target_Daylight
properties:
  Cost: Action + Level 3 Spell Slot
  Details:
  - 'Range: 18 m (60 ft)'
  - 'AoE: 15 m (50 ft) Radius'
  - 'Creates Area: Daylight'
---

# Daylight: Sphere

**Daylight: Sphere** is a [level 3 evocation spell](https://bg3.wiki/wiki/Spells). This spell is a variant of the spell [Daylight](https://bg3.wiki/wiki/Daylight) This variant allows spellcasters to dispel darkness by summoning a sphere of light.

## Description

Summon a sphere of sunlight that dispels all darkness around it. The sphere cannot be moved.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 3 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Details**
  - Range: 18 m (60 ft)
  - AoE: 15 m (50 ft) Radius
  - Creates Area: Daylight

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_Daylight`

Spell flags

CannotTargetCharacter, CannotTargetItems, [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Area: Daylight

**[Daylight](https://bg3.wiki/wiki/Daylight_(area))**Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest)AoE: 15 m (50 ft) Radius A sphere of powerful light, bright as the sun. Type: [Summoned](https://bg3.wiki/wiki/Area#Summoned) Condition: Daylight **[Daylight](https://bg3.wiki/wiki/Daylight_(condition))** • Shining with the light of the sun. Dispels [Darkness](https://bg3.wiki/wiki/Darkness_(cloud)) within a radius of 15 m (50 ft).<br>• The [Enchant Item](https://bg3.wiki/wiki/Daylight:_Enchant_Item) version of this spell requires the target creature have a [Weapon](https://bg3.wiki/wiki/Weapons) in their main hand.

## How to learn

This spell is a variation of:<br>[Daylight](https://bg3.wiki/wiki/Daylight)

## Notes

- Darkness clouds within range are only dispelled when this sphere is initially summoned.
- Daylight does not cause [Sussur Blooms](https://bg3.wiki/wiki/Sussur_Bloom) to wither while in the [Underdark](https://bg3.wiki/wiki/Underdark).

## Bugs

- Although exposing [Duergar](https://bg3.wiki/wiki/Duergar), [Drow](https://bg3.wiki/wiki/Drow) and other NPCs to light within radius from spell does trigger [Sunlight Sensitivity](https://bg3.wiki/wiki/Sunlight_Sensitivity), it will not show any status effect for the player to see (e.g., as a passive or condition on their character sheets, if examined), yet one can check the combat logs to see the effects of [Disadvantage](https://bg3.wiki/wiki/Disadvantage) being applied.
