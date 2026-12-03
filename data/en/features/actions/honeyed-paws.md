---
id: honeyed-paws
title_en: Honeyed Paws
section: features/actions
source_url: https://bg3.wiki/wiki/Honeyed_Paws
source_revision: 438810
source_lastmod: '2026-11-28T13:23:36Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Class actions
- Actions
- Sources of Slashing damage
uids:
- Target_StickyPaws_Bear
properties:
  Cost: Action
  'Damage: 1~8 + modifiers': 1d8 + Strength modifier Slashing
  Details:
  - Attack Roll
  - 'Melee: 1.5 m (5 ft)'
---

# Honeyed Paws

**Honeyed Paws** is an action gained by the [Beast Master's](../../classes/subclasses/beast-master.md) [Bear Companion](bear-companion.md) at level 5. It is an upgraded claw attack which can additionally disarm or knock down the target.

## Description

Lash out with paws sticky from honey and [Disarm](../../conditions/disarmed.md) your target. If it isn't holding any weapons, it falls [Prone](../../conditions/prone.md) instead.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 1~8 + modifiers**: 1d8 + [Strength modifier](../../core-rules/abilities/strength.md) [Slashing](../../core-rules/damage-types/slashing.md)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)

## Technical details

UID

`Target_StickyPaws_Bear`

Spell flags

[IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Weapon Dropped!

**[Weapon Dropped!](../../conditions/weapon-dropped.md)**

Duration: 1 turn

- An enemy has made you drop your weapon to the ground.

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 1 turn

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Classes:

- Class level 5: [Beast Master](../../classes/subclasses/beast-master.md)

Used by creatures: [Ursa Ingens](../../creatures/ursa-ingens.md) and [Ursa Major](../../creatures/ursa-major.md)

## Notes

- The extra effect has no saving throw. The attack just needs to hit and the target will be disarmed or knocked prone.
