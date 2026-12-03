---
id: punish-divinity
title_en: Punish Divinity
section: spells/level-6
source_url: https://bg3.wiki/wiki/Punish_Divinity
source_revision: 296548
source_lastmod: '2026-11-28T13:27:36Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 6 Spells
- Dexterity saving throws
- Reactions
uids:
- Target_LOW_Raphael_RepelDivinity_Spell
- Target_LOW_Raphael_RepelDivinity_Spell_Ascended
- LOW_Raphael_RepelDivinity
properties:
  Cost: Reaction
  Details:
  - DEX Save (DC 18)
  - 'Range: 30 m (100 ft)'
  - Concentration
  - 'Duration: 4 turns'
---

# Punish Divinity

**Punish Divinity** is a [level 6 spell](../spells.md). When [Raphael](../../creatures/raphael.md) is dealt [Radiant](../../core-rules/damage-types/radiant.md) damage, he can use this spell as a reaction to stun the attacker. It cannot be learned by party members.

## Description

After taking [Radiant](../../core-rules/damage-types/radiant.md) damage, [Stun](../../conditions/infernal-stun.md) the attacker, allowing you to [Drain](soul-drain.md) its hit points.

## Properties

- **Cost**: [Reaction](../../core-rules/resources.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 18)
  - Range: 30 m (100 ft)
  - [Concentration](../../core-rules/concentration.md)
  - Duration: 4 turns

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UIDs

`Target_LOW_Raphael_RepelDivinity_Spell`

Action used in normal form

`Target_LOW_Raphael_RepelDivinity_Spell_Ascended`

Action used in ascended form

`LOW_Raphael_RepelDivinity`

Reaction which triggers the actions

Spell flags

[HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsConcentration](../technical/isconcentration-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Grants:

- [Soul Drain](soul-drain.md)

## Condition: Infernal Stun

**[Infernal Stun](../../conditions/infernal-stun.md)**

Duration: 4 turns

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 18)

- This creature cannot move or act, and Raphael can [Soul Drain](soul-drain.md) it at will.

## How to learn

Used by creatures: [Raphael](../../creatures/raphael.md)

## Notes

- Raphael will not use this reaction if he is [concentrating](../../core-rules/concentration.md) on an other spell such as an earlier use of Punish Divinity.
