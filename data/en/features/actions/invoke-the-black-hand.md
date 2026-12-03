---
id: invoke-the-black-hand
title_en: Invoke the Black Hand
section: features/actions
source_url: https://bg3.wiki/wiki/Invoke_the_Black_Hand
source_revision: 433264
source_lastmod: '2026-11-28T13:25:29Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bugs
uids:
- Shout_WYR_CallForHelp_Bane_Gortash
- Interrupt_WYR_Gortash_Gortane
properties:
  Details: 'Recharge: Per combat'
---

# Invoke the Black Hand

**Invoke the Black Hand** is a [reaction](../../core-rules/resources.md) that allows Gortash to call upon [Bane](../../creatures/bane-deity.md) for aid, granting him lots of temporary hit points and new strength and powers. Gortash can use this reaction after reaching 75% [hit points](../../core-rules/hit-points.md).

## Description

Gortash calls upon Bane's tyrannical aid, gaining 150 [temporary hit points](../../core-rules/hit-points.md) along with new strength and powers.

## Properties

- **Details**: Recharge: Per combat

## Technical details

UIDs

`Shout_WYR_CallForHelp_Bane_Gortash`

Action triggered by the reaction

`Interrupt_WYR_Gortash_Gortane`

Reaction which triggers the action

Spell flags

[HasVerbalComponent](../../spells/technical/hasverbalcomponent-spell-flag.md), [IgnoreVisionBlock](../../spells/technical/ignorevisionblock-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), RangeIgnoreBlindness

## Grants:

- [The Closed Fist of Bane](../../spells/level-6/the-closed-fist-of-bane.md)
- [Tyrant's Bindings](../../spells/level-6/tyrants-bindings.md)
- [Empowered Unarmed Strike](empowered-unarmed-strike.md)

## Condition: Avatar of Tyranny

**[Avatar of Tyranny](../../conditions/avatar-of-tyranny.md)**

Duration: Until [long rest](../../core-rules/resting.md)

- Bane has come to Gortash's aid! Gortash has 150 [temporary hit points](../../core-rules/hit-points.md), [Advantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) [Checks](../../core-rules/abilities.md) and [Strength](../../core-rules/abilities/strength.md) [Saving Throws](../../core-rules/saving-throws.md)... And now has fearsome new powers!
- Affected entity gains an extra 1d4 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage to unarmed attacks and [Immunity](../../core-rules/resistances.md) to [Thunder](../../core-rules/damage-types/thunder.md), [Fire](../../core-rules/damage-types/fire.md), and [Force](../../core-rules/damage-types/force.md) damage.

## How to learn

Used by creatures: [Enver Gortash](../../creatures/enver-gortash.md)

## Bugs

- Despite possessing a verbal component, this reaction is usable by Gortash when [Silenced](../../conditions/silenced.md).
