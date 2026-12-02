---
id: entangle
title_en: Entangle
section: spells/level-1
source_url: https://bg3.wiki/wiki/Entangle
source_revision: 418246
source_lastmod: '2026-11-28T13:23:15Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Conjuration spells
- Strength saving throws
- Actions
- Bugs
uids:
- Target_Entangle
properties:
  Cost: Action + Level 1 Spell Slot
  Details:
  - STR Save (Spell save DC)
  - 'Range: 18 m (60 ft)'
  - 'AoE: 3 m (10 ft) Radius'
  - 'Creates Area: Twisting Vines'
  - Concentration
---

# Entangle

> For the version used by Wood Woads, see [Entangle (Wood Woad)](https://bg3.wiki/wiki/Entangle_(Wood_Woad)).

**Entangle** is a [level 1 conjuration spell](https://bg3.wiki/wiki/Spells). It allows spellcasters to conjure magical vines and turn an area within range into difficult terrain. Creatures are possibly [Entangled](https://bg3.wiki/wiki/Entangled) and move at half speed while standing in this area.

## Description

Vines sprout from the ground, turning it into [Difficult Terrain](https://bg3.wiki/wiki/Difficult_Terrain) and possibly [Entangling](https://bg3.wiki/wiki/Entangled) creatures within.

Entangled creatures cannot move. An ally can use its help action to try and tear away the vines.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 1 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Details**
  - [STR](https://bg3.wiki/wiki/Strength) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))
  - Range: 18 m (60 ft)
  - AoE: 3 m (10 ft) Radius
  - Creates Area: Twisting Vines
  - [Concentration](https://bg3.wiki/wiki/Concentration)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_Entangle`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Area: Twisting Vines

**[Twisting Vines](https://bg3.wiki/wiki/Twisting_Vines)**Duration: 10 turnsAoE: 3 m (10 ft) Radius Difficult terrain - movement speed is halved and creatures may become Entangled. Entangled creatures cannot move. Type: [Surface](https://bg3.wiki/wiki/Area#Surface) Condition: Entangled **[Entangled](https://bg3.wiki/wiki/Entangled)**Duration: 1 turn[STR](https://bg3.wiki/wiki/Strength) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC)) • Cannot move.<br>• [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll) against the creature have [Advantage](https://bg3.wiki/wiki/Advantage), while the creature's Attack Rolls and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) have [Disadvantage](https://bg3.wiki/wiki/Disadvantage). Condition: Difficult Terrain: Vines **[Difficult Terrain: Vines](https://bg3.wiki/wiki/Difficult_Terrain:_Vines)**Duration: Whilst on surface • [Movement speed](https://bg3.wiki/wiki/Movement_Speed) halved.

## How to learn

Classes:

- Class level 1: [Druid](https://bg3.wiki/wiki/Druid)
- Class level 6: [College of Lore](https://bg3.wiki/wiki/College_of_Lore) (via [Magical Secrets](https://bg3.wiki/wiki/Magical_Secrets))
- Class level 10: [Bard](https://bg3.wiki/wiki/Bard) (via [Magical Secrets](https://bg3.wiki/wiki/Magical_Secrets))

Granted by feats: [Magic Initiate: Druid](https://bg3.wiki/wiki/Magic_Initiate:_Druid)

Used by creatures: [Harvard Willoughby (Nature's Vengeance)](https://bg3.wiki/wiki/Harvard_Willoughby_(Nature%27s_Vengeance))

## Notes

- If a character becomes [Entangled](https://bg3.wiki/wiki/Entangled) when this spell is cast, it remains so until the end of its next turn, because Entangled loses duration at the end of the *combat* turn. Instead, [Prone](https://bg3.wiki/wiki/Prone) from [Grease](https://bg3.wiki/wiki/Grease_(surface)) or [Enwebbed](https://bg3.wiki/wiki/Enwebbed) from [Web](https://bg3.wiki/wiki/Web_(surface)) do not prevent a character from moving during *its* next turn (unless they get this condition again when moving).
- An equivalent spell, [Faithwarden's Vines](https://bg3.wiki/wiki/Faithwarden%27s_Vines), is provided by [Pale Oak](https://bg3.wiki/wiki/Pale_Oak).

## Bugs

- Entangle has `TargetConditions` of `not Grounded()`, which means it cannot be targeted against creatures that have the `Grounded` attribute (such [Ketheric Thorm](https://bg3.wiki/wiki/Ketheric_Thorm) with [Reaper's Rigidity](https://bg3.wiki/wiki/Reaper%27s_Rigidity)). Despite this restriction, Entangle *does* affect creatures that have the `Grounded` attribute (without any change in functionality), and can be cast against such creatures by indirectly targeting them within the AoE circle.
