---
id: clench-of-the-north-wind
title_en: Clench of the North Wind
section: features/actions
source_url: https://bg3.wiki/wiki/Clench_of_the_North_Wind
source_revision: 374434
source_lastmod: '2026-11-28T13:23:57Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Wisdom saving throws
- Actions
- Ki actions
- Bugs
uids:
- Target_HoldPerson_Monk
properties:
  Cost: Action + 3 Ki Points
  Details:
  - WIS Save
  - 'Range: 18 m (60 ft)'
  - Concentration
---

# Clench of the North Wind

**Clench of the North Wind** is an action that allows a [Way of the Four Elements](../../classes/subclasses/way-of-the-four-elements.md) monk to cast their equivalent of [Hold Person](../../spells/level-2/hold-person.md) by expending [Ki Points](../other/ki-point.md) instead of spell slots.

## Description

Hold a [humanoid](../../races/humanoid.md) enemy still. They can't move, act or react. Attacks from within 3 m (10 ft) are always [critical hits](../../core-rules/critical-hit.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + 3 [Ki Points](../other/ki-point.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md)
  - Range: 18 m (60 ft)
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

At level 9, hold up to 2 humanoids.

## Technical details

UID

`Target_HoldPerson_Monk`

Spell flags

[HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../../spells/technical/hasverbalcomponent-spell-flag.md), [IsConcentration](../../spells/technical/isconcentration-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Hold Person

**[Hold Person](../../conditions/hold-person-condition.md)**

Duration: 10 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Affected entity can't [Move](../../core-rules/resources.md) or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md).
- Attacks against the entity automatically succeed their [Attack Roll](../../core-rules/attacks.md).
- Attacks against the entity are always [Critical Hits](../../core-rules/critical-hit.md) if the attacker is within Range: 3 m (10 ft).
- Affected entity automatically fails all [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- At the end of each turn, the affected entity makes a [Wisdom](../../core-rules/abilities/wisdom.md) [Saving Throw](../../core-rules/saving-throws.md). On a successful save, the condition is removed.

## How to learn

Classes:

- Class level 6: [Way of the Four Elements](../../classes/subclasses/way-of-the-four-elements.md)

## Notes

- Unlike with an upcast [Hold Person](../../spells/level-2/hold-person.md), the targets of a level 9 Clench of the North Wind do not need to be distinct. This means a single target can be chosen twice, forcing it to make two initial saves. However, on subsequent turns, it will only need to succeed one saving throw to remove the [Hold Person](../../conditions/hold-person-condition.md) effect since multiple instances of this effect do not stack.

## Bugs

- Unlike other Way of the Four Elements actions, this still retains its `HasVerbalComponent` SpellFlag from its parent spell Hold Person and thus cannot be used while [Silenced](../../conditions/silenced.md).
