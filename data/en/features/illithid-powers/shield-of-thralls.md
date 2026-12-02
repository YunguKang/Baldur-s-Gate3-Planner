---
id: shield-of-thralls
title_en: Shield of Thralls
section: features/illithid-powers
source_url: https://bg3.wiki/wiki/Shield_of_Thralls
source_revision: 423148
source_lastmod: '2026-11-28T13:25:08Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Bugs
- Illithid Powers
uids:
- Target_TAD_ShieldOfThralls
- Projectile_TAD_ShieldOfThralls_Explosion
properties:
  Cost: Action
  Details:
  - 'Range: 9 m (30 ft)'
  - 'Recharge: Short rest'
  - 'Duration: Until long rest'
---

# Shield of Thralls

> This article is about the base illithid power. For the upgraded full-illitihid power, see [Augmented Shield of Thralls](https://bg3.wiki/wiki/Augmented_Shield_of_Thralls).

**Shield of Thralls** is an Action and [Illithid Power](https://bg3.wiki/wiki/Illithid_Power). When used, this ability grants a character 10 [temporary hit points](https://bg3.wiki/wiki/Temporary_Hit_Points). If the temporary hit points are lost, all nearby enemies may be [Stunned](https://bg3.wiki/wiki/Stunned) for 1 turn.

## Description

Conjure a volatile shield around yourself or an ally, granting the target 10 [temporary hit points](https://bg3.wiki/wiki/Temporary_Hit_Points).

If these temporary hit points are lost due to incoming damage, the shield bursts, possibly [Stunning](https://bg3.wiki/wiki/Stunned) nearby foes.

Can only have [temporary hit points](https://bg3.wiki/wiki/Hit_Points#Temporary_Hit_Points) from one source.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Details**
  - Range: 9 m (30 ft)
  - Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest)
  - Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest)

AoE: 3 m (10 ft) (Explosion radius)

## Technical details

UIDs

`Target_TAD_ShieldOfThralls`

Shield action

`Projectile_TAD_ShieldOfThralls_Explosion`

Explosion triggered when the shield is broken

Spell flags

DisableBlood

## Condition: Volatile Shield

**[Volatile Shield](https://bg3.wiki/wiki/Volatile_Shield)**

Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest)

- Affected entity has been granted temporary hit points by an illithid. If these are removed by incoming damage, the shield bursts, possibly [Stunning](https://bg3.wiki/wiki/Stunned) nearby foes.
- The shield only bursts after all temporary hit points have been removed. This also removes the condition.
- When the shield bursts, enemies within 9 m (30 ft) are [Stunned](https://bg3.wiki/wiki/Stunned) for 1 turn, unless they succeed a [DC](https://bg3.wiki/wiki/Dice_rolls#Save_DCs) 15 [Intelligence](https://bg3.wiki/wiki/Intelligence) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw).

## Condition: Stunned

**[Stunned](https://bg3.wiki/wiki/Stunned)**

Duration: 1 turn

[INT](https://bg3.wiki/wiki/Intelligence) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 15)

- Affected creatures cannot move or take [Actions](https://bg3.wiki/wiki/Resources#Action), [Bonus Actions](https://bg3.wiki/wiki/Resources#Bonus_Action), or [Reactions](https://bg3.wiki/wiki/Resources#Reaction).
- Affected creatures automatically fail [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Removed by [Freedom of Movement](https://bg3.wiki/wiki/Freedom_of_Movement), [Greater Restoration](https://bg3.wiki/wiki/Greater_Restoration), [Unshackling Strike](https://bg3.wiki/wiki/Unshackling_Strike).
- Attack Rolls against affected creatures have [Advantage](https://bg3.wiki/wiki/Advantage).
- Breaks [Concentration](https://bg3.wiki/wiki/Concentration) of target when applied

## How to learn

Other ways to learn:

- Unlock from the [illithid power](https://bg3.wiki/wiki/Illithid_powers) skill tree with a [Mind Flayer Parasite Specimen](https://bg3.wiki/wiki/Mind_Flayer_Parasite_Specimen) after obtaining the following:
  - [Transfuse Health](https://bg3.wiki/wiki/Transfuse_Health)

## Bugs

- The short rest required between casts of Shield of Thralls can be circumvented by traveling in between [Act One](https://bg3.wiki/wiki/Act_One) and [Act Two](https://bg3.wiki/wiki/Act_Two). This can allow multiple party members to start the day with Shield of Thralls active even if only one party member has access to the ability.
  - This can also be done in [Act Three](https://bg3.wiki/wiki/Act_Three), by traveling between locations that have loading zones. For example, traveling from [Rivington](https://bg3.wiki/wiki/Rivington), to a location in the [Lower City](https://bg3.wiki/wiki/Lower_City), and vice versa.
