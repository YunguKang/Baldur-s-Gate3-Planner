---
id: mental-inhibition
title_en: Mental Inhibition
section: features/passive
source_url: https://bg3.wiki/wiki/Mental_Inhibition
source_revision: 432842
source_lastmod: '2026-11-28T13:22:52Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Psychic_MentalFatigue_Ring_Passive
---

# Mental Inhibition

**Mental Inhibition** is a passive feature that tires out a mind targeted by the ring's wearer.

## Description

When a foe fails a [Saving Throw](../../core-rules/saving-throws.md) against one of your spells or actions, they gain [Mental Fatigue](../../conditions/mental-fatigue.md) for 2 turns.

## Technical details

UID

`MAG_Psychic_MentalFatigue_Ring_Passive`

Stats functor context: `OnAttack`

## Condition: Mental Fatigue

**[Mental Fatigue](../../conditions/mental-fatigue.md)**

Duration: 2 turns

- Affected entity has a -1 penalty to [Wisdom](../../core-rules/abilities/wisdom.md), [Intelligence](../../core-rules/abilities/intelligence.md) and [Charisma](../../core-rules/abilities/charisma.md) [saving throws](../../core-rules/saving-throws.md) for every turn remaining.
- When it fails a Wisdom, Intelligence, or Charisma saving throw while having 5 or more turns of this condition remaining, the entity takes 1d4 [Psychic](../../core-rules/damage-types/psychic.md)[DRS](../../core-rules/damage-mechanics.md) damage and is no longer mentally fatigued.
- Mental Fatigue has a maximum Duration: 7 turns.

## How to learn

Granted by the equipment:

- [Ring of Mental Inhibition](../../equipment/rings/ring-of-mental-inhibition.md)

## Notes

- [Mental Fatigue](../../conditions/mental-fatigue.md) is not applied on saving throws made to shake off an *effect*. For example, if a creature is under the effect of [Hold Person](../../spells/level-2/hold-person.md), it makes a Wisdom saving throw at the end of each turn to end the *effect*. Failing that saving throw does *not* apply Mental Fatigue.
- As of Patch 2 Hotfix 5, the condition is not applied to failed saves from weapon passive effects, coatings, clouds, or wall spells, such as [Cloudkill](../../spells/level-5/cloudkill.md), [Stinking Cloud](../../spells/level-3/stinking-cloud.md), or [Wall of Fire](../../spells/level-4/wall-of-fire.md). In these cases, the saving throw appears to be against the *area of effect* instead of the caster.[*verify*]

## Bugs

- Despite the description, Mental Inhibition also applies to allies.
