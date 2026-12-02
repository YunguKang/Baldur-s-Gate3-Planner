---
id: branding-smite
title_en: Branding Smite
section: spells/level-2
source_url: https://bg3.wiki/wiki/Branding_Smite
source_revision: 416734
source_lastmod: '2026-11-28T13:23:26Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Spells
- Level 2 Spells
- Evocation spells
- Spells that gain benefits at higher levels
- Actions
- Bonus actions
- Sources of Radiant damage
- Bugs
- Light Emitting
uids:
- Target_Smite_Branding_Container
properties:
  Cost: Action
  Cost on hit: Bonus Action + Level 2 Spell Slot
  'Damage: 2~12': Normal weapon damage + 2d6 Radiant
  Details:
  - Attack Roll
  - 'Range: Normal weapon range'
  - Concentration
---

# Branding Smite

> See also: [Legacy of Avernus: Branding Smite](https://bg3.wiki/wiki/Legacy_of_Avernus:_Branding_Smite)

**Branding Smite** is a [level 2 evocation spell](https://bg3.wiki/wiki/Spells). It causes a spellcaster's weapon to gleam with astral radiance, allowing them to mark targets with light, preventing them from turning [Invisible](https://bg3.wiki/wiki/Invisible).

## Description

Your weapon gleams with astral radiance as you strike and possibly mark your targets with light, preventing it from turning [Invisible](https://bg3.wiki/wiki/Invisible).

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Cost on hit**: [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action) + [Level 2 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Damage: 2~12**: Normal weapon damage+ 2d6 [Radiant](https://bg3.wiki/wiki/Radiant)
- **Details**
  - [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - Range: Normal weapon range
  - [Concentration](https://bg3.wiki/wiki/Concentration)

## At higher levels

Deals an additional 1d6 [Radiant](https://bg3.wiki/wiki/Radiant) damage per level.

## Technical details

UID

`Target_Smite_Branding_Container`

Spell flags

[HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsLinkedSpellContainer](https://bg3.wiki/wiki/IsLinkedSpellContainer_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Variants

- [Branding Smite (Melee)](https://bg3.wiki/wiki/Branding_Smite_(Melee))
- [Branding Smite (Ranged)](https://bg3.wiki/wiki/Branding_Smite_(Ranged))

## Condition: Branding Smite

**[Branding Smite](https://bg3.wiki/wiki/Branding_Smite_(condition))**

Duration: 10 turns

- Cannot turn [Invisible](https://bg3.wiki/wiki/Condition#Invisible).

## How to learn

Classes:

- Class level 3: [The Hexblade](https://bg3.wiki/wiki/The_Hexblade)
- Class level 5: [Paladin](https://bg3.wiki/wiki/Paladin)

## Notes

- See [Smite](https://bg3.wiki/wiki/Smite) for additional functionality information.
- This spell, unlike most other Smite spells, works with ranged weaponry.
- [Zariel tieflings](https://bg3.wiki/wiki/Zariel_tiefling) get a special version called [Legacy of Avernus: Branding Smite](https://bg3.wiki/wiki/Legacy_of_Avernus:_Branding_Smite) that can only be cast once per [Long Rest](https://bg3.wiki/wiki/Long_Rest), but doesn't consume a spell slot on hit.
- This spell differs from [Branding Smite (Melee)](https://bg3.wiki/wiki/Branding_Smite_(Melee)) in that it has a small 1 m (3 ft) radius in which it can be used to target the ground and still cause damage and apply [Branding Smite](https://bg3.wiki/wiki/Branding_Smite_(condition)) to a single target which may be [Invisible](https://bg3.wiki/wiki/Invisible) and thus not directly targetable.

## Bugs

- Branding Smite cast with a [Level 4 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots) incorrectly lists tooltip damage using the [Level 2 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots) of the spell.
- The spell container for Branding Smite does not correctly display the current spell slot level for Warlocks.
- This spell lacks a restriction against targeting items, and due to the small radius and its target limit of 1 it is possible to target a creature but have [Branding Smite](https://bg3.wiki/wiki/Branding_Smite_(condition)) applied to an item within the radius.
