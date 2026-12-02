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

**Hellflame Cleave** is a [cantrip](https://bg3.wiki/wiki/Spells). It is a unique attack granted by the [Hellfire Greataxe](https://bg3.wiki/wiki/Hellfire_Greataxe) which cleaves through an area, covering it with deadly hellfire.

## Description

Spew hellish flames and strike your foes.

Hellfire ignores [resistance](https://bg3.wiki/wiki/Resistance) and [immunity](https://bg3.wiki/wiki/Damage_types#Immunity) to [Fire](https://bg3.wiki/wiki/Fire) damage.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 2~12**: Normal weapon damage+ 2d6 [Fire](https://bg3.wiki/wiki/Fire)
- **Details**
  - [DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC)) (On Save: Targets still take half damage.)
  - AoE: 3 m (10 ft) Cone
  - Creates Area: Hellfire
  - Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest)

## Technical details

UID

`Zone_MAG_Automaton_Human_Steelwatcher_HellfireCleave`

Spell flags

[CanAreaDamageEvade](https://bg3.wiki/wiki/CanAreaDamageEvade_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), IsDefaultWeaponAction, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Roiling Hellfire

**[Roiling Hellfire](https://bg3.wiki/wiki/Roiling_Hellfire)**

Duration: 1 turn

- Flames from the heart of Avernus engulf this entity, inflicting 6d6 [Fire](https://bg3.wiki/wiki/Fire) damage per turn.

## Area: Hellfire

**[Hellfire](https://bg3.wiki/wiki/Hellfire)**Duration: 2 turnsAoE: 3 m (10 ft) Cone Deals 6d6 Fire damage per turn that ignores [Resistances](https://bg3.wiki/wiki/Resistant) and [Immunities](https://bg3.wiki/wiki/Immune). Type: [Surface](https://bg3.wiki/wiki/Area#Surface) Condition: Roiling Hellfire **[Roiling Hellfire](https://bg3.wiki/wiki/Roiling_Hellfire)**Duration: Whilst on surface • Flames from the heart of Avernus engulf this entity, inflicting 6d6 [Fire](https://bg3.wiki/wiki/Fire) damage per turn.

## How to learn

Granted by items:

- [Hellfire Greataxe](https://bg3.wiki/wiki/Hellfire_Greataxe)

## Notes

- This weapon action does not count as an attack for the purposes of [Extra Attack](https://bg3.wiki/wiki/Extra_Attack) and requires a full [Action](https://bg3.wiki/wiki/Resources#Action) to use.
- Instead, this is actually classified as a cantrip which results in some unexpected interactions.
  - It can be [Counterspelled](https://bg3.wiki/wiki/Counterspell).
  - A [sorcerer](https://bg3.wiki/wiki/Sorcerer) can apply [Metamagic](https://bg3.wiki/wiki/Metamagic) to it. The applicable options are [Careful Spell](https://bg3.wiki/wiki/Metamagic:_Careful_Spell), [Extended Spell](https://bg3.wiki/wiki/Metamagic:_Extended_Spell), [Heightened Spell](https://bg3.wiki/wiki/Metamagic:_Heightened_Spell), [Subtle Spell](https://bg3.wiki/wiki/Metamagic:_Subtle_Spell), and perhaps most importantly, [Quickened Spell](https://bg3.wiki/wiki/Metamagic:_Quickened_Spell).
  - It benefits from spell and cantrip specific damage bonuses like [Elemental Affinity: Damage](https://bg3.wiki/wiki/Elemental_Affinity:_Damage) and [Necklace of Elemental Augmentation](https://bg3.wiki/wiki/Necklace_of_Elemental_Augmentation).
  - It activates [Eldritch Knight's](https://bg3.wiki/wiki/Eldritch_Knight) [War Magic](https://bg3.wiki/wiki/War_Magic).
  - It can still be cast while [Silenced](https://bg3.wiki/wiki/Silenced).
  - It cannot be cast while [Raging](https://bg3.wiki/wiki/Rage).
- The Roiling Hellfire condition is applied by both the weapon action itself and the [Hellfire](https://bg3.wiki/wiki/Hellfire) surface it creates. Even if a target saves against the attack, it will still be inflicted with Roiling Hellfire cause by the surface.

## Bugs

- Despite the tooltip saying that Hellfire ignores resistances and immunities, it does not.
- Since this attack does not involve an attack roll, it does not benefit from certain bonus damage sources which check the attack roll type despite listing the additional damage on the tooltip. These include:
  - [Arcane Synergy](https://bg3.wiki/wiki/Arcane_Synergy)
  - [Great Weapon Master: All In](https://bg3.wiki/wiki/Great_Weapon_Master:_All_In)
  - [Hunter's Mark](https://bg3.wiki/wiki/Hunter%27s_Mark)
  - [Prepare](https://bg3.wiki/wiki/Prepare)
  - [Wrath](https://bg3.wiki/wiki/Wrath)
