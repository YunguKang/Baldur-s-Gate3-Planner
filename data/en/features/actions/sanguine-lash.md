---
id: sanguine-lash
title_en: Sanguine Lash
section: features/actions
source_url: https://bg3.wiki/wiki/Sanguine_Lash
source_revision: 422627
source_lastmod: '2026-11-28T13:27:50Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Honour mode
- Class actions
- Dexterity saving throws
- Sources of Slashing damage
uids:
- Zone_LOW_BloodSwipe_Orin
- Interrupt_LOW_BloodSwipe_Orin
properties:
  Details:
  - 'DEX Save (Spell save DC) (On Save: Targets still take half damage.)'
  - 'AoE: 4 m (13 ft) Cone'
  - 'Targets: All enemies in the cone'
  - 'Recharge: Per turn'
---

# Sanguine Lash

This page is about content exclusive to [Honour mode](../../core-rules/difficulty.md).

**Sanguine Lash** is a [legendary action](../honour-mode/legendary-actions.md) available to [Orin](../../creatures/orin.md) in [Honour mode](../../core-rules/difficulty.md). Once per turn, she can use this reaction to retaliate against nearby attackers with a sweeping slash that hits all enemies in a 180° cone.

## Description

Sweep a warped appendage in front of you that [Bleeds](../../conditions/bleeding.md) targets and knock them back 6ft.

## Properties

Damage: 8~648d8 [Slashing](../../core-rules/damage-types/slashing.md)

- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) (On Save: Targets still take half damage.)
  - AoE: 4 m (13 ft) Cone
  - Targets: All enemies in the cone
  - Recharge: Per turn

## Technical details

UIDs

`Zone_LOW_BloodSwipe_Orin`

Actual attack action

`Interrupt_LOW_BloodSwipe_Orin`

Reaction which triggers the attack

Spell flags

[CanAreaDamageEvade](../../spells/technical/canareadamageevade-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Bleeding

**[Bleeding](../../conditions/bleeding.md)**

Duration: 3 turns

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Takes 2 [Slashing](../../core-rules/damage-types/slashing.md)[DRS](../../core-rules/damage-mechanics.md) damage at the start of each turn and has [Disadvantage](../../core-rules/advantage.md) on [Constitution](../../core-rules/abilities/constitution.md) [Saving Throws](../../core-rules/saving-throws.md).
- Removed by healing.

## How to learn

Granted by features:

- [Legendary Action: Sanguine Lash](../passive/legendary-action-sanguine-lash.md)

Used by creatures: [Orin](../../creatures/orin.md)

## Notes

- Orin will not use this reaction if the attacker is beyond its 4 m (13 ft) range. Any attacks inside the 4 m (13 ft) radius can trigger the reaction whether or not they are melee attacks.
- If Orin does not use Sanguine Lash in a round, the [Boon of Bhaal](../../creatures/boon-of-bhaal.md) will place [Bhaal's Edict](../../conditions/bhaals-edict-condition.md) on a party member.
- The party should be wary of standing too near the edge of the abyss, as this attack can potentially send multiple party members to their deaths.
