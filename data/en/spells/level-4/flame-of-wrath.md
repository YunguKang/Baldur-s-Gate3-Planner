---
id: flame-of-wrath
title_en: Flame of Wrath
section: spells/level-4
source_url: https://bg3.wiki/wiki/Flame_of_Wrath
source_revision: 365791
source_lastmod: '2026-11-28T13:23:58Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells that last until long rest
- Spells
- Level 4 Spells
- Evocation spells
- Actions
- Unique Spells
uids:
- Shout_MAG_TheChromatic_FireAttunement
properties:
  Cost: Action
  Details:
  - 'Range: Self'
  - 'Recharge: Short rest'
---

# Flame of Wrath

**Flame of Wrath** is a [level 4 evocation spell](../spells.md). It is a variant of [Kereska's Favour](kereskas-favour.md) that allows its caster to imbue themselves with the power of fire and unlock resistances and spells associated with it. It is granted by [Markoheshkir](../../equipment/weapons/markoheshkir.md).

## Description

Embrace Kereska's flame to gain [resistance](../../core-rules/resistances.md) to [Fire](../../core-rules/damage-types/fire.md) damage. Your fire spells deal additional [Fire](../../core-rules/damage-types/fire.md) damage equal to your [proficiency bonus](../../core-rules/proficiency.md).

When you deal spell damage, gain 2 turns*[See Notes]* of [Heat](../../conditions/heat.md). While attuned to Kereska's flame you can cast [Fireball](../level-3/fireball.md) and [Wall of Fire](wall-of-fire.md) once each per [short rest](../../core-rules/resting.md).

- **[Fireball](../level-3/fireball.md) (Action)**: Cast as a level 3 spell (Recharge: [Short rest](../../core-rules/resting.md).)

- **[Wall of Fire](wall-of-fire.md) (Action)**: Cast as a level 5 spell (Recharge: [Short rest](../../core-rules/resting.md).)

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - Range: Self
  - Recharge: [Short rest](../../core-rules/resting.md)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Shout_MAG_TheChromatic_FireAttunement`

Spell flags

[HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Condition: Gripped by Kereska's Flame

**[Gripped by Kereska's Flame](../../conditions/gripped-by-kereskas-flame.md)**

Duration: Until [long rest](../../core-rules/resting.md)

- Affected entity has [resistance](../../core-rules/resistances.md) to [Fire](../../core-rules/damage-types/fire.md) damage.
- Its fire spells deal additional damage equal to its [proficiency bonus](../../core-rules/proficiency.md).
- When it deals spell damage, it gains 2 turns of [Heat](../../conditions/heat.md).
- While attuned to Kereska's flame, it can cast [Fireball](../level-3/fireball.md) at 3rd level and [Wall of Fire](wall-of-fire.md) at 5th level once per short rest.

## How to learn

Granted by items:

- [Markoheshkir](../../equipment/weapons/markoheshkir.md)

This spell is a variation of:<br>[Kereska's Favour](kereskas-favour.md)

## Notes

- The in-game tooltip says this effect grants 1 turn of Heat, but it actually grants 2 turns.
- This interacts a bit poorly with [Elemental Adept: Fire](../../features/passive/elemental-adept-fire.md). Heat counts as your own fire damage, and thus its self-damage ignores the resistance granted by this effect.
