---
id: tentacle-whip-full-illithid
title_en: Tentacle Whip (Full-illithid)
section: features/actions
source_url: https://bg3.wiki/wiki/Tentacle_Whip_(Full-illithid)
source_revision: 423910
source_lastmod: '2026-11-28T13:28:54Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Intelligence saving throws
- Melee spell attacks
- Actions
- Sources of Psychic damage
uids:
- Target_Tentacles_MindFlayer
properties:
  Cost: Action
  'Damage: 8~35': 3d10 + 5 Psychic
  Details:
  - Melee Spell Attack Roll
  - INT Save (DC 14)
  - 'Melee: 1.5 m (5 ft)'
---

# Tentacle Whip (Full-illithid)

> This article is about the attack available in full-illithid form. For the version used by normal mind flayers, see [Tentacle Whip (Mind Flayer)](https://bg3.wiki/wiki/Tentacle_Whip_(Mind_Flayer)). For other uses, see [Tentacle Whip (disambiguation)](https://bg3.wiki/wiki/Tentacle_Whip_(disambiguation)).

**Tentacle Whip** is a melee attack available to [full-illithids](../../races/full-illithid.md) which inflicts [Psychic](../../core-rules/damage-types/psychic.md) damage and possibly stuns the target. It is stronger than the [version used by normal mind flayers](https://bg3.wiki/wiki/Tentacle_Whip_(Mind_Flayer)).

## Description

Lash out with your tentacles and possibly Stun your target.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 8~35**: 3d10 + 5 [Psychic](../../core-rules/damage-types/psychic.md)
- **Details**
  - Melee Spell [Attack Roll](../../core-rules/attacks.md)
  - [INT](../../core-rules/abilities/intelligence.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 14)
  - Melee: 1.5 m (5 ft)

## Technical details

UID

`Target_Tentacles_MindFlayer`

Spell flags

[IsAttack](https://bg3.wiki/wiki/IsAttack_(spell_flag)), [IsEnemySpell](https://bg3.wiki/wiki/IsEnemySpell_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Condition: Stunned

**[Stunned](../../conditions/stunned.md)**

Duration: 1 turn

[INT](../../core-rules/abilities/intelligence.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 14)

- Affected creatures cannot move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md).
- Affected creatures automatically fail [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Removed by [Freedom of Movement](../../spells/level-4/freedom-of-movement.md), [Greater Restoration](../../spells/level-5/greater-restoration.md), [Unshackling Strike](unshackling-strike.md).
- Attack Rolls against affected creatures have [Advantage](../../core-rules/advantage.md).
- Breaks [Concentration](../../core-rules/concentration.md) of target when applied

## How to learn

Used by creatures: [Full-illithid](../../races/full-illithid.md)

## Notes

- Since this attack used a melee spell attack roll, it does not qualify for use with [Extra Attack](../passive/extra-attack.md).
- The [Difficulty Class](../../core-rules/dice-rolls.md) of this action is fixed at 14 and does not scale with any modifiers or features.
