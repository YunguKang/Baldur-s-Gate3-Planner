---
id: dazzling-breath
title_en: Dazzling Breath
section: features/actions
source_url: https://bg3.wiki/wiki/Dazzling_Breath
source_revision: 448335
source_lastmod: '2026-11-28T13:28:47Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Bonus actions
- Sources of Radiant damage
- Patch 8 content
uids:
- Zone_StarryForm_Dragon_BreathWeapon
properties:
  Cost: Bonus Action
  'Damage: 2~12 + modifiers': 2d6 + Spellcasting modifier Radiant
  Details:
  - 'DEX Save (DC 8 + Constitution modifier + proficiency bonus) (On Save: Targets still take half damage.)'
  - 'AoE: 5 m (17 ft) Cone'
  - 'Recharge: Per turn'
---

# Dazzling Breath

It allows a [Circle of the Stars](../../classes/subclasses/circle-of-the-stars.md) druid using [Starry Form: Dragon](starry-form-dragon.md) to deal radiant damage in a cone shape.

## Description

Spew forth a dazzling cone of stars.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Damage: 2~12 + modifiers**: 2d6 + [Spellcasting modifier](../../spells/spells.md) [Radiant](../../core-rules/damage-types/radiant.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 8 + [Constitution](../../core-rules/abilities/constitution.md) modifier + [proficiency bonus](../../core-rules/proficiency.md)) (On Save: Targets still take half damage.)
  - AoE: 5 m (17 ft) Cone
  - Recharge: Per turn

## At higher levels

- At druid level 5, the damage increases to 3d6 + [Spellcasting modifier](../../spells/spells.md) [Radiant](../../core-rules/damage-types/radiant.md).
- At druid level 10, the damage increases to 4d6 + [Spellcasting modifier](../../spells/spells.md) [Radiant](../../core-rules/damage-types/radiant.md).

## Technical details

UID

`Zone_StarryForm_Dragon_BreathWeapon`

Spell flags

[CanAreaDamageEvade](../../spells/technical/canareadamageevade-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [Temporary](../../spells/technical/temporary-spell-flag.md)

## How to learn

Classes:

- Class level 2: [Circle of the Stars](../../classes/subclasses/circle-of-the-stars.md)

## Notes

- Unlike most other druid features, this attack uses [Constitution](../../core-rules/abilities/constitution.md) to determine the [DC](../../core-rules/dice-rolls.md) instead of [Wisdom](../../core-rules/abilities/wisdom.md). This is the same behaviour as [breath weapon](../../unsorted/breath-weapon.md) attacks of [dragonborn](../../races/dragonborn.md) characters.
- Despite scaling with a different ability score, the DC still benefits from [anything that improves spell save DC](../../lists/list-of-sources-that-affect-spell-save-dc.md).
- When receiving this ability via Starry Form, this spell is not granted with [Wisdom](../../core-rules/abilities/wisdom.md) as its [spellcasting modifier](../../spells/spells.md), and instead uses the spellcasting modifier of the most recently acquired spellcasting class.
