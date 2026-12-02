---
id: heat-metal
title_en: Heat Metal
section: spells/level-2
source_url: https://bg3.wiki/wiki/Heat_Metal
source_revision: 428632
source_lastmod: '2026-11-28T13:23:20Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Transmutation spells
- Spells that gain benefits at higher levels
- Constitution saving throws
- Actions
- Sources of Fire damage
- Bugs
- Recastable spells
uids:
- Target_HeatMetal
properties:
  Cost: Action + Level 2 Spell Slot
  'Damage: 2~16': 2d8 Fire
  Details:
  - 'CON Save (On Save: Target takes full damage, but suffers Disadvantage on attack rolls instead of being disarmed)'
  - 'Range: 18 m (60 ft)'
  - Concentration
---

# Heat Metal

**Heat Metal** is a [level 2 transmutation spell](https://bg3.wiki/wiki/Spells). It allows spellcasters to heat up a metal weapon or armour on the targeted creature, forcing them to let go or receive damage or suffer various penalties.

## Description

Cause a metal weapon or armour to glow red-hot and force the wearer to let go or receive [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll) and [Ability Checks](https://bg3.wiki/wiki/Ability_Check).

If the creature is only wearing metal armour, it always receives Disadvantage.

If the creature is still touching the metal, you can use a bonus action on subsequent turns to deal another 2d8 [Fire](https://bg3.wiki/wiki/Fire) and force the creature to let go or receive Disadvantage.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 2 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Damage: 2~16**: 2d8 [Fire](https://bg3.wiki/wiki/Fire)
- **Details**
  - [CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) (On Save: Target takes full damage, but suffers [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on attack rolls instead of being disarmed)
  - Range: 18 m (60 ft)
  - [Concentration](https://bg3.wiki/wiki/Concentration)

## At higher levels

[Upcasting](https://bg3.wiki/wiki/Upcasting): Casting this spell at a higher level deals an extra 1d8 [Fire](https://bg3.wiki/wiki/Fire) damage for each spell slot level above 2nd.

## Technical details

UID

`Target_HeatMetal`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Grants:

- [Heat Metal: Reapply Damage](https://bg3.wiki/wiki/Heat_Metal:_Reapply_Damage)

## Condition: Weapon Dropped!

**[Weapon Dropped!](https://bg3.wiki/wiki/Weapon_Dropped!)**

[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- An enemy has made you drop your weapon to the ground.

## Condition: Heat Metal: Disadvantage

**[Heat Metal: Disadvantage](https://bg3.wiki/wiki/Heat_Metal:_Disadvantage)**

Duration: 1 turn

- Has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll) and [Ability Checks](https://bg3.wiki/wiki/Ability_Check) until the start of the caster's next Turn.

## Condition: Heat Metal

**[Heat Metal](https://bg3.wiki/wiki/Heat_Metal_(condition))**

Duration: 10 turns

- Heats up a metal weapon or armour on a creature with no save (weapon is automatically prioritized).
- Metal weapons are dropped if the creature holding it fails their initial [Saving Throw](https://bg3.wiki/wiki/Saving_Throw).
- If the creature is touching the heated metal item, they receive [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll) and [Ability Checks](https://bg3.wiki/wiki/Ability_Check).
- Each subsequent turn, if the creature is still touching the metal, the spellcaster can use [Reapply Heat Metal](https://bg3.wiki/wiki/Reapply_Heat_Metal) to deal another 2d8 [Fire](https://bg3.wiki/wiki/Fire) damage, forcing the creature to pass a Saving Throw again or drop the item (if it is a metal weapon).

## How to learn

Classes:

- Class level 3: [Bard](https://bg3.wiki/wiki/Bard) and [Druid](https://bg3.wiki/wiki/Druid)

Used by creatures: [Magma Mephit](https://bg3.wiki/wiki/Magma_Mephit)

Other ways to learn:

- There are no scrolls available for [wizards](https://bg3.wiki/wiki/Wizard) to [transcribe](https://bg3.wiki/wiki/Transcribing_scrolls) to their spellbooks. [Scroll of Heat Metal](https://bg3.wiki/wiki/Scroll_of_Heat_Metal) has been entirely removed from the game.

## Notes

- The bonus action cast provided by the [Heat Metal](https://bg3.wiki/wiki/Heat_Metal_(condition)) condition receives the same upcasting damage bonus as the main cast.
- The bonus action recast is not available until the caster's next turn.
- Having resistance or immunity to fire does not prevent the weapon disarm effect.
- [Reapply Heat Metal](https://bg3.wiki/wiki/Reapply_Heat_Metal) is a "granted" spell, or one that can be recast. *Granted spells* are issued to the caster after casting the original, and can be cast again without spending another spell slot as long as [Concentration](https://bg3.wiki/wiki/Concentration) is not broken. Granted spells such as this are not directly tied to the casters' repertoire of known spells (i.e., their spellbook icon in the game). Therefore, if a granted spell is cast when multiclassing, subsequent recasts (in this case, [Reapply Heat Metal](https://bg3.wiki/wiki/Reapply_Heat_Metal)) use the spellcasting modifier of the most recently acquired spellcasting class rather than the spellcasting modifier that was used for the initial casting of Heat Metal. In this case, it may result in an unexpectedly low spell save DC.

## Bugs

- Due to a coding error, the condition which provides Disadvantage to the target (applied after a successful saving throw) is removed if another unrelated condition is removed from the target.
  - This particular bug only affects the level 2 version of this spell.
- Due to a coding error, the condition which provides Disadvantage to the target is *not* automatically removed if the Heat Metal spell is ended early.
  - This particular bug affects all levels of this spell.
- Heat Metal cast at level 4 deals only 2d8 [Fire](https://bg3.wiki/wiki/Fire), and its tooltip does not display the damage which Reapply Heat Metal deals.
  - It additionally lacks several other functors found in other levels of this spell.
  - Reapply Heat Metal cast at level 4 correctly deals 4d8 [Fire](https://bg3.wiki/wiki/Fire).
- Reapply Heat Metal cast at levels 5 and 6 incorrectly displays its tooltip damage as the level 3 version.
