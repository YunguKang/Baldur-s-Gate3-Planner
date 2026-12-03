---
id: frenzied-strike
title_en: Frenzied Strike
section: features/actions
source_url: https://bg3.wiki/wiki/Frenzied_Strike
source_revision: 418707
source_lastmod: '2026-11-28T13:22:03Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee weapon attacks
- Bonus actions
- Bugs
uids:
- Target_FrenziedStrike
properties:
  Cost: Bonus Action
  Damage: Normal weapon damage
  Details:
  - Melee Weapon Attack Roll
  - 'Range: Normal weapon range'
  - 'Recharge: Per turn'
---

# Frenzied Strike

> This article is about the version of the ability available to Berserkers. For the version used by Boar companions, see [Frenzied Strike (Boar)](frenzied-strike-boar.md).

**Frenzied Strike** is a [Berserker](../../classes/subclasses/berserker.md) [barbarian](../../classes/barbarian.md) bonus action. This ability allows the Berserker to make a melee attack as a bonus action once per turn while frenzied.

## Description

As a bonus action, make a melee attack with your equipped weapon.

Will cause a stack of [Frenzied Strain](../../conditions/frenzied-strain.md) on the barbarian.

Must be Enraged.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Damage**: Normal weapon damage
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - Range: Normal weapon range
  - Recharge: Per turn

## Technical details

UID

`Target_FrenziedStrike`

Spell flags

[IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Frenzied Strain

**[Frenzied Strain](../../conditions/frenzied-strain.md)**

Duration: 1 turn

- Using Frenzied Strike adds a stack of Frenzied Strain. The barbarian takes a **-1** penalty on [Attack Rolls](../../core-rules/attacks.md) for every stack.
- All stacks are removed when [Frenzy](frenzy.md) ends.

## How to learn

Classes:

- Class level 3: [Berserker](../../classes/subclasses/berserker.md)

Used by creatures: [Abby](../../creatures/abby.md), [Bombasto](../../creatures/bombasto.md), [Gleeful Clong](../../creatures/gleeful-clong.md), [Inku Neza](../../creatures/inku-neza.md), and [Lord Jannath's Bodyguard](../../creatures/lord-jannaths-bodyguard.md)

## Bugs

- This attack no longer applies Frenzied Strain once the Barbarian reaches level 9.
