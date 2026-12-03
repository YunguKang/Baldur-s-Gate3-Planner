---
id: share-untenable-secret
title_en: Share Untenable Secret
section: spells/level-4
source_url: https://bg3.wiki/wiki/Share_Untenable_Secret
source_revision: 327905
source_lastmod: '2026-11-28T13:28:48Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 4 Spells
- Enchantment spells
- Wisdom saving throws
- Bonus actions
- Sources of Psychic damage
- Sources of Necrotic damage
uids:
- Target_SHA_Justiciar_UntenableSecret_Ally
properties:
  Cost: Bonus Action
  'Damage: 3~24': 3d8 Psychic (Per turn)
  Details:
  - WIS Save (DC 14)
  - 'Range: 2 m (7 ft)'
---

# Share Untenable Secret

**Share Untenable Secret** is a [level 4 enchantment spell](../spells.md).

## Description

Share a secret with an ally to prevent the damage caused by [Untenable Secret](untenable-secret.md). The ally must pass a Wisdom [Saving Throw](../../core-rules/saving-throws.md) or is forced to pass on the secret to another ally.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Damage: 3~24**: 3d8 [Psychic](../../core-rules/damage-types/psychic.md) (Per turn)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 14)
  - Range: 2 m (7 ft)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_SHA_Justiciar_UntenableSecret_Ally`

Spell flags

[HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsEnemySpell](../technical/isenemyspell-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Condition: Untenable Secret

**[Untenable Secret](../../conditions/untenable-secret-condition.md)**

Duration: 1 turn

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 14)

- Ravaged by a monstrous secret. Affected entity must cast Share Untenable Secret on an ally or suffer debilitating [Psychic](../../core-rules/damage-types/psychic.md) damage.

## How to learn

Other ways to learn:

- Share Untenable Secret is only available as long as the [Untenable Secret](../../conditions/untenable-secret-condition.md) condition is active.

## Notes

- Using this spell will remove the [Untenable Secret](../../conditions/untenable-secret-condition.md) condition from the caster, but possibly pass it on to the targetted ally.
