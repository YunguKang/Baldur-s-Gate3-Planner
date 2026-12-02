---
id: light
title_en: Light
section: spells/level-0
source_url: https://bg3.wiki/wiki/Light
source_revision: 422847
source_lastmod: '2026-11-28T13:21:31Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells that last until long rest
- Spells
- Cantrips
- Evocation spells
- Actions
- Bugs
- Light Emitting
uids:
- Target_Light
properties:
  Cost: Action
  Details: 'Melee: 1.5 m (5 ft)'
---

# Light

> For the weapon property, see [Light (weapon property)](https://bg3.wiki/wiki/Light_(weapon_property)).

**Light** is a [cantrip (Evocation)](https://bg3.wiki/wiki/Spells). It makes an object shed light in a small area.

## Description

Infuse an object with an aura of light.

Only affects one target at a time.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Details**: Melee: 1.5 m (5 ft)

## Technical details

UID

`Target_Light`

Spell flags

[HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Light

**[Light](https://bg3.wiki/wiki/Light_(condition))**

Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest)

- This object has an aura of light with a radius of 7.5 m (25 ft).

## How to learn

Classes:

- Class level 1: [Bard](https://bg3.wiki/wiki/Bard), [Cleric](https://bg3.wiki/wiki/Cleric), [Light Domain](https://bg3.wiki/wiki/Light_Domain) (Domain Spell), [Sorcerer](https://bg3.wiki/wiki/Sorcerer), and [Wizard](https://bg3.wiki/wiki/Wizard)
- Class level 3: [Arcane Archer](https://bg3.wiki/wiki/Arcane_Archer), [Arcane Trickster](https://bg3.wiki/wiki/Arcane_Trickster), and [Eldritch Knight](https://bg3.wiki/wiki/Eldritch_Knight)

Races:

- Character level 1: [High Elf](https://bg3.wiki/wiki/High_Elf) and [High Half-Elf](https://bg3.wiki/wiki/High_Half-Elf)

(*Character level* is the sum of all class levels for a multi-classed character.)

Granted by feats: [Magic Initiate: Bard](https://bg3.wiki/wiki/Magic_Initiate:_Bard), [Magic Initiate: Cleric](https://bg3.wiki/wiki/Magic_Initiate:_Cleric), [Magic Initiate: Sorcerer](https://bg3.wiki/wiki/Magic_Initiate:_Sorcerer), and [Magic Initiate: Wizard](https://bg3.wiki/wiki/Magic_Initiate:_Wizard)

Granted by items:

- [Guiding Light](https://bg3.wiki/wiki/Guiding_Light)

Other ways to learn:

- There are no scrolls available for [wizards](https://bg3.wiki/wiki/Wizard) to [transcribe](https://bg3.wiki/wiki/Transcribing_scrolls) to their spellbooks.

## Notes

- When cast on a non-ally creature, a [Dexterity](https://bg3.wiki/wiki/Dexterity) saving throw with a DC equal to the caster's [spell save DC](https://bg3.wiki/wiki/Spell_save_DC) is rolled and the [Light](https://bg3.wiki/wiki/Light_(condition)) condition is applied if the creature fails this saving throw.
- This spell grants the full Until Long Rest condition duration only when cast on a character. Objects like scenery or items lit up while on the ground receive a 20 turn condition duration instead.
  - When cast on a character, it applies the effect to their *active weapon*.
- Characters whose Armour Set Visibility setting is set to "Camp" only shed light if they are actively making an attack (since in this mode, the active weapon is not visible when stowed). However, the spell is still active and switching the setting back to Default causes the light to appear again.
- Light has two incantations: **Fiat Lux**, Latin for *"let there be light"*, and **Sol Invictus**, Latin for *"unconquered sun"*.
- Light cannot penetrate [Darkness](https://bg3.wiki/wiki/Darkness).

## Bugs

- Light applied to a weapon that was previously equipped does not lose the condition during a long rest if the weapon is not equipped by or stored in the inventory of a character.
  - The Light condition is unique per caster, and can be removed from an affected weapon by having the original caster apply Light on another object. Light may also be overwritten by another caster, who then applies Light on another object.
