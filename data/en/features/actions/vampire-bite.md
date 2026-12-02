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

**Vampire Bite** is a unique action available to [Astarion](https://bg3.wiki/wiki/Astarion). It can be used without breaking stealth, deals piercing damage, heals Astarion, and increases his abilities while debilitating the target.

- Origin Astarion gets access to the Vampire Bite action after completing the [prologue](https://bg3.wiki/wiki/Prologue) and waking up on the beach.
- Companion Astarion gets access to the Vampire Bite action after he is outed as a vampire.

## Description

Suck the blood from a living creature to regain [hit points](https://bg3.wiki/wiki/Hit_points). The target takes 2d4 [Piercing](https://bg3.wiki/wiki/Piercing) damage, but not if it is [Sleeping](https://bg3.wiki/wiki/Sleeping)*[See: Bugs]* or you are [Hiding](https://bg3.wiki/wiki/Hiding).

If the target is [humanoid](https://bg3.wiki/wiki/Humanoid), you become [Happy](https://bg3.wiki/wiki/Happy) and the target becomes [Bloodless](https://bg3.wiki/wiki/Bloodless).

Biting a creature does not break stealth.

## Properties

- **Cost**: [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action)
- **Damage: 2~8**: 2d4 [Piercing](https://bg3.wiki/wiki/Piercing) (if Astarion is not Hiding)
- **Healing: 2~8**: 2d4 [Healing](https://bg3.wiki/wiki/Healing) (if the target is alive and not Gale or Karlach)
- **Details**
  - Melee: 1.5 m (5 ft)
  - Targets: A creature that is not an [undead](https://bg3.wiki/wiki/Undead), [plant](https://bg3.wiki/wiki/Plant), [elemental](https://bg3.wiki/wiki/Elemental), [ooze](https://bg3.wiki/wiki/Ooze), [construct](https://bg3.wiki/wiki/Construct), or [Petrified](https://bg3.wiki/wiki/Petrified_(status_group))
  - Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest)

## Technical details

UID

`Target_VampireBite_Astarion`

Spell flags

CannotTargetItems, CannotTargetTerrain, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [Stealth](https://bg3.wiki/wiki/Stealth_(spell_flag))

## Condition: Happy

**[Happy](https://bg3.wiki/wiki/Happy)**

Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest)

- [Astarion's](https://bg3.wiki/wiki/Astarion) vampiric hunger has been temporarily sated. +1 to all [Attack Rolls](https://bg3.wiki/wiki/Attack_Rolls), [Saving Throws](https://bg3.wiki/wiki/Saving_Throws), and most [Ability Checks](https://bg3.wiki/wiki/Ability_Check).

## How to learn

Used by creatures: [Astarion](https://bg3.wiki/wiki/Astarion)

## Notes

- Attempting to use this action on the following creatures neither heals Astarion nor grants the Happy condition, and also causes an additional effect:
  - [Karlach](https://bg3.wiki/wiki/Karlach) before her heart is [upgraded twice](https://bg3.wiki/wiki/Heart_Ablaze) – inflicts 3 turns of [Burning](https://bg3.wiki/wiki/Burning)
  - [Gale](https://bg3.wiki/wiki/Gale) or [Dead](https://bg3.wiki/wiki/Dead) creatures – inflicts 3 turns of [Poisoned](https://bg3.wiki/wiki/Poisoned)
- Compared to the unique features and abilities of other [origin characters](https://bg3.wiki/wiki/Origin_characters), Vampire Bite stands out for its combat potential and extended buff.
- Companions confront origin Astarion about his vampirism if he uses this action in front of them without having previously revealed his condition to them.
- Using this ability on companions causes them to lose some approval, unless the player character is dating them.[*verify*]

## Bugs

- The attack uses the wrong condition (`SLEEPING` rather than `SLEEP`) to check if a target is [Sleeping](https://bg3.wiki/wiki/Sleeping), and therefore does not correctly avoid dealing damage to Sleeping targets, unless Astarion is also [Hiding](https://bg3.wiki/wiki/Hiding).
