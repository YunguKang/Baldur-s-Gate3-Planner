---
id: black-hole
title_en: Black Hole
section: features/illithid-powers
source_url: https://bg3.wiki/wiki/Black_Hole
source_revision: 416505
source_lastmod: '2026-11-28T13:25:20Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Intelligence saving throws
- Actions
- Actions that push or pull
- Illithid Powers
uids:
- Target_TAD_BlackHole
properties:
  Cost: Action
  Details:
  - INT Save (Spell save DC)
  - 'Range: 18 m (60 ft)'
  - 'AoE: 9 m (30 ft) Radius'
  - 'Pulls: 6 m (20 ft) (Towards AoE center, no saving throw)'
  - 'Targets: All enemies in AoE'
  - 'Recharge: Short rest'
  - 'Duration: 5 turns'
---

# Black Hole

> This article is about the normal illithid power. For the improved full-illithid version, see [Nebulous Black Hole](https://bg3.wiki/wiki/Nebulous_Black_Hole).

**Black Hole** is an action and [Illithid Power](https://bg3.wiki/wiki/Illithid_Power). This ability creates a black hole which pulls in nearby enemies and possibly [Slows](https://bg3.wiki/wiki/Slow) them.

## Description

Create a point of intense gravity that pulls in all nearby enemies and possibly [Slows](https://bg3.wiki/wiki/Slowed) them.

Five more black holes can be summoned after this spell's initial casting.*[See Notes]* Afterwards, you must [Short Rest](https://bg3.wiki/wiki/Short_Rest) before casting it again.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Details**
  - [INT](https://bg3.wiki/wiki/Intelligence) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))
  - Range: 18 m (60 ft)
  - AoE: 9 m (30 ft) Radius
  - Pulls: 6 m (20 ft) (Towards AoE center, no saving throw)
  - Targets: All enemies in AoE
  - Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest)
  - Duration: 5 turns

## Technical details

UID

`Target_TAD_BlackHole`

Spell flags

DisableBlood, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag))

## Condition: Slowed (Black Hole)

**[Slowed](https://bg3.wiki/wiki/Slowed_(Black_Hole))**

Duration: 1 turn

[INT](https://bg3.wiki/wiki/Intelligence) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Affected entity's [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) is halved, and its [Armour Class](https://bg3.wiki/wiki/Armour_Class) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) are reduced by 2.
- The entity can't take [Reactions](https://bg3.wiki/wiki/Resources#Reaction) or make more than 1 attack per turn,*[[See: Bugs](https://bg3.wiki/wiki/Slowed_(Black_Hole)#Bugs)]* and can only take either an [Action](https://bg3.wiki/wiki/Resources#Action) or a [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action).
- Spells cast might be delayed for 1 turn.*[[See: Bugs](https://bg3.wiki/wiki/Slowed_(Black_Hole)#Bugs)]*

## How to learn

Used by creatures: [Disciple Z'rell](https://bg3.wiki/wiki/Disciple_Z%27rell) and [Metamage Persecutor](https://bg3.wiki/wiki/Metamage_Persecutor)

Other ways to learn:

- Unlock with a [Mind Flayer Parasite Specimen](https://bg3.wiki/wiki/Mind_Flayer_Parasite_Specimen) after obtaining one of the following [illithid powers](https://bg3.wiki/wiki/Illithid_powers):
  - [Displace](https://bg3.wiki/wiki/Displace)
  - [Psionic Dominance](https://bg3.wiki/wiki/Psionic_Dominance)

## Notes

- The description that "five more black holes can be summoned after this spell's initial casting" is misleading. Rather, the caster is granted the ability to recast Black Hole for 5 turns. This ability will be lost after 5 turns whether or not Black Hole was used 5 more times. Conversely, with sources of additional actions, Black Hole can be recast more than 5 times during this period.
