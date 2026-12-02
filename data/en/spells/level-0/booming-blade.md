---
id: booming-blade
title_en: Booming Blade
section: spells/level-0
source_url: https://bg3.wiki/wiki/Booming_Blade
source_revision: 441921
source_lastmod: '2026-11-28T13:28:47Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Cantrips
- Evocation spells
- Spells that gain benefits at higher levels
- Melee weapon attacks
- Actions
- Sources of Thunder damage
- Bugs
- Spells that can be cast while silenced
- Patch 8 content
uids:
- Target_BoomingBlade_ClassSpell
properties:
  Cost: Action
  'Damage: 1~8': Normal weapon damage + 1d8 Thunder (When the target moves)
  Details:
  - Melee Weapon Attack Roll
  - 'Range: Normal weapon range'
  - 'Recharge: Per action'
---

# Booming Blade

**Booming Blade** is a [cantrip (Evocation)](../spells.md). It allows the caster to strike with their melee weapon, dealing further damage if the target moves afterwards.

## Description

Strike with your weapon, afflicting your foe with a resonance that hurts them for 1d8 [Thunder](../../core-rules/damage-types/thunder.md) when they move.

This spell can be cast while you are [Silenced](../../conditions/silenced.md).

Requires [proficiency](../../core-rules/proficiency.md) with the equipped weapon

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 1~8**: Normal weapon damage+ 1d8 [Thunder](../../core-rules/damage-types/thunder.md) (When the target moves)
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - Range: Normal weapon range
  - Recharge: Per action

## At higher levels

At [character level](../../core-rules/character-level.md) 5, the damage increases to

Damage: 3~24Normal weapon damage+ 1d8 [Thunder](../../core-rules/damage-types/thunder.md)+ 2d8 [Thunder](../../core-rules/damage-types/thunder.md) (When the target moves)

At character level 11, the damage increases to

Damage: 5~40Normal weapon damage+ 2d8 [Thunder](../../core-rules/damage-types/thunder.md)+ 3d8 [Thunder](../../core-rules/damage-types/thunder.md) (When the target moves)

## Technical details

UID

`Target_BoomingBlade_ClassSpell`

Spell flags

IsDefaultWeaponAction, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Booming Blade

**[Booming Blade](https://bg3.wiki/wiki/Booming_Blade_(condition))**

Duration: 1 turn

- Affected entity will take 1d8 [Thunder](../../core-rules/damage-types/thunder.md) damage when it moves.

## How to learn

Classes:

- Class level 1: [Sorcerer](../../classes/sorcerer.md), [Wizard](../../classes/wizard.md), and [Warlock](../../classes/warlock.md)
- Class level 3: [Arcane Trickster](../../classes/subclasses/arcane-trickster.md) and [Eldritch Knight](../../classes/subclasses/eldritch-knight.md)

Races:

- Character level 1: [High Elf](../../races/elf.md) and [High Half-Elf](../../races/half-elf.md)

(*Character level* is the sum of all class levels for a multi-classed character.)

Granted by feats: [Magic Initiate: Sorcerer](../../features/passive/magic-initiate-sorcerer.md), [Magic Initiate: Warlock](../../features/passive/magic-initiate-warlock.md), and [Magic Initiate: Wizard](../../features/passive/magic-initiate-wizard.md)

Other ways to learn:

- There are no scrolls available for [wizards](../../classes/wizard.md) to [transcribe](../../core-rules/transcribing-scrolls.md) to their spellbooks.

## Notes

- Since this cantrip uses a weapon attack roll, it qualifies for [Extra Attack](../../features/passive/extra-attack.md). Whenever the caster could make a normal melee attack, this cantrip can be cast instead; although it is limited to one cast per action.
  - Receiving Extra Attack via the [Sentinel: Vengeance](../../features/passive/sentinel-vengeance.md) passive on a character who has already begun their turn will allow that character to attack once with Booming Blade, and then again by using an Action, circumventing the one cast per action restriction.
- Unlike every other cantrip in the game, Booming Blade receives its final upgrade at level 11, not level 10.
- Because its damage includes weapon's damage, this spell allows to trigger effects that care about spell damage type (e.g., [Poisoner's Robe](../../equipment/armour/poisoners-robe.md), [Mourning Frost](../../equipment/weapons/mourning-frost.md)) with weapon damage.
- Booming Blade causes [Diadem of Arcane Synergy](../../equipment/headwear/diadem-of-arcane-synergy.md) to grant [Arcane Synergy](../../conditions/arcane-synergy.md) as it inflicts a condition.
- It also triggers the [Ring of Arcane Synergy](../../equipment/rings/ring-of-arcane-synergy.md) by virtue of being a damage-dealing cantrip.
- Although the spell can be cast while [Silenced](../../conditions/silenced.md) other creatures that are also Silenced will be immune to the extra [Thunder](../../core-rules/damage-types/thunder.md) damage afforded by it.

## Bugs

- Though it is not displayed in its description, Booming Blade can be cast while [Silenced](../../conditions/silenced.md).
- This cantrip is not correctly classified as a [Thunder](../../core-rules/damage-types/thunder.md) spell so it does not work with the following effects:
  - [Bone-shaking Thunder](https://bg3.wiki/wiki/Bone-shaking_Thunder)
  - [Destructive Wrath](../../features/passive/destructive-wrath.md)
  - [Elemental Adept: Thunder](../../features/passive/elemental-adept-thunder.md)
  - [Heart of the Storm: Thunder](../../features/actions/heart-of-the-storm-thunder.md)
  - [Necklace of Elemental Augmentation](../../equipment/amulets/necklace-of-elemental-augmentation.md)
  - [Ring of Absolute Force](../../equipment/rings/ring-of-absolute-force.md)
  - [Prophecy: Thunderous Applause](https://bg3.wiki/wiki/Prophecy:_Thunderous_Applause)
- Some other elemental effects are implemented differently and work with the [Thunder](../../core-rules/damage-types/thunder.md) damage Booming Blade receives at level 5. These effects include:
  - [Boots of Elemental Momentum](../../equipment/footwear/boots-of-elemental-momentum.md)
  - [Gloves of Belligerent Skies](https://bg3.wiki/wiki/Gloves_of_Belligerent_Skies)
  - [Hat of Storm Scion's Power](../../equipment/headwear/hat-of-storm-scions-power.md)
  - [Ring of Elemental Infusion](../../equipment/rings/ring-of-elemental-infusion.md)
    - Due to an additional bug, these items do *not* work in Honour mode unless the weapon itself deals elemental damage (e.g., from [Elemental Weapon](../level-3/elemental-weapon.md) or any innate elemental damage bonus).
- Both the caster and the target of Booming Blade receive a technical passive named "%%% Empty" visible in their respective Notable Features lists for one turn.
