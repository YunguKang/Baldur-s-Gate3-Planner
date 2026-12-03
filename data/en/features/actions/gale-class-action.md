---
id: gale-class-action
title_en: Gale (class action)
section: features/actions
source_url: https://bg3.wiki/wiki/Gale_(class_action)
source_revision: 418780
source_lastmod: '2026-11-28T13:27:58Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Actions
- Bugs
- Actions that push or pull
uids:
- Zone_StrongWind_GiantEagle
properties:
  Cost: Action
  Details:
  - 'DEX Save (Spell save DC) (On Save: Targets aren''t pushed back or knocked prone.)'
  - 'AoE: 6 m (20 ft) Cone'
  - 'Pushes: 5 m (17 ft)'
  - 'Targets: All enemies in the cone'
---

# Gale (class action)

> This article is about the action used by Giant Eagles. For the origin character, see [Gale](../../creatures/gale.md).

**Gale** is a [class action](../../core-rules/actions.md) available to [giant eagles](../../creatures/giant-eagle-creature.md).

## Description

Beat your majestic wings to create a gust that knocks creatures back 5 m (17 ft) and makes them fall [Prone](../../conditions/prone.md).

The target can't be pushed if it is [Large](https://bg3.wiki/wiki/Large) or [Huge](https://bg3.wiki/wiki/Huge) in size.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) (On Save: Targets aren't pushed back or knocked prone.)
  - AoE: 6 m (20 ft) Cone
  - Pushes: 5 m (17 ft)
  - Targets: All enemies in the cone

## Technical details

UID

`Zone_StrongWind_GiantEagle`

Spell flags

[AddFallDamageOnLand](../../spells/technical/addfalldamageonland-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md)

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 1 turn

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Used by creatures: [Giant Eagle](https://bg3.wiki/wiki/Giant_Eagle) and [Ancient Giant Eagle](../../creatures/ancient-giant-eagle.md)

## Bugs

- The tooltip incorrectly states this requires a Strength save. The correct Dexterity save is listed above.
