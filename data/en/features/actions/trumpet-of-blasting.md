---
id: trumpet-of-blasting
title_en: Trumpet of Blasting
section: features/actions
source_url: https://bg3.wiki/wiki/Trumpet_of_Blasting
source_revision: 377331
source_lastmod: '2026-11-28T13:28:23Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Constitution saving throws
- Actions
- Sources of Thunder damage
uids:
- Zone_TrumpetOfBlasting_Hollyphant
properties:
  Cost: Action
  'Damage: 2~8': 2d4 Thunder
  Details:
  - 'CON Save (DC 12) (On Save: Targets still take half damage.)'
  - 'AoE: 6 m (20 ft) Cone'
  - 'Targets: All non-allied creatures in the cone'
  - 'Recharge: Per turn'
---

# Trumpet of Blasting

**Trumpet of Blasting** is a class action unique to [Valeria](../../creatures/valeria.md) that allows her to deal damage to creatures and push objects away.

## Description

Blast a cone of celestial noise from your trunk that knocks creatures [Prone](../../conditions/prone.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~8**: 2d4 [Thunder](../../core-rules/damage-types/thunder.md)
- **Details**
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 12) (On Save: Targets still take half damage.)
  - AoE: 6 m (20 ft) Cone
  - Targets: All non-allied creatures in the cone
  - Recharge: Per turn

## Technical details

UID

`Zone_TrumpetOfBlasting_Hollyphant`

Spell flags

[HasVerbalComponent](../../spells/technical/hasverbalcomponent-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 12)

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Used by creatures: [Valeria](../../creatures/valeria.md)
