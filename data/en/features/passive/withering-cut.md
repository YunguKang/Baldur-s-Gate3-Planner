---
id: withering-cut
title_en: Withering Cut
section: features/passive
source_url: https://bg3.wiki/wiki/Withering_Cut
source_revision: 425439
source_lastmod: '2026-11-28T13:24:13Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Passive item features
- Bugs
- Passive features
uids:
- MAG_TheDueller_WitheringCut_Passive
- Interrupt_TheDueller_WitheringCut
---

# Withering Cut

**Withering Cut** is a passive feature that lets the wielder deal extra damage using a reaction.

## Description

On a hit with a melee weapon, use a [Reaction](https://bg3.wiki/wiki/Resources#Reaction) to deal additional [Necrotic](https://bg3.wiki/wiki/Necrotic) damage equal to your [Proficiency Bonus](https://bg3.wiki/wiki/Proficiency_Bonus).

## Technical details

UID

`MAG_TheDueller_WitheringCut_Passive`

## Reaction: Withering Cut

Withering Cut (Reaction)

When you hit a creature with melee weapon, you can spend a reaction to deal additional Necrotic damage equal to your [Proficiency Bonus](https://bg3.wiki/wiki/Proficiency_Bonus).

- Targets: Enemy
- Ask
- UID `Interrupt_TheDueller_WitheringCut`

## How to learn

Granted by the weapons:

- [Duellist's Prerogative](https://bg3.wiki/wiki/Duellist%27s_Prerogative)

## Bugs

- The reaction triggers on attacks that are already killing blows, wasting a reaction point for no additional damage benefit.
- A hidden technical condition, which is responsible for applying a visual effect to struck targets, triggers the passives from [Boots of Stormy Clamour](https://bg3.wiki/wiki/Boots_of_Stormy_Clamour), [Coldbrim Hat](https://bg3.wiki/wiki/Coldbrim_Hat), and [Diadem of Arcane Synergy](https://bg3.wiki/wiki/Diadem_of_Arcane_Synergy).
