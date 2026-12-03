---
id: see-invisibility-class-action
title_en: See Invisibility (class action)
section: features/actions
source_url: https://bg3.wiki/wiki/See_Invisibility_(class_action)
source_revision: 439647
source_lastmod: '2026-11-28T13:25:26Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Actions
uids:
- Shout_SeeInvisibility_TrainedEye
properties:
  Cost: Action
  Details:
  - DEX Save (Spell save DC)
  - 'Range: Self'
  - 'AoE: 9 m (30 ft) Radius'
  - 'Recharge: Short rest'
---

# See Invisibility (class action)

> This article is about the Illusion wizard class action. For other uses, see [See Invisibility (disambiguation)](../../disambiguation/see-invisibility-disambiguation.md).

**See Invisibility** is an [Illusion School](../../classes/subclasses/illusion-school.md) wizard class action granted at level 6. It lets these wizards see nearby invisible creatures and objects until [Long Rest](../../core-rules/resting.md). The effect is equivalent to the spell [See Invisibility](../../spells/level-2/see-invisibility.md).

## Description

Glimpse [Invisible](../../conditions/invisible.md) creatures, and possibly reveal them to others.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: Self
  - AoE: 9 m (30 ft) Radius
  - Recharge: [Short rest](../../core-rules/resting.md)

## Technical details

UID

`Shout_SeeInvisibility_TrainedEye`

Spell flags

[HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../../spells/technical/hasverbalcomponent-spell-flag.md)

## Condition: See Invisibility

**[See Invisibility](../../conditions/see-invisibility-condition.md)**

Duration: Until [long rest](../../core-rules/resting.md)

- Can see [Invisible](../../conditions/invisible.md) creatures within 9 m (30 ft).
- Creatures must succeed a [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throw](../../core-rules/saving-throws.md) or lose their Invisibility.

## Condition: Revealed

**[Revealed](../../conditions/revealed.md)**

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

Affected entity lost its [Invisibility](../../conditions/invisible.md) due to the effects of [See Invisibility](../../conditions/see-invisibility-condition.md).

## How to learn

Classes:

- Class level 6: [Illusion School](../../classes/subclasses/illusion-school.md)

## Notes

- Invisible enemies within the radius make a [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throw](../../core-rules/saving-throws.md) or become [Revealed](../../conditions/revealed.md). Invisible objects are revealed without a roll.
