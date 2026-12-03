---
id: bad-omen
title_en: Bad Omen
section: features/actions
source_url: https://bg3.wiki/wiki/Bad_Omen
source_revision: 416241
source_lastmod: '2026-11-28T13:23:16Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Wisdom saving throws
- Actions
- Sources of Piercing damage
uids:
- Projectile_BadOmen_Raven
properties:
  Cost: Action
  'Damage: 2~16': 2d8 Piercing
  Details:
  - 'WIS Save (Spell save DC) (On Save: Target still takes half damage.)'
  - 'Range: 9 m (30 ft)'
  - 'Recharge: Per turn'
---

# Bad Omen

> This article is about the Beast Master companion's action. For the cursed voodoo doll related to Help the Hag Survivors, see [Help the Hag Survivors#Finding the Doll](../../quests/help-the-hag-survivors.md).

**Bad Omen** is an action gained by the [Beast Master](../../classes/subclasses/beast-master.md) Ranger's [Dire Raven Companion](dire-raven-companion.md) at level 5.

## Description

Hurl one of your feathers at a target to mark it as cursed.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~16**: 2d8 [Piercing](../../core-rules/damage-types/piercing.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) (On Save: Target still takes half damage.)
  - Range: 9 m (30 ft)
  - Recharge: Per turn

## Technical details

UID

`Projectile_BadOmen_Raven`

Spell flags

[IsHarmful](../../spells/technical/isharmful-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## Condition: Curse of the Dire Raven

**[Curse of the Dire Raven](../../conditions/curse-of-the-dire-raven.md)**

Duration: 2 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Marked by the feather of a dire raven. [Attack Rolls](../../core-rules/attacks.md) against the affected entity have [Advantage](../../core-rules/advantage.md).

## How to learn

Classes:

- Class level 5: [Beast Master](../../classes/subclasses/beast-master.md)

Used by creatures: [Corvus Celer](../../creatures/corvus-celer.md) and [Corvus Major](../../creatures/corvus-major.md)

## Notes

- The DC of this ability uses the raven's Wisdom. It is 12 at level 5 and 14 at level 11.
  - Prior to patch 7, the DC was based instead off of the raven's Strength modifier (-2).
- The damage bonus from Companion's Bond and Prey's Scent is *not* halved on a successful save.
