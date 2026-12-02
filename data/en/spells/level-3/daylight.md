---
id: daylight
title_en: Daylight
section: spells/level-3
source_url: https://bg3.wiki/wiki/Daylight
source_revision: 417566
source_lastmod: '2026-11-28T13:23:20Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells that last until long rest
- Spells
- Level 3 Spells
- Evocation spells
- Actions
- Bugs
- Light Emitting
uids:
- Target_Daylight_Container
properties:
  Cost: Action + Level 3 Spell Slot
  Details: 'Range: 18 m (60 ft)'
---

# Daylight

**Daylight** is a [level 3 evocation spell](https://bg3.wiki/wiki/Spells). It allows spellcasters to dispel darkness by summoning a sphere of light or enchanting an item to shine like the sun.

## Description

Enchant an item to shine like the sun or summon a sphere of sunlight that dispels all darkness around it.

Items can only be enchanted with Daylight for 20 turns.*[See: Bugs]*

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 3 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Details**: Range: 18 m (60 ft)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_Daylight_Container`

Spell flags

CannotTargetItems, [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsLinkedSpellContainer](https://bg3.wiki/wiki/IsLinkedSpellContainer_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Variants

- [Daylight: Sphere](https://bg3.wiki/wiki/Daylight:_Sphere)
- [Daylight: Enchant Item](https://bg3.wiki/wiki/Daylight:_Enchant_Item)

## Condition: Daylight

**[Daylight](https://bg3.wiki/wiki/Daylight_(condition))**

Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest)

- Shining with the light of the sun. Dispels [Darkness](https://bg3.wiki/wiki/Darkness_(cloud)) within a radius of 15 m (50 ft).
- The [Enchant Item](https://bg3.wiki/wiki/Daylight:_Enchant_Item) version of this spell requires the target creature have a [Weapon](https://bg3.wiki/wiki/Weapons) in their main hand.

## How to learn

Classes:

- Class level 5: [Cleric](https://bg3.wiki/wiki/Cleric), [Druid](https://bg3.wiki/wiki/Druid), [Sorcerer](https://bg3.wiki/wiki/Sorcerer), [Light Domain](https://bg3.wiki/wiki/Light_Domain) (Domain Spell), and [Circle of the Land](https://bg3.wiki/wiki/Circle_of_the_Land) (Grassland)
- Class level 6: [College of Lore](https://bg3.wiki/wiki/College_of_Lore) (via [Magical Secrets](https://bg3.wiki/wiki/Magical_Secrets))
- Class level 9: [Ranger](https://bg3.wiki/wiki/Ranger) and [Paladin](https://bg3.wiki/wiki/Paladin)
- Class level 10: [Bard](https://bg3.wiki/wiki/Bard) (via [Magical Secrets](https://bg3.wiki/wiki/Magical_Secrets))

## Notes

- Daylight does not cause [Sussur Blooms](https://bg3.wiki/wiki/Sussur_Bloom) to wither while in the [Underdark](https://bg3.wiki/wiki/Underdark).

## Bugs

- Although exposing [Duergar](https://bg3.wiki/wiki/Duergar), [Drow](https://bg3.wiki/wiki/Drow) and other NPCs to either variant of this spell does trigger [Sunlight Sensitivity](https://bg3.wiki/wiki/Sunlight_Sensitivity), it will not show any status effect for the player to see (e.g., as a passive or condition on their character sheets, if examined), yet one can check the combat logs to see the effects of [Disadvantage](https://bg3.wiki/wiki/Disadvantage) being applied.
- Although the in-game description of the enchant item variant lists a 20-turn limit, if applied to a character, the effect will be applied to their held main-hand weapon until [long rest](https://bg3.wiki/wiki/Long_rest) and will persist even if the caster is no longer in the active party.
