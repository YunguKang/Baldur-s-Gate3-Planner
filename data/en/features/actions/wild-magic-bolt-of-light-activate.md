---
id: wild-magic-bolt-of-light-activate
title_en: 'Wild Magic: Bolt of Light (Activate)'
section: features/actions
source_url: https://bg3.wiki/wiki/Wild_Magic:_Bolt_of_Light_(Activate)
source_revision: 439220
source_lastmod: '2026-11-28T13:25:08Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Constitution saving throws
- Bonus actions
- Sources of Radiant damage
uids:
- Projectile_WildMagicBarbarian_LightBolt
properties:
  Cost: Bonus Action
  'Damage: 1~6': 1d6 Radiant
  Details:
  - CON Save (DC 12)
  - 'Range: 9 m (30 ft)'
---

# Wild Magic: Bolt of Light (Activate)

**Wild Magic: Bolt of Light** is a special [Wild Magic barbarian](../../classes/subclasses/wild-magic-barbarian-subclass.md) action that is randomly used when they trigger a [Wild Magic](rage-wild-magic.md) roll and can be reactivated for a [Bonus Action](../../core-rules/resources.md) on subsequent turns. It allows them to shoot a bolt of light from their chest that deals [Radiant](../../core-rules/damage-types/radiant.md) damage and has a chance to [Blind](../../conditions/blinded.md) the target.

## Description

Shoot a bolt of light from your chest that [Blinds](../../conditions/blinded.md) the target

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Damage: 1~6**: 1d6 [Radiant](../../core-rules/damage-types/radiant.md)
- **Details**
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 12)
  - Range: 9 m (30 ft)

## Technical details

UID

`Projectile_WildMagicBarbarian_LightBolt`

Spell flags

[HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md), [Temporary](../../spells/technical/temporary-spell-flag.md)

## Condition: Blinded

**[Blinded](../../conditions/blinded.md)**

Duration: 1 turn

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 12)

- Has [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md). Range of attacks and spells reduced to 3 m (10 ft).
- Attack Rolls against Blinded creatures have [Advantage](../../core-rules/advantage.md).

## How to learn

Classes:

- Class level 3: [Wild Magic (barbarian subclass)](../../classes/subclasses/wild-magic-barbarian-subclass.md)
