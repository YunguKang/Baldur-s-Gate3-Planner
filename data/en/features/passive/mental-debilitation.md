---
id: mental-debilitation
title_en: Mental Debilitation
section: features/passive
source_url: https://bg3.wiki/wiki/Mental_Debilitation
source_revision: 432841
source_lastmod: '2026-11-28T13:26:10Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Unobtainable
- Passive item features
- Passive features
uids:
- MAG_Psychic_MentalFatigue_Cape_Passive
---

# Mental Debilitation

|  | This article is about content – such as characters, quests, items, or mechanics – that **does not appear in normal gameplay** as of Patch 8, but can still be accessed through third party tools. |
|---|---|

**Mental Debilitation** is a passive feature that mentally exhausts attacking foes.

## Description

When the wearer succeeds a [Saving Throw](../../core-rules/saving-throws.md) against any foe's spells or actions, that foe gains [Mental Fatigue](../../conditions/mental-fatigue.md).

## Technical details

UID

`MAG_Psychic_MentalFatigue_Cape_Passive`

Stats functor context: `OnAttacked`

## Condition: Mental Fatigue

**[Mental Fatigue](../../conditions/mental-fatigue.md)**

Duration: 2 turns

- Affected entity has a -1 penalty to [Wisdom](../../core-rules/abilities/wisdom.md), [Intelligence](../../core-rules/abilities/intelligence.md) and [Charisma](../../core-rules/abilities/charisma.md) [saving throws](../../core-rules/saving-throws.md) for every turn remaining.
- When it fails a Wisdom, Intelligence, or Charisma saving throw while having 5 or more turns of this condition remaining, the entity takes 1d4 [Psychic](../../core-rules/damage-types/psychic.md)[DRS](../../core-rules/damage-mechanics.md) damage and is no longer mentally fatigued.
- Mental Fatigue has a maximum Duration: 7 turns.

## How to learn

Granted by the equipment:

- [Braindrain Cape](../../equipment/cloaks/braindrain-cape.md) *(unobtainable)*
