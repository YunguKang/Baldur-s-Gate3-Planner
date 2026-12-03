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

> This article is about the version of the action used by Spiritual Weapons. For the normal weapon action, see [Piercing Strike](https://bg3.wiki/wiki/Piercing_Strike).

**Piercing Strike** is a weapon action available to [tridents](https://bg3.wiki/wiki/Spiritual_Weapon_(trident)) and [spears](https://bg3.wiki/wiki/Spiritual_Weapon_(spear)) summoned by [Spiritual Weapon](https://bg3.wiki/wiki/Spiritual_Weapon).

## Description

Deal regular damage and possibly inflict [Gaping Wounds](https://bg3.wiki/wiki/Gaping_Wounds), which cause extra damage on attacks.

[Undead](https://bg3.wiki/wiki/Undead) and [Constructs](https://bg3.wiki/wiki/Constructs) can't receive Gaping Wounds.

## Properties

- **Cost**: [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action)
- **Damage: 2~9 + modifiers**: 1d8 + 1 + [Spellcasting modifier](https://bg3.wiki/wiki/Spells#Spellcasting_ability) [Force](https://bg3.wiki/wiki/Force)
- **Details**
  - Melee Spell [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - [CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Weapon action DC](https://bg3.wiki/wiki/Dice_rolls#Weapon_action_DC))
  - Melee: 1.5 m (5 ft)
  - Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest)

## At higher levels

[Upcast](https://bg3.wiki/wiki/Upcasting): The damage of this attack increases by 1d8 [Force](https://bg3.wiki/wiki/Force) damage for every 2 spell slot levels above 2 used to cast [Spiritual Weapon](https://bg3.wiki/wiki/Spiritual_Weapon).

## Technical details

UIDs

`Target_PiercingThrust_SpiritualWeapon_Trident`

`Target_PiercingThrust_SpiritualWeapon_Spear`

Spell flags

IsDefaultWeaponAction, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Condition: Gaping Wounds

**[Gaping Wounds](https://bg3.wiki/wiki/Gaping_Wounds)**

Duration: 2 turns

[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Weapon action DC](https://bg3.wiki/wiki/Dice_rolls#Weapon_action_DC) + 2)

- Successful attacks against the creature deal an additional 2 [Piercing](https://bg3.wiki/wiki/Piercing) damage.
- Removed by healing.

## How to learn

Used by creatures: [Spiritual Weapon (spear)](https://bg3.wiki/wiki/Spiritual_Weapon_(spear)) and [Spiritual Weapon (trident)](https://bg3.wiki/wiki/Spiritual_Weapon_(trident))

## Notes

- The attack roll and damage for this attack uses the summoner's spellcasting modifier, but the DC to inflict the condition is based on the *summoned weapon's* [weapon action DC](https://bg3.wiki/wiki/Dice_rolls#Save_DCs) (with an inherent +2 bonus). Since the weapon has ability scores of 10, this results in a DC of just 12 (at proficiency bonus of 2) to 14 (at proficiency bonus of 4).
- The once per short rest cooldown of this attack is reset when resummoning a spiritual weapon, so it is effectively once per summon instead.

## Bugs

- The in-game tooltip is incorrect - all the damage dealt is [Force](https://bg3.wiki/wiki/Force) damage.
