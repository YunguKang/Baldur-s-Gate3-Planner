---
id: fanatic-retaliation
title_en: Fanatic Retaliation
section: spells/level-3
source_url: https://bg3.wiki/wiki/Fanatic_Retaliation
source_revision: 418392
source_lastmod: '2026-11-28T13:28:04Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Honour mode
- Spells
- Level 3 Spells
- Evocation spells
- Intelligence saving throws
- Sources of Psychic damage
- Bugs
uids:
- Target_SCL_Drider_PsionicVengeance
properties:
  Details:
  - 'INT Save (Spell save DC) (On Save: Target still takes half damage.)'
  - 'Range: 18 m (60 ft)'
---

# Fanatic Retaliation

This page is about content exclusive to [Honour mode](../../core-rules/difficulty.md).

**Fanatic Retaliation** is a [level 3 evocation spell](../spells.md). It is a legendary action used by [Kar'niss](../../creatures/karniss.md) when one of his spindleweb fanatics are killed, and he will target the killer. It cannot be learned by party members.

## Description

Avenge a fallen [Spindleweb Fanatic](../../conditions/spindleweb-fanatic.md) with a psionic barrage that can [Silence](../../conditions/silenced.md) its killer.

## Properties

Damage: 6~606d10 [Psychic](../../core-rules/damage-types/psychic.md)

- **Details**
  - [INT](../../core-rules/abilities/intelligence.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) (On Save: Target still takes half damage.)
  - Range: 18 m (60 ft)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_SCL_Drider_PsionicVengeance`

Spell flags

[HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Condition: Silenced

**[Silenced](../../conditions/silenced.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Creature can't speak or cast spells with a verbal component, and is immune to [Thunder](../../core-rules/damage-types/thunder.md) damage.

## How to learn

Granted by features:

- [Legendary Action: Fanatic Retaliation](../../features/passive/legendary-action-fanatic-retaliation.md)

Used by creatures: [Kar'niss](../../creatures/karniss.md)

## Bugs

- Despite having the [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md) flag, this reaction can be cast while silenced.
