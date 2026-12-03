---
id: soul-ascension
title_en: Soul Ascension
section: spells/level-6
source_url: https://bg3.wiki/wiki/Soul_Ascension
source_revision: 449328
source_lastmod: '2026-11-28T13:27:50Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Honour mode
- Spells
- Level 6 Spells
- Evocation spells
- Dexterity saving throws
- Sources of Necrotic damage
- Bugs
- Reactions
- Legendary actions
uids:
- Target_LOW_Raphael_CascadeOfSouls
properties:
  Details:
  - 'DEX Save (On Save: Targets still take half damage.)'
  - 'Range: 18 m (60 ft)'
  - 'Creates Area: Soul Ascension'
---

# Soul Ascension

This page is about content exclusive to [Honour mode](../../core-rules/difficulty.md).

**Soul Ascension** is a [level 6 evocation spell](../spells.md). It is available to [Raphael](../../creatures/raphael.md) while he is in his [Ascended Fiend](../../features/actions/fiendish-ascension.md) form. It creates an area that, while inside, lets his cambions deal Hellfire damage, and causes Necrotic damage to enemies. It cannot be learned by party members.

## Description

Create a column of writhing souls that transforms allied [Cambions](../../creatures/vengeful-cambion.md) into [Hellfire Cambions](../../conditions/hellfire-cambion.md) and deals 6d10 [Necrotic](../../core-rules/damage-types/necrotic.md) to any non-fiend caught inside.

Cambions ascended by this cascade deal Hellfire damage, which ignores [Resistance](../../core-rules/resistances.md) and [Immunity](../../core-rules/resistances.md) to Fire damage.

## Properties

Damage: 6~606d10 [Necrotic](../../core-rules/damage-types/necrotic.md)

- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) (On Save: Targets still take half damage.)
  - Range: 18 m (60 ft)
  - Creates Area: Soul Ascension

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_LOW_Raphael_CascadeOfSouls`

Spell flags

CannotTargetItems, [HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Area: Soul Ascension

**[Soul Ascension](../areas/soul-ascension-area.md)**Duration: 2 turnsAoE: 3 m (10 ft) Radius Type: [Summoned](../../core-rules/areas.md) Condition: Writhing Souls **[Writhing Souls](../../conditions/writhing-souls.md)**[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) • While stood within the Soul Ascension, this non-fiend will take 6d10 [Necrotic](../../core-rules/damage-types/necrotic.md) every turn as its soul is rended. Condition: Hellfire Cambion **[Hellfire Cambion](../../conditions/hellfire-cambion.md)** • This cambion's attacks deal Hellfire damage, ignoring [Resistance](../../core-rules/resistances.md) and [Immunity](../../core-rules/resistances.md) to [Fire](../../core-rules/damage-types/fire.md) damage.

## How to learn

Used by creatures: [Raphael](../../creatures/raphael.md)

## Notes

- Raphael casts this spell as a reaction to being attacked (no matter if it is a melee attack, ranged attack, or a spell), but it does not consume his [Reaction](../../core-rules/resources.md). Instead, it costs him 1 charge of [Legendary Action: Soul Ascension](../../features/passive/legendary-action-soul-ascension.md).
- Raphael only casts this spell if the attacker does not already stand in the Writhing Souls area created by the previous casting of this spell.
- Every time Raphael recasts this spell, the previous area of Writhing Souls is removed.

## Bugs

- [Silence](../../conditions/silenced.md) does not prevent Raphael from casting this spell despite technically requiring a verbal component.
