---
id: psionic-overload
title_en: Psionic Overload
section: features/illithid-powers
source_url: https://bg3.wiki/wiki/Psionic_Overload
source_revision: 296526
source_lastmod: '2026-11-28T13:25:08Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Sources of Psychic damage
- Illithid Powers
uids:
- Shout_TAD_PsionicOverload
properties:
  Cost: Action
  'Damage: 2~8': 1d4 Psychic (Per attack) + 1d4 Psychic (Per turn to caster)
  Details:
  - 'Range: Self'
  - 'Recharge: Short rest'
  - 'Duration: 10 turns'
---

# Psionic Overload

**Psionic Overload** is an action and [Illithid Power](https://bg3.wiki/wiki/Illithid_Power). It grants a 1d4 [Psychic](../../core-rules/damage-types/psychic.md) damage bonus to each of the caster's attacks at the cost of dealing 1d4 [Psychic](../../core-rules/damage-types/psychic.md) damage to the caster each turn. This lasts for 10 turns or until the end of combat.

## Description

Your attacks deal an additional 1d4 [Psychic](../../core-rules/damage-types/psychic.md) damage, but you take 1d4 [Psychic](../../core-rules/damage-types/psychic.md) damage every turn.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~8**: 1d4 [Psychic](../../core-rules/damage-types/psychic.md) (Per attack)+ 1d4 [Psychic](../../core-rules/damage-types/psychic.md) (Per turn to caster)
- **Details**
  - Range: Self
  - Recharge: [Short rest](../../core-rules/resting.md)
  - Duration: 10 turns

## Technical details

UID

`Shout_TAD_PsionicOverload`

## Condition: Overloaded With Synaptic Power

**[Overloaded With Synaptic Power](https://bg3.wiki/wiki/Overloaded_With_Synaptic_Power_(condition))**

Duration: 10 turns

- Affected entity deals an additional 1d4 [Psychic](../../core-rules/damage-types/psychic.md) damage with its attacks, but also receives 1d4 [Psychic](../../core-rules/damage-types/psychic.md) damage per turn.

## How to learn

Used by creatures: [Illithid](../../races/mind-flayer.md), [Partial-Illithid](https://bg3.wiki/wiki/Partial-Illithid), and [Full-Illithid](https://bg3.wiki/wiki/Full-Illithid)

Other ways to learn:

- Unlock from the [illithid power](illithid-powers.md) skill tree with a [Mind Flayer Parasite Specimen](../../items/consumables/mind-flayer-parasite-specimen.md)
- Obtained automatically after becoming a Partial-Illithid
- Obtained automatically after becoming a Full-Illithid

## Notes

- The extra damage inflicted is added to any action using an [Attack Roll](../../core-rules/attacks.md) including weapon attacks, unarmed strikes, attack roll spells, and thrown attacks. Actions involving multiple attack rolls such as [Eldritch Blast](../../spells/level-0/eldritch-blast.md) or [Flurry of Blows](../actions/flurry-of-blows.md) gain the bonus damage for each individual hit.
- Spells that do not use attack rolls, such as [Magic Missile](../../spells/level-1/magic-missile.md), do not benefit from this ability.
- Self-damage received each round still induces [Concentration](../../core-rules/concentration.md) checks if using spells which require it. If must-have spells (e.g. [Haste](../../spells/level-3/haste.md)) are wanted alongside Psionic Overload, it may be advisable to have an ally cast them (on the character using Psionic Overload).
- Self-damage from this ability breaks [Sanctuary](../../spells/level-1/sanctuary.md) on the caster, despite the spell stating it breaks from damaging "another creature".
- Self-damage from this ability may result in multiple damage riders on the caster: having effects such as [Lightning Charges](../../conditions/lightning-charges.md) or radiant damage from the [Callous Glow Ring](../../equipment/rings/callous-glow-ring.md) while Psionic Overload is active will likely result in the user of this ability taking significant damage each turn.
