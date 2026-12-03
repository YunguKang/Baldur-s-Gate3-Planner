---
id: ascendant-bite
title_en: Ascendant Bite
section: features/actions
source_url: https://bg3.wiki/wiki/Ascendant_Bite
source_revision: 286175
source_lastmod: '2026-11-28T13:26:58Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Sources of Necrotic damage
uids:
- Target_LOW_Astarion_VampireAscendant
properties:
  Cost: Bonus Action
  'Damage: 6~36': 6d6 Necrotic (to target)
  'Healing: 6~36': 6d6 Healing (to self)
  Details:
  - 'Melee: 1.5 m (5 ft)'
  - 'Recharge: Short rest'
---

# Ascendant Bite

**Ascendant Bite** is a class action usable only by [Astarion](../../creatures/astarion.md) if he completed his [quest](../../quests/the-pale-elf.md) by ascending. Ascendant Bite behaves similarly to [Vampire Bite](vampire-bite.md), healing 6d6 [Hit Points](../../core-rules/hit-points.md) damage and dealing 6d6 [Necrotic](../../core-rules/damage-types/necrotic.md) damage to the target.

## Description

Suck the blood from a living creature to heal yourself.

If the target is humanoid, you become [Happy](../../conditions/happy.md) and the target becomes [Bloodless](../../conditions/bloodless.md)

Biting a creature does not break stealth.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Damage: 6~36**: 6d6 [Necrotic](../../core-rules/damage-types/necrotic.md) (to target)
- **Healing: 6~36**: 6d6 [Healing](../../core-rules/healing.md) (to self)
- **Details**
  - Melee: 1.5 m (5 ft)
  - Recharge: [Short rest](../../core-rules/resting.md)

## Technical details

UID

`Target_LOW_Astarion_VampireAscendant`

Spell flags

CannotTargetItems, CannotTargetTerrain, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md), [Stealth](../../spells/technical/stealth-spell-flag.md)

## Condition: Happy

**[Happy](../../conditions/happy.md)**

Duration: Until [long rest](../../core-rules/resting.md)

- [Astarion's](../../creatures/astarion.md) vampiric hunger has been temporarily sated. +1 to all [Attack Rolls](../../core-rules/attacks.md), [Saving Throws](../../core-rules/saving-throws.md), and most [Ability Checks](../../core-rules/abilities.md).

## Condition: Bloodless

**[Bloodless](../../conditions/bloodless.md)**

Duration: Until [long rest](../../core-rules/resting.md)

- Feels a bit woozy. -1 to all [Attack Rolls](../../core-rules/attacks.md), [Saving Throws](../../core-rules/saving-throws.md), and most [Ability Checks](../../core-rules/abilities.md).

## How to learn

Other ways to learn:

- Only able to be learned by [Astarion](../../creatures/astarion.md) after becoming an ascendant vampire.

## Notes

- Ascendant Bite does not replace [Vampire Bite](vampire-bite.md); both attacks will be available after ascending.
- Cannot be used on [Undead](../../races/undead.md), [Plant](../../races/plant.md), [Elemental](../../races/elemental.md), [Ooze](../../creatures/ooze.md), and [Construct](../../creatures/construct.md) creature types.
- Cannot be used on creatures that are [Petrified](../../conditions/petrified.md).
