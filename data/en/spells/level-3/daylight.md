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

**Daylight** is a [level 3 evocation spell](../spells.md). It allows spellcasters to dispel darkness by summoning a sphere of light or enchanting an item to shine like the sun.

## Description

Enchant an item to shine like the sun or summon a sphere of sunlight that dispels all darkness around it.

Items can only be enchanted with Daylight for 20 turns.*[See: Bugs]*

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 3 Spell Slot](../spells.md)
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

Duration: Until [long rest](../../core-rules/resting.md)

- Shining with the light of the sun. Dispels [Darkness](../../core-rules/surfaces/darkness-cloud.md) within a radius of 15 m (50 ft).
- The [Enchant Item](https://bg3.wiki/wiki/Daylight:_Enchant_Item) version of this spell requires the target creature have a [Weapon](../../equipment/weapons/weapons.md) in their main hand.

## How to learn

Classes:

- Class level 5: [Cleric](../../classes/cleric.md), [Druid](../../classes/druid.md), [Sorcerer](../../classes/sorcerer.md), [Light Domain](../../classes/subclasses/light-domain.md) (Domain Spell), and [Circle of the Land](../../classes/subclasses/circle-of-the-land.md) (Grassland)
- Class level 6: [College of Lore](../../classes/subclasses/college-of-lore.md) (via [Magical Secrets](../../features/other/magical-secrets.md))
- Class level 9: [Ranger](../../classes/ranger.md) and [Paladin](../../classes/paladin.md)
- Class level 10: [Bard](../../classes/bard.md) (via [Magical Secrets](../../features/other/magical-secrets.md))

## Notes

- Daylight does not cause [Sussur Blooms](https://bg3.wiki/wiki/Sussur_Bloom) to wither while in the [Underdark](../../locations/underdark.md).

## Bugs

- Although exposing [Duergar](../../races/dwarf.md), [Drow](../../races/drow.md) and other NPCs to either variant of this spell does trigger [Sunlight Sensitivity](https://bg3.wiki/wiki/Sunlight_Sensitivity), it will not show any status effect for the player to see (e.g., as a passive or condition on their character sheets, if examined), yet one can check the combat logs to see the effects of [Disadvantage](../../core-rules/advantage.md) being applied.
- Although the in-game description of the enchant item variant lists a 20-turn limit, if applied to a character, the effect will be applied to their held main-hand weapon until [long rest](../../core-rules/resting.md) and will persist even if the caster is no longer in the active party.
