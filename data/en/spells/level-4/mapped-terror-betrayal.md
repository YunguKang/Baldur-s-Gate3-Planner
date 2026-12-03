---
id: mapped-terror-betrayal
title_en: 'Mapped Terror: Betrayal'
section: spells/level-4
source_url: https://bg3.wiki/wiki/Mapped_Terror:_Betrayal
source_revision: 420802
source_lastmod: '2026-11-28T13:27:45Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 4 Spells
- Illusion spells
- Wisdom saving throws
- Actions
uids:
- Target_LOW_HouseOfGrief_ExploitFear_Betrayal
properties:
  Cost: Action + Level 4 Spell Slot
  Details:
  - WIS Save
  - 'Range: 18 m (60 ft)'
  - 'AoE: 18 m (60 ft) Radius'
  - 'Recharge: Per turn'
---

# Mapped Terror: Betrayal

> For other versions of Mapped Terror, see [Mapped Terror (disambiguation)](https://bg3.wiki/wiki/Mapped_Terror_(disambiguation)).

**Mapped Terror: Betrayal** is a [level 4 illusion spell](../spells.md). This spell dominates a target and then frightens their ally with the inexorable terror of betrayal. It cannot be learned by party members.

## Description

Exploit the target's mapped fear to [Frighten](../../conditions/frightened.md) it and [Dominate](../../conditions/dominated.md) one of its allies.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 4 Spell Slot](../spells.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md)
  - Range: 18 m (60 ft)
  - AoE: 18 m (60 ft) Radius
  - Recharge: Per turn

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_LOW_HouseOfGrief_ExploitFear_Betrayal`

Spell flags

[HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsEnemySpell](../technical/isenemyspell-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md)

## Condition: Frightened

**[Frightened](../../conditions/frightened.md)**

Duration: 2 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 16)

- Cannot move. Frightened entities also have [Disadvantage](../../core-rules/advantage.md) on [Ability Checks](../../core-rules/abilities.md) and [Attack Rolls](../../core-rules/attacks.md).

## Condition: Dominated

**[Dominated](../../conditions/dominated.md)**

Duration: 2 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 16)

- Affected entity will follow and fight alongside the caster of this spell.
- Every time it takes damage, it may break the caster's control over it with a successful Wisdom [Saving Throw](../../core-rules/saving-throws.md).

## How to learn

Used by creatures: [Viconia DeVir](../../creatures/viconia-devir.md)

## Notes

- Cast by [Viconia DeVir](../../creatures/viconia-devir.md) after using [Castigate Heartform](castigate-heartform.md) on a character who professed to fearing "Betrayal" during the [Mapping of the Heart](../../locations/mapping-of-the-heart.md)
- The spell targets one of the party members who *did not* undergo the mapping of the heart. On a failed save, they are [Dominated](../../conditions/dominated.md). If the character who underwent the mapping is within 18 m (60 ft) of that party member, then they make the same save or become [Frightened](../../conditions/frightened.md).
- This spell inflicts a special version of Dominated with a `StackPriority` of 2. This means that it overwrites any existing Dominated conditions.
- The target who makes a save against being Dominated still benefits from effects which grant advantage or disadvantage on saving throws against being Frightened, such as [Countercharm](../../conditions/countercharm-condition.md).
