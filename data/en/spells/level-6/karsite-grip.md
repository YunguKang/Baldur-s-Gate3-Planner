---
id: karsite-grip
title_en: Karsite Grip
section: spells/level-6
source_url: https://bg3.wiki/wiki/Karsite_Grip
source_revision: 420031
source_lastmod: '2026-11-28T13:27:58Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Honour mode
- Spells
- Level 6 Spells
- Evocation spells
- Dexterity saving throws
- Actions
- Sources of Force damage
uids:
- Projectile_EnnervationRay
properties:
  Cost: Action
  'Damage: 8~64': 8d8 Force
  Details:
  - 'DEX Save (DC 20) (On Save: Targets still take half damage.)'
  - 'Range: 60 m (200 ft)'
---

# Karsite Grip

This page is about content exclusive to [Honour mode](../../core-rules/difficulty.md).

**Karsite Grip** is a [level 6 evocation spell](../spells.md). This spell, cast once per round by the [Crown of Karsus](../../items/other/crown-of-karsus.md) on [Honour Mode](../../core-rules/difficulty.md), fires a deadly and disoriented force beam between up to four targets. It cannot be learned by party members.

## Description

Crush a creature's being with pure Netherese energy that can fork across to three other targets within 8m.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 8~64**: 8d8 [Force](../../core-rules/damage-types/force.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 20) (On Save: Targets still take half damage.)
  - Range: 60 m (200 ft)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Projectile_EnnervationRay`

Spell flags

[HasHighGroundRangeExtension](../technical/hashighgroundrangeextension-spell-flag.md), [IgnoreVisionBlock](../technical/ignorevisionblock-spell-flag.md), ImmediateCast, [IsSpell](../technical/isspell-spell-flag.md), RangeIgnoreBlindness

## Condition: Dazed

**[Dazed](../../conditions/dazed.md)**

Duration: 1 turn

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 20)

- Has [Disadvantage](../../core-rules/advantage.md) on [Wisdom](../../core-rules/abilities/wisdom.md) [Saving Throws](../../core-rules/saving-throws.md), can't take [Reactions](../../core-rules/resources.md), and loses the [Dexterity](../../core-rules/abilities/dexterity.md) bonus to their [Armour Class](../../core-rules/armour-class.md).
- Removed if an ally [Helps](../../features/actions/help.md) this creature.

## Condition: Weak Grip

**[Weak Grip](../../conditions/weak-grip.md)**

Duration: 1 turn

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 20)

- Has [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md) and [Strength](../../core-rules/abilities/strength.md) [Saving Throws](../../core-rules/saving-throws.md).
- Removed if an ally [Helps](../../features/actions/help.md) this creature.

## How to learn

Used by creatures: [Crown of Karsus](../../items/other/crown-of-karsus.md)
