---
id: boot-of-the-giants
title_en: Boot of the Giants
section: features/actions
source_url: https://bg3.wiki/wiki/Boot_of_the_Giants
source_revision: 416674
source_lastmod: '2026-11-28T13:28:46Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Sources of Bludgeoning damage
- Patch 8 content
uids:
- Target_BootOfTheGiants
properties:
  Cost: Bonus Action
  Damage: Unarmed Bludgeoning
  Details: 'Melee: 1.5 m (5 ft)'
---

# Boot of the Giants

**Boot of the Giants** is a [Giant](../../classes/subclasses/giant-barbarian-subclass.md) barbarian class action that allows them to send enemies flying with a swift kick.

## Description

Try to kick a target away. Your chances depend on your [Athletics](../../core-rules/skills/athletics.md), and are higher if you're hidden or invisible.

You can kick a target up to twice the weight that [Shoving](shove.md) them would allow.*[See Notes]*

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Damage**: Unarmed [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**: Melee: 1.5 m (5 ft)

## Technical details

UID

`Target_BootOfTheGiants`

Spell flags

[AddFallDamageOnLand](../../spells/technical/addfalldamageonland-spell-flag.md), CombatLogSetSingleLineRoll, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## How to learn

Classes:

- Class level 5: [Giant (barbarian subclass)](../../classes/subclasses/giant-barbarian-subclass.md)

## Notes

- Like [Shove](shove.md), this ability involves a contested Athletics check. Refer to [Shove roll](shove.md) for details on how this is calculated.
- This ability uses your unarmed damage and can be increased by anything that normally increases unarmed damage such as:
  - [Tavern Brawler](../passive/tavern-brawler.md) will add your Strength modifier to the damage.
  - [Martial Arts: Deft Strikes](../passive/martial-arts-deft-strikes.md) will increase it to 1d4 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) when multiclassing into [Monk](../../classes/monk.md).
  - [Gloves of Crushing](../../equipment/handwear/gloves-of-crushing.md) and similar items will increase the damage.
- This ability cannot target enemies who are too heavy or immune to shoving such as [Ethereal](../passive/ethereal.md) creatures. Thus, the kick cannot even be used to deal damage against such targets.
- As with shove, the maximum weight of a creature that can be moved is Strength score × Multiplier.
  - For Boot of the Giants, this multiplier is 24 always.[1]
  - For Shove, the multiplier is 12 normally, 5.1 when [Reduced](../../conditions/reduced.md), and 28.2 when [Enlarged](../../conditions/enlarged.md).

## References

1. ↑ From the definition of `CanBarbarianGiantShoveWeight()` in `Scripts/thoth/helpers/CommonConditions.khn`.
