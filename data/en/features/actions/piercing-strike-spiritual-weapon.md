---
id: piercing-strike-spiritual-weapon
title_en: Piercing Strike (Spiritual Weapon)
section: features/actions
source_url: https://bg3.wiki/wiki/Piercing_Strike_(Spiritual_Weapon)
source_revision: 421805
source_lastmod: '2026-11-28T13:28:43Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Constitution saving throws
- Actions which use weapon action DC
- Melee spell attacks
- Bonus actions
- Sources of Force damage
- Bugs
uids:
- Target_PiercingThrust_SpiritualWeapon_Trident
- Target_PiercingThrust_SpiritualWeapon_Spear
properties:
  Cost: Bonus Action
  'Damage: 2~9 + modifiers': 1d8 + 1 + Spellcasting modifier Force
  Details:
  - Melee Spell Attack Roll
  - CON Save (Weapon action DC)
  - 'Melee: 1.5 m (5 ft)'
  - 'Recharge: Short rest'
---

# Piercing Strike (Spiritual Weapon)

> This article is about the version of the action used by Spiritual Weapons. For the normal weapon action, see [Piercing Strike](piercing-strike.md).

**Piercing Strike** is a weapon action available to [tridents](../../creatures/spiritual-weapon-trident.md) and [spears](../../creatures/spiritual-weapon-spear.md) summoned by [Spiritual Weapon](../../spells/level-2/spiritual-weapon.md).

## Description

Deal regular damage and possibly inflict [Gaping Wounds](../../conditions/gaping-wounds.md), which cause extra damage on attacks.

[Undead](../../races/undead.md) and [Constructs](https://bg3.wiki/wiki/Constructs) can't receive Gaping Wounds.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Damage: 2~9 + modifiers**: 1d8 + 1 + [Spellcasting modifier](../../spells/spells.md) [Force](../../core-rules/damage-types/force.md)
- **Details**
  - Melee Spell [Attack Roll](../../core-rules/attacks.md)
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md))
  - Melee: 1.5 m (5 ft)
  - Recharge: [Short rest](../../core-rules/resting.md)

## At higher levels

[Upcast](../../core-rules/upcasting.md): The damage of this attack increases by 1d8 [Force](../../core-rules/damage-types/force.md) damage for every 2 spell slot levels above 2 used to cast [Spiritual Weapon](../../spells/level-2/spiritual-weapon.md).

## Technical details

UIDs

`Target_PiercingThrust_SpiritualWeapon_Trident`

`Target_PiercingThrust_SpiritualWeapon_Spear`

Spell flags

IsDefaultWeaponAction, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Gaping Wounds

**[Gaping Wounds](../../conditions/gaping-wounds.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md) + 2)

- Successful attacks against the creature deal an additional 2 [Piercing](../../core-rules/damage-types/piercing.md) damage.
- Removed by healing.

## How to learn

Used by creatures: [Spiritual Weapon (spear)](../../creatures/spiritual-weapon-spear.md) and [Spiritual Weapon (trident)](../../creatures/spiritual-weapon-trident.md)

## Notes

- The attack roll and damage for this attack uses the summoner's spellcasting modifier, but the DC to inflict the condition is based on the *summoned weapon's* [weapon action DC](../../core-rules/dice-rolls.md) (with an inherent +2 bonus). Since the weapon has ability scores of 10, this results in a DC of just 12 (at proficiency bonus of 2) to 14 (at proficiency bonus of 4).
- The once per short rest cooldown of this attack is reset when resummoning a spiritual weapon, so it is effectively once per summon instead.

## Bugs

- The in-game tooltip is incorrect - all the damage dealt is [Force](../../core-rules/damage-types/force.md) damage.
