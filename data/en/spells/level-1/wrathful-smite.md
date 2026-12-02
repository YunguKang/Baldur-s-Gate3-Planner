---
id: wrathful-smite
title_en: Wrathful Smite
section: spells/level-1
source_url: https://bg3.wiki/wiki/Wrathful_Smite
source_revision: 405899
source_lastmod: '2026-11-28T13:23:26Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Spells
- Level 1 Spells
- Evocation spells
- Wisdom saving throws
- Actions
- Bonus actions
- Sources of Psychic damage
uids:
- Target_Smite_Wrathful
properties:
  Cost: Action
  Cost on hit: Bonus Action + Level 1 Spell Slot
  'Damage: 1~6': Normal weapon damage + 1d6 Psychic
  Details:
  - Attack Roll
  - 'WIS Save (Spell save DC) (On Save: Target takes full damage but isn''t frightened)'
  - 'Range: Normal weapon range'
  - Concentration
---

# Wrathful Smite

**Wrathful Smite** is a [level 1 evocation spell](../spells.md). It allows spellcasters to channel their wrath through their melee weapon, possibly [Frightening](../../conditions/frightened.md) their target on hit.

## Description

Your weapon absorbs your wrath as you strike, possibly [Frightening](../../conditions/frightened.md) your target.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Cost on hit**: [Bonus Action](../../core-rules/resources.md) + [Level 1 Spell Slot](../spells.md)
- **Damage: 1~6**: Normal weapon damage+ 1d6 [Psychic](../../core-rules/damage-types/psychic.md)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) (On Save: Target takes full damage but isn't frightened)
  - Range: Normal weapon range
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_Smite_Wrathful`

Spell flags

[HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Frightened

**[Frightened](../../conditions/frightened.md)**

Duration: 2 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Cannot move. Frightened entities also have [Disadvantage](../../core-rules/advantage.md) on [Ability Checks](../../core-rules/abilities.md) and [Attack Rolls](../../core-rules/attacks.md).

## How to learn

Classes:

- Class level 1: [The Hexblade](../../classes/subclasses/the-hexblade.md)
- Class level 2: [Paladin](../../classes/paladin.md)

Granted by items:

- [Voss' Silver Sword](../../equipment/weapons/voss-silver-sword.md) (Recharge: [Short rest](../../core-rules/resting.md))

## Notes

- See [Smite](../other/smite.md) for additional functionality information.
