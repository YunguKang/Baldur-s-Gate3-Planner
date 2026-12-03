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

- Affected entity has a -1 penalty to [Wisdom](../core-rules/abilities/wisdom.md), [Intelligence](../core-rules/abilities/intelligence.md) and [Charisma](../core-rules/abilities/charisma.md) [saving throws](../core-rules/saving-throws.md) for every turn remaining.
- When it fails a Wisdom, Intelligence, or Charisma saving throw while having 5 or more turns of this condition remaining, the entity takes 1d4 [Psychic](../core-rules/damage-types/psychic.md)[DRS](../core-rules/damage-mechanics.md) damage and is no longer mentally fatigued.
- Mental Fatigue has a maximum Duration: 7 turns.

## Technical details

UID

`MAG_PSYCHIC_MENTAL_FATIGUE`

[Stack ID](../core-rules/conditions.md): `MAG_PSYCHIC_MENTAL_FATIGUE`

[If already applied](../core-rules/conditions.md): add to duration

[More properties](../core-rules/conditions.md): [MultiplyEffectsByDuration](technical/status-properties-multiplyeffectsbyduration.md)

## Notes

- The damage from Mental Fatigue is listed in the combat log as "Psychic Discharge".

## Bugs

- Despite the tooltip, Mental Fatigue can be stacked up to any arbitrary number on screen. The actual cap for the saving throw penalty appears to be -7.[*verify*]

## Sources of Mental Fatigue

- [Braindrain Cape](../equipment/cloaks/braindrain-cape.md)
- [Braindrain Gloves](../equipment/handwear/braindrain-gloves.md)
- [Ring of Mental Inhibition](../equipment/rings/ring-of-mental-inhibition.md)
- [Mental Debilitation](../features/passive/mental-debilitation.md)
- [Mental Inhibition](../features/passive/mental-inhibition.md)
- [Mental Interference](../features/passive/mental-interference.md)
