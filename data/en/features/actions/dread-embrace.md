---
id: dread-embrace
title_en: Dread Embrace
section: features/actions
source_url: https://bg3.wiki/wiki/Dread_Embrace
source_revision: 448962
source_lastmod: '2026-11-28T13:28:23Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Wisdom saving throws
- Bonus actions
uids:
- Target_LOW_UnholyAssassin_HoldPerson
properties:
  Cost: Bonus Action
  Details:
  - WIS Save (Spell save DC)
  - 'Range: 9 m (30 ft)'
---

# Dread Embrace

**Dread Embrace** is a class action used by [Mitchia](../../creatures/mitchia.md) which paralyses enemies very briefly. This sets up Mitchia to unleash a guaranteed critical hit [Sneak Attack (Melee)](sneak-attack-melee.md) on the same turn.

## Description

Hold a humanoid enemy still. They can't move, act, or react. Attacks from within 3 m (10 ft) are always [Critical Hits](../../core-rules/critical-hit.md).

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: 9 m (30 ft)

## Technical details

UID

`Target_LOW_UnholyAssassin_HoldPerson`

Spell flags

[HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Hold Person

**[Hold Person](../../conditions/hold-person-condition.md)**

Duration: 1 turn

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Affected entity can't [Move](../../core-rules/resources.md) or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md).
- Attacks against the entity automatically succeed their [Attack Roll](../../core-rules/attacks.md).
- Attacks against the entity are always [Critical Hits](../../core-rules/critical-hit.md) if the attacker is within Range: 3 m (10 ft).
- Affected entity automatically fails all [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- At the end of each turn, the affected entity makes a [Wisdom](../../core-rules/abilities/wisdom.md) [Saving Throw](../../core-rules/saving-throws.md). On a successful save, the condition is removed.

## How to learn

Used by creatures: [Mitchia](../../creatures/mitchia.md)

## Notes

- If target fails the saving throw, Mitchia can immediately follow up with a devastating, guaranteed critical hit [Sneak Attack (Melee)](sneak-attack-melee.md) dealing 12d6 [Piercing](../../core-rules/damage-types/piercing.md) extra damage, which is further doubled due to [Aura of Murder](../passive/aura-of-murder-passive-feature.md). In total, this will deal an average of 106 [Piercing](../../core-rules/damage-types/piercing.md) damage.
