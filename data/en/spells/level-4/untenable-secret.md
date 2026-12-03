---
id: untenable-secret
title_en: Untenable Secret
section: spells/level-4
source_url: https://bg3.wiki/wiki/Untenable_Secret
source_revision: 280024
source_lastmod: '2026-11-28T13:28:48Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 4 Spells
- Enchantment spells
- Wisdom saving throws
- Actions
- Sources of Psychic damage
- Sources of Necrotic damage
uids:
- Target_SHA_Justiciar_UntenableSecret
properties:
  Cost: Action
  'Damage: 3~24': 3d8 Psychic (Per turn)
  Details:
  - WIS Save (DC 14)
  - 'Range: 2 m (7 ft)'
---

# Untenable Secret

**Untenable Secret** is a [level 4 enchantment spell](../spells.md). Forces the target to make a Wisdom [Saving Throw](../../core-rules/saving-throws.md) or be forced to share a secret. Failure to do so results in taking Necrotic damage. It cannot be learned by party members.

## Description

Inflict a mind-scarring secret upon a creature that it must pass on to an ally or receive damage after 1 turn.

The afflicted creature learns the spell [Share Untenable Secret](share-untenable-secret.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 3~24**: 3d8 [Psychic](../../core-rules/damage-types/psychic.md) (Per turn)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 14)
  - Range: 2 m (7 ft)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_SHA_Justiciar_UntenableSecret`

Spell flags

[HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsEnemySpell](../technical/isenemyspell-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Condition: Untenable Secret

**[Untenable Secret](../../conditions/untenable-secret-condition.md)**

Duration: 1 turn

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 14)

- Ravaged by a monstrous secret. Affected entity must cast [Share Untenable Secret](share-untenable-secret.md) on an ally or suffer debilitating [Psychic](../../core-rules/damage-types/psychic.md) damage.

## How to learn

Used by creatures: [Justiciar Nightweaver](../../creatures/justiciar-nightweaver.md)
