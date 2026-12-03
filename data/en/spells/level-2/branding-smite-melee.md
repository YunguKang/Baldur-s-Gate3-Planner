---
id: branding-smite-melee
title_en: Branding Smite (Melee)
section: spells/level-2
source_url: https://bg3.wiki/wiki/Branding_Smite_(Melee)
source_revision: 279142
source_lastmod: '2026-11-28T13:27:31Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Evocation spells
- Spells that gain benefits at higher levels
- Melee weapon attacks
- Actions
- Bonus actions
- Sources of Radiant damage
uids:
- Target_Smite_Branding
properties:
  Cost: Action
  Cost on hit: Bonus Action + Level 2 Spell Slot
  'Damage: 2~12': Normal weapon damage + 2d6 Radiant
  Details:
  - Melee Weapon Attack Roll
  - 'Range: Normal weapon range'
  - Concentration
---

# Branding Smite (Melee)

**Branding Smite (Melee)** is a [level 2 evocation spell](../spells.md). This spell is a variant of [Branding Smite](branding-smite.md). It allows spellcasters to cause their melee weapon to gleam with astral radiance, allow them to mark targets with light, preventing them from turning [Invisible](../../conditions/invisible.md)

## Description

Your melee weapon gleams with astral radiance as you strike and possibly mark your targets with light, preventing it from turning [Invisible](../../conditions/invisible.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Cost on hit**: [Bonus Action](../../core-rules/resources.md) + [Level 2 Spell Slot](../spells.md)
- **Damage: 2~12**: Normal weapon damage+ 2d6 [Radiant](../../core-rules/damage-types/radiant.md)
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - Range: Normal weapon range
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

Deals an additional 1d6 [Radiant](../../core-rules/damage-types/radiant.md) damage per level.

## Technical details

UID

`Target_Smite_Branding`

Spell flags

[HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsConcentration](../technical/isconcentration-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsMelee](../technical/ismelee-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Condition: Branding Smite

**[Branding Smite](../../conditions/branding-smite-condition.md)**

Duration: 10 turns

- Cannot turn [Invisible](../../core-rules/conditions.md).

## How to learn

Races:

- Character level 5: [Zariel Tiefling](../../races/tiefling.md)

(*Character level* is the sum of all class levels for a multi-classed character.)

This spell is a variation of:<br>[Branding Smite](branding-smite.md)

## Notes

- See [Smite](../other/smite.md) for additional functionality information.
- This spell, unlike most other Smite spells, will work with ranged weaponry.
- Zariel [Tieflings](../../races/tiefling.md) can only cast the spell once per [Long Rest](../../core-rules/resting.md).
