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

When you deal [Psychic](../../core-rules/damage-types/psychic.md) damage, you also inflict [Mental Fatigue](../../conditions/mental-fatigue.md) for 2 turns.

## Technical details

UID

`MAG_Psychic_MentalFatigue_Gloves_Passive`

Stats functor context: `OnDamage`

## Condition: Mental Fatigue

**[Mental Fatigue](../../conditions/mental-fatigue.md)**

Duration: 2 turns

- Affected entity has a -1 penalty to [Wisdom](../../core-rules/abilities/wisdom.md), [Intelligence](../../core-rules/abilities/intelligence.md) and [Charisma](../../core-rules/abilities/charisma.md) [saving throws](../../core-rules/saving-throws.md) for every turn remaining.
- When it fails a Wisdom, Intelligence, or Charisma saving throw while having 5 or more turns of this condition remaining, the entity takes 1d4 [Psychic](../../core-rules/damage-types/psychic.md)[DRS](../../core-rules/damage-mechanics.md) damage and is no longer mentally fatigued.
- Mental Fatigue has a maximum Duration: 7 turns.

## How to learn

Granted by the equipment:

- [Braindrain Gloves](../../equipment/handwear/braindrain-gloves.md)

## Notes

- In [Honour mode](../../core-rules/difficulty.md), the [Psychic](../../core-rules/damage-types/psychic.md) damage from [Flurry of Moths: Attack](../actions/flurry-of-moths-attack.md) does not trigger Mental Interference. However, the separate psychic damage from [Prey's Scent](preys-scent-swarmkeeper.md) against a marked target *does* trigger it. Both damage instances apply Mental Fatigue outside of the Honour mode ruleset.
