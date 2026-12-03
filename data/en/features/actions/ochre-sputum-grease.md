---
id: ochre-sputum-grease
title_en: Ochre Sputum (grease)
section: features/actions
source_url: https://bg3.wiki/wiki/Ochre_Sputum_(grease)
source_revision: 421436
source_lastmod: '2026-11-28T13:28:43Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Class actions
- Actions
- Sources of Acid damage
- Bugs
uids:
- Projectile_LOW_GreaseWizard_Ooze_Spit
properties:
  Cost: Action
  'Damage: 2~12': 2d6 Acid
  Details:
  - Attack Roll
  - 'Range: 18 m (60 ft)'
  - 'Creates Area: Grease'
---

# Ochre Sputum (grease)

> This article is about the version of the ability used by Greaseballs. For the version used by Ochre Jellies, see [Ochre Sputum (acid)](ochre-sputum-acid.md).

**Ochre Sputum** is a class action available to [Greaseballs](../../creatures/greaseball.md) that allows them to spit acid at a target, leaving behind a grease surface.

## Description

Spit out an acidic substance and create a [Grease](../../core-rules/surfaces/grease-surface.md) surface on impact.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~12**: 2d6 [Acid](../../core-rules/damage-types/acid.md)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - Range: 18 m (60 ft)
  - Creates Area: Grease

## Technical details

UID

`Projectile_LOW_GreaseWizard_Ooze_Spit`

Spell flags

[HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md)

## Area: Grease

**[Grease](../../core-rules/surfaces/grease-surface.md)**Duration: 3 turnsAoE: 1 m (3 ft) Radius Difficult terrain - [movement speed](../../core-rules/resources.md) is halved and creatures may fall Prone. Flammable. Type: [Surface](../../core-rules/areas.md) Condition: Prone **[Prone](../../conditions/prone.md)**Duration: 1 turn[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) • Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).<br>• Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.<br>• A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.<br>• Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).<br>• If a creatures falls Prone on its turn, the turn immediately ends. Condition: Difficult Terrain **[Difficult Terrain](../../conditions/difficult-terrain.md)**Duration: Whilst on surface • [Movement Speed](../../core-rules/resources.md) halved

## How to learn

Used by creatures: [Greaseball](../../creatures/greaseball.md)

## Bugs

- The in-game description mentions it creates an [Acid](../../core-rules/surfaces/acid-surface.md) surface when instead it creates a [Grease](../../core-rules/surfaces/grease-surface.md) surface. It also says it inflicts [Poisoned](../../conditions/poisoned.md) and involves a [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md) save, but this is not true either.
