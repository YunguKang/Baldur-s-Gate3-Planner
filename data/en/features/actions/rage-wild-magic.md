---
id: rage-wild-magic
title_en: 'Rage: Wild Magic'
section: features/actions
source_url: https://bg3.wiki/wiki/Rage:_Wild_Magic
source_revision: 439499
source_lastmod: '2026-11-28T13:23:57Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Rage actions
- Bugs
uids:
- Shout_Rage_WildMagic
properties:
  Cost: Bonus Action + Rage Charge
  Details:
  - 'Range: Self'
  - 'Duration: 10 turns'
---

# Rage: Wild Magic

> This article is about the Wild Magic version of the Rage action. For other uses, see [Rage (disambiguation)](https://bg3.wiki/wiki/Rage_(disambiguation)).

**Rage: Wild Magic** is a [Wild Magic](../../classes/subclasses/wild-magic-barbarian-subclass.md) barbarian bonus action. It replaces normal [Rage](rage.md) and triggers a random magical effect when entering the rage.

## Description

Enter a [Rage](../../conditions/rage-condition.md) that releases all the magic roiling inside you, causing a random magical effect.

Gain [Resistance](../../core-rules/resistances.md) to physical damage, and [Advantage](../../core-rules/advantage.md) on Strength [Ability Checks](../../core-rules/abilities.md) and [saves](../../core-rules/saving-throws.md).

Available only in combat.<br>Rage ends early if you don't attack an enemy or take damage each turn.<br>You can't cast or concentrate on spells while raging.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md) + [Rage Charge](../other/rage-charge.md)
- **Details**
  - Range: Self
  - Duration: 10 turns

## Magical Effects

| Effect | Description |
|---|---|
| [Bolt of Light](https://bg3.wiki/wiki/Wild_Magic:_Bolt_of_Light) | Each turn, as a [Bonus Action](../../core-rules/resources.md), choose to shoot a Bolt of Light from your chest at a target within 10 m (33 ft) of you. Wild Magic: Bolt of Light deals 1d6 [Radiant](../../core-rules/damage-types/radiant.md) damage and [Blinds](../../conditions/blinded.md) the target on a failed [DC](../../core-rules/dice-rolls.md) 12 [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md) for 1 turn. |
| [Dark Tendrils](https://bg3.wiki/wiki/Wild_Magic:_Dark_Tendrils) | Shadowy tendrils lash outwards from you. Each creature within 9 m (30 ft) of you must succeed a [DC](../../core-rules/dice-rolls.md) 12 [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md) or take 1d12 [Necrotic](../../core-rules/damage-types/necrotic.md) damage. Additionally, you gain 1d12 [temporary hit points](../../core-rules/hit-points.md). |
| [Intangible Spirit](https://bg3.wiki/wiki/Wild_Magic:_Intangible_Spirit) | Each turn, as a [Bonus Action](../../core-rules/resources.md), choose to summon a spectral flumph within 10 m (33 ft) of you. The flumph explodes at the end of your turn, dealing 1d6 [Force](../../core-rules/damage-types/force.md) damage to anyone within 4.5 m (15 ft) on a failed [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throw](../../core-rules/saving-throws.md). The DC is based on the summoner's Constitution modifier. |
| [Magic Retribution](https://bg3.wiki/wiki/Wild_Magic:_Magic_Retribution) | You are protected by wild, vengeful magic. Enemies that hit you take 1d6 [Force](../../core-rules/damage-types/force.md) damage in retaliation. |
| [Protective Lights](https://bg3.wiki/wiki/Wild_Magic:_Protective_Lights) | You, and any allies within 3 m (10 ft) of you, have a +1 bonus to [Armour Class](../../core-rules/armour-class.md). |
| [Teleport](https://bg3.wiki/wiki/Wild_Magic:_Teleport_(barbarian)) | Each turn, as a [Bonus Action](../../core-rules/resources.md), choose to Teleport to an unoccupied space you can see within 18 m (60 ft) |
| [Vine Growth](https://bg3.wiki/wiki/Wild_Magic:_Vine_Growth) | Flowers and vines spread outward from you in a radius of 4.5 m (15 ft) creating [Difficult Terrain](../../conditions/difficult-terrain.md) for everyone other than you. |
| [Weapon Infusion](https://bg3.wiki/wiki/Wild_Magic:_Weapon_Infusion) | Magic infuses your weapon. It deals an additional 1d6 [Force](../../core-rules/damage-types/force.md) damage and gains the [Light](../../equipment/weapon-properties/light-weapon-property.md) and [Thrown](../../equipment/weapon-properties/thrown.md) properties. If thrown, it immediately reappears in your hand. |

## At higher levels

At level 9, the bonus damage to attacks increases to **+3**.

## Technical details

UID

`Shout_Rage_WildMagic`

## Condition: Rage

**[Rage](../../conditions/rage-condition.md)**

Duration: 10 turns

- Deals an additional 2 (increased to 3 at level 9) damage with melee and improvised weapons, unarmed strikes, and while throwing objects.
- Has [resistance](../../core-rules/resistances.md) to [Physical](../../core-rules/damage.md) damage, and [Advantage](../../core-rules/advantage.md) on Strength [Checks](../../core-rules/abilities.md) and [Saving Throws](../../core-rules/saving-throws.md).
- Cannot cast or concentrate on [Spells](../../spells/spells.md).

## Condition: Rage Impeded

**[Rage Impeded](https://bg3.wiki/wiki/Rage_Impeded)**

Duration: Permanent

- Weighed down by [Heavy Armour](../../equipment/armour/armour.md). Until the armour is removed, [Raging](rage.md) won't grant extra damage, [resistance](../../core-rules/damage.md) to physical damage, or [Advantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) [Checks](../../core-rules/abilities.md) and [Saving Throws](../../core-rules/saving-throws.md).

## How to learn

Classes:

- Class level 3: [Wild Magic (barbarian subclass)](../../classes/subclasses/wild-magic-barbarian-subclass.md)

## Bugs

- This version of Rage is usable when already affected by Rage once the Barbarian reaches level 9.
- The condition which is responsible for blocking spell casting while under the effects of Rage is not immediately applied when using Rage: Wild Magic, and is instead applied after the Wild Magic surge occurs. This leaves a very brief moment, before the Wild Magic surge, where a Wild Magic Barbarian can still cast spells while under the effects of Rage.
