---
id: mental-fatigue
title_en: Mental Fatigue
section: conditions
source_url: https://bg3.wiki/wiki/Mental_Fatigue
source_revision: 447051
source_lastmod: '2026-11-28T13:54:31Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- No stack priority (temp)
- Damage Rider As Source
- Has stack type
- Has status properties
- Bugs
- Conditions
uids:
- MAG_PSYCHIC_MENTAL_FATIGUE
- MAG_PSYCHIC_MENTAL_FATIGUE
---

# Mental Fatigue

**Mental Fatigue**

- Affected entity has a -1 penalty to [Wisdom](https://bg3.wiki/wiki/Wisdom), [Intelligence](https://bg3.wiki/wiki/Intelligence) and [Charisma](https://bg3.wiki/wiki/Charisma) [saving throws](https://bg3.wiki/wiki/Saving_throws) for every turn remaining.
- When it fails a Wisdom, Intelligence, or Charisma saving throw while having 5 or more turns of this condition remaining, the entity takes 1d4 [Psychic](https://bg3.wiki/wiki/Psychic)[DRS](https://bg3.wiki/wiki/Damage_rider_as_source) damage and is no longer mentally fatigued.
- Mental Fatigue has a maximum Duration: 7 turns.

## Technical details

UID

`MAG_PSYCHIC_MENTAL_FATIGUE`

[Stack ID](https://bg3.wiki/wiki/Stack_ID): `MAG_PSYCHIC_MENTAL_FATIGUE`

[If already applied](https://bg3.wiki/wiki/Conditions#Stack_type): add to duration

[More properties](https://bg3.wiki/wiki/Status_properties): [MultiplyEffectsByDuration](https://bg3.wiki/wiki/Status_properties/MultiplyEffectsByDuration)

## Notes

- The damage from Mental Fatigue is listed in the combat log as "Psychic Discharge".

## Bugs

- Despite the tooltip, Mental Fatigue can be stacked up to any arbitrary number on screen. The actual cap for the saving throw penalty appears to be -7.[*verify*]

## Sources of Mental Fatigue

- [Braindrain Cape](https://bg3.wiki/wiki/Braindrain_Cape)
- [Braindrain Gloves](https://bg3.wiki/wiki/Braindrain_Gloves)
- [Ring of Mental Inhibition](https://bg3.wiki/wiki/Ring_of_Mental_Inhibition)
- [Mental Debilitation](https://bg3.wiki/wiki/Mental_Debilitation)
- [Mental Inhibition](https://bg3.wiki/wiki/Mental_Inhibition)
- [Mental Interference](https://bg3.wiki/wiki/Mental_Interference)
