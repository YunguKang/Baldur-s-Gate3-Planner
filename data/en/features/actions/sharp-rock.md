---
id: sharp-rock
title_en: Sharp Rock
section: features/actions
source_url: https://bg3.wiki/wiki/Sharp_Rock
source_revision: 441053
source_lastmod: '2026-11-28T13:27:42Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Ranged weapon attacks
- Actions
- Sources of Bludgeoning damage
- Bugs
uids:
- Projectile_StoneThrow_Harpy
properties:
  Cost: Action
  'Damage: 2~8 + modifiers': 2d4 + Strength modifier Bludgeoning
  Details:
  - Ranged Weapon Attack Roll
  - 'Range: 18 m (60 ft)'
  - 'Targets: Creature not affected by Luring Song'
---

# Sharp Rock

> This article is about the attack used by Harpies. For for similar attacks, see [Throw Stone (disambiguation)](../../disambiguation/throw-stone-disambiguation.md).

**Sharp Rock** is a ranged attack used by [Harpies](../../creatures/harpy-creature.md).

## Description

Throw a sizable, rugged stone.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~8 + modifiers**: 2d4 + [Strength modifier](../../core-rules/abilities/strength.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - Ranged Weapon [Attack Roll](../../core-rules/attacks.md)
  - Range: 18 m (60 ft)
  - Targets: Creature not affected by [Luring Song](../../conditions/luring-song-condition.md)

## Technical details

UID

`Projectile_StoneThrow_Harpy`

Spell flags

[HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), [IgnoreSilence](../../spells/technical/ignoresilence-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md)

## How to learn

Used by creatures: [Harpy](../../races/harpy.md)

## Bugs

- This attack lacks an [IsHarmful](../../spells/technical/isharmful-spell-flag.md) [spell flag](../../spells/technical/spell-flags.md), and thus can target creatures protected by [Sanctuary](../../conditions/sanctuary-condition.md).
- Due to how [Luring Song](luring-song.md) is coded, harpies cannot use this attack against any target that was in the Luring Song's radius when it was applied – regardless of whether the target saves against the effect or not – as long as the song continues. They can only use [Multiattack](multiattack-harpy.md) against such targets.
