---
id: intimidating-presence
title_en: Intimidating Presence
section: features/actions
source_url: https://bg3.wiki/wiki/Intimidating_Presence
source_revision: 446706
source_lastmod: '2026-11-28T13:24:18Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Wisdom saving throws
- Actions
- Bugs
uids:
- Target_IntimidatingPresence
properties:
  Cost: Action
  Details:
  - WIS Save (Spell save DC)
  - 'Range: 9 m (30 ft)'
---

# Intimidating Presence

**Intimidating Presence** is a [Berserker](../../classes/subclasses/berserker.md) barbarian class action. This ability allows the barbarian instil fear into a enemy.

## Description

Menace an enemy and instil a terrible [Fear](../../conditions/fearful.md) within them.

You can use [Maintain Intimidating Presence](https://bg3.wiki/wiki/Maintain_Intimidating_Presence) to prolong the target's fear.

If the target resists this effect, it can't be targeted again until it Long Rests.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: 9 m (30 ft)

## Technical details

UID

`Target_IntimidatingPresence`

Spell flags

[IgnoreSilence](https://bg3.wiki/wiki/IgnoreSilence_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag))

## Grants:

- [Maintain Intimidating Presence](https://bg3.wiki/wiki/Maintain_Intimidating_Presence)

## Condition: Fearful (Intimidating Presence)

**[Fearful](https://bg3.wiki/wiki/Fearful_(Intimidating_Presence))**

Duration: 2 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Has [Disadvantage](../../core-rules/advantage.md) on [Ability Checks](../../core-rules/abilities.md) and [Attack Rolls](../../core-rules/attacks.md).
- Must run from the source of its fear and cannot take any additional actions.
- Targets can make a [Saving Throw](../../core-rules/saving-throws.md) to shake off this effect if they end their turn out of sight from their source of fear.

## How to learn

Classes:

- Class level 10: [Berserker](../../classes/subclasses/berserker.md)

## Notes

- Only the initial application of this effect has a saving throw. [Maintain Intimidating Presence](https://bg3.wiki/wiki/Maintain_Intimidating_Presence) extends the duration without involving additional saving throws.

## Bugs

- This ability is not affected by effects providing Fearful saves advantage (e.g., [Countercharm](countercharm.md)) or disadvantage (e.g., [Shield of the Undevout](https://bg3.wiki/wiki/Shield_of_the_Undevout)).
