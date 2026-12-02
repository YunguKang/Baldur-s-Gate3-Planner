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

**Boot of the Giants** is a [Giant](https://bg3.wiki/wiki/Giant_(barbarian_subclass)) barbarian class action that allows them to send enemies flying with a swift kick.

## Description

Try to kick a target away. Your chances depend on your [Athletics](https://bg3.wiki/wiki/Athletics), and are higher if you're hidden or invisible.

You can kick a target up to twice the weight that [Shoving](https://bg3.wiki/wiki/Shove) them would allow.*[See Notes]*

## Properties

- **Cost**: [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action)
- **Damage**: Unarmed [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning)
- **Details**: Melee: 1.5 m (5 ft)

## Technical details

UID

`Target_BootOfTheGiants`

Spell flags

[AddFallDamageOnLand](https://bg3.wiki/wiki/AddFallDamageOnLand_(spell_flag)), CombatLogSetSingleLineRoll, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## How to learn

Classes:

- Class level 5: [Giant (barbarian subclass)](https://bg3.wiki/wiki/Giant_(barbarian_subclass))

## Notes

- Like [Shove](https://bg3.wiki/wiki/Shove), this ability involves a contested Athletics check. Refer to [Shove roll](https://bg3.wiki/wiki/Shove#Roll) for details on how this is calculated.
- This ability uses your unarmed damage and can be increased by anything that normally increases unarmed damage such as:
  - [Tavern Brawler](https://bg3.wiki/wiki/Tavern_Brawler) will add your Strength modifier to the damage.
  - [Martial Arts: Deft Strikes](https://bg3.wiki/wiki/Martial_Arts:_Deft_Strikes) will increase it to 1d4 [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning) when multiclassing into [Monk](https://bg3.wiki/wiki/Monk).
  - [Gloves of Crushing](https://bg3.wiki/wiki/Gloves_of_Crushing) and similar items will increase the damage.
- This ability cannot target enemies who are too heavy or immune to shoving such as [Ethereal](https://bg3.wiki/wiki/Ethereal) creatures. Thus, the kick cannot even be used to deal damage against such targets.
- As with shove, the maximum weight of a creature that can be moved is Strength score × Multiplier.
  - For Boot of the Giants, this multiplier is 24 always.[1]
  - For Shove, the multiplier is 12 normally, 5.1 when [Reduced](https://bg3.wiki/wiki/Reduced), and 28.2 when [Enlarged](https://bg3.wiki/wiki/Enlarged).

## References

1. ↑ From the definition of `CanBarbarianGiantShoveWeight()` in `Scripts/thoth/helpers/CommonConditions.khn`.
