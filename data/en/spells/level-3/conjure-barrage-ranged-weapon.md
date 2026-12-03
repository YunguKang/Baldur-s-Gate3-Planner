---
id: conjure-barrage-ranged-weapon
title_en: 'Conjure Barrage: Ranged Weapon'
section: spells/level-3
source_url: https://bg3.wiki/wiki/Conjure_Barrage:_Ranged_Weapon
source_revision: 429340
source_lastmod: '2026-11-28T13:24:24Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Conjuration spells
- Spells that gain benefits at higher levels
- Dexterity saving throws
- Actions
- Bugs
uids:
- Zone_ConjureBarrage_Ranged
properties:
  Cost: Action + Level 3 Spell Slot
  'Damage: 2~16': Normal weapon damage + 2d8 Weapon
  Details:
  - 'DEX Save (On Save: Targets still take half damage.)'
  - 'Range: Self'
  - 'AoE: 9 m (30 ft) Cone'
---

# Conjure Barrage: Ranged Weapon

**Conjure Barrage: Ranged Weapon** is a [level 3 conjuration spell](../spells.md). This spell allows rangers to use their ranged weapon to strike everyone within a wide cone with a barrage of magical blades. This spell is a variant of [Conjure Barrage](conjure-barrage.md).

## Description

Channel your weapon's essence into a destructive, widespread volley.

Requires a ranged weapon equipped.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 3 Spell Slot](../spells.md)
- **Damage: 2~16**: Normal weapon damage+ 2d8 [Weapon](../../equipment/weapons/weapons.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) (On Save: Targets still take half damage.)
  - Range: Self
  - AoE: 9 m (30 ft) Cone

## At higher levels

Cannot be upcast.*[See: Bugs]*

## Technical details

UID

`Zone_ConjureBarrage_Ranged`

Spell flags

[CanAreaDamageEvade](../technical/canareadamageevade-spell-flag.md), [HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## How to learn

This spell is a variation of:<br>[Conjure Barrage](conjure-barrage.md)

## Bugs

- Since this attack does not involve an attack roll, it does not benefit from certain bonus damage sources which check the attack roll type despite listing the additional damage on the tooltip. These include:
  - [Arcane Synergy](../../conditions/arcane-synergy.md)
  - [Gloves of Archery](../../equipment/handwear/gloves-of-archery.md)
  - [Hunter's Mark](../level-1/hunters-mark.md)
  - [Sharpshooter: All In](../../features/passive/sharpshooter-all-in.md)
  - [Titanstring Bow](../../equipment/weapons/titanstring-bow.md)
- Due to missing spell entries, Conjure Barrage cannot be upcast even if the caster has higher level spell slots.
