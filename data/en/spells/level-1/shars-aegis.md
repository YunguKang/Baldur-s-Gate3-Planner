---
id: shars-aegis
title_en: Shar's Aegis
section: spells/level-1
source_url: https://bg3.wiki/wiki/Shar's_Aegis
source_revision: 403492
source_lastmod: '2026-11-28T13:25:08Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Abjuration spells
- Bonus actions
- Bugs
uids:
- Shout_MAG_DarkJusticiarArmor_ShieldOfFaith
properties:
  Cost: Bonus Action
  Details:
  - 'Range: Self'
  - 'Recharge: Long rest'
  - Concentration
---

# Shar's Aegis

**Shar's Aegis** is a [level 1 abjuration spell](../spells.md). It allows spellcasters to surround themselves with [Shar's](../../creatures/shar.md) protection and gain a bonus to their [Armour Class](../../core-rules/armour-class.md), reduce incoming damage and apply [Necrotic](../../core-rules/damage-types/necrotic.md) damage to all attackers.*[See: Bugs]*

## Description

Encase yourself with a shimmering field of magic that increases your [Armour Class](../../core-rules/armour-class.md) by 2.

Spell ends if the armour is unequipped.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Details**
  - Range: Self
  - Recharge: [Long rest](../../core-rules/resting.md)
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Shout_MAG_DarkJusticiarArmor_ShieldOfFaith`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Shield of Faith

**[Shield of Faith](../../conditions/shield-of-faith-condition.md)**

Duration: Until [long rest](../../core-rules/resting.md)

- Receives +2 bonus to [Armour Class](../../core-rules/armour-class.md).

## Condition: Sharran Retribution

**[Sharran Retribution](https://bg3.wiki/wiki/Sharran_Retribution_(condition))**

Duration: Until [long rest](../../core-rules/resting.md)

- [Shield of Faith](../../conditions/shield-of-faith-condition.md) reduces all damage by 2 and deals 1d4 [Necrotic](../../core-rules/damage-types/necrotic.md) damage back at the attacker.

## How to learn

Granted by items:

- [Dark Justiciar Half-Plate (Rare)](../../equipment/armour/dark-justiciar-half-plate-rare.md) (Recharge: [Long rest](../../core-rules/resting.md))
- [Dark Justiciar Half-Plate (Very Rare)](../../equipment/armour/dark-justiciar-half-plate-very-rare.md) (Recharge: [Long rest](../../core-rules/resting.md))

## Bugs

- This spell always applies [Sharran Retribution](https://bg3.wiki/wiki/Sharran_Retribution_(condition)), regardless of which Dark Justiciar Half-Plate variant is used to cast it, despite this condition only being listed on the [very rare variant](../../equipment/armour/dark-justiciar-half-plate-very-rare.md) under [Shar's Protection](../../features/passive/shars-protection.md). However, when applied through the [rare variant](../../equipment/armour/dark-justiciar-half-plate-rare.md), the condition only reduces damage and has no damaging effect.
