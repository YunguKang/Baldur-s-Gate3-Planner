---
id: shars-protection
title_en: Shar's Protection
section: features/passive
source_url: https://bg3.wiki/wiki/Shar's_Protection
source_revision: 433122
source_lastmod: '2026-11-28T13:26:24Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_DarkJusticiar_Armor_Protection_Passive
---

# Shar's Protection

**Shar's Protection** is a passive feature that further enhances Shield of Faith.

## Description

While the wearer has [Shield of Faith](https://bg3.wiki/wiki/Shield_of_Faith_(condition)) active, reduce all incoming damage by 2 and reflect damage received back at the attacker, who takes 1d4 [Necrotic](https://bg3.wiki/wiki/Necrotic) damage.

## Technical details

UID

`MAG_DarkJusticiar_Armor_Protection_Passive`

Stats functor context: `OnDamaged`, `OnStatusApplied`

## How to learn

Granted by the equipment:

- [Dark Justiciar Half-Plate](https://bg3.wiki/wiki/Dark_Justiciar_Half-Plate_(Very_Rare))

## Bugs

- If a a wearer of this item with [Sharran Retribution](https://bg3.wiki/wiki/Sharran_Retribution_(condition)) casts [Warding Bond](https://bg3.wiki/wiki/Warding_Bond) on an ally, when that ally takes damage, it may trigger an infinite Necrotic damage loop. This loop continues until either the ally or the caster dies; however, if both characters have enough hit points to survive the cycle for an extended period, the game usually freezes or crashes.
- Even though Shar's Protection is not listed as a passive feature on [Dark Justiciar Half-Plate (Rare)](https://bg3.wiki/wiki/Dark_Justiciar_Half-Plate_(Rare)), casting [Shar's Aegis](https://bg3.wiki/wiki/Shar%27s_Aegis) with that armour equipped still applies [Sharran Retribution](https://bg3.wiki/wiki/Sharran_Retribution_(condition)) to the wearer. However, only the damage reduction effect is functional.
