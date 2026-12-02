---
id: hellflame-cleave
title_en: Hellflame Cleave
section: spells/level-0
source_url: https://bg3.wiki/wiki/Hellflame_Cleave
source_revision: 382684
source_lastmod: '2026-11-28T13:24:24Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Cantrips
- Dexterity saving throws
- Actions
- Sources of Fire damage
- Bugs
uids:
- Zone_MAG_Automaton_Human_Steelwatcher_HellfireCleave
properties:
  Cost: Action
  'Damage: 2~12': Normal weapon damage + 2d6 Fire
  Details:
  - 'DEX Save (Spell save DC) (On Save: Targets still take half damage.)'
  - 'AoE: 3 m (10 ft) Cone'
  - 'Creates Area: Hellfire'
  - 'Recharge: Short rest'
---

# Hellflame Cleave

**Hellflame Cleave** is a [cantrip](../spells.md). It is a unique attack granted by the [Hellfire Greataxe](../../equipment/weapons/hellfire-greataxe.md) which cleaves through an area, covering it with deadly hellfire.

## Description

Spew hellish flames and strike your foes.

Hellfire ignores [resistance](../../core-rules/resistances.md) and [immunity](https://bg3.wiki/wiki/Damage_types#Immunity) to [Fire](../../core-rules/damage-types/fire.md) damage.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~12**: Normal weapon damage+ 2d6 [Fire](../../core-rules/damage-types/fire.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) (On Save: Targets still take half damage.)
  - AoE: 3 m (10 ft) Cone
  - Creates Area: Hellfire
  - Recharge: [Short rest](../../core-rules/resting.md)

## Technical details

UID

`Zone_MAG_Automaton_Human_Steelwatcher_HellfireCleave`

Spell flags

[CanAreaDamageEvade](https://bg3.wiki/wiki/CanAreaDamageEvade_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), IsDefaultWeaponAction, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Roiling Hellfire

**[Roiling Hellfire](../../conditions/roiling-hellfire.md)**

Duration: 1 turn

- Flames from the heart of Avernus engulf this entity, inflicting 6d6 [Fire](../../core-rules/damage-types/fire.md) damage per turn.

## Area: Hellfire

**[Hellfire](../../core-rules/surfaces/hellfire.md)**Duration: 2 turnsAoE: 3 m (10 ft) Cone Deals 6d6 Fire damage per turn that ignores [Resistances](../../core-rules/resistances.md) and [Immunities](../../core-rules/resistances.md). Type: [Surface](../../core-rules/areas.md) Condition: Roiling Hellfire **[Roiling Hellfire](../../conditions/roiling-hellfire.md)**Duration: Whilst on surface • Flames from the heart of Avernus engulf this entity, inflicting 6d6 [Fire](../../core-rules/damage-types/fire.md) damage per turn.

## How to learn

Granted by items:

- [Hellfire Greataxe](../../equipment/weapons/hellfire-greataxe.md)

## Notes

- This weapon action does not count as an attack for the purposes of [Extra Attack](../../features/passive/extra-attack.md) and requires a full [Action](../../core-rules/resources.md) to use.
- Instead, this is actually classified as a cantrip which results in some unexpected interactions.
  - It can be [Counterspelled](../level-3/counterspell.md).
  - A [sorcerer](../../classes/sorcerer.md) can apply [Metamagic](../../features/other/metamagic.md) to it. The applicable options are [Careful Spell](../../features/passive/metamagic-careful-spell.md), [Extended Spell](../../features/passive/metamagic-extended-spell.md), [Heightened Spell](../../features/passive/metamagic-heightened-spell.md), [Subtle Spell](../../features/passive/metamagic-subtle-spell.md), and perhaps most importantly, [Quickened Spell](../../features/passive/metamagic-quickened-spell.md).
  - It benefits from spell and cantrip specific damage bonuses like [Elemental Affinity: Damage](../../features/passive/elemental-affinity-damage.md) and [Necklace of Elemental Augmentation](../../equipment/amulets/necklace-of-elemental-augmentation.md).
  - It activates [Eldritch Knight's](../../classes/subclasses/eldritch-knight.md) [War Magic](../../features/passive/war-magic.md).
  - It can still be cast while [Silenced](../../conditions/silenced.md).
  - It cannot be cast while [Raging](../../features/actions/rage.md).
- The Roiling Hellfire condition is applied by both the weapon action itself and the [Hellfire](../../core-rules/surfaces/hellfire.md) surface it creates. Even if a target saves against the attack, it will still be inflicted with Roiling Hellfire cause by the surface.

## Bugs

- Despite the tooltip saying that Hellfire ignores resistances and immunities, it does not.
- Since this attack does not involve an attack roll, it does not benefit from certain bonus damage sources which check the attack roll type despite listing the additional damage on the tooltip. These include:
  - [Arcane Synergy](../../conditions/arcane-synergy.md)
  - [Great Weapon Master: All In](../../features/passive/great-weapon-master-all-in.md)
  - [Hunter's Mark](../level-1/hunters-mark.md)
  - [Prepare](../../features/actions/prepare.md)
  - [Wrath](../../conditions/wrath.md)
