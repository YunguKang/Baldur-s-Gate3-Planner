---
id: ochre-sputum-acid
title_en: Ochre Sputum (acid)
section: features/actions
source_url: https://bg3.wiki/wiki/Ochre_Sputum_(acid)
source_revision: 421435
source_lastmod: '2026-11-28T13:27:52Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Ranged unarmed attacks
- Actions
- Sources of Acid damage
- Bugs
uids:
- Projectile_ToxicSpit_Ooze
properties:
  Cost: Action
  'Damage: 2~12': 2d6 Acid
  Details:
  - Ranged Unarmed Attack Roll
  - 'Range: 12 m (40 ft)'
  - 'Creates Area: Acid'
---

# Ochre Sputum (acid)

> This article is about the version of the ability used by Ochre Jellies. For the version used by Greaseballs, see [Ochre Sputum (grease)](ochre-sputum-grease.md).

**Ochre Sputum** is a class action available to [Ochre Jellies](../../creatures/ochre-jelly.md) that allows them to spit acid at a target, leaving a surface.

## Description

Spit out an acidic substance and create an [Acid](../../core-rules/surfaces/acid-surface.md) surface on impact.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~12**: 2d6 [Acid](../../core-rules/damage-types/acid.md)
- **Details**
  - Ranged Unarmed [Attack Roll](../../core-rules/attacks.md)
  - Range: 12 m (40 ft)
  - Creates Area: Acid

## Technical details

UID

`Projectile_ToxicSpit_Ooze`

Spell flags

[HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md)

## Area: Acid

**[Acid](../../core-rules/surfaces/acid-surface.md)**Duration: 3 turnsAoE: 1 m (3 ft) Radius Reduces [Armour Class](../../core-rules/armour-class.md) by 2. Type: [Surface](../../core-rules/areas.md) Condition: Acid **[Acid](../../conditions/acid-condition.md)**Duration: Whilst on surface • Reduces [Armour Class](../../core-rules/armour-class.md) by 2.

## How to learn

Used by creatures: [Ochre Jelly](../../creatures/ochre-jelly.md)

## Bugs

- The in-game tooltip indicates that this attack can inflict [Poisoned](../../conditions/poisoned.md) and involves a [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md), but this is not true.
