---
id: greasy-discharge
title_en: Greasy Discharge
section: features/actions
source_url: https://bg3.wiki/wiki/Greasy_Discharge
source_revision: 288830
source_lastmod: '2026-11-28T13:28:48Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Actions
uids:
- Zone_LOW_GreaseWizard_Mephit_Breath
properties:
  Cost: Action
  Details:
  - DEX Save (Spell save DC)
  - 'AoE: 5 m (17 ft) Cone'
  - 'Recharge: Per turn'
---

# Greasy Discharge

**Greasy Discharge** is a [Grease Mephit](../../creatures/grease-mephit.md) action. Grease Mephits use this ability to vomit grease at all enemies in a cone.

## Description

Belch flammable grease at a target to knock it [Prone](../../conditions/prone.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - AoE: 5 m (17 ft) Cone
  - Recharge: Per turn

## Technical details

UID

`Zone_LOW_GreaseWizard_Mephit_Breath`

Spell flags

[CanAreaDamageEvade](../../spells/technical/canareadamageevade-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 1 turn

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Used by creatures: [Grease Mephit](../../creatures/grease-mephit.md)
