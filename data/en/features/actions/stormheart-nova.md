---
id: stormheart-nova
title_en: Stormheart Nova
section: features/actions
source_url: https://bg3.wiki/wiki/Stormheart_Nova
source_revision: 433258
source_lastmod: '2026-11-28T13:27:31Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Actions
- Sources of Lightning damage
- Bugs
- Actions that push or pull
uids:
- Projectile_SuperNova_Dragon_Skeletal
properties:
  Cost: Action
  'Damage: 18~180': 18d10 Lightning
  Details:
  - 'DEX Save (Spell save DC) (On Save: Targets still take half damage and are not pushed back. [ See: Bugs ])'
  - 'Range: Self'
  - 'AoE: 40 m (133 ft) Radius'
  - 'Pushes: 2 m (7 ft)'
  - 'Recharge: Per turn'
---

# Stormheart Nova

> See also: [Gather Power](gather-power.md)

**Stormheart Nova** is a unique class action available only to [Ansur](../../creatures/ansur.md). After [Gathering Power](gather-power.md), Ansur will use this action to unleash a devastating blast of lightning damage, hitting every creature who has not taken cover.

## Description

Blast the entire arena with an explosion of lightning, possibly [Shocking](../../conditions/shocked.md) your foes.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 18~180**: 18d10 [Lightning](../../core-rules/damage-types/lightning.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) (On Save: Targets still take half damage and are not pushed back.*[See: Bugs]*)
  - Range: Self
  - AoE: 40 m (133 ft) Radius
  - Pushes: 2 m (7 ft)
  - Recharge: Per turn

## Technical details

UID

`Projectile_SuperNova_Dragon_Skeletal`

Spell flags

[CanAreaDamageEvade](../../spells/technical/canareadamageevade-spell-flag.md), CannotTargetCharacter, CannotTargetItems, [HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), RangeIgnoreSourceBounds, RangeIgnoreTargetBounds, [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## Condition: Shocked

**[Shocked](../../conditions/shocked.md)**

Duration: 2 turns

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Cannot take [Reactions](../../core-rules/resources.md) and has [Disadvantage](../../core-rules/advantage.md) on [Ability Checks](../../core-rules/abilities.md) and [Saving Throws](../../core-rules/saving-throws.md) using [Dexterity](../../core-rules/abilities/dexterity.md).

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 2 turns

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Used by creatures: [Ansur](../../creatures/ansur.md)

## Bugs

- Stormheart Nova is supposed to give targets a saving throw to halve its damage, but because the spell is cast via scripting, this saving throw does not occur, and every character hit by Stormheart Nova takes full damage and is pushed back.
