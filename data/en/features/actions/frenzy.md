---
id: frenzy
title_en: Frenzy
section: features/actions
source_url: https://bg3.wiki/wiki/Frenzy
source_revision: 418709
source_lastmod: '2026-11-28T13:22:03Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Rage actions
- Bugs
uids:
- Shout_Rage_Frenzy
properties:
  Cost: Bonus Action + Rage Charge
  Details: 'Range: Self'
---

# Frenzy

**Frenzy** is a [Berserker](../../classes/subclasses/berserker.md) [barbarian](../../classes/barbarian.md) bonus action that is a variant of [Rage](rage.md). It turns the Berserker's anger into an uncontrollable fury and grants additional abilities in addition to those from Rage. Wearing [Heavy Armour](../../equipment/armour/armour.md) triggers the [Rage Impeded](../../conditions/rage-impeded.md) condition, removing some benefits of Frenzy.

## Description

Your [Rage](../../conditions/rage-condition.md) turns into a frenzy! You gain [Frenzied Strike](frenzied-strike.md) and [Enraged Throw](enraged-throw.md). You can also make an [Improvised Melee Weapon](improvised-melee-weapon-bonus-action.md) attack as a bonus action.

Deal 2 extra damage with melee and improvised weapons, and throwing. Gain [Resistance](../../core-rules/resistances.md) to physical damage, and [Advantage](../../core-rules/advantage.md) on Strength [Checks](../../core-rules/abilities.md) and [Saving Throws](../../core-rules/saving-throws.md).

Available only in combat.<br>Rage ends early if you don't attack an enemy or take damage each turn.<br>You can't cast or concentrate on spells while raging.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md) + [Rage Charge](../other/rage-charge.md)
- **Details**: Range: Self

## At higher levels

At level 9, the bonus damage to attacks granted by Frenzy increases to **+3**.

## Technical details

UID

`Shout_Rage_Frenzy`

## Grants:

- [Frenzied Strike](frenzied-strike.md)
- [Enraged Throw](enraged-throw.md)
- [Improvised Melee Weapon (Bonus Action)](improvised-melee-weapon-bonus-action.md)

## Condition: Frenzied

**[Frenzied](../../conditions/frenzied.md)**

Duration: 10 turns

- Deal an additional 2 (increased to 3 at level 9) damage with melee and improvised weapons, and when throwing objects.
- Also has Resistance to [physical damage](../../core-rules/damage.md), and [Advantage](../../core-rules/advantage.md) on Strength [checks](../../core-rules/abilities.md) and [saving throws](../../core-rules/saving-throws.md).
- Cannot cast or concentrate on [spells](../../spells/spells.md).

## Condition: Rage Impeded

**[Rage Impeded](../../conditions/rage-impeded.md)**

Duration: Permanent

- Weighed down by [Heavy Armour](../../equipment/armour/armour.md). Until the armour is removed, [Raging](rage.md) won't grant extra damage, [resistance](../../core-rules/damage.md) to physical damage, or [Advantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) [Checks](../../core-rules/abilities.md) and [Saving Throws](../../core-rules/saving-throws.md).

## How to learn

Classes:

- Class level 3: [Berserker](../../classes/subclasses/berserker.md)

Used by creatures: [Abby](../../creatures/abby.md), [Bombasto](../../creatures/bombasto.md), [Gleeful Clong](../../creatures/gleeful-clong.md), [Inku Neza](../../creatures/inku-neza.md), [Lord Jannath's Bodyguard](../../creatures/lord-jannaths-bodyguard.md), and [Morgya](../../creatures/morgya.md)

## Bugs

- This version of Rage is usable when already affected by Rage once the Barbarian reaches level 9.
