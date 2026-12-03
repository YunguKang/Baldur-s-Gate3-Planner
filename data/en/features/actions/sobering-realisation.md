---
id: sobering-realisation
title_en: Sobering Realisation
section: features/actions
source_url: https://bg3.wiki/wiki/Sobering_Realisation
source_revision: 423359
source_lastmod: '2026-11-28T13:28:46Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee unarmed attacks
- Actions
- Ki actions
- Sources of Bludgeoning damage
- Sources of Psychic damage
- Bugs
- Patch 8 content
uids:
- Target_SoberingRealisation
properties:
  Cost: Action + Ki Point
  'Damage: 2~16 + modifiers': Unarmed Bludgeoning + 2d8 + Wisdom modifier Psychic
  Details:
  - Melee Unarmed Attack Roll
  - 'Melee: 1.5 m (5 ft)'
---

# Sobering Realisation

**Sobering Realisation** is a [Way of the Drunken Master](../../classes/subclasses/way-of-the-drunken-master.md) monk class action. It lets a monk sober up an intoxicated target by striking them.

## Description

Hit a [Drunk](../../conditions/drunk.md) target and sober them up by dealing bonus [Psychic](../../core-rules/damage-types/psychic.md) damage. On a successful hit, the monk also loses [Life of the Party](../../conditions/life-of-the-party-condition.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Ki Point](../other/ki-point.md)
- **Damage: 2~16 + modifiers**: Unarmed [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)+ 2d8 + [Wisdom modifier](../../core-rules/abilities/wisdom.md) [Psychic](../../core-rules/damage-types/psychic.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)

## Technical details

UID

`Target_SoberingRealisation`

Spell flags

DisableBlood, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## How to learn

Classes:

- Class level 9: [Way of the Drunken Master](../../classes/subclasses/way-of-the-drunken-master.md)

## Bugs

- The [Psychic](../../core-rules/damage-types/psychic.md) damage from this attack does not work with [Braindrain Gloves](../../equipment/handwear/braindrain-gloves.md) in Honour mode.
- This attack only deals 1d8 [Psychic](../../core-rules/damage-types/psychic.md) in Honour mode.
