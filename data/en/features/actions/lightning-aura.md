---
id: lightning-aura
title_en: Lightning Aura
section: features/actions
source_url: https://bg3.wiki/wiki/Lightning_Aura
source_revision: 429129
source_lastmod: '2026-11-28T13:27:13Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Actions
- Sources of Lightning damage
uids:
- Shout_MAG_ChargedLightning_LightningAura
properties:
  Cost: Action
  'Damage: 2~10': 1d6 Lightning + 1d4 Lightning (Per turn)
  Details:
  - DEX Save (DC 13)
  - 'AoE: 6 m (20 ft) Radius'
  - 'Recharge: Long rest'
---

# Lightning Aura

**Lightning Aura** is a special class action granted by [The Real Sparky Sparkswall](../../equipment/shields/the-real-sparky-sparkswall.md) that allows the wielder to activate a lightning aura that deals damage to enemies on their turn and prevents reactions.

## Description

Consume 3 [Lightning Charges](../../conditions/lightning-charges.md) and release a blast of electricity that damages and [Jolts](../../conditions/jolted.md) nearby enemies.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~10**: 1d6 [Lightning](../../core-rules/damage-types/lightning.md)+ 1d4 [Lightning](../../core-rules/damage-types/lightning.md) (Per turn)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 13)
  - AoE: 6 m (20 ft) Radius
  - Recharge: [Long rest](../../core-rules/resting.md)

## Technical details

UID

`Shout_MAG_ChargedLightning_LightningAura`

## Condition: Lightning Aura

**[Lightning Aura](../../conditions/lightning-aura-condition.md)**

Duration: 3 turns

- [Jolts](../../conditions/jolted.md) nearby enemies.

## How to learn

Granted by items:

- [The Real Sparky Sparkswall](../../equipment/shields/the-real-sparky-sparkswall.md)

## Notes

- Only the initial 1d6 [Lightning](../../core-rules/damage-types/lightning.md) damage involves a saving throw. The [Jolted](../../conditions/jolted.md) condition and its damage are applied automatically when a creature starts its turn in the aura.
