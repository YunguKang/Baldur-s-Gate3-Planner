---
id: evards-black-tentacles
title_en: Evard's Black Tentacles
section: spells/level-4
source_url: https://bg3.wiki/wiki/Evard's_Black_Tentacles
source_revision: 328321
source_lastmod: '2026-11-28T13:23:56Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 4 Spells
- Conjuration spells
- Spells that can be transcribed
- Strength saving throws
- Actions
- Sources of Bludgeoning damage
uids:
- Target_BlackTentacles
properties:
  Cost: Action + Level 4 Spell Slot
  'Damage: 3~18': 3d6 Bludgeoning (Strength Saving Throw to negate)
  Details:
  - STR Save
  - 'Range: 18 m (60 ft)'
  - 'AoE: 6 m (20 ft) Radius'
  - 'Creates Area: Black Tentacles'
  - Concentration
---

# Evard's Black Tentacles

**Evard's Black Tentacles** is a [level 4 conjuration spell](../spells.md). It summons tentacles in an area that make it difficult to move and harm creatures.

## Description

Tentacles sprout from the ground, turning the area into [Difficult Terrain](../../conditions/difficult-terrain.md), attacking and [Smothering](https://bg3.wiki/wiki/Black_Tentacles_(condition)) creatures within.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 4 Spell Slot](../spells.md)
- **Damage: 3~18**: 3d6 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) ([Strength](../../core-rules/abilities/strength.md) [Saving Throw](../../core-rules/saving-throws.md) to negate)
- **Details**
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md)
  - Range: 18 m (60 ft)
  - AoE: 6 m (20 ft) Radius
  - Creates Area: Black Tentacles
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_BlackTentacles`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Area: Black Tentacles

**[Black Tentacles](https://bg3.wiki/wiki/Black_Tentacles)**Duration: 10 turnsAoE: 6 m (20 ft) Radius Squirming, ebony tentacles fill the area, turning it into [Difficult Terrain](../../conditions/difficult-terrain.md), and dealing 3~18 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage to all creatures entering it and [Smothering](https://bg3.wiki/wiki/Black_Tentacles_(condition)) them. Type: [Surface](../../core-rules/areas.md) Condition: Black Tentacles **[Black Tentacles](https://bg3.wiki/wiki/Black_Tentacles_(condition))**Duration: Whilst on surface[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) • Restrained by dark tendrils. Affected entity can't move and takes 3d6 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage per turn. • [Attack Rolls](../../core-rules/attacks.md) against the affected entity have [Advantage](../../core-rules/advantage.md), while the entity's Attack Rolls and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md) have [Disadvantage](../../core-rules/advantage.md) Condition: Difficult Terrain **[Difficult Terrain](../../conditions/difficult-terrain.md)**Duration: Whilst on surface • [Movement Speed](../../core-rules/resources.md) halved

## How to learn

Classes:

- Class level 7: [Wizard](../../classes/wizard.md) and [The Great Old One](../../classes/subclasses/the-great-old-one.md)

Granted by items:

- [Strange Tendril Amulet](../../equipment/amulets/strange-tendril-amulet.md) (Recharge: [Long rest](../../core-rules/resting.md))

Other ways to learn:

- [Wizards](../../classes/wizard.md) with a [Level 4 Spell Slot](../spells.md) can [transcribe](../../core-rules/transcribing-scrolls.md) a [Scroll of Evard's Black Tentacles](https://bg3.wiki/wiki/Scroll_of_Evard's_Black_Tentacles) to their spellbooks.

## Notes

- [Black Tentacles](https://bg3.wiki/wiki/Black_Tentacles_(condition)) condition has two possible effects: it can prevent a character from moving, and it can deal damage.
- There is a saving throw for restraining, and restraining may happen
  - when the spell is cast
  - at the beginning of a character's turn
  - when re-entering the area.
- Damage is dealt only at the beginning of the turn when a character fails the save *and* also had the condition before the turn.
- An affected character seems to lose all movement speed, but actually the duration of this condition is only applied *whilst on its surface*; this means that movement speed is returned if the character escapes the surface, for example by using [Misty Step](../level-2/misty-step.md). As a comparison, [Enwebbed](../../conditions/enwebbed.md) has duration of 1, so escaping the webbed surface does not return the movement speed.
- If a character is dealt damage by a weapon (at least, spells and fists do not appear to have this effect) earlier in the same round, it is not affected when the spell is cast. However, if later in the same turn such a character moves in the affected surface, they will need to make the saving throw.
