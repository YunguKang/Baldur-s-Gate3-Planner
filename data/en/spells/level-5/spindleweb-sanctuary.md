---
id: spindleweb-sanctuary
title_en: Spindleweb Sanctuary
section: spells/level-5
source_url: https://bg3.wiki/wiki/Spindleweb_Sanctuary
source_revision: 317897
source_lastmod: '2026-11-28T13:28:04Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 5 Spells
- Abjuration spells
- Intelligence saving throws
- Bonus actions
- Sources of Psychic damage
- Actions that push or pull
uids:
- Target_Sanctuary_Drider_Hardcore
properties:
  Cost: Bonus Action + Level 4 Spell Slot
  'Damage: 3~24': 3d8 Psychic (When the sanctuary shatters)
  Details:
  - 'INT Save (DC 12) (On Save: Targets still take half damage.)'
  - 'Range: 18 m (60 ft)'
  - 'AoE: 3 m (10 ft) Radius'
  - 'Pushes: 4 m (13 ft) (on failed Strength saving throw)'
---

# Spindleweb Sanctuary

**Spindleweb Sanctuary** is a [level 5 abjuration spell](../spells.md). This spell allows spellcasters to ward themselves or an ally against enemy attacks and then damage enemies when it ends. It cannot be learned by party members.

## Description

Protect yourself from attackers in the Absolute's gaze. If you attack or harm another creature, the sanctuary shatters, dealing 3d8 [Psychic](../../core-rules/damage-types/psychic.md) to nearby creatures.

Until the affected entity attacks or harms another creature, it cannot be targeted by enemy attacks. However, it can still take damage from spells that influence a larger area.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md) + [Level 4 Spell Slot](../spells.md)
- **Damage: 3~24**: 3d8 [Psychic](../../core-rules/damage-types/psychic.md) (When the sanctuary shatters)
- **Details**
  - [INT](../../core-rules/abilities/intelligence.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 12) (On Save: Targets still take half damage.)
  - Range: 18 m (60 ft)
  - AoE: 3 m (10 ft) Radius
  - Pushes: 4 m (13 ft) (on failed Strength saving throw)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_Sanctuary_Drider_Hardcore`

Spell flags

[HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Condition: Spindleweb Sanctuary

**[Spindleweb Sanctuary](../../conditions/spindleweb-sanctuary-condition.md)**

Duration: 2 turns

- Affected entity can't be targeted by enemy attacks or spells. However, it can still take damage from spells that influence a larger area. If the affected entity attacks or harms another creature, the sanctuary will shatter, dealing 3d8 [Psychic](../../core-rules/damage-types/psychic.md) to nearby creatures.

## How to learn

Used by creatures: [Kar'niss](../../creatures/karniss.md)

## Notes

- The normal [Sanctuary](../level-1/sanctuary.md) rules apply to this spell as well.
- There are two saving throws involved in the explosion that occurs when the sanctuary breaks. First is a [DC](../../core-rules/dice-rolls.md) 12 [Intelligence](../../core-rules/abilities/intelligence.md) [Saving Throw](../../core-rules/saving-throws.md) to halve the damage. Then, there is a second [Spell Save DC](../../core-rules/dice-rolls.md) [Strength](../../core-rules/abilities/strength.md) [Saving Throw](../../core-rules/saving-throws.md) to avoid being pushed back 4 m (13 ft). This second saving throw occurs regardless if the first saving throw was successful.
