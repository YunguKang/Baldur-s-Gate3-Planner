---
id: nebulous-black-hole
title_en: Nebulous Black Hole
section: features/illithid-powers
source_url: https://bg3.wiki/wiki/Nebulous_Black_Hole
source_revision: 421263
source_lastmod: '2026-11-28T13:27:37Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Intelligence saving throws
- Actions
- Sources of Force damage
- Bugs
- Illithid Powers
uids:
- Target_MF_BlackHole
properties:
  Cost: Action
  'Damage: 7~34': 3d10 + 4 Force
  Details:
  - INT Save (Spell save DC)
  - 'Range: 18 m (60 ft)'
  - 'AoE: 9 m (30 ft) Radius'
  - 'Targets: All enemies in range'
---

# Nebulous Black Hole

> This article is about the improved full-illithid power. For the partial-illithid version, see [Black Hole](https://bg3.wiki/wiki/Black_Hole).

**Nebulous Black Hole** is an action and [Illithid Power](https://bg3.wiki/wiki/Illithid_Power) available to [Full-Illithids](https://bg3.wiki/wiki/Full-Illithid). This ability creates a black hole which violently pulls in nearby enemies, dealing [Force](https://bg3.wiki/wiki/Force) damage and possibly slowing them.

## Description

Create a point of intense gravity that pulls in all nearby enemies and possibly [Slows](https://bg3.wiki/wiki/Slowed) them.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 7~34**: 3d10 + 4 [Force](https://bg3.wiki/wiki/Force)
- **Details**
  - [INT](https://bg3.wiki/wiki/Intelligence) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))
  - Range: 18 m (60 ft)
  - AoE: 9 m (30 ft) Radius
  - Targets: All enemies in range

## Technical details

UID

`Target_MF_BlackHole`

Spell flags

DisableBlood, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), Wildshape

## Condition: Black Hole

**[Black Hole](https://bg3.wiki/wiki/Black_Hole_(condition))**

Duration: 1 turn

[INT](https://bg3.wiki/wiki/Intelligence) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- The black hole pulls nearby creatures and deals 3d10+4 [Force](https://bg3.wiki/wiki/Force) damage. The nearby area is [Difficult Terrain](https://bg3.wiki/wiki/Difficult_Terrain) and can [Slow](https://bg3.wiki/wiki/Slowed) creatures within it.*[[See: Bugs](https://bg3.wiki/wiki/Black_Hole_(condition)#Bugs)]*

## How to learn

Used by creatures: [Full-Illithid](https://bg3.wiki/wiki/Full-Illithid)

## Notes

- This action is obtained automatically after becoming a [Full-Illithid](https://bg3.wiki/wiki/Full-Illithid).
- This action deals damage immediately when cast and then the [Black Hole](https://bg3.wiki/wiki/Black_Hole_(condition)) condition deals damage again when applied, effectively making Nebulous Black Hole deal 6d10+8 [Force](https://bg3.wiki/wiki/Force) damage to creatures that fail their saving throws.

## Bugs

- Due to a miscoded `Force()` function, the trajectory arcs of affected creatures can be manipulated to throw them over the black hole entity and to the other side of it. [Black Hole](https://bg3.wiki/wiki/Black_Hole) behaves as intended.
