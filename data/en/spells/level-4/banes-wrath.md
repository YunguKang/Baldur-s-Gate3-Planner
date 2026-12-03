---
id: banes-wrath
title_en: Bane's Wrath
section: spells/level-4
source_url: https://bg3.wiki/wiki/Bane's_Wrath
source_revision: 375170
source_lastmod: '2026-11-28T13:28:07Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 4 Spells
- Wisdom saving throws
- Melee weapon attacks
- Actions
- Sources of Psychic damage
uids:
- Target_BanesWrath
properties:
  Cost: Action
  'Damage: 6~36': Normal weapon damage + 6d6 Psychic
  Details:
  - Melee Weapon Attack Roll
  - WIS Save (Spell save DC)
  - 'Melee: 1.5 m (5 ft)'
  - Concentration
---

# Bane's Wrath

**Bane's Wrath** is a [level 4 spell](../spells.md). It is a weapon attack that deals massive psychic damage weapon and possibly frightens the target, similar to [Wrathful Smite](../level-1/wrathful-smite.md). [Iron Consuls of Bane](../../creatures/iron-consul-of-bane.md) grant this spell to fellow Banites with [Voice of Command](../../features/actions/voice-of-command.md). It cannot be learned by party members.

## Description

Strike with the Black Hand's ire, dealing more damage and possibly [Frightening](../../conditions/frightened.md) your target.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 6~36**: Normal weapon damage+ 6d6 [Psychic](../../core-rules/damage-types/psychic.md)
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Melee: 1.5 m (5 ft)
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_BanesWrath`

Spell flags

[HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsConcentration](../technical/isconcentration-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsMelee](../technical/ismelee-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Condition: frightened

**[Frightened](../../conditions/frightened.md)**

Duration: 2 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Cannot move. Frightened entities also have [Disadvantage](../../core-rules/advantage.md) on [Ability Checks](../../core-rules/abilities.md) and [Attack Rolls](../../core-rules/attacks.md).

## How to learn

Granted by conditions:

- [Bane's Command](../../conditions/banes-command.md)
