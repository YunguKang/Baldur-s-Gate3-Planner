---
id: storms-fury
title_en: Storm's Fury
section: features/actions
source_url: https://bg3.wiki/wiki/Storm's_Fury
source_revision: 444611
source_lastmod: '2026-11-28T13:25:02Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Strength saving throws
- Reactions
- Sources of Lightning damage
- Bugs
- Actions that push or pull
uids:
- Target_StormsFury
properties:
  Cost: Reaction
  Damage: (Sorcerer Level) Lightning
  Details:
  - 'STR Save (Spell save DC) (On Save: Target still takes the full damage, but is not pushed away.)'
  - 'Pushes: 6 m (20 ft)'
---

# Storm's Fury

> For the reaction that triggers this action and the passive that grants it, see [Storm's Fury (passive feature)](https://bg3.wiki/wiki/Storm%27s_Fury_(passive_feature))

**Storm's Fury** is a [Storm Sorcery](https://bg3.wiki/wiki/Storm_Sorcery) sorcerer class action triggered by the [Storm's Fury](https://bg3.wiki/wiki/Storm%27s_Fury_(passive_feature)) passive. When struck by a melee attacker, the sorcerer can use this reaction push the attacker away with a blast of lightning damage.

## Description

When struck by a melee attack, you may deal [Lightning](https://bg3.wiki/wiki/Lightning) damage to the attacker and possibly push them back 6 m (20 ft).

## Properties

- **Cost**: [Reaction](https://bg3.wiki/wiki/Resources#Reaction)
- **Damage**: (Sorcerer Level) [Lightning](https://bg3.wiki/wiki/Lightning)
- **Details**
  - [STR](https://bg3.wiki/wiki/Strength) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC)) (On Save: Target still takes the full damage, but is not pushed away.)
  - Pushes: 6 m (20 ft)

## Technical details

UID

`Target_StormsFury`

Spell flags

[IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag))

## How to learn

Classes:

- Class level 11: [Storm Sorcery](https://bg3.wiki/wiki/Storm_Sorcery)

## Notes

- Prior to Patch 8, this reaction incorrectly dealt [Thunder](https://bg3.wiki/wiki/Thunder) damage.

## Bugs

- The retaliatory attack is still incorrectly flagged with a `DamageType` of Thunder.
