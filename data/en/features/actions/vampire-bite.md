---
id: vampire-bite
title_en: Vampire Bite
section: features/actions
source_url: https://bg3.wiki/wiki/Vampire_Bite
source_revision: 403290
source_lastmod: '2026-11-28T13:23:48Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Sources of Piercing damage
- Bugs
- Unique actions
- Sources of healing
uids:
- Target_VampireBite_Astarion
properties:
  Cost: Bonus Action
  'Damage: 2~8': 2d4 Piercing (if Astarion is not Hiding)
  'Healing: 2~8': 2d4 Healing (if the target is alive and not Gale or Karlach)
  Details:
  - 'Melee: 1.5 m (5 ft)'
  - 'Targets: A creature that is not an undead, plant, elemental, ooze, construct, or Petrified'
  - 'Recharge: Short rest'
---

# Vampire Bite

**Vampire Bite** is a unique action available to [Astarion](../../creatures/astarion.md). It can be used without breaking stealth, deals piercing damage, heals Astarion, and increases his abilities while debilitating the target.

- Origin Astarion gets access to the Vampire Bite action after completing the [prologue](../../quests/escape-the-nautiloid.md) and waking up on the beach.
- Companion Astarion gets access to the Vampire Bite action after he is outed as a vampire.

## Description

Suck the blood from a living creature to regain [hit points](../../core-rules/hit-points.md). The target takes 2d4 [Piercing](../../core-rules/damage-types/piercing.md) damage, but not if it is [Sleeping](../../conditions/sleeping.md)*[See: Bugs]* or you are [Hiding](../../conditions/hiding.md).

If the target is [humanoid](../../races/humanoid.md), you become [Happy](../../conditions/happy.md) and the target becomes [Bloodless](../../conditions/bloodless.md).

Biting a creature does not break stealth.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Damage: 2~8**: 2d4 [Piercing](../../core-rules/damage-types/piercing.md) (if Astarion is not Hiding)
- **Healing: 2~8**: 2d4 [Healing](../../core-rules/healing.md) (if the target is alive and not Gale or Karlach)
- **Details**
  - Melee: 1.5 m (5 ft)
  - Targets: A creature that is not an [undead](../../races/undead.md), [plant](../../races/plant.md), [elemental](../../races/elemental.md), [ooze](../../creatures/ooze.md), [construct](../../creatures/construct.md), or [Petrified](../../conditions/technical/petrified-status-group.md)
  - Recharge: [Short rest](../../core-rules/resting.md)

## Technical details

UID

`Target_VampireBite_Astarion`

Spell flags

CannotTargetItems, CannotTargetTerrain, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md), [Stealth](../../spells/technical/stealth-spell-flag.md)

## Condition: Happy

**[Happy](../../conditions/happy.md)**

Duration: Until [long rest](../../core-rules/resting.md)

- [Astarion's](../../creatures/astarion.md) vampiric hunger has been temporarily sated. +1 to all [Attack Rolls](../../core-rules/attacks.md), [Saving Throws](../../core-rules/saving-throws.md), and most [Ability Checks](../../core-rules/abilities.md).

## How to learn

Used by creatures: [Astarion](../../creatures/astarion.md)

## Notes

- Attempting to use this action on the following creatures neither heals Astarion nor grants the Happy condition, and also causes an additional effect:
  - [Karlach](../../creatures/karlach.md) before her heart is [upgraded twice](../passive/heart-ablaze.md) – inflicts 3 turns of [Burning](../../conditions/burning.md)
  - [Gale](../../creatures/gale.md) or [Dead](../../conditions/dead.md) creatures – inflicts 3 turns of [Poisoned](../../conditions/poisoned.md)
- Compared to the unique features and abilities of other [origin characters](../../character-creation/origins.md), Vampire Bite stands out for its combat potential and extended buff.
- Companions confront origin Astarion about his vampirism if he uses this action in front of them without having previously revealed his condition to them.
- Using this ability on companions causes them to lose some approval, unless the player character is dating them.[*verify*]

## Bugs

- The attack uses the wrong condition (`SLEEPING` rather than `SLEEP`) to check if a target is [Sleeping](../../conditions/sleeping.md), and therefore does not correctly avoid dealing damage to Sleeping targets, unless Astarion is also [Hiding](../../conditions/hiding.md).
