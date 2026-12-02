---
id: ice-storm
title_en: Ice Storm
section: spells/level-4
source_url: https://bg3.wiki/wiki/Ice_Storm
source_revision: 328618
source_lastmod: '2026-11-28T13:23:56Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 4 Spells
- Evocation spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Dexterity saving throws
- Actions
- Sources of Bludgeoning damage
- Sources of Cold damage
uids:
- Target_IceStorm
properties:
  Cost: Action + Level 4 Spell Slot
  'Damage: 6~40': 2d8 Bludgeoning + 4d6 Cold
  Details:
  - 'DEX Save (On Save: Targets still take half damage.)'
  - 'Range: 18 m (60 ft)'
  - 'AoE: 6 m (20 ft) Radius'
  - 'Creates Area: Ice'
---

# Ice Storm

**Ice Storm** is a [level 4 evocation spell](../spells.md). It allows spellcasters to summon an ice storm to strike an area.

## Description

Impel a storm of hail and ice to crash from the sky, covering the ground and striking all objects and creatures within range, dealing [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) and [Cold](../../core-rules/damage-types/cold.md) damage. It also creates an [Ice](../../core-rules/surfaces/ice.md) surface that lasts 2 turns.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 4 Spell Slot](../spells.md)
- **Damage: 6~40**: 2d8 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)+ 4d6 [Cold](../../core-rules/damage-types/cold.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) (On Save: Targets still take half damage.)
  - Range: 18 m (60 ft)
  - AoE: 6 m (20 ft) Radius
  - Creates Area: Ice

## At higher levels

[Upcasting](../../core-rules/upcasting.md): Casting this spell at a higher level deals an extra 1d8 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage for each spell slot level above 4th.

## Technical details

UID

`Target_IceStorm`

Spell flags

[CanAreaDamageEvade](https://bg3.wiki/wiki/CanAreaDamageEvade_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Area: Ice

**[Ice](../../core-rules/surfaces/ice.md)**Duration: 2 turnsAoE: 6 m (20 ft) Radius Difficult terrain - [movement speed](../../core-rules/resources.md) is halved and creatures may fall Prone. Type: [Surface](../../core-rules/areas.md) Condition: Prone **[Prone](../../conditions/prone.md)**Duration: 1 turn[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) • Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).<br>• Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.<br>• A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.<br>• Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).<br>• If a creatures falls Prone on its turn, the turn immediately ends. Condition: Difficult Terrain **[Difficult Terrain](../../conditions/difficult-terrain.md)**Duration: Whilst on surface • [Movement Speed](../../core-rules/resources.md) halved

## How to learn

Classes:

- Class level 7: [Druid](../../classes/druid.md), [Sorcerer](../../classes/sorcerer.md), [Wizard](../../classes/wizard.md), [Tempest Domain](../../classes/subclasses/tempest-domain.md) (Domain Spell), and [Circle of the Land](../../classes/subclasses/circle-of-the-land.md) (Arctic)
- Class level 10: [Bard](../../classes/bard.md) (via [Magical Secrets](../../features/other/magical-secrets.md))

Granted by items:

- [Markoheshkir](../../equipment/weapons/markoheshkir.md) (Recharge: [Short rest](../../core-rules/resting.md))

Other ways to learn:

- [Wizards](../../classes/wizard.md) with a [Level 4 Spell Slot](../spells.md) can [transcribe](../../core-rules/transcribing-scrolls.md) a [Scroll of Ice Storm](https://bg3.wiki/wiki/Scroll_of_Ice_Storm) to their spellbooks.

## Notes

- The incantation for Ice Storm is **Tremē**, the Latin command *"Tremble/quake!"*
