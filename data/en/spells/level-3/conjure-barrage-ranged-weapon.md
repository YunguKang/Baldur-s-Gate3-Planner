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

**Conjure Barrage: Ranged Weapon** is a [level 3 conjuration spell](https://bg3.wiki/wiki/Spells). This spell allows rangers to use their ranged weapon to strike everyone within a wide cone with a barrage of magical blades. This spell is a variant of [Conjure Barrage](https://bg3.wiki/wiki/Conjure_Barrage).

## Description

Channel your weapon's essence into a destructive, widespread volley.

Requires a ranged weapon equipped.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 3 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Damage: 2~16**: Normal weapon damage+ 2d8 [Weapon](https://bg3.wiki/wiki/Weapon)
- **Details**
  - [DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) (On Save: Targets still take half damage.)
  - Range: Self
  - AoE: 9 m (30 ft) Cone

## At higher levels

Cannot be upcast.*[See: Bugs]*

## Technical details

UID

`Zone_ConjureBarrage_Ranged`

Spell flags

[CanAreaDamageEvade](https://bg3.wiki/wiki/CanAreaDamageEvade_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## How to learn

This spell is a variation of:<br>[Conjure Barrage](https://bg3.wiki/wiki/Conjure_Barrage)

## Bugs

- Since this attack does not involve an attack roll, it does not benefit from certain bonus damage sources which check the attack roll type despite listing the additional damage on the tooltip. These include:
  - [Arcane Synergy](https://bg3.wiki/wiki/Arcane_Synergy)
  - [Gloves of Archery](https://bg3.wiki/wiki/Gloves_of_Archery)
  - [Hunter's Mark](https://bg3.wiki/wiki/Hunter%27s_Mark)
  - [Sharpshooter: All In](https://bg3.wiki/wiki/Sharpshooter:_All_In)
  - [Titanstring Bow](https://bg3.wiki/wiki/Titanstring_Bow)
- Due to missing spell entries, Conjure Barrage cannot be upcast even if the caster has higher level spell slots.
