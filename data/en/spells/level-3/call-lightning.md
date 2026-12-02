---
id: call-lightning
title_en: Call Lightning
section: spells/level-3
source_url: https://bg3.wiki/wiki/Call_Lightning
source_revision: 391881
source_lastmod: '2026-11-28T13:23:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Conjuration spells
- Spells that gain benefits at higher levels
- Dexterity saving throws
- Actions
- Sources of Lightning damage
- Recastable spells
uids:
- Target_CallLightning
properties:
  Cost: Action + Level 3 Spell Slot
  'Damage: 3~30': 3d10 Lightning
  Details:
  - 'DEX Save (On Save: Targets still take half damage.)'
  - 'Range: 18 m (60 ft)'
  - 'AoE: 2 m (7 ft) Radius'
  - Concentration
---

# Call Lightning

**Call Lightning** is a [level 3 conjuration spell](https://bg3.wiki/wiki/Spells). It allows spellcasters to call down lightning to hit all targets within the area of effect. The spellcaster can also call down lightning repeatedly on subsequent turns.

## Description

Lightning strikes all targets within the area of effect for 3d10 [Lightning](https://bg3.wiki/wiki/Lightning) damage. Then for 10 turns, you can call down lightning again without expending a spell slot.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 3 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Damage: 3~30**: 3d10 [Lightning](https://bg3.wiki/wiki/Lightning)
- **Details**
  - [DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) (On Save: Targets still take half damage.)
  - Range: 18 m (60 ft)
  - AoE: 2 m (7 ft) Radius
  - [Concentration](https://bg3.wiki/wiki/Concentration)

## At higher levels

[Upcasting](https://bg3.wiki/wiki/Upcasting): When the spell is cast using a 4th-level spell slot or higher, it deals an additional 1d10 [Lightning](https://bg3.wiki/wiki/Lightning) damage for each spell slot level above 3rd for the initial casting and all granted free casts.

## Technical details

UID

`Target_CallLightning`

Spell flags

[CanAreaDamageEvade](https://bg3.wiki/wiki/CanAreaDamageEvade_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Grants:

- [Activate Call Lightning](https://bg3.wiki/wiki/Activate_Call_Lightning)

## Condition: Call Lightning

**[Call Lightning](https://bg3.wiki/wiki/Call_Lightning_(condition))**

Duration: 10 turns

- Can [Call Lightning](https://bg3.wiki/wiki/Activate_Call_Lightning) without expending a [spell slot](https://bg3.wiki/wiki/Spell_Slot).

## How to learn

Classes:

- Class level 5: [Druid](https://bg3.wiki/wiki/Druid), [Tempest Domain](https://bg3.wiki/wiki/Tempest_Domain), [Circle of the Land](https://bg3.wiki/wiki/Circle_of_the_Land) (Coast or Forest), and [Warlock](https://bg3.wiki/wiki/Warlock) (via [Pact of the Tome](https://bg3.wiki/wiki/Pact_of_the_Tome) once per long rest)
- Class level 6: [Storm Sorcery](https://bg3.wiki/wiki/Storm_Sorcery) and [College of Lore](https://bg3.wiki/wiki/College_of_Lore) (Magical Secrets)
- Class level 10: [Bard](https://bg3.wiki/wiki/Bard) (Magical Secrets)

Used by creatures: [Halsin](https://bg3.wiki/wiki/Halsin) and [Harvard Willoughby (Nature's Vengeance)](https://bg3.wiki/wiki/Harvard_Willoughby_(Nature%27s_Vengeance))

## Notes

- Call Lightning is a recastable spell, and can be used without spending another spell slot so long as [Concentration](https://bg3.wiki/wiki/Concentration) is not broken.
- All free recasts will match the level of the initial casting. For example, if the spell is initially upcast to 6th level, dealing 6d10 damage, all subsequent recasts will also deal 6d10.
- Free recasts can be placed in different locations than the initial casting.
- [Activate Call Lightning](https://bg3.wiki/wiki/Activate_Call_Lightning) is the "granted spell" given to the caster after the initial casting and can be used to recast the spell. Granted spells such as this are not directly tied to the caster's known spells (i.e., their spellbook icon in the game). Therefore, if a granted spell (in this case, [Activate Call Lightning](https://bg3.wiki/wiki/Activate_Call_Lightning)) is cast when multiclassed, it uses the spellcasting modifier of the most recently acquired class rather than the spellcasting modifier that was used for the initial casting of Call Lightning. In this case, it may result in an unexpectedly low spell save DC.
- The incantation for Call Lightning is **Perurē**, the Latin command *"Burn/scorch!"*
