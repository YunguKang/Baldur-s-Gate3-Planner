---
id: rolans-fireball
title_en: Rolan's Fireball
section: spells/level-4
source_url: https://bg3.wiki/wiki/Rolan's_Fireball
source_revision: 422457
source_lastmod: '2026-11-28T13:29:06Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 4 Spells
- Evocation spells
- Dexterity saving throws
- Actions
- Sources of Fire damage
uids:
- Projectile_LOW_Rolan_Fireball
properties:
  Cost: Action + Level 4 Spell Slot
  'Damage: 7~42': 7d6 Fire
  Details:
  - 'DEX Save (On Save: Targets still take half damage.)'
  - 'Range: 18 m (60 ft)'
  - 'AoE: 4 m (13 ft) Radius'
---

# Rolan's Fireball

> For the original spell, see [Fireball](https://bg3.wiki/wiki/Fireball).

**Rolan's Fireball** is a [level 4 evocation spell](https://bg3.wiki/wiki/Spells). It is a special version of [Fireball](https://bg3.wiki/wiki/Fireball) only used by [Rolan](https://bg3.wiki/wiki/Rolan) if [Lorroakan](https://bg3.wiki/wiki/Lorroakan) is defeated and Rolan becomes the master of [Ramazith's Tower](https://bg3.wiki/wiki/Ramazith%27s_Tower). It allows him to unleash a large explosion at a chosen point within range and causing foes to drop equipped weapons.

## Description

Shoot a bright flame from your fingers that explodes upon contact, torching everything in the vicinity and [Heating](https://bg3.wiki/wiki/Heat_Metal_(condition)) metal weapons and armour caught in the flames.

If the creature is only wearing metal armour, it always receives Disadvantage.

If the creature is still touching the metal, you can use a bonus action on subsequent turns to deal another and force the creature to let go or receive Disadvantage.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 4 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Damage: 7~42**: 7d6 [Fire](https://bg3.wiki/wiki/Fire)
- **Details**
  - [DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) (On Save: Targets still take half damage.)
  - Range: 18 m (60 ft)
  - AoE: 4 m (13 ft) Radius

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Projectile_LOW_Rolan_Fireball`

Spell flags

[CanAreaDamageEvade](https://bg3.wiki/wiki/CanAreaDamageEvade_(spell_flag)), [HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## Condition: Heat Metal

**[Heat Metal](https://bg3.wiki/wiki/Heat_Metal_(condition))**

Duration: 10 turns

- Heats up a metal weapon or armour on a creature with no save (weapon is automatically prioritized).
- Metal weapons are dropped if the creature holding it fails their initial [Saving Throw](https://bg3.wiki/wiki/Saving_Throw).
- If the creature is touching the heated metal item, they receive [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll) and [Ability Checks](https://bg3.wiki/wiki/Ability_Check).
- Each subsequent turn, if the creature is still touching the metal, the spellcaster can use [Heat Metal: Reapply Damage](https://bg3.wiki/wiki/Heat_Metal:_Reapply_Damage) to deal another 2d8 [Fire](https://bg3.wiki/wiki/Fire) damage, forcing the creature to pass a Saving Throw again or drop the item (if it is a metal weapon).

## Condition: Heat Metal: Disadvantage

**[Heat Metal: Disadvantage](https://bg3.wiki/wiki/Heat_Metal:_Disadvantage)**

Duration: 10 turns

- Has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll) and [Ability Checks](https://bg3.wiki/wiki/Ability_Check) until the start of the caster's next Turn.

## How to learn

Used by creatures: [Rolan](https://bg3.wiki/wiki/Rolan)

## Notes

- Unlike the [Heat Metal](https://bg3.wiki/wiki/Heat_Metal) spell, Rolan's Fireball does not cause victims to gain the [Weapon Dropped!](https://bg3.wiki/wiki/Weapon_Dropped!) condition and drop their weapons.
