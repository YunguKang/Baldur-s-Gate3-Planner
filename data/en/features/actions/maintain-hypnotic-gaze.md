---
id: maintain-hypnotic-gaze
title_en: Maintain Hypnotic Gaze
section: features/actions
source_url: https://bg3.wiki/wiki/Maintain_Hypnotic_Gaze
source_revision: 420746
source_lastmod: '2026-11-28T13:25:26Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
uids:
- Target_HypnoticGaze_Maintain
properties:
  Cost: Action
  Details:
  - 'Melee: 1.5 m (5 ft)'
  - 'Targets: Creature affected by Hypnotic Gaze'
---

# Maintain Hypnotic Gaze

**Maintain Hypnotic Gaze** is an [Enchantment School](../../classes/subclasses/enchantment-school.md) wizard class action which extends the effect of [Hypnotic Gaze](hypnotic-gaze.md) on an creature already hypnotised.

## Description

Maintain your [Hypnotic Gaze](hypnotic-gaze.md) to extend its duration.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - Melee: 1.5 m (5 ft)
  - Targets: Creature affected by [Hypnotic Gaze](../../conditions/hypnotic-gaze-condition.md)

## Technical details

UID

`Target_HypnoticGaze_Maintain`

Spell flags

[IsMelee](../../spells/technical/ismelee-spell-flag.md), [Temporary](../../spells/technical/temporary-spell-flag.md)

## Condition: Hypnotic Gaze

**[Hypnotic Gaze](../../conditions/hypnotic-gaze-condition.md)**

Duration: 2 turns

- Can't move or take actions, bonus actions, or reactions.
- Spellcaster has [Advantage](../../core-rules/advantage.md) on [Ability Checks](../../core-rules/abilities.md) in dialogue.
- Removed upon taking damage.
- Duration can be extended with Maintain Hypnotic Gaze

## How to learn

Granted by spells:

- [Hypnotic Gaze](hypnotic-gaze.md)

## Notes

- Extending the gaze resets its duration to 2 turns. It does not add 2 additional turns of the effect.
- Unlike the initial use of [Hypnotic Gaze](hypnotic-gaze.md), this action does not involve a saving throw.
