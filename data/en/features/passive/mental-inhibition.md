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

When a foe fails a [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) against one of your spells or actions, they gain [Mental Fatigue](https://bg3.wiki/wiki/Mental_Fatigue) for 2 turns.

## Technical details

UID

`MAG_Psychic_MentalFatigue_Ring_Passive`

Stats functor context: `OnAttack`

## Condition: Mental Fatigue

**[Mental Fatigue](https://bg3.wiki/wiki/Mental_Fatigue)**

Duration: 2 turns

- Affected entity has a -1 penalty to [Wisdom](https://bg3.wiki/wiki/Wisdom), [Intelligence](https://bg3.wiki/wiki/Intelligence) and [Charisma](https://bg3.wiki/wiki/Charisma) [saving throws](https://bg3.wiki/wiki/Saving_throws) for every turn remaining.
- When it fails a Wisdom, Intelligence, or Charisma saving throw while having 5 or more turns of this condition remaining, the entity takes 1d4 [Psychic](https://bg3.wiki/wiki/Psychic)[DRS](https://bg3.wiki/wiki/Damage_rider_as_source) damage and is no longer mentally fatigued.
- Mental Fatigue has a maximum Duration: 7 turns.

## How to learn

Granted by the equipment:

- [Ring of Mental Inhibition](https://bg3.wiki/wiki/Ring_of_Mental_Inhibition)

## Notes

- [Mental Fatigue](https://bg3.wiki/wiki/Mental_Fatigue) is not applied on saving throws made to shake off an *effect*. For example, if a creature is under the effect of [Hold Person](https://bg3.wiki/wiki/Hold_Person), it makes a Wisdom saving throw at the end of each turn to end the *effect*. Failing that saving throw does *not* apply Mental Fatigue.
- As of Patch 2 Hotfix 5, the condition is not applied to failed saves from weapon passive effects, coatings, clouds, or wall spells, such as [Cloudkill](https://bg3.wiki/wiki/Cloudkill), [Stinking Cloud](https://bg3.wiki/wiki/Stinking_Cloud), or [Wall of Fire](https://bg3.wiki/wiki/Wall_of_Fire). In these cases, the saving throw appears to be against the *area of effect* instead of the caster.[*verify*]

## Bugs

- Despite the description, Mental Inhibition also applies to allies.
