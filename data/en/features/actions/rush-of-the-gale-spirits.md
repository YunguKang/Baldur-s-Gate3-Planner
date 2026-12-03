---
id: rush-of-the-gale-spirits
title_en: Rush of the Gale Spirits
section: features/actions
source_url: https://bg3.wiki/wiki/Rush_of_the_Gale_Spirits
source_revision: 422530
source_lastmod: '2026-11-28T13:24:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Strength saving throws
- Actions
- Ki actions
uids:
- Zone_GustOfWind_Monk
properties:
  Cost: Action + 2 Ki Points
  Details:
  - 'STR Save (Spell save DC) (On Save: Targets aren''t pushed back or put off balance.)'
  - 'AoE: 12 m (40 ft) Line'
---

# Rush of the Gale Spirits

**Rush of the Gale Spirits** is an action that allows a [Way of the Four Elements](../../classes/subclasses/way-of-the-four-elements.md) monk to conjure a squall to clear dangerous gasses or throw creatures back, potentially causing a dangerous fall. This action is the monk's equivalent of [Gust of Wind](../../spells/level-2/gust-of-wind.md)

## Description

Summon a strong wind that clears all clouds and pushes creatures back 5 m (17 ft), forcing them [Off Balance](../../conditions/off-balance.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + 2 [Ki Points](../other/ki-point.md)
- **Details**
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) (On Save: Targets aren't pushed back or put off balance.)
  - AoE: 12 m (40 ft) Line

## Technical details

UID

`Zone_GustOfWind_Monk`

Spell flags

[AddFallDamageOnLand](../../spells/technical/addfalldamageonland-spell-flag.md), [HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md)

## Grants:

- [Martial Arts: Bonus Unarmed Strike](../passive/martial-arts-bonus-unarmed-strike.md)

## Condition: Off Balance

**[Off Balance](../../conditions/off-balance.md)**

Duration: 1 turn

[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- The affected entity has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Ability Checks](../../core-rules/abilities.md), and [Attack Rolls](../../core-rules/attacks.md) against the entity have [Advantage](../../core-rules/advantage.md).
- Removed by taking damage or when [Helped](help.md).

## How to learn

Classes:

- Class level 3: [Way of the Four Elements](../../classes/subclasses/way-of-the-four-elements.md)

## Notes

- Unlike Gust of Wind, this action does not remove [Burning](../../conditions/burning.md) from creatures and objects.
