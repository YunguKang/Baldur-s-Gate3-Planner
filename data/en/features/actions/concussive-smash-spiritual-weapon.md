---
id: concussive-smash-spiritual-weapon
title_en: Concussive Smash (Spiritual Weapon)
section: features/actions
source_url: https://bg3.wiki/wiki/Concussive_Smash_(Spiritual_Weapon)
source_revision: 417230
source_lastmod: '2026-11-28T13:28:43Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Constitution saving throws
- Melee spell attacks
- Bonus actions
- Sources of Force damage
- Bugs
uids:
- Target_ConcussiveSmash_SpiritualWeapon_Maul
properties:
  Cost: Bonus Action
  'Damage: 2~9 + modifiers': 1d8 + 1 + Spellcasting modifier Force
  Details:
  - Melee Spell Attack Roll
  - CON Save (Hybrid DC)
  - 'Melee: 1.5 m (5 ft)'
  - 'Recharge: Short rest'
---

# Concussive Smash (Spiritual Weapon)

> This article is about the version of the attack used by Spiritual Weapons. For the normal weapon action, see [Concussive Smash](concussive-smash.md).

**Concussive Smash** is a weapon action available to [mauls](../../creatures/spiritual-weapon-maul.md) summoned by [Spiritual Weapon](../../spells/level-2/spiritual-weapon.md).

## Description

Possibly [Daze](../../conditions/dazed.md) your target. They can't take reactions and lose the [Dexterity](../../core-rules/abilities/dexterity.md) bonus to their [Armour Class](../../core-rules/armour-class.md).

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Damage: 2~9 + modifiers**: 1d8 + 1 + [Spellcasting modifier](../../spells/spells.md) [Force](../../core-rules/damage-types/force.md)
- **Details**
  - Melee Spell [Attack Roll](../../core-rules/attacks.md)
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Hybrid DC](../../core-rules/dice-rolls.md))
  - Melee: 1.5 m (5 ft)
  - Recharge: [Short rest](../../core-rules/resting.md)

## At higher levels

[Upcast](../../core-rules/upcasting.md): The damage of this attack increases by 1d8 [Force](../../core-rules/damage-types/force.md) damage for every 2 spell slot levels above 2 used to cast [Spiritual Weapon](../../spells/level-2/spiritual-weapon.md).

## Technical details

UID

`Target_ConcussiveSmash_SpiritualWeapon_Maul`

Spell flags

IsDefaultWeaponAction, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Dazed

**[Dazed](../../conditions/dazed.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Hybrid DC](../../core-rules/dice-rolls.md))

- Has [Disadvantage](../../core-rules/advantage.md) on [Wisdom](../../core-rules/abilities/wisdom.md) [Saving Throws](../../core-rules/saving-throws.md), can't take [Reactions](../../core-rules/resources.md), and loses the [Dexterity](../../core-rules/abilities/dexterity.md) bonus to their [Armour Class](../../core-rules/armour-class.md).
- Removed if an ally [Helps](help.md) this creature.

## How to learn

Used by creatures: [Spiritual Weapon (maul)](../../creatures/spiritual-weapon-maul.md)

## Notes

- The attack roll and damage for this attack uses the summoner's spellcasting modifier, but the DC to inflict the condition is based on the *summoned weapon's* [weapon action DC](../../core-rules/dice-rolls.md) (with an inherent +2 bonus). Since the weapon has ability scores of 10, this results in a DC of just 12 (at proficiency bonus of 2) to 14 (at proficiency bonus of 4).
- The once per short rest cooldown of this attack is reset when resummoning a spiritual weapon, so it is effectively once per summon instead.

## Bugs

- The in-game tooltip is incorrect - all the damage dealt is [Force](../../core-rules/damage-types/force.md) damage.
  - Contrary to other Spiritual Weapon attacks, the damage dealt is non-magical.
