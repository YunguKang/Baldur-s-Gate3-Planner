---
id: mental-interference
title_en: Mental Interference
section: features/passive
source_url: https://bg3.wiki/wiki/Mental_Interference
source_revision: 449197
source_lastmod: '2026-11-28T13:26:06Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Passive item features
- Passive features
uids:
- MAG_Psychic_MentalFatigue_Gloves_Passive
---

# Mental Interference

**Mental Interference** is a passive feature that tires out the user's targets when dealing psychic damage to them.

## Description

When you deal [Psychic](https://bg3.wiki/wiki/Psychic) damage, you also inflict [Mental Fatigue](https://bg3.wiki/wiki/Mental_Fatigue) for 2 turns.

## Technical details

UID

`MAG_Psychic_MentalFatigue_Gloves_Passive`

Stats functor context: `OnDamage`

## Condition: Mental Fatigue

**[Mental Fatigue](https://bg3.wiki/wiki/Mental_Fatigue)**

Duration: 2 turns

- Affected entity has a -1 penalty to [Wisdom](https://bg3.wiki/wiki/Wisdom), [Intelligence](https://bg3.wiki/wiki/Intelligence) and [Charisma](https://bg3.wiki/wiki/Charisma) [saving throws](https://bg3.wiki/wiki/Saving_throws) for every turn remaining.
- When it fails a Wisdom, Intelligence, or Charisma saving throw while having 5 or more turns of this condition remaining, the entity takes 1d4 [Psychic](https://bg3.wiki/wiki/Psychic)[DRS](https://bg3.wiki/wiki/Damage_rider_as_source) damage and is no longer mentally fatigued.
- Mental Fatigue has a maximum Duration: 7 turns.

## How to learn

Granted by the equipment:

- [Braindrain Gloves](https://bg3.wiki/wiki/Braindrain_Gloves)

## Notes

- In [Honour mode](https://bg3.wiki/wiki/Honour_mode), the [Psychic](https://bg3.wiki/wiki/Psychic) damage from [Flurry of Moths: Attack](https://bg3.wiki/wiki/Flurry_of_Moths:_Attack) does not trigger Mental Interference. However, the separate psychic damage from [Prey's Scent](https://bg3.wiki/wiki/Prey%27s_Scent_(Swarmkeeper)) against a marked target *does* trigger it. Both damage instances apply Mental Fatigue outside of the Honour mode ruleset.
