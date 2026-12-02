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

> This article is about the normal illithid power. For the improved full-illithid version, see [Nebulous Black Hole](nebulous-black-hole.md).

**Black Hole** is an action and [Illithid Power](https://bg3.wiki/wiki/Illithid_Power). This ability creates a black hole which pulls in nearby enemies and possibly [Slows](../../spells/level-3/slow.md) them.

## Description

Create a point of intense gravity that pulls in all nearby enemies and possibly [Slows](../../conditions/slowed.md) them.

Five more black holes can be summoned after this spell's initial casting.*[See Notes]* Afterwards, you must [Short Rest](../../core-rules/resting.md) before casting it again.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - [INT](../../core-rules/abilities/intelligence.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: 18 m (60 ft)
  - AoE: 9 m (30 ft) Radius
  - Pulls: 6 m (20 ft) (Towards AoE center, no saving throw)
  - Targets: All enemies in AoE
  - Recharge: [Short rest](../../core-rules/resting.md)
  - Duration: 5 turns

## Technical details

UID

`Target_TAD_BlackHole`

Spell flags

DisableBlood, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag))

## Condition: Slowed (Black Hole)

**[Slowed](https://bg3.wiki/wiki/Slowed_(Black_Hole))**

Duration: 1 turn

[INT](../../core-rules/abilities/intelligence.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Affected entity's [Movement Speed](../../core-rules/resources.md) is halved, and its [Armour Class](../../core-rules/armour-class.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md) are reduced by 2.
- The entity can't take [Reactions](../../core-rules/resources.md) or make more than 1 attack per turn,*[[See: Bugs](https://bg3.wiki/wiki/Slowed_(Black_Hole)#Bugs)]* and can only take either an [Action](../../core-rules/resources.md) or a [Bonus Action](../../core-rules/resources.md).
- Spells cast might be delayed for 1 turn.*[[See: Bugs](https://bg3.wiki/wiki/Slowed_(Black_Hole)#Bugs)]*

## How to learn

Used by creatures: [Disciple Z'rell](https://bg3.wiki/wiki/Disciple_Z'rell) and [Metamage Persecutor](https://bg3.wiki/wiki/Metamage_Persecutor)

Other ways to learn:

- Unlock with a [Mind Flayer Parasite Specimen](../../items/consumables/mind-flayer-parasite-specimen.md) after obtaining one of the following [illithid powers](illithid-powers.md):
  - [Displace](displace.md)
  - [Psionic Dominance](psionic-dominance.md)

## Notes

- The description that "five more black holes can be summoned after this spell's initial casting" is misleading. Rather, the caster is granted the ability to recast Black Hole for 5 turns. This ability will be lost after 5 turns whether or not Black Hole was used 5 more times. Conversely, with sources of additional actions, Black Hole can be recast more than 5 times during this period.
