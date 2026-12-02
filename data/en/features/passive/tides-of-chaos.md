---
id: tides-of-chaos
title_en: Tides of Chaos
section: features/passive
source_url: https://bg3.wiki/wiki/Tides_of_Chaos
source_revision: 441517
source_lastmod: '2026-11-28T13:26:51Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Bugs
- Class features
- Passive features
- Toggleable passive features
uids:
- TidesOfChaos
- TidesOfChaos_Unlock
- Interrupt_TidesOfChaos
properties:
  _: Toggleable
---

# Tides of Chaos

**Tides of Chaos** is a [Wild Magic](../../classes/subclasses/wild-magic-sorcerer-subclass.md) sorcerer toggleable passive feature/reaction which grants [Advantage](../../core-rules/advantage.md) on the sorcerer's next ability check. After this feature is triggered, the next spell cast has a 50% chance of a creating a Wild Magic surge instead of the normal 5%.

## Description

Activate to gain [Advantage](../../core-rules/advantage.md) on your next [Attack Roll](../../core-rules/attacks.md), [Ability Check](../../core-rules/abilities.md), or [Saving Throw](../../core-rules/saving-throws.md).

Increased chance of [Wild Magic](wild-magic-passive-feature.md) surge afterwards.

## Properties

- **Details**

- Toggleable

## Technical details

UIDs

`TidesOfChaos`

The main passive

`TidesOfChaos_Unlock`

A hidden passive that unlocks the reaction

Property flags: Highlighted, IsToggled, ToggledDefaultAddToHotbar

Enabled context: `OnAbilityCheck`, `OnLongRest`, `OnShortRest`, `OnStatusApplied`

Stats functor context: `OnAbilityCheck`

## Reaction: Tides of Chaos

Tides of Chaos (Tides of Chaos Charge)

Gain [Advantage](../../core-rules/advantage.md) on your next [Attack Roll](../../core-rules/attacks.md), [Ability Check](../../core-rules/abilities.md), or [Saving Throw](../../core-rules/saving-throws.md). Increased chance of [Wild Magic](wild-magic-passive-feature.md) surge afterwards.

- Ask
- UID `Interrupt_TidesOfChaos`

## Condition: Tides of Chaos

**[Tides of Chaos](https://bg3.wiki/wiki/Tides_of_Chaos_(condition))**

Duration: Until [long rest](../../core-rules/resting.md)

- Increased chance of [Wild Magic](wild-magic-passive-feature.md) surge (to 50%).
- Lost immediately after casting a Level 1 or higher Spell and rolling a [Wild Magic](wild-magic-passive-feature.md) Check.

## How to learn

Classes:

- Class level 1: [Wild Magic (sorcerer subclass)](../../classes/subclasses/wild-magic-sorcerer-subclass.md)

## Notes

- Wild Magic Sorcerers receive 1 [Tides of Chaos Charge](../other/tides-of-chaos-charge.md) which is replenished on every [Short Rest](../../core-rules/resting.md) or [Long Rest](../../core-rules/resting.md).
- Normally, a d20 is rolled each time a levelled spell is cast. If the result is 20, a Surge is triggered. Tides of Chaos reduces the [Difficulty Class](../../core-rules/dice-rolls.md) (DC) to 11 (i.e., a 50% chance).
- Although it is triggered as a [reaction](../../core-rules/resources.md), it does not consume a [Reaction](../../core-rules/resources.md) resource.
- [Ring of Feywild Sparks](../../equipment/rings/ring-of-feywild-sparks.md) makes the chance for the wild magic surge 100%.

## Bugs

- Tides of Chaos grants a toggleable passive of the same name that provides Advantage on the character's next Ability Check. When first acquired, the passive defaults to "off" and cannot be toggled "on" until the character completes a short or long rest, makes an ability check, or receives a condition.
- Tides of Chaos does not appear as an option in the "Add Bonus" menu for rolls made via dialogue options when the passive was enabled prior to the dialogue starting.

## Brief preview

Activate to gain [Advantage](../../core-rules/advantage.md) on your next [Attack Roll](../../core-rules/attacks.md), [Ability Check](../../core-rules/abilities.md), or [Saving Throw](../../core-rules/saving-throws.md). Increase change of [Wild Magic](wild-magic-passive-feature.md) surge after.
