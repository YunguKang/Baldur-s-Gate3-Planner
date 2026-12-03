---
id: bladesong
title_en: Bladesong
section: features/actions
source_url: https://bg3.wiki/wiki/Bladesong
source_revision: 446267
source_lastmod: '2026-11-28T13:28:46Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bugs
- Patch 8 content
uids:
- Shout_Bladesong
properties:
  Cost: Bladesong Power
---

# Bladesong

> For the subclass, see [Bladesinging](../../classes/subclasses/bladesinging.md).

**Bladesong** is the signature feature of [Bladesinging](../../classes/subclasses/bladesinging.md) wizards.

## Description

Invoke the Bladesong. You gain a +2 bonus to [Armour Class](../../core-rules/armour-class.md) and your [movement speed](../../core-rules/resources.md) increases by 3 m (10 ft). You also gain [Advantage](../../core-rules/advantage.md) in [Acrobatics](../../core-rules/skills/acrobatics.md) and a +2 to [Constitution](../../core-rules/abilities/constitution.md) [Saving Throws](../../core-rules/saving-throws.md).

You also unlock [Bladesong Climax](bladesong-climax.md) and the ability to accumulate Bladesong charges in combat.

You can't wear Medium or Heavy Armour or Shields while Bladesinging

You must be wielding a [dagger](../../equipment/other/daggers.md), [longsword](../../equipment/other/longswords.md), [rapier](../../equipment/other/rapiers.md), [scimitar](../../equipment/other/scimitars.md), [shortsword](../../equipment/other/shortswords.md), or [sickle](../../equipment/other/sickles.md).

## Properties

- **Cost**: [Bladesong Power](../other/bladesong-power.md)

## At higher levels

- At Wizard level 5, the bonus to AC and [Constitution](../../core-rules/abilities/constitution.md) [Saving Throws](../../core-rules/saving-throws.md) increases to +3.
- At Wizard level 9, the bonus to AC and [Constitution](../../core-rules/abilities/constitution.md) [Saving Throws](../../core-rules/saving-throws.md) increases to +4.

## Technical details

UID

`Shout_Bladesong`

## Grants:

- [Bladesong Climax](bladesong-climax.md)

## Condition: Bladesinging

**[Bladesinging](../../conditions/bladesinging-condition.md)**

Duration: 10 turns

- Invoking the Bladesong. You gain a +2/+3/+4 bonus to [Armour Class](../../core-rules/armour-class.md) and your [movement speed](../../core-rules/resources.md) is increased by 3 m (10 ft). You also gain [Advantage](../../core-rules/advantage.md) in [Acrobatics](../../core-rules/skills/acrobatics.md) and a +2/+3/+4 bonus to Constitution [Saving Throws](../../core-rules/saving-throws.md).
- The AC and saving throws bonus is +2, +3, or +4 at Bladesinger levels 2, 5, or 9 respectively.

## Condition: Bladesong Damage Charge

**[Bladesong Damage Charge](../../conditions/bladesong-damage-charge.md)**

- A charge that will increase how much damage you deal to enemies by 1d6 [Force](../../core-rules/damage-types/force.md) when using [Bladesong Climax](bladesong-climax.md).
- You can accumulate these charges by casting Level 1 spells or above that are not weapon attacks.

## Condition: Bladesong Healing Charge

**[Bladesong Healing Charge](../../conditions/bladesong-healing-charge.md)**

- A charge that increases how much you heal yourself and your allies by 1d6 [Hit Points](../../core-rules/hit-points.md) when using [Bladesong Climax](bladesong-climax.md).
- You can accumulate these charges by attacking with weapons.

## Condition: Bladesong Impeded (armour)

**[Bladesong Impeded](../../conditions/bladesong-impeded-armour.md)**

- Bladesinging impeded by armour. Until the armour is removed, your [Bladesong](../../conditions/bladesinging-condition.md) won't grant any benefits or let you generate Bladesong Charges.

## Condition: Bladesong Impeded (shield)

**[Bladesong Impeded](../../conditions/bladesong-impeded-shield.md)**

- Bladesinging impeded by a shield. Until the shield is removed, your [Bladesong](../../conditions/bladesinging-condition.md) won't grant any benefits or let you generate Bladesong Charges.

## Condition: Bladesong Impeded (weapon)

**[Bladesong Impeded](../../conditions/bladesong-impeded-weapon.md)**

- Bladesinging impeded by a weapon. Until the weapon is removed, your [Bladesong](../../conditions/bladesinging-condition.md) won't grant any benefits or let you generate Bladesong Charges.

## How to learn

Classes:

- Class level 2: [Bladesinger](../../classes/subclasses/bladesinging.md)

## Notes

- While Bladesong can be activated outside of combat, Bladesong charges can only be generated in combat.
- Some recastable spells like [Move Moonbeam](../../spells/level-2/move-moonbeam.md) do not count towards generating [Bladesong Damage Charges](../../conditions/bladesong-damage-charge.md). However, the list of exclusions is not comprehensive and other free recasts *do* generate charges such as [Activate Call Lightning](../../spells/level-3/activate-call-lightning.md).[1]

## Bugs

- The requirement to be wielding a dagger, longsword, etc. applies only to the main hand. While "Bladesong Impeded" will be displayed on the Wizard, Bladesong will still be usable even if the off hand is wielding an incompatible weapon.
  - Bladesinger wizards cannot accumulate climax charges if the weapon in their offhand is not compatible, nor can they use the climax.

## References

1. ↑ From the definition of `IsRecastSpell()` in `Scripts/thoth/helpers/CommonConditions.khn`.
