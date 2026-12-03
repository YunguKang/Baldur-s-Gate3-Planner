---
id: polearm-clout
title_en: Polearm Clout
section: features/actions
source_url: https://bg3.wiki/wiki/Polearm_Clout
source_revision: 448838
source_lastmod: '2026-11-28T13:28:53Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Melee weapon attacks
- Bonus actions
- Sources of Bludgeoning damage
uids:
- Target_PolearmMaster_BonusAttack
properties:
  Cost: Bonus Action
  'Damage: 1~4 + modifiers': 1d4 + Strength or Dexterity modifier Bludgeoning
  Details:
  - Melee Weapon Attack Roll
  - 'Range: Normal weapon range'
  - 'Recharge: Per turn'
---

# Polearm Clout

**Polearm Clout** is a bonus action attack granted by the [Polearm Master](../../feats/feats.md) feat after making an attack with a polearm. It is a bludgeoning attack made with the butt of the polearm.

## Description

Sweep your polearm around, whacking a foe with the weapon's heavy haft.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Damage: 1~4 + modifiers**: 1d4 + [Strength or Dexterity modifier](../../equipment/weapon-properties/finesse.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - Range: Normal weapon range
  - Recharge: Per turn

## Technical details

UID

`Target_PolearmMaster_BonusAttack`

Spell flags

[IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md), [Temporary](../../spells/technical/temporary-spell-flag.md)

## How to learn

Granted by features:

- [Polearm Master: Bonus Attack](../passive/polearm-master-bonus-attack.md)

## Notes

- The damage modifier of this attack uses [Strength](../../core-rules/abilities/strength.md) or [Dexterity](../../core-rules/abilities/dexterity.md), whichever is higher, even if the weapon does not have the [finesse](../../equipment/weapon-properties/finesse.md) property, or Charisma in the case of [Pact of the Blade](pact-of-the-blade.md)/ [Bind Hexed Weapon](bind-hexed-weapon.md). It does not change to spellcasting modifier in the case of [Shillelagh](../../spells/level-0/shillelagh.md).
- This attack can only be triggered once per turn. Therefore, a [Thief](../../classes/subclasses/thief.md) who gains [Extra Attack](../passive/extra-attack.md) through multiclassing cannot use *Polearm Master: Bonus Attack* twice, even though they have two bonus actions. This behaviour is different from that of [Martial Arts: Bonus Unarmed Strike](../passive/martial-arts-bonus-unarmed-strike.md), which can be used twice (e.g., by attacking with an action, making a bonus action attack, then making the attack granted by Extra Attack, then making a second bonus action attack.
