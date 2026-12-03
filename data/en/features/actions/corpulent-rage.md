---
id: corpulent-rage
title_en: Corpulent Rage
section: features/actions
source_url: https://bg3.wiki/wiki/Corpulent_Rage
source_revision: 406433
source_lastmod: '2026-11-28T13:26:58Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Strength saving throws
- Sources of Thunder damage
- Actions that push or pull
uids:
- Shout_Berserk_FleshGolem
properties:
  Details:
  - STR Save (DC 13)
  - 'Range: Self'
  - 'AoE: 2 m (7 ft) Radius'
  - 'Pushes: 3 m (10 ft)'
  - 'Recharge: Short rest'
---

# Corpulent Rage

**Corpulent Rage** is a free class action used by [Flesh](../../creatures/flesh.md) and triggered by [Berserk](../passive/berserk.md). When its health drops below 40%, Flesh will let out a roar which damages and pushes away everything in a small radius and go [Berserk](../../conditions/berserk-condition.md). In [Tactician](../../core-rules/difficulty.md) difficulty and above, this also gives Flesh the effects of [Reckless Attack](../../conditions/reckless-attack-condition.md) with both its benefits and drawbacks.

## Description

As your health diminishes, let out a bone-quaking roar that pushes back anyone near you, and go [Berserk](../../conditions/berserk-condition.md).

**Tactician difficulty:**

In addition, you gain the effects of [Reckless Attack](../../conditions/reckless-attack-condition.md).

## Properties

Damage: 2~82d4 [Thunder](../../core-rules/damage-types/thunder.md)

- **Details**
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 13)
  - Range: Self
  - AoE: 2 m (7 ft) Radius
  - Pushes: 3 m (10 ft)
  - Recharge: [Short rest](../../core-rules/resting.md)

## Technical details

UID

`Shout_Berserk_FleshGolem`

Spell flags

[IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md)

## Condition: Berserk

**[Berserk](../../conditions/berserk-condition.md)**

Duration: Until [long rest](../../core-rules/resting.md)

- A frenetic rage racks the affected entity's flesh. Its [Multiattacks](multiattack-flesh.md) each deal an additional 1d8 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage and knocks targets [Prone](../../conditions/prone.md)
- It also gains [Resistance](../../core-rules/resistances.md) to Slashing, Piercing, and Bludgeoning damage, and has [Advantage](../../core-rules/advantage.md) on Strength [Checks](../../core-rules/abilities.md) and [Saving Throws](../../core-rules/saving-throws.md).
- This frenzy ends if the affected entity regains all its hit points.

## Condition: Reckless Attack

**[Reckless Attack](../../conditions/reckless-attack-condition.md)**

Duration: Until [long rest](../../core-rules/resting.md)

- Affected entity has [Advantage](../../core-rules/advantage.md) on Melee and Throwing [Attack Rolls](../../core-rules/attacks.md). Enemies have Advantage on Attack Rolls against it.

## How to learn

Used by creatures: [Flesh](../../creatures/flesh.md)

## Notes

- Flesh cannot use this reaction while [Blinded](../../conditions/blinded.md) or afflicted with any other condition in that [status group](../../conditions/technical/blinded-status-group.md).
- Flesh will attack his allies while [Berserk](../../conditions/berserk-condition.md).
- This effect can be dispelled with [Calm Emotions](../../spells/level-2/calm-emotions.md).
