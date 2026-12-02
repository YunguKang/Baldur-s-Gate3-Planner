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

**Booming Blade** is a [cantrip (Evocation)](https://bg3.wiki/wiki/Spells). It allows the caster to strike with their melee weapon, dealing further damage if the target moves afterwards.

## Description

Strike with your weapon, afflicting your foe with a resonance that hurts them for 1d8 [Thunder](https://bg3.wiki/wiki/Thunder) when they move.

This spell can be cast while you are [Silenced](https://bg3.wiki/wiki/Silenced).

Requires [proficiency](https://bg3.wiki/wiki/Proficiency) with the equipped weapon

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 1~8**: Normal weapon damage+ 1d8 [Thunder](https://bg3.wiki/wiki/Thunder) (When the target moves)
- **Details**
  - Melee Weapon [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - Range: Normal weapon range
  - Recharge: Per action

## At higher levels

At [character level](https://bg3.wiki/wiki/Character_level) 5, the damage increases to

Damage: 3~24Normal weapon damage+ 1d8 [Thunder](https://bg3.wiki/wiki/Thunder)+ 2d8 [Thunder](https://bg3.wiki/wiki/Thunder) (When the target moves)

At character level 11, the damage increases to

Damage: 5~40Normal weapon damage+ 2d8 [Thunder](https://bg3.wiki/wiki/Thunder)+ 3d8 [Thunder](https://bg3.wiki/wiki/Thunder) (When the target moves)

## Technical details

UID

`Target_BoomingBlade_ClassSpell`

Spell flags

IsDefaultWeaponAction, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Booming Blade

**[Booming Blade](https://bg3.wiki/wiki/Booming_Blade_(condition))**

Duration: 1 turn

- Affected entity will take 1d8 [Thunder](https://bg3.wiki/wiki/Thunder) damage when it moves.

## How to learn

Classes:

- Class level 1: [Sorcerer](https://bg3.wiki/wiki/Sorcerer), [Wizard](https://bg3.wiki/wiki/Wizard), and [Warlock](https://bg3.wiki/wiki/Warlock)
- Class level 3: [Arcane Trickster](https://bg3.wiki/wiki/Arcane_Trickster) and [Eldritch Knight](https://bg3.wiki/wiki/Eldritch_Knight)

Races:

- Character level 1: [High Elf](https://bg3.wiki/wiki/High_Elf) and [High Half-Elf](https://bg3.wiki/wiki/High_Half-Elf)

(*Character level* is the sum of all class levels for a multi-classed character.)

Granted by feats: [Magic Initiate: Sorcerer](https://bg3.wiki/wiki/Magic_Initiate:_Sorcerer), [Magic Initiate: Warlock](https://bg3.wiki/wiki/Magic_Initiate:_Warlock), and [Magic Initiate: Wizard](https://bg3.wiki/wiki/Magic_Initiate:_Wizard)

Other ways to learn:

- There are no scrolls available for [wizards](https://bg3.wiki/wiki/Wizard) to [transcribe](https://bg3.wiki/wiki/Transcribing_scrolls) to their spellbooks.

## Notes

- Since this cantrip uses a weapon attack roll, it qualifies for [Extra Attack](https://bg3.wiki/wiki/Extra_Attack). Whenever the caster could make a normal melee attack, this cantrip can be cast instead; although it is limited to one cast per action.
  - Receiving Extra Attack via the [Sentinel: Vengeance](https://bg3.wiki/wiki/Sentinel:_Vengeance) passive on a character who has already begun their turn will allow that character to attack once with Booming Blade, and then again by using an Action, circumventing the one cast per action restriction.
- Unlike every other cantrip in the game, Booming Blade receives its final upgrade at level 11, not level 10.
- Because its damage includes weapon's damage, this spell allows to trigger effects that care about spell damage type (e.g., [Poisoner's Robe](https://bg3.wiki/wiki/Poisoner%27s_Robe), [Mourning Frost](https://bg3.wiki/wiki/Mourning_Frost)) with weapon damage.
- Booming Blade causes [Diadem of Arcane Synergy](https://bg3.wiki/wiki/Diadem_of_Arcane_Synergy) to grant [Arcane Synergy](https://bg3.wiki/wiki/Arcane_Synergy) as it inflicts a condition.
- It also triggers the [Ring of Arcane Synergy](https://bg3.wiki/wiki/Ring_of_Arcane_Synergy) by virtue of being a damage-dealing cantrip.
- Although the spell can be cast while [Silenced](https://bg3.wiki/wiki/Silenced) other creatures that are also Silenced will be immune to the extra [Thunder](https://bg3.wiki/wiki/Thunder) damage afforded by it.

## Bugs

- Though it is not displayed in its description, Booming Blade can be cast while [Silenced](https://bg3.wiki/wiki/Silenced).
- This cantrip is not correctly classified as a [Thunder](https://bg3.wiki/wiki/Thunder) spell so it does not work with the following effects:
  - [Bone-shaking Thunder](https://bg3.wiki/wiki/Bone-shaking_Thunder)
  - [Destructive Wrath](https://bg3.wiki/wiki/Destructive_Wrath)
  - [Elemental Adept: Thunder](https://bg3.wiki/wiki/Elemental_Adept:_Thunder)
  - [Heart of the Storm: Thunder](https://bg3.wiki/wiki/Heart_of_the_Storm:_Thunder)
  - [Necklace of Elemental Augmentation](https://bg3.wiki/wiki/Necklace_of_Elemental_Augmentation)
  - [Ring of Absolute Force](https://bg3.wiki/wiki/Ring_of_Absolute_Force)
  - [Prophecy: Thunderous Applause](https://bg3.wiki/wiki/Prophecy:_Thunderous_Applause)
- Some other elemental effects are implemented differently and work with the [Thunder](https://bg3.wiki/wiki/Thunder) damage Booming Blade receives at level 5. These effects include:
  - [Boots of Elemental Momentum](https://bg3.wiki/wiki/Boots_of_Elemental_Momentum)
  - [Gloves of Belligerent Skies](https://bg3.wiki/wiki/Gloves_of_Belligerent_Skies)
  - [Hat of Storm Scion's Power](https://bg3.wiki/wiki/Hat_of_Storm_Scion%27s_Power)
  - [Ring of Elemental Infusion](https://bg3.wiki/wiki/Ring_of_Elemental_Infusion)
    - Due to an additional bug, these items do *not* work in Honour mode unless the weapon itself deals elemental damage (e.g., from [Elemental Weapon](https://bg3.wiki/wiki/Elemental_Weapon) or any innate elemental damage bonus).
- Both the caster and the target of Booming Blade receive a technical passive named "%%% Empty" visible in their respective Notable Features lists for one turn.
