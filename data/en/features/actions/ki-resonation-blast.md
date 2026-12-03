---
id: ki-resonation-blast
title_en: 'Ki Resonation: Blast'
section: features/actions
source_url: https://bg3.wiki/wiki/Ki_Resonation:_Blast
source_revision: 420111
source_lastmod: '2026-11-28T13:25:20Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Ki actions
- Sources of Force damage
uids:
- Target_KiResonation_Blast
- Projectile_KiResonation_Blast_Target
properties:
  Cost: Ki Point
  'Damage: 3~18': 3d6 Force (Per explosion)
  Details:
  - 'DEX Save (Spell save DC) (On Save: Targets still take half damage.)'
  - 'Range: 18 m (60 ft)'
  - 'AoE: 5 m (17 ft) Radius'
  - 'Recharge: Per turn'
---

# Ki Resonation: Blast

**Ki Resonation: Blast** is a [Way of the Open Hand](../../classes/subclasses/way-of-the-open-hand.md) monk free action that allows to detonate the ki in anyone resonating with the monk. The explosion hits the creature and all creatures other than party members and summoned creatures nearby. Any additional targets hit by the explosion that are also resonating create additional explosions in a chain reaction.

## Description

Detonate the ki of a creature [Resonating](../../conditions/resonating-ki-condition.md) with you, hitting the creature and all creatures other than party members and summoned creatures within 5 m (17 ft) of it.

The resulting explosion causes any nearby creatures Resonating with you to also detonate.

## Properties

- **Cost**: [Ki Point](../other/ki-point.md)
- **Damage: 3~18**: 3d6 [Force](../../core-rules/damage-types/force.md) (Per explosion)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) (On Save: Targets still take half damage.)
  - Range: 18 m (60 ft)
  - AoE: 5 m (17 ft) Radius
  - Recharge: Per turn

## Technical details

UIDs

`Target_KiResonation_Blast`

Action to trigger the explosions

`Projectile_KiResonation_Blast_Target`

Explosion created at each Reasonating target

Spell flags

[CanAreaDamageEvade](../../spells/technical/canareadamageevade-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## How to learn

Classes:

- Class level 9: [Way of the Open Hand](../../classes/subclasses/way-of-the-open-hand.md)

## Notes

- The Dexterity save uses the character's spellcasting ability modifier of the last class the character took a first level in. This may not be Wisdom if the character multiclassed from Monk to another class.
