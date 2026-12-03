---
id: curse-of-regret
title_en: Curse of Regret
section: spells/level-1
source_url: https://bg3.wiki/wiki/Curse_of_Regret
source_revision: 437816
source_lastmod: '2026-11-28T13:27:42Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Enchantment spells
- Charisma saving throws
- Actions
- Sources of Psychic damage
uids:
- Target_HAG_MaskOfRegret
properties:
  Cost: Action
  'Damage: 2~5': 1d4 + 1 Psychic (Per turn)
  Details:
  - CHA Save (DC 14)
  - 'Range: 16 m (53 ft)'
  - 'AoE: 3 m (10 ft) Radius'
---

# Curse of Regret

**Curse of Regret** is a [level 1 enchantment spell](../spells.md). This spell applies the [Curse of Regret](../../conditions/curse-of-regret-condition.md) debuff on a target, applying [Psychic](../../core-rules/damage-types/psychic.md) [vulnerability](../../core-rules/resistances.md) and dealing [Psychic damage](https://bg3.wiki/wiki/Psychic_damage) each turn. It cannot be learned by party members.

## Description

Curse a creature with regret. It takes 4~10 [Psychic](../../core-rules/damage-types/psychic.md) damage every turn, and becomes [vulnerable](../../core-rules/resistances.md) to Psychic damage.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~5**: 1d4 + 1 [Psychic](../../core-rules/damage-types/psychic.md) (Per turn)
- **Details**
  - [CHA](../../core-rules/abilities/charisma.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 14)
  - Range: 16 m (53 ft)
  - AoE: 3 m (10 ft) Radius

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_HAG_MaskOfRegret`

Spell flags

[HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Condition: Curse of Regret

**[Curse of Regret](../../conditions/curse-of-regret-condition.md)**

Duration: 4 turns

- Takes 1d4+1 [Psychic](../../core-rules/damage-types/psychic.md) every turn, and is vulnerable to Psychic damage. Deal damage to remove this condition.

## How to learn

Used by creatures: [Mask of Regret](https://bg3.wiki/wiki/Mask_of_Regret)

## Notes

- The damage vulnerability is applied before the first instance of damage is dealt so the 1d4+1 [Psychic](../../core-rules/damage-types/psychic.md) damage becomes 4~10 damage per turn.
