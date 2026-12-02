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

**Shar's Aegis** is a [level 1 abjuration spell](https://bg3.wiki/wiki/Spells). It allows spellcasters to surround themselves with [Shar's](https://bg3.wiki/wiki/Shar) protection and gain a bonus to their [Armour Class](https://bg3.wiki/wiki/Armour_Class), reduce incoming damage and apply [Necrotic](https://bg3.wiki/wiki/Necrotic) damage to all attackers.*[See: Bugs]*

## Description

Encase yourself with a shimmering field of magic that increases your [Armour Class](https://bg3.wiki/wiki/Armour_Class) by 2.

Spell ends if the armour is unequipped.

## Properties

- **Cost**: [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action)
- **Details**
  - Range: Self
  - Recharge: [Long rest](https://bg3.wiki/wiki/Long_rest)
  - [Concentration](https://bg3.wiki/wiki/Concentration)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Shout_MAG_DarkJusticiarArmor_ShieldOfFaith`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Shield of Faith

**[Shield of Faith](https://bg3.wiki/wiki/Shield_of_Faith_(condition))**

Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest)

- Receives +2 bonus to [Armour Class](https://bg3.wiki/wiki/Armour_Class).

## Condition: Sharran Retribution

**[Sharran Retribution](https://bg3.wiki/wiki/Sharran_Retribution_(condition))**

Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest)

- [Shield of Faith](https://bg3.wiki/wiki/Shield_of_Faith_(condition)) reduces all damage by 2 and deals 1d4 [Necrotic](https://bg3.wiki/wiki/Necrotic) damage back at the attacker.

## How to learn

Granted by items:

- [Dark Justiciar Half-Plate (Rare)](https://bg3.wiki/wiki/Dark_Justiciar_Half-Plate_(Rare)) (Recharge: [Long rest](https://bg3.wiki/wiki/Long_rest))
- [Dark Justiciar Half-Plate (Very Rare)](https://bg3.wiki/wiki/Dark_Justiciar_Half-Plate_(Very_Rare)) (Recharge: [Long rest](https://bg3.wiki/wiki/Long_rest))

## Bugs

- This spell always applies [Sharran Retribution](https://bg3.wiki/wiki/Sharran_Retribution_(condition)), regardless of which Dark Justiciar Half-Plate variant is used to cast it, despite this condition only being listed on the [very rare variant](https://bg3.wiki/wiki/Dark_Justiciar_Half-Plate_(Very_Rare)) under [Shar's Protection](https://bg3.wiki/wiki/Shar%27s_Protection). However, when applied through the [rare variant](https://bg3.wiki/wiki/Dark_Justiciar_Half-Plate_(Rare)), the condition only reduces damage and has no damaging effect.
