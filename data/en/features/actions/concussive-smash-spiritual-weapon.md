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

> This article is about the version of the attack used by Spiritual Weapons. For the normal weapon action, see [Concussive Smash](https://bg3.wiki/wiki/Concussive_Smash).

**Concussive Smash** is a weapon action available to [mauls](https://bg3.wiki/wiki/Spiritual_Weapon_(maul)) summoned by [Spiritual Weapon](https://bg3.wiki/wiki/Spiritual_Weapon).

## Description

Possibly [Daze](https://bg3.wiki/wiki/Dazed) your target. They can't take reactions and lose the [Dexterity](https://bg3.wiki/wiki/Dexterity) bonus to their [Armour Class](https://bg3.wiki/wiki/Armour_Class).

## Properties

- **Cost**: [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action)
- **Damage: 2~9 + modifiers**: 1d8 + 1 + [Spellcasting modifier](https://bg3.wiki/wiki/Spells#Spellcasting_ability) [Force](https://bg3.wiki/wiki/Force)
- **Details**
  - Melee Spell [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - [CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Hybrid DC](https://bg3.wiki/wiki/Dice_rolls#Hybrid_DC))
  - Melee: 1.5 m (5 ft)
  - Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest)

## At higher levels

[Upcast](https://bg3.wiki/wiki/Upcasting): The damage of this attack increases by 1d8 [Force](https://bg3.wiki/wiki/Force) damage for every 2 spell slot levels above 2 used to cast [Spiritual Weapon](https://bg3.wiki/wiki/Spiritual_Weapon).

## Technical details

UID

`Target_ConcussiveSmash_SpiritualWeapon_Maul`

Spell flags

IsDefaultWeaponAction, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Condition: Dazed

**[Dazed](https://bg3.wiki/wiki/Dazed)**

Duration: 2 turns

[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Hybrid DC](https://bg3.wiki/wiki/Dice_rolls#Hybrid_DC))

- Has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Wisdom](https://bg3.wiki/wiki/Wisdom) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw), can't take [Reactions](https://bg3.wiki/wiki/Resources#Reaction), and loses the [Dexterity](https://bg3.wiki/wiki/Dexterity) bonus to their [Armour Class](https://bg3.wiki/wiki/Armour_Class).
- Removed if an ally [Helps](https://bg3.wiki/wiki/Help) this creature.

## How to learn

Used by creatures: [Spiritual Weapon (maul)](https://bg3.wiki/wiki/Spiritual_Weapon_(maul))

## Notes

- The attack roll and damage for this attack uses the summoner's spellcasting modifier, but the DC to inflict the condition is based on the *summoned weapon's* [weapon action DC](https://bg3.wiki/wiki/Dice_rolls#Save_DCs) (with an inherent +2 bonus). Since the weapon has ability scores of 10, this results in a DC of just 12 (at proficiency bonus of 2) to 14 (at proficiency bonus of 4).
- The once per short rest cooldown of this attack is reset when resummoning a spiritual weapon, so it is effectively once per summon instead.

## Bugs

- The in-game tooltip is incorrect - all the damage dealt is [Force](https://bg3.wiki/wiki/Force) damage.
  - Contrary to other Spiritual Weapon attacks, the damage dealt is non-magical.
