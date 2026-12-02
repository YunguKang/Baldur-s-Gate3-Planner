---
id: concentrated-blast
title_en: Concentrated Blast
section: features/illithid-powers
source_url: https://bg3.wiki/wiki/Concentrated_Blast
source_revision: 417224
source_lastmod: '2026-11-28T13:24:51Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Sources of Psychic damage
- Illithid Powers
- Sources of healing
uids:
- Target_TAD_ConcentratedBlast
properties:
  Cost: Action
  'Damage: 3~18': 3d6 Psychic
  'Healing: 3~18': 3d6 Healing (Conditional)
  Details:
  - 'Range: 9 m (30 ft)'
  - 'Recharge: Per turn'
---

# Concentrated Blast

> This article is about the normal illithid power. For the improved full-illithid version, see [Potent Concentrated Blast](https://bg3.wiki/wiki/Potent_Concentrated_Blast).

**Concentrated Blast** is an action and [Illithid Power](https://bg3.wiki/wiki/Illithid_Power). This ability deals 3d6 [Psychic](https://bg3.wiki/wiki/Psychic) damage to an enemy, but can only be cast by a character who is [concentrating](https://bg3.wiki/wiki/Concentration) on another spell. If the target is also [concentrating](https://bg3.wiki/wiki/Concentration) on a spell, the caster is healed for an amount equal to the damage dealt. When this ability is used, whatever spell the caster was [concentrating](https://bg3.wiki/wiki/Concentration) on will end.

## Description

You must be [concentrating](https://bg3.wiki/wiki/Concentration) on another spell to cast this. If the target was concentrating, you heal as much as the damage that was dealt to it.

The spell you were concentrating on will end.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 3~18**: 3d6 [Psychic](https://bg3.wiki/wiki/Psychic)
- **Healing: 3~18**: 3d6 [Healing](https://bg3.wiki/wiki/Healing) (Conditional)
- **Details**
  - Range: 9 m (30 ft)
  - Recharge: Per turn

## Technical details

UID

`Target_TAD_ConcentratedBlast`

Spell flags

DisableBlood, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag))

## How to learn

Used by creatures: [Illithid](https://bg3.wiki/wiki/Illithid) and [Partial-Illithid](https://bg3.wiki/wiki/Partial-Illithid)

Other ways to learn:

- Unlock from the [illithid power](https://bg3.wiki/wiki/Illithid_powers) skill tree with a [Mind Flayer Parasite Specimen](https://bg3.wiki/wiki/Mind_Flayer_Parasite_Specimen).
- Unlocked automatically after becoming a Partial-Illithid

## Notes

- The caster must have an active [Concentration](https://bg3.wiki/wiki/Concentration) spell
- Ends the caster's active [Concentration](https://bg3.wiki/wiki/Concentration) spell when cast
- On a successful hit, if the target was concentrating on a spell itself, heals the caster for an amount equal to the damage dealt to the target. If the target wasn't concentrating on a spell, only damage is dealt but no healing received.
- Concentrated Blast has no [Attack Roll](https://bg3.wiki/wiki/Attack_Roll) or [Saving Throw](https://bg3.wiki/wiki/Saving_Throw), which means that it will always hit an eligible target.
