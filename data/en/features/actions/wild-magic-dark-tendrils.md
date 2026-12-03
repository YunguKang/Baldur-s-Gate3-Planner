---
id: wild-magic-dark-tendrils
title_en: 'Wild Magic: Dark Tendrils'
section: features/actions
source_url: https://bg3.wiki/wiki/Wild_Magic:_Dark_Tendrils
source_revision: 439225
source_lastmod: '2026-11-28T13:25:26Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Constitution saving throws
- Bugs
uids:
- Shout_WildMagicBarbarian_ShadowyTendrils
properties:
  Details:
  - CON Save (DC 12)
  - 'Range: Self'
  - 'AoE: 9 m (30 ft) Radius'
---

# Wild Magic: Dark Tendrils

**Wild Magic: Dark Tendrils** is a [Wild Magic barbarian](../../classes/subclasses/wild-magic-barbarian-subclass.md) free action which is randomly used when triggered by a [Rage: Wild Magic](rage-wild-magic.md) roll. Every turn, it deals [Necrotic](../../core-rules/damage-types/necrotic.md) damage to all nearby creatures and heals the barbarian.

## Description

Shadowy tendrils lash outwards from you. Each creature within 9 m (30 ft) of you must succeed a [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md) or take 1d12 [Necrotic](../../core-rules/damage-types/necrotic.md) damage. Additionally, you gain 1d12 [temporary hit points](../../core-rules/hit-points.md).

Can only have temporary hit points from one source.

## Properties

- **Details**
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 12)
  - Range: Self
  - AoE: 9 m (30 ft) Radius

## Technical details

UID

`Shout_WildMagicBarbarian_ShadowyTendrils`

## Condition: Wild Magic: Dark Tendrils

**[Wild Magic: Dark Tendrils](../../conditions/wild-magic-dark-tendrils-condition.md)**

Duration: 10 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 12)

- Each creature within 9 m (30 ft) of you must succeed a [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md) or take 1d12 [Necrotic](../../core-rules/damage-types/necrotic.md) damage. Additionally, you gain 1d12 [temporary hit points](../../core-rules/hit-points.md).

## How to learn

Classes:

- Class level 3: [Wild Magic (barbarian subclass)](../../classes/subclasses/wild-magic-barbarian-subclass.md)

## Bugs

- Despite the tooltip warning, the condition which grants the temporary hit points does not use the "TEMPORARY_HP" `StackId` and thus may be active on a character in addition to other sources of temporary hit points. In this case, the character will receive the temporary hit points from the highest source, while any lower sources will be used to replenish any lost temporary hit points from the highest source.
