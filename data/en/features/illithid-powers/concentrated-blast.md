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

> This article is about the normal illithid power. For the improved full-illithid version, see [Potent Concentrated Blast](potent-concentrated-blast.md).

**Concentrated Blast** is an action and [Illithid Power](https://bg3.wiki/wiki/Illithid_Power). This ability deals 3d6 [Psychic](../../core-rules/damage-types/psychic.md) damage to an enemy, but can only be cast by a character who is [concentrating](../../core-rules/concentration.md) on another spell. If the target is also [concentrating](../../core-rules/concentration.md) on a spell, the caster is healed for an amount equal to the damage dealt. When this ability is used, whatever spell the caster was [concentrating](../../core-rules/concentration.md) on will end.

## Description

You must be [concentrating](../../core-rules/concentration.md) on another spell to cast this. If the target was concentrating, you heal as much as the damage that was dealt to it.

The spell you were concentrating on will end.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 3~18**: 3d6 [Psychic](../../core-rules/damage-types/psychic.md)
- **Healing: 3~18**: 3d6 [Healing](../../core-rules/healing.md) (Conditional)
- **Details**
  - Range: 9 m (30 ft)
  - Recharge: Per turn

## Technical details

UID

`Target_TAD_ConcentratedBlast`

Spell flags

DisableBlood, [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## How to learn

Used by creatures: [Illithid](../../races/mind-flayer.md) and [Partial-Illithid](https://bg3.wiki/wiki/Partial-Illithid)

Other ways to learn:

- Unlock from the [illithid power](illithid-powers.md) skill tree with a [Mind Flayer Parasite Specimen](../../items/consumables/mind-flayer-parasite-specimen.md).
- Unlocked automatically after becoming a Partial-Illithid

## Notes

- The caster must have an active [Concentration](../../core-rules/concentration.md) spell
- Ends the caster's active [Concentration](../../core-rules/concentration.md) spell when cast
- On a successful hit, if the target was concentrating on a spell itself, heals the caster for an amount equal to the damage dealt to the target. If the target wasn't concentrating on a spell, only damage is dealt but no healing received.
- Concentrated Blast has no [Attack Roll](../../core-rules/attacks.md) or [Saving Throw](../../core-rules/saving-throws.md), which means that it will always hit an eligible target.
