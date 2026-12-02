---
id: bursting-sinew
title_en: Bursting Sinew
section: spells/level-0
source_url: https://bg3.wiki/wiki/Bursting_Sinew
source_revision: 404058
source_lastmod: '2026-11-28T13:28:47Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Cantrips
- Necromancy spells
- Spells that gain benefits at higher levels
- Dexterity saving throws
- Actions
- Sources of Piercing damage
- Patch 8 content
uids:
- Target_BurstingSinew
properties:
  Cost: Action
  'Damage: 1~10': 1d10 Piercing (Dexterity Saving Throw to negate)
  Details:
  - DEX Save
  - 'Range: 18 m (60 ft)'
  - 'AoE: 3 m (10 ft) Radius'
  - 'Targets: 1 fresh corpse'
---

# Bursting Sinew

**Bursting Sinew** is a [cantrip (Necromancy)](../spells.md). It allows the caster to detonate a corpse into a small AoE of damage.

## Description

Explode a corpse, causing it to impale those around it.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 1~10**: 1d10 [Piercing](../../core-rules/damage-types/piercing.md) ([Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throw](../../core-rules/saving-throws.md) to negate)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md)
  - Range: 18 m (60 ft)
  - AoE: 3 m (10 ft) Radius
  - Targets: 1 fresh corpse

## At higher levels

- At [character level](../../core-rules/character-level.md) 5, the damage increases to 2d10 [Piercing](../../core-rules/damage-types/piercing.md).
- At character level 10, the damage increases to 3d10 [Piercing](../../core-rules/damage-types/piercing.md).

## Technical details

UID

`Target_BurstingSinew`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## How to learn

Classes:

- Class level 1: [Cleric](../../classes/cleric.md), [Sorcerer](../../classes/sorcerer.md), [Wizard](../../classes/wizard.md), and [Death Domain](../../classes/subclasses/death-domain.md) (Domain Spell)
- Class level 3: [Eldritch Knight](../../classes/subclasses/eldritch-knight.md) and [Arcane Trickster](../../classes/subclasses/arcane-trickster.md)

Races:

- Character level 1: [High Elf](../../races/elf.md) and [High Half-Elf](../../races/half-elf.md)

(*Character level* is the sum of all class levels for a multi-classed character.)

Granted by feats: [Magic Initiate: Cleric](../../features/passive/magic-initiate-cleric.md), [Magic Initiate: Sorcerer](../../features/passive/magic-initiate-sorcerer.md), and [Magic Initiate: Wizard](../../features/passive/magic-initiate-wizard.md)

Other ways to learn:

- There are no scrolls available for [wizards](../../classes/wizard.md) to [transcribe](../../core-rules/transcribing-scrolls.md) to their spellbooks.

## Notes

- The damage is considered non-magical so creatures resistant to non-magical piercing damage take only half damage.
- The corpse cannot be an [ooze](../../creatures/ooze.md), [plant](../../races/plant.md), [construct](../../creatures/construct.md), or [elemental](../../races/elemental.md). Any other creature type works.
- The corpse must be "fresh". This is the same criteria as for [Speak with Dead](../level-3/speak-with-dead.md). If killed where the final form of damage is by [Fire](../../core-rules/damage-types/fire.md), [Radiant](../../core-rules/damage-types/radiant.md), or [Acid](../../core-rules/damage-types/acid.md), the corpse is unusable with Speak with Dead and also this cantrip.
- After using this spell, the target corpse is reduced to a pile of viscera which cannot be reused for this spell nor reanimated with spells like [Animate Dead](../level-3/animate-dead.md).
- With the Death Domain Cleric feature, [Reaper](../../features/passive/reaper.md), this cantrip can be twin cast on two separate corpses at once. If the area of effects overlap, creatures in the overlap take damage from both explosions. It is one of the only area of effect spells that can be twin cast.
- This cantrip cannot be twin cast by Sorcerers using [Metamagic: Twinned Spell](../../features/passive/metamagic-twinned-spell.md).
