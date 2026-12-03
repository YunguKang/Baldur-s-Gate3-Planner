---
id: constrict
title_en: Constrict
section: features/actions
source_url: https://bg3.wiki/wiki/Constrict
source_revision: 449154
source_lastmod: '2026-11-28T13:28:00Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Strength saving throws
- Actions
- Sources of Bludgeoning damage
- Sources of Necrotic damage
uids:
- Target_Constrict_Blight_Vine
properties:
  Cost: Action
  'Damage: 7~20': 2d6 + 4 Bludgeoning + 1d4 Necrotic
  Details:
  - STR Save (DC 14)
  - 'Range: 14 m (47 ft)'
  - 'Recharge: Per turn'
  - Concentration
---

# Constrict

**Constrict** is a [class action](../../core-rules/actions.md) exclusive to [Shadow-Cursed Vine Blights](../../creatures/shadow-cursed-vine-blight.md). It restrains and damages a target as long as the blight maintains concentration. It spreads shadow-cursed vines in an area leading to and around the target. The blight is considered [Constricting](../../conditions/constricting.md) while concentrating on this ability and cannot move or act.

## Description

Wrap your cursed tendrils around a creature to constrict it.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 7~20**: 2d6 + 4 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)+ 1d4 [Necrotic](../../core-rules/damage-types/necrotic.md)
- **Details**
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 14)
  - Range: 14 m (47 ft)
  - Recharge: Per turn
  - [Concentration](../../core-rules/concentration.md)

## Technical details

UID

`Target_Constrict_Blight_Vine`

Spell flags

CannotTargetItems, CannotTargetTerrain, [HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), [IgnoreSilence](../../spells/technical/ignoresilence-spell-flag.md), [IsConcentration](../../spells/technical/isconcentration-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md)

## Condition: Constricted

**[Constricted](../../conditions/constricted.md)**

Duration: 4 turns

[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 14)

- Affected entity can't move. [Attack Rolls](../../core-rules/attacks.md) against it have [Advantage](../../core-rules/advantage.md), while its attack rolls and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md) have [Disadvantage](../../core-rules/advantage.md).
- The entity takes 2d6+2 [Piercing](../../core-rules/damage-types/piercing.md) and 1d4 [Necrotic](../../core-rules/damage-types/necrotic.md) per turn.
- Can be removed by [Help](help.md).

## Condition: Constricting

**[Constricting](../../conditions/constricting.md)**

Duration: 4 turns

- Wrapped around a target to [Constrict](../../conditions/constricted.md) it and can't move.

## How to learn

Used by creatures: [Shadow-Cursed Vine Blight](../../creatures/shadow-cursed-vine-blight.md)

## Notes

- [Land's Stride: Advantage](../passive/lands-stride-advantage.md) gives [Advantage](../../core-rules/advantage.md) on the saving throw of this ability.
- [Land's Stride: Plants](../passive/lands-stride-plants.md), [Freedom of Movement](../../spells/level-4/freedom-of-movement.md), and similar features will prevent you from being restrained by this ability, but the initial damage will still be applied on a failed save. If this happens, the blight will continue to behave as if it successfully restrained its target and be stuck in place [Constricting](../../conditions/constricting.md) nothing for 4 turns.
- The [Constricted](../../conditions/constricted.md) condition can be removed by [Help](help.md).
- A blight will prioritize using this ability on a target afflicted by [Digestive Juices](../../conditions/digestive-juices.md) to set up the [Shadow-Cursed Shambling Mound](../../creatures/shadow-cursed-shambling-mound.md)'s deadly [Devour](devour-shambling-mound.md) attack.
