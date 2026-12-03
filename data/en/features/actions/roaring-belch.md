---
id: roaring-belch
title_en: Roaring Belch
section: features/actions
source_url: https://bg3.wiki/wiki/Roaring_Belch
source_revision: 356016
source_lastmod: '2026-11-28T13:28:13Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Constitution saving throws
- Actions
- Sources of Bludgeoning damage
- Bugs
- Actions that push or pull
uids:
- Zone_Belch_Physical_Brewer
properties:
  Cost: Action
  'Damage: 3~30 + modifiers': 3d10 + Strength modifier Bludgeoning
  Details:
  - 'CON Save (Spell save DC) (On Save: Targets still take half damage.)'
  - 'Range: Self'
  - 'AoE: 4 m (13 ft) Cone'
  - 'Pushes: 5 m (17 ft)'
  - 'Recharge: Per turn'
---

# Roaring Belch

**Roaring Belch** is an action available to [Thisobald Thorm](https://bg3.wiki/wiki/Thisobald_Thorm) while he has the condition [Gaseous Reflux](https://bg3.wiki/wiki/Gaseous_Reflux).

## Description

Let out a colossal burp and possibly push nearby objects and creatures back 5 m (17 ft).

On a successful Constitution [Saving Throw](https://bg3.wiki/wiki/Saving_Throw), target still takes half damage.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 3~30 + modifiers**: 3d10 + [Strength modifier](https://bg3.wiki/wiki/Strength#Strength_modifier_chart) [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning)
- **Details**
  - [CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC)) (On Save: Targets still take half damage.)
  - Range: Self
  - AoE: 4 m (13 ft) Cone
  - Pushes: 5 m (17 ft)
  - Recharge: Per turn

## Technical details

UID

`Zone_Belch_Physical_Brewer`

Spell flags

[IgnoreSilence](https://bg3.wiki/wiki/IgnoreSilence_(spell_flag)), [IsEnemySpell](https://bg3.wiki/wiki/IsEnemySpell_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag))

## How to learn

Used by creatures: [Thisobald Thorm](https://bg3.wiki/wiki/Thisobald_Thorm)

## Notes

- Thisobald appears to be more likely to use this action after a player character casts a spell requiring concentration that affects him or uses a persistent spell like [Shadow Blade](https://bg3.wiki/wiki/Shadow_Blade), particularly after his supporting zombies have been killed. Otherwise he will simply use his weapon attack.[*verify*]
- This action does not apply toward [Moderately Inebriated](https://bg3.wiki/wiki/Moderately_Inebriated) or [Profoundly Intoxicated](https://bg3.wiki/wiki/Profoundly_Intoxicated), despite using a similar animation and AOE damage effect as some of the regurgitations.

## Bugs

- The tooltip says that the attack deals [Thunder](https://bg3.wiki/wiki/Thunder) damage, and on a successful save, the damage type is indeed [Thunder](https://bg3.wiki/wiki/Thunder) instead of [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning).
