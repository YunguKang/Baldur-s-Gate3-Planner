---
id: legacy-of-avernus-searing-smite
title_en: 'Legacy of Avernus: Searing Smite'
section: spells/level-1
source_url: https://bg3.wiki/wiki/Legacy_of_Avernus:_Searing_Smite
source_revision: 420279
source_lastmod: '2026-11-28T13:24:24Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Spells
- Level 1 Spells
- Evocation spells
- Actions
- Bonus actions
- Sources of Fire damage
uids:
- Target_Smite_Searing_ZarielTiefling
properties:
  Cost: Action
  Cost on hit: Bonus Action
  'Damage: 3~18': Normal weapon damage + 2d6 Fire + 1d6 Fire (Per turn)
  Details:
  - Attack Roll
  - 'Range: Normal weapon range'
  - 'Recharge: Long rest'
  - Concentration
---

# Legacy of Avernus: Searing Smite

> See also: [Searing Smite](searing-smite.md)

**Legacy of Avernus: Searing Smite** is a [level 1 evocation spell](../spells.md). This is a unique variant of [Searing Smite](searing-smite.md) available to [Zariel Tieflings](../../races/tiefling.md) starting at level 3.

## Description

Deal an extra 2d6 [Fire](../../core-rules/damage-types/fire.md) and set your target on fire: it takes 1d6 [Fire](../../core-rules/damage-types/fire.md) every turn.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Cost on hit**: [Bonus Action](../../core-rules/resources.md)
- **Damage: 3~18**: Normal weapon damage+ 2d6 [Fire](../../core-rules/damage-types/fire.md)+ 1d6 [Fire](../../core-rules/damage-types/fire.md) (Per turn)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - Range: Normal weapon range
  - Recharge: [Long rest](../../core-rules/resting.md)
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_Smite_Searing_ZarielTiefling`

Spell flags

[HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsConcentration](../technical/isconcentration-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md), NoCooldownOnMiss

## Condition: Searing Smite

**[Searing Smite](../../conditions/searing-smite-condition.md)**

Duration: 10 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Takes 1d6 [Fire](../../core-rules/damage-types/fire.md) damage per turn.
- The condition ends if target succeeds a [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md).

## How to learn

Races:

- Character level 3: [Zariel Tiefling](../../races/tiefling.md)

(*Character level* is the sum of all class levels for a multi-classed character.)

## Notes

- Missing with this attack does not put it on cooldown, nor does it consume the [Bonus Action](../../core-rules/resources.md).
- There is no saving throw for the initial application of [Searing Smite](../../conditions/searing-smite-condition.md). Instead, the target makes a saving throw at the start of each round to remove the condition.
