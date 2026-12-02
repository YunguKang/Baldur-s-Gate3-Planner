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

**Entangle** is a [level 1 conjuration spell](../spells.md). It allows spellcasters to conjure magical vines and turn an area within range into difficult terrain. Creatures are possibly [Entangled](../../conditions/entangled.md) and move at half speed while standing in this area.

## Description

Vines sprout from the ground, turning it into [Difficult Terrain](../../conditions/difficult-terrain.md) and possibly [Entangling](../../conditions/entangled.md) creatures within.

Entangled creatures cannot move. An ally can use its help action to try and tear away the vines.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 1 Spell Slot](../spells.md)
- **Details**
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: 18 m (60 ft)
  - AoE: 3 m (10 ft) Radius
  - Creates Area: Twisting Vines
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_Entangle`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Area: Twisting Vines

**[Twisting Vines](https://bg3.wiki/wiki/Twisting_Vines)**Duration: 10 turnsAoE: 3 m (10 ft) Radius Difficult terrain - movement speed is halved and creatures may become Entangled. Entangled creatures cannot move. Type: [Surface](../../core-rules/areas.md) Condition: Entangled **[Entangled](../../conditions/entangled.md)**Duration: 1 turn[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) • Cannot move.<br>• [Attack Rolls](../../core-rules/attacks.md) against the creature have [Advantage](../../core-rules/advantage.md), while the creature's Attack Rolls and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md) have [Disadvantage](../../core-rules/advantage.md). Condition: Difficult Terrain: Vines **[Difficult Terrain: Vines](../../conditions/difficult-terrain-vines.md)**Duration: Whilst on surface • [Movement speed](../../core-rules/resources.md) halved.

## How to learn

Classes:

- Class level 1: [Druid](../../classes/druid.md)
- Class level 6: [College of Lore](../../classes/subclasses/college-of-lore.md) (via [Magical Secrets](../../features/other/magical-secrets.md))
- Class level 10: [Bard](../../classes/bard.md) (via [Magical Secrets](../../features/other/magical-secrets.md))

Granted by feats: [Magic Initiate: Druid](../../features/passive/magic-initiate-druid.md)

Used by creatures: [Harvard Willoughby (Nature's Vengeance)](https://bg3.wiki/wiki/Harvard_Willoughby_(Nature's_Vengeance))

## Notes

- If a character becomes [Entangled](../../conditions/entangled.md) when this spell is cast, it remains so until the end of its next turn, because Entangled loses duration at the end of the *combat* turn. Instead, [Prone](../../conditions/prone.md) from [Grease](../../core-rules/surfaces/grease-surface.md) or [Enwebbed](../../conditions/enwebbed.md) from [Web](../../core-rules/surfaces/web-surface.md) do not prevent a character from moving during *its* next turn (unless they get this condition again when moving).
- An equivalent spell, [Faithwarden's Vines](faithwardens-vines.md), is provided by [Pale Oak](../../equipment/weapons/pale-oak.md).

## Bugs

- Entangle has `TargetConditions` of `not Grounded()`, which means it cannot be targeted against creatures that have the `Grounded` attribute (such [Ketheric Thorm](../../creatures/ketheric-thorm.md) with [Reaper's Rigidity](../../features/passive/reapers-rigidity.md)). Despite this restriction, Entangle *does* affect creatures that have the `Grounded` attribute (without any change in functionality), and can be cast against such creatures by indirectly targeting them within the AoE circle.
