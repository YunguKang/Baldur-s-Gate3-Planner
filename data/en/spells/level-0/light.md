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

> For the weapon property, see [Light (weapon property)](../../equipment/weapon-properties/light-weapon-property.md).

**Light** is a [cantrip (Evocation)](../spells.md). It makes an object shed light in a small area.

## Description

Infuse an object with an aura of light.

Only affects one target at a time.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**: Melee: 1.5 m (5 ft)

## Technical details

UID

`Target_Light`

Spell flags

[HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Light

**[Light](../../conditions/light-condition.md)**

Duration: Until [long rest](../../core-rules/resting.md)

- This object has an aura of light with a radius of 7.5 m (25 ft).

## How to learn

Classes:

- Class level 1: [Bard](../../classes/bard.md), [Cleric](../../classes/cleric.md), [Light Domain](../../classes/subclasses/light-domain.md) (Domain Spell), [Sorcerer](../../classes/sorcerer.md), and [Wizard](../../classes/wizard.md)
- Class level 3: [Arcane Archer](../../classes/subclasses/arcane-archer.md), [Arcane Trickster](../../classes/subclasses/arcane-trickster.md), and [Eldritch Knight](../../classes/subclasses/eldritch-knight.md)

Races:

- Character level 1: [High Elf](../../races/elf.md) and [High Half-Elf](../../races/half-elf.md)

(*Character level* is the sum of all class levels for a multi-classed character.)

Granted by feats: [Magic Initiate: Bard](../../features/passive/magic-initiate-bard.md), [Magic Initiate: Cleric](../../features/passive/magic-initiate-cleric.md), [Magic Initiate: Sorcerer](../../features/passive/magic-initiate-sorcerer.md), and [Magic Initiate: Wizard](../../features/passive/magic-initiate-wizard.md)

Granted by items:

- [Guiding Light](../../equipment/rings/guiding-light.md)

Other ways to learn:

- There are no scrolls available for [wizards](../../classes/wizard.md) to [transcribe](../../core-rules/transcribing-scrolls.md) to their spellbooks.

## Notes

- When cast on a non-ally creature, a [Dexterity](../../core-rules/abilities/dexterity.md) saving throw with a DC equal to the caster's [spell save DC](../../core-rules/dice-rolls.md) is rolled and the [Light](../../conditions/light-condition.md) condition is applied if the creature fails this saving throw.
- This spell grants the full Until Long Rest condition duration only when cast on a character. Objects like scenery or items lit up while on the ground receive a 20 turn condition duration instead.
  - When cast on a character, it applies the effect to their *active weapon*.
- Characters whose Armour Set Visibility setting is set to "Camp" only shed light if they are actively making an attack (since in this mode, the active weapon is not visible when stowed). However, the spell is still active and switching the setting back to Default causes the light to appear again.
- Light has two incantations: **Fiat Lux**, Latin for *"let there be light"*, and **Sol Invictus**, Latin for *"unconquered sun"*.
- Light cannot penetrate [Darkness](../level-2/darkness.md).

## Bugs

- Light applied to a weapon that was previously equipped does not lose the condition during a long rest if the weapon is not equipped by or stored in the inventory of a character.
  - The Light condition is unique per caster, and can be removed from an affected weapon by having the original caster apply Light on another object. Light may also be overwritten by another caster, who then applies Light on another object.
