---
id: shield-blow
title_en: Shield Blow
section: features/actions
source_url: https://bg3.wiki/wiki/Shield_Blow
source_revision: 406487
source_lastmod: '2026-11-28T13:28:15Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spell pages without how-to-learn
- Class actions
- Strength saving throws
- Reactions
- Bugs
uids:
- Target_ShieldBlow_Riposte
properties:
  Cost: Reaction
  Details:
  - STR Save (Spell save DC)
  - 'Melee: 1.5 m (5 ft)'
---

# Shield Blow

**Shield Blow** is a class action triggered by [Shield Bash](../passive/shield-bash.md) on many [Shields](../../equipment/other/shields-equipment.md) that allows the wearer to strike back with the shield when hit by a melee attack, possibly knocking the attacker [Prone](../../conditions/prone.md).

## Description

When struck by a melee attack, your attacker must succeed a Dexterity [Saving Throw](../../core-rules/saving-throws.md) or fall [Prone](../../conditions/prone.md).

## Properties

- **Cost**: [Reaction](../../core-rules/resources.md)
- **Details**
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Melee: 1.5 m (5 ft)

## Technical details

UID

`Target_ShieldBlow_Riposte`

Spell flags

IsDefaultWeaponAction, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 1 turn

[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

*(Information not yet added.)*

## Notes

- As the saving throw to apply [Prone](../../conditions/prone.md) use the wielder's [spell save DC](../../core-rules/dice-rolls.md), Shield Blow is more effective on casters than it is on martial characters.

## Bugs

- The in-game description of this ability states it requires a Dexterity saving throw, but it actually is a Strength saving throw.
