---
id: drunken-technique
title_en: Drunken Technique
section: features/actions
source_url: https://bg3.wiki/wiki/Drunken_Technique
source_revision: 417994
source_lastmod: '2026-11-28T13:28:46Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee unarmed attacks
- Bonus actions
- Ki actions
- Sources of Bludgeoning damage
- Bugs
uids:
- Target_DrunkenTechnique
properties:
  Cost: Bonus Action + Ki Point
  Damage: Unarmed Bludgeoning + Unarmed Bludgeoning
  Details:
  - Melee Unarmed Attack Roll
  - 'Melee: 1.5 m (5 ft)'
---

# Drunken Technique

**Drunken Technique** is a [Way of the Drunken Master](../../classes/subclasses/way-of-the-drunken-master.md) monk class action. It is an enhanced variant of [Flurry of Blows](flurry-of-blows.md) that grants additional movement.

## Description

Punch twice in quick succession and grant yourself an additional 3 m (10 ft) movement and the benefits of [Disengage](disengage.md).

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md) + [Ki Point](../other/ki-point.md)
- **Damage**: Unarmed [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)+ Unarmed [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)

## Technical details

UID

`Target_DrunkenTechnique`

Spell flags

DisableBlood, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Condition: Drunken Technique

**[Drunken Technique](https://bg3.wiki/wiki/Drunken_Technique_(condition))**

Duration: 1 turn

- You gain an additional 3 m (10 ft) movement and can move without provoking [Opportunity Attacks](../passive/opportunity-attack.md).

## How to learn

Classes:

- Class level 3: [Way of the Drunken Master](../../classes/subclasses/way-of-the-drunken-master.md)

## Notes

- This attack is equivalent to two [Unarmed Strikes](unarmed-strike.md) and is affected by everything that applies to normal unarmed attacks such as [Martial Arts: Deft Strikes](../passive/martial-arts-deft-strikes.md) and [Martial Arts: Dextrous Attacks](../passive/martial-arts-dextrous-attacks.md).

## Bugs

- This attack does not trigger [Cloak of Cunning Brume](../../equipment/cloaks/cloak-of-cunning-brume.md) despite granting the benefits of [Disengage](disengage.md).
