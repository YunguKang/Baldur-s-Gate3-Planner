---
id: touch-of-the-storm
title_en: Touch of the Storm
section: features/actions
source_url: https://bg3.wiki/wiki/Touch_of_the_Storm
source_revision: 371825
source_lastmod: '2026-11-28T13:23:56Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee spell attacks
- Actions
- Ki actions
- Sources of Lightning damage
- Bugs
uids:
- Target_ShockingGrasp_Monk
properties:
  Cost: Action + Ki Point
  'Damage: 1~10': 1d10 Lightning
  Details:
  - Melee Spell Attack Roll
  - 'Melee: 1.5 m (5 ft)'
---

# Touch of the Storm

**Touch of the Storm** is an action that allows the [Way of the Four Elements](../../classes/subclasses/way-of-the-four-elements.md) monk to strike nearby enemies with lightning, causing them to be unable to use reactions. This is the monk's equivalent of [Shocking Grasp](../../spells/level-0/shocking-grasp.md).

## Description

The target cannot use reactions. This spell has [Advantage](../../core-rules/advantage.md) on creatures with metal armour.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Ki Point](../other/ki-point.md)
- **Damage: 1~10**: 1d10 [Lightning](../../core-rules/damage-types/lightning.md)
- **Details**
  - Melee Spell [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)

## At higher levels

At level 9 with [Improved Elemental Casting](../passive/improved-elemental-casting.md), the damage increases to 2d10 [Lightning](../../core-rules/damage-types/lightning.md).

## Technical details

UID

`Target_ShockingGrasp_Monk`

Spell flags

DisableBlood, [HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../../spells/technical/hasverbalcomponent-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Grants:

- [Martial Arts: Bonus Unarmed Strike](../passive/martial-arts-bonus-unarmed-strike.md)

## Condition: Shocking Grasp

**[Shocking Grasp](../../conditions/shocking-grasp-condition.md)**

Duration: 1 turn

- Cannot take [Reactions](../../core-rules/reactions.md).

## How to learn

Classes:

- Class level 3: [Way of the Four Elements](../../classes/subclasses/way-of-the-four-elements.md)

## Bugs

- Unlike other Way of the Four Elements actions, this still retains its `HasVerbalComponent` SpellFlag from its parent spell [Shocking Grasp](../../spells/level-0/shocking-grasp.md) and thus cannot be used while [Silenced](../../conditions/silenced.md).
