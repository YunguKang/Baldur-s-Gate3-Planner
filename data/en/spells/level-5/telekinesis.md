---
id: telekinesis
title_en: Telekinesis
section: spells/level-5
source_url: https://bg3.wiki/wiki/Telekinesis
source_revision: 429183
source_lastmod: '2026-11-28T13:23:53Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 5 Spells
- Transmutation spells
- Spells that can be transcribed
- Strength saving throws
- Actions
- Bugs
- Recastable spells
uids:
- Throw_Telekinesis
- Throw_Telekinesis_Recast
properties:
  Cost: Action + Level 5 Spell Slot
  Details:
  - STR Save
  - 'Range: 18 m (60 ft)'
  - Concentration
---

# Telekinesis

**Telekinesis** is a [level 5 transmutation spell](../spells.md). It allows spellcasters to throw creatures and objects around with only their mind.

## Description

Throw a creature or object up to 18 m (60 ft) with a thought. Once per turn, you can use Telekinesis again without expending a [Spell Slot](../spells.md).

Heavier items deal more damage.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 5 Spell Slot](../spells.md)
- **Details**
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md)
  - Range: 18 m (60 ft)
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UIDs

`Throw_Telekinesis`

`Throw_Telekinesis_Recast`

Spell flags

AbortOnSecondarySpellRollFail, AbortOnSpellRollFail, [AddFallDamageOnLand](https://bg3.wiki/wiki/AddFallDamageOnLand_(spell_flag)), CombatLogSetSingleLineRoll, [HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IgnoreVisionBlock](https://bg3.wiki/wiki/IgnoreVisionBlock_(spell_flag)), InventorySelection, [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## Condition: Telekinesis

**[Telekinesis](https://bg3.wiki/wiki/Telekinesis_(condition))**

Duration: 10 turns

[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Once per turn, the affected entity can telekinetically throw a creature or object again without expending a [Spell Slot](../spells.md)

## How to learn

Classes:

- Class level 9: [Sorcerer](../../classes/sorcerer.md), [Wizard](../../classes/wizard.md), [Knowledge Domain](../../classes/subclasses/knowledge-domain.md), and [The Great Old One](../../classes/subclasses/the-great-old-one.md)

Granted by items:

- [Hr'a'cknir Bracers](https://bg3.wiki/wiki/Hr'a'cknir_Bracers) (Recharge: [Short rest](../../core-rules/resting.md))
- [Tressym Collar](../../equipment/amulets/tressym-collar.md) (Recharge: [Long rest](../../core-rules/resting.md))

Other ways to learn:

- [Wizards](../../classes/wizard.md) with a [Level 5 Spell Slot](../spells.md) can [transcribe](../../core-rules/transcribing-scrolls.md) a [Scroll of Telekinesis](https://bg3.wiki/wiki/Scroll_of_Telekinesis) to their spellbooks.

## Notes

- Bodies or objects that cannot be looted or picked up because they have landed in chasms can sometimes be retrieved using telekinesis.
- If the target is a creature who succeeds their initial save, the caster does not get the [Telekinesis](https://bg3.wiki/wiki/Telekinesis_(condition)) condition and thus, cannot recast this spell. This can be avoided by targeting an item with the initial cast, guaranteeing the Telekinesis condition and recast spell, and then targeting a creature on subsequent casts with the recast spell.
  - Creatures succeeding a saving throw against the recast spell do not prematurely end the Telekinesis condition.
- [Telekinesis](https://bg3.wiki/wiki/Telekinesis_(condition)) is considered a "granted" condition not unlike that of a "granted" spell. *Granted* spells are issued to the caster after using the original, and can be recast without spending another spell slot as long as [Concentration](../../core-rules/concentration.md) is not broken. This condition is not directly tied to the casters' repertoire of known spells (i.e., their spellbook icon in the game). Therefore, if a granted spell (or, in this case, a granted condition) is used when multiclassing, subsequent re-uses (in this case, [Telekinesis](https://bg3.wiki/wiki/Telekinesis_(condition))) use the spellcasting modifier of the most recently acquired spellcasting class rather than the spellcasting modifier that was used for the initial casting of Telekinesis. In the case of this condition, it may result in an unexpectedly low spell save DC.

## Bugs

- Using Telekinesis to throw a [Burning](../../conditions/burning.md) object at a target sets the caster on fire. This does not occur if the thrown object impacts only the ground.
- The limit to once per turn is not applied.
