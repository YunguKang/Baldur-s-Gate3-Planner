---
id: fiendish-charm
title_en: Fiendish Charm
section: spells/level-1
source_url: https://bg3.wiki/wiki/Fiendish_Charm
source_revision: 279050
source_lastmod: '2026-11-28T13:27:49Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Enchantment spells
- Wisdom saving throws
- Actions
uids:
- Target_FiendishCharm_Cambion
properties:
  Cost: Action
  Details:
  - WIS Save
  - 'Range: 18 m (60 ft)'
---

# Fiendish Charm

**Fiendish Charm** is a [level 1 enchantment spell](../spells.md). **Fiendish Charm** is a class action available to [Cambions](../../races/cambion.md). It allows the user to charm a humanoid enemy, prevented it from attacking the user. It cannot be learned by party members.

## Description

[Charm](../../conditions/charmed.md) a humanoid to prevent it from attacking you. You gain [Advantage](../../core-rules/advantage.md) on Charisma [Ability Checks](../../core-rules/abilities.md) in dialogue.

You can only Charm a humanoid once per day with this action.

Condition ends early if you or an ally hurts the target.<br>In higher difficulty modes, the target might accuse you of enchanting them.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md)
  - Range: 18 m (60 ft)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_FiendishCharm_Cambion`

Spell flags

[HasHighGroundRangeExtension](../technical/hashighgroundrangeextension-spell-flag.md), [HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IgnorePreviouslyPickedEntities](../technical/ignorepreviouslypickedentities-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Condition: Charmed

**[Charmed](../../conditions/charmed.md)**

Duration: 10 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Cannot attack the spellcaster. The spellcaster has [Advantage](../../core-rules/advantage.md) on [Charisma](../../core-rules/abilities/charisma.md) [Checks](../../core-rules/abilities.md) in dialogue.

## How to learn

Used by creatures: [Cambion](../../races/cambion.md)
