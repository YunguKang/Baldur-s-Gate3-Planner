---
id: activate-call-lightning
title_en: Activate Call Lightning
section: spells/level-3
source_url: https://bg3.wiki/wiki/Activate_Call_Lightning
source_revision: 361163
source_lastmod: '2026-11-28T13:26:36Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Conjuration spells
- Spells that gain benefits at higher levels
- Dexterity saving throws
- Actions
- Sources of Lightning damage
uids:
- Target_CallLightning_LightningBolt
properties:
  Cost: Action
  'Damage: 3~30': 3d10 Lightning
  Details:
  - 'DEX Save (On Save: Targets still take half damage.)'
  - 'Range: 18 m (60 ft)'
  - 'AoE: 2 m (7 ft) Radius'
---

# Activate Call Lightning

**Activate Call Lightning** is a [level 3 conjuration spell](../spells.md). This spell allows spellcasters to call down lightning again to hit all targets within the area of effect. It can only be obtained while concentrating on [Call Lightning](call-lightning.md).

## Description

Call down more lightning to hit all targets within the area of effect.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 3~30**: 3d10 [Lightning](../../core-rules/damage-types/lightning.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) (On Save: Targets still take half damage.)
  - Range: 18 m (60 ft)
  - AoE: 2 m (7 ft) Radius

## At higher levels

If [Call Lightning](call-lightning.md) was cast using a 4th-level spell slot or higher, it deals an additional 1d10 [Lightning](../../core-rules/damage-types/lightning.md) damage for each spell slot level above 3rd.

## Technical details

UID

`Target_CallLightning_LightningBolt`

Spell flags

[CanAreaDamageEvade](../technical/canareadamageevade-spell-flag.md), [HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md), [Temporary](../technical/temporary-spell-flag.md)

## How to learn

Granted by spells:

- [Call Lightning](call-lightning.md)
