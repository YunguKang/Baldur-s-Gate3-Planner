---
id: dirty-trick-vicious-mockery
title_en: 'Dirty Trick: Vicious Mockery'
section: spells/level-0
source_url: https://bg3.wiki/wiki/Dirty_Trick:_Vicious_Mockery
source_revision: 417732
source_lastmod: '2026-11-28T13:28:46Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Cantrips
- Enchantment spells
- Spells that gain benefits at higher levels
- Wisdom saving throws
- Bonus actions
- Sources of Psychic damage
- Bugs
- Patch 8 content
uids:
- Target_DirtyTrick_Vicious
properties:
  Cost: Bonus Action
  'Damage: 1~4': 1d4 Psychic
  Details:
  - WIS Save (Spell save DC)
  - 'Range: 18 m (60 ft)'
---

# Dirty Trick: Vicious Mockery

> See also: [Vicious Mockery (disambiguation)](https://bg3.wiki/wiki/Vicious_Mockery_(disambiguation))

**Dirty Trick: Vicious Mockery** is a [cantrip (Enchantment)](../spells.md). It is only available to [Swashbuckler](../../classes/subclasses/swashbuckler.md) rogues.

## Description

Insult a creature: it has [Disadvantage](../../core-rules/advantage.md) on its next [Attack Roll](../../core-rules/attacks.md).

Gain [Advantage](../../core-rules/advantage.md) on your next attack.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Damage: 1~4**: 1d4 [Psychic](../../core-rules/damage-types/psychic.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: 18 m (60 ft)

## At higher levels

- At [character level](../../core-rules/character-level.md) 5, the damage increases to 2d4 [Psychic](../../core-rules/damage-types/psychic.md).
- At character level 10, the damage increases to 3d4 [Psychic](../../core-rules/damage-types/psychic.md).

## Technical details

UID

`Target_DirtyTrick_Vicious`

Spell flags

[HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Vicious Mockery

**[Vicious Mockery](https://bg3.wiki/wiki/Vicious_Mockery_(condition))**

Duration: 1 turn

- [Disadvantage](../../core-rules/advantage.md) on the next [Attack Roll](../../core-rules/attacks.md).

## Condition: Dirty Advantage

**[Dirty Advantage](https://bg3.wiki/wiki/Dirty_Advantage)**

Duration: 2 turns

- Gain [Advantage](../../core-rules/advantage.md) on your next attack.

## How to learn

Classes:

- Class level 4: [Swashbuckler](../../classes/subclasses/swashbuckler.md)

## Notes

- This action uses [spell save DC](../../core-rules/dice-rolls.md) calculated using [Charisma](../../core-rules/abilities/charisma.md).

## Bugs

- When the target fails the saving throw, the combat log erroneously states that the *caster* failed the saving throw.
