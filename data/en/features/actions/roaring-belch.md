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

**Roaring Belch** is an action available to [Thisobald Thorm](../../creatures/thisobald-thorm.md) while he has the condition [Gaseous Reflux](../../conditions/gaseous-reflux.md).

## Description

Let out a colossal burp and possibly push nearby objects and creatures back 5 m (17 ft).

On a successful Constitution [Saving Throw](../../core-rules/saving-throws.md), target still takes half damage.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 3~30 + modifiers**: 3d10 + [Strength modifier](../../core-rules/abilities/strength.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) (On Save: Targets still take half damage.)
  - Range: Self
  - AoE: 4 m (13 ft) Cone
  - Pushes: 5 m (17 ft)
  - Recharge: Per turn

## Technical details

UID

`Zone_Belch_Physical_Brewer`

Spell flags

[IgnoreSilence](../../spells/technical/ignoresilence-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## How to learn

Used by creatures: [Thisobald Thorm](../../creatures/thisobald-thorm.md)

## Notes

- Thisobald appears to be more likely to use this action after a player character casts a spell requiring concentration that affects him or uses a persistent spell like [Shadow Blade](../../spells/level-2/shadow-blade.md), particularly after his supporting zombies have been killed. Otherwise he will simply use his weapon attack.[*verify*]
- This action does not apply toward [Moderately Inebriated](../../conditions/moderately-inebriated.md) or [Profoundly Intoxicated](../../conditions/profoundly-intoxicated.md), despite using a similar animation and AOE damage effect as some of the regurgitations.

## Bugs

- The tooltip says that the attack deals [Thunder](../../core-rules/damage-types/thunder.md) damage, and on a successful save, the damage type is indeed [Thunder](../../core-rules/damage-types/thunder.md) instead of [Bludgeoning](../../core-rules/damage-types/bludgeoning.md).
