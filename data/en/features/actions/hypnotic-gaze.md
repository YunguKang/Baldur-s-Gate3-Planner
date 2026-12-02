---
id: hypnotic-gaze
title_en: Hypnotic Gaze
section: features/actions
source_url: https://bg3.wiki/wiki/Hypnotic_Gaze
source_revision: 419638
source_lastmod: '2026-11-28T13:25:08Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Wisdom saving throws
- Actions
uids:
- Target_HypnoticGaze
properties:
  Cost: Action
  Details:
  - WIS Save (Spell save DC)
  - 'Melee: 1.5 m (5 ft)'
  - 'Recharge: Long rest'
---

# Hypnotic Gaze

**Hypnotic Gaze** is an [Enchantment School](../../classes/subclasses/enchantment-school.md) wizard class action which hypnotises a creature, rendering it entirely incapacitated for a brief period. Additional actions can be spent to maintain this effect.

## Description

[Charm](../../conditions/charmed.md) and [Incapacitates](../../conditions/incapacitated-condition.md) a creature. It cannot attack you. It cannot act.

You can [Maintain Hypnotic Gaze](https://bg3.wiki/wiki/Maintain_Hypnotic_Gaze) your Hypnotic Gaze each turn to extend its duration.

The condition ends upon taking damage.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Melee: 1.5 m (5 ft)
  - Recharge: [Long rest](../../core-rules/resting.md)

## Technical details

UID

`Target_HypnoticGaze`

Spell flags

[IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Grants:

- [Maintain Hypnotic Gaze](https://bg3.wiki/wiki/Maintain_Hypnotic_Gaze)

## Condition: Hypnotic Gaze

**[Hypnotic Gaze](https://bg3.wiki/wiki/Hypnotic_Gaze_(condition))**

Duration: 2 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Can't move or take actions, bonus actions, or reactions.
- Spellcaster has [Advantage](../../core-rules/advantage.md) on [Ability Checks](../../core-rules/abilities.md) in dialogue.
- Removed upon taking damage.
- Duration can be extended with [Maintain Hypnotic Gaze](https://bg3.wiki/wiki/Maintain_Hypnotic_Gaze)

## How to learn

Classes:

- Class level 2: [Enchantment School](../../classes/subclasses/enchantment-school.md)

## Notes

- This action does not count as a spell and cannot be used with [Split Enchantment](../passive/split-enchantment.md).
- Only the initial application of this effect has a saving throw. [Maintain Hypnotic Gaze](https://bg3.wiki/wiki/Maintain_Hypnotic_Gaze) will extend the duration without requiring additional saving throws.
- Under certain conditions, this action does not break [Sanctuary](../../spells/level-1/sanctuary.md), such as being out of combat or being [Invisible](../../conditions/invisible.md), though it will end invisibility. This can allow an enchantment wizard to use hypnotic gaze much more safely than otherwise.
