---
id: animating-spores
title_en: Animating Spores
section: features/actions
source_url: https://bg3.wiki/wiki/Animating_Spores
source_revision: 441121
source_lastmod: '2026-11-30T03:35:41Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
uids:
- Target_AnimatingSpores
properties:
  Cost: Action
  Details:
  - 'Range: 3 m (10 ft)'
  - 'Targets: Corpse of a monstrosity, humanoid, or beast'
  - 'Recharge: Per turn'
---

# Animating Spores

> This article is about the action used by Glut. For the similar action learned by Circle of the Spores druids, see [Fungal Infestation](fungal-infestation.md).

**Animating Spores** is a special class action available to [Glut](../../creatures/glut.md) and [Spaw](../../creatures/spaw.md) which allows them to reanimate a corpse and have it fight by their side. The reanimated creature retains all of its actions, though it cannot use spellcasting.

## Description

Release spores at a corpse to animate it as a spore servant under your command.

Only affects one target at a time.<br>No effect on corpses of constructs, plants, or aberrations.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - Range: 3 m (10 ft)
  - Targets: Corpse of a [monstrosity](../../creatures/monstrosity.md), [humanoid](../../races/humanoid.md), or [beast](../../creatures/beast.md)
  - Recharge: Per turn

## Technical details

UID

`Target_AnimatingSpores`

Spell flags

[HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md)

## Condition: Spore Servant

**[Spore Servant](../../conditions/spore-servant.md)**

Duration: Until [long rest](../../core-rules/resting.md)

- The animating spores of a myconid sovereign have taken over this dead creature's body, moving it according to the sovereign's will.
- Resurrected creature is classified as a [plant](../../races/plant.md).
- Immune to all [Frightened](../../conditions/technical/frightened-status-group.md) conditions, [Blinded](../../conditions/technical/blinded-status-group.md) conditions, [Befuddled](../../conditions/befuddled-timmask-spores.md), [Charmed](../../conditions/charmed.md), [Crown of Madness](../../conditions/crown-of-madness-condition.md), [Friends](../../conditions/friends-condition.md), [Hideous Laughter](../../conditions/hideous-laughter.md), [Hold Person](../../conditions/hold-person-condition.md), [Mind Mastery](../../conditions/mind-mastery-condition.md), [Noxious Fumes](../../conditions/noxious-fumes-bibberbang-condition.md), [Paralysed](../../conditions/paralysed.md), and [Sleeping](../../conditions/sleeping.md).
- Creature is resistant to [Poison](../../core-rules/damage-types/poison.md) damage.
- Creature is unable to cast spells or wild shape.

## How to learn

Used by creatures: [Glut](../../creatures/glut.md) and [Spaw](../../creatures/spaw.md)

## Notes

- The targeted creature is reanimated with 65% hit points.
- Only one creature can be animated at once with this action. Reanimating a new one kills the already existing one.
- A corpse can only be reanimated once with this action.
- While [Glut](../../creatures/glut.md) is a temporary companion, this action allows player characters to take direct control of some powerful monsters by reanimating them. The most notable example is the [Bulette](../../creatures/bulette-creature.md) with some other examples including [Minotaurs](../../creatures/minotaur.md) and [Hook Horrors](../../creatures/hook-horror-creature.md).
  - Additionally, corpses from outside the Underdark can be brought to Glut to reanimate. A notable example is [Dror Ragzlin](../../creatures/dror-ragzlin.md) who even retains his legendary action in [Honour](../../core-rules/difficulty.md) mode. For this to work, corpses must be light enough to pick up, so heavier monsters like the [Owlbear](../../creatures/owlbear.md) or [Phase Spider Matriarch](../../creatures/phase-spider-matriarch.md) will not work.
  - The description does not state it, but this cannot be used on [Fiends](../../races/fiend.md), (excluding [Flind](../../creatures/flind.md), who is also affected by spells which only work on [humanoids](https://bg3.wiki/wiki/Humanoids) such as [Hold Person](../../spells/level-2/hold-person.md)).
