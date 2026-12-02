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

> This article is about the version of the ability available to Berserkers. For the version used by Boar companions, see [Frenzied Strike (Boar)](https://bg3.wiki/wiki/Frenzied_Strike_(Boar)).

**Frenzied Strike** is a [Berserker](https://bg3.wiki/wiki/Berserker) [barbarian](https://bg3.wiki/wiki/Barbarian) bonus action. This ability allows the Berserker to make a melee attack as a bonus action once per turn while frenzied.

## Description

As a bonus action, make a melee attack with your equipped weapon.

Will cause a stack of [Frenzied Strain](https://bg3.wiki/wiki/Frenzied_Strain) on the barbarian.

Must be Enraged.

## Properties

- **Cost**: [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action)
- **Damage**: Normal weapon damage
- **Details**
  - Melee Weapon [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - Range: Normal weapon range
  - Recharge: Per turn

## Technical details

UID

`Target_FrenziedStrike`

Spell flags

[IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Condition: Frenzied Strain

**[Frenzied Strain](https://bg3.wiki/wiki/Frenzied_Strain)**

Duration: 1 turn

- Using Frenzied Strike adds a stack of Frenzied Strain. The barbarian takes a **-1** penalty on [Attack Rolls](https://bg3.wiki/wiki/Attack_Rolls) for every stack.
- All stacks are removed when [Frenzy](https://bg3.wiki/wiki/Frenzy) ends.

## How to learn

Classes:

- Class level 3: [Berserker](https://bg3.wiki/wiki/Berserker)

Used by creatures: [Abby](https://bg3.wiki/wiki/Abby), [Bombasto](https://bg3.wiki/wiki/Bombasto), [Gleeful Clong](https://bg3.wiki/wiki/Gleeful_Clong), [Inku Neza](https://bg3.wiki/wiki/Inku_Neza), and [Lord Jannath's Bodyguard](https://bg3.wiki/wiki/Lord_Jannath%27s_Bodyguard)

## Bugs

- This attack no longer applies Frenzied Strain once the Barbarian reaches level 9.
