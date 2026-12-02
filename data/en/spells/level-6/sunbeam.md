---
id: sunbeam
title_en: Sunbeam
section: spells/level-6
source_url: https://bg3.wiki/wiki/Sunbeam
source_revision: 446297
source_lastmod: '2026-11-28T13:24:19Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 6 Spells
- Evocation spells
- Spells that can be transcribed
- Constitution saving throws
- Actions
- Sources of Radiant damage
- Recastable spells
uids:
- Zone_Sunbeam
properties:
  Cost: Action + Level 6 Spell Slot
  'Damage: 6~48': 6d8 Radiant
  Details:
  - 'CON Save (On Save: Targets still take half damage.)'
  - 'AoE: 18 m (60 ft) Line'
  - Concentration
---

# Sunbeam

**Sunbeam** is a [level 6 evocation spell](../spells.md). It allows spellcasters to project a beam of light, Blinding and dealing Radiant damage to everything in its path. They can then use [Recast Sunbeam](recast-sunbeam.md) on subsequent turns without expending a Spell Slot.

## Description

A beam of brilliant light sears and [Blinds](../../conditions/blinded.md) all creatures in its path.

Until the spell ends, you can recast Sunbeam without expending a [spell slot](../spells.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 6 Spell Slot](../spells.md)
- **Damage: 6~48**: 6d8 [Radiant](../../core-rules/damage-types/radiant.md)
- **Details**
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) (On Save: Targets still take half damage.)
  - AoE: 18 m (60 ft) Line
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Zone_Sunbeam`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Grants:

- [Recast Sunbeam](recast-sunbeam.md)

## Condition: Blinded (Sunbeam)

**[Blinded](https://bg3.wiki/wiki/Blinded_(Sunbeam))**

Duration: 10 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Has [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md). Range of attacks and spells reduced to 3 m (10 ft).
- Attack Rolls against Blinded creatures have [Advantage](../../core-rules/advantage.md).

## Condition: Sunbeam

**[Sunbeam](https://bg3.wiki/wiki/Sunbeam_(condition))**

Duration: 10 turns

- Can [Recast Sunbeam](recast-sunbeam.md)

## How to learn

Classes:

- Class level 11: [Druid](../../classes/druid.md), [Sorcerer](../../classes/sorcerer.md), and [Wizard](../../classes/wizard.md)

Granted by items:

- [The Blood of Lathander](../../equipment/weapons/the-blood-of-lathander.md) (Recharge: [Long rest](../../core-rules/resting.md))

Other ways to learn:

- [Wizards](../../classes/wizard.md) with a [Level 6 Spell Slot](../spells.md) can [transcribe](../../core-rules/transcribing-scrolls.md) a [Scroll of Sunbeam](https://bg3.wiki/wiki/Scroll_of_Sunbeam) to their spellbooks.

## Notes

- This spell creates a beam of light from the caster out to a distance of 18 m (60 ft). The beam is 2.5 m (8 ft) wide.
- A character concentrating on Sunbeam emits a 9 m (30 ft) aura of sunlight which triggers [Sunlight Hypersensitivity](https://bg3.wiki/wiki/Sunlight_Hypersensitivity). Hitting a creature with a Sunbeam does not trigger Sunlight Hypersensitivity; the aura (maintained by concentration) is what does this.
- [Recast Sunbeam](recast-sunbeam.md) is a "granted" spell. *Granted* spells are issued to the caster after casting the original, and can be recast without spending another spell slot as long as [Concentration](../../core-rules/concentration.md) is not broken. Granted spells such as this are not directly tied to the casters' repertoire of known spells (i.e., their spellbook icon in the game). Therefore, if a granted spell is cast when multiclassing, subsequent recasts (in this case, [Recast Sunbeam](recast-sunbeam.md)) use the spellcasting modifier of the most recently acquired spellcasting class rather than the spellcasting modifier that was used for the initial casting of Sunbeam. In this case, it may result in an unexpectedly low spell save DC.
- The incantation for Sunbeam is *Incendē*, the Latin command "Set on fire/inflame!"
