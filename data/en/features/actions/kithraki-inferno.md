---
id: kithraki-inferno
title_en: Kith'raki Inferno
section: features/actions
source_url: https://bg3.wiki/wiki/Kith'raki_Inferno
source_revision: 375693
source_lastmod: '2026-11-28T13:27:19Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Actions
- Sources of Fire damage
uids:
- Wall_END_AllyAbility_VossDragonFire
properties:
  Cost: Action
  'Damage: 12~72': 12d6 Fire
  Details:
  - 'DEX Save (On Save: Targets still take half damage.)'
  - 'Range: 30 m (100 ft)'
  - 'Creates Area: Wall of Fire'
---

# Kith'raki Inferno

**Kith'raki Inferno** is a unique class action only available during the [Confront the Elder Brain](../../quests/confront-the-elder-brain.md) quest with [Kith'rak Voss](../../creatures/voss.md) as an ally. It allows the party to call upon [Qudenos](../../creatures/qudenos.md) to incinerate the battlefield, dealing massive fire damage and leaving a lingering wall of flames akin to [Wall of Fire](../../spells/level-4/wall-of-fire.md).

## Description

Command the [red dragon](../../creatures/qudenos.md) of Supreme Kith'rak Voss to breathe a wall of fire onto the battlefield.

The caster can only use this feature once in their adventure.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 12~72**: 12d6 [Fire](../../core-rules/damage-types/fire.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) (On Save: Targets still take half damage.)
  - Range: 30 m (100 ft)
  - Creates Area: Wall of Fire

## Technical details

UID

`Wall_END_AllyAbility_VossDragonFire`

Spell flags

[HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../../spells/technical/hasverbalcomponent-spell-flag.md)

## Area: Wall of Fire

**[Wall of Fire](../../spells/areas/wall-of-fire-area.md)**Duration: 10 turnsAoE: 36 m (120 ft) Line Type: [Summoned](../../core-rules/areas.md) Condition: Wall of Fire **[Wall of Fire](../../conditions/wall-of-fire-condition.md)**[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) • A blazing wall of fire that deals 5d8 [Fire](../../core-rules/damage-types/fire.md) to anyone within 3 m (10 ft). Condition: Burning **[Burning](../../conditions/burning.md)**Duration: Whilst on surface • Takes 1d4 [Fire](../../core-rules/damage-types/fire.md) damage per turn.

## How to learn

This spell is a variation of:<br>[Gather Your Allies (class action)](gather-your-allies-class-action.md)

Other ways to learn:

- By gaining [Kith'rak Voss](../../creatures/voss.md) as an ally during [Gather Your Allies](../../quests/gather-your-allies-quest.md).
