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

> This article is about the action used by Glut. For the similar action learned by Circle of the Spores druids, see [Fungal Infestation](https://bg3.wiki/wiki/Fungal_Infestation).

**Animating Spores** is a special class action available to [Glut](https://bg3.wiki/wiki/Glut) and [Spaw](https://bg3.wiki/wiki/Spaw) which allows them to reanimate a corpse and have it fight by their side. The reanimated creature retains all of its actions, though it cannot use spellcasting.

## Description

Release spores at a corpse to animate it as a spore servant under your command.

Only affects one target at a time.<br>No effect on corpses of constructs, plants, or aberrations.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Details**
  - Range: 3 m (10 ft)
  - Targets: Corpse of a [monstrosity](https://bg3.wiki/wiki/Monstrosity), [humanoid](https://bg3.wiki/wiki/Humanoid), or [beast](https://bg3.wiki/wiki/Beast)
  - Recharge: Per turn

## Technical details

UID

`Target_AnimatingSpores`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [IsEnemySpell](https://bg3.wiki/wiki/IsEnemySpell_(spell_flag))

## Condition: Spore Servant

**[Spore Servant](https://bg3.wiki/wiki/Spore_Servant)**

Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest)

- The animating spores of a myconid sovereign have taken over this dead creature's body, moving it according to the sovereign's will.
- Resurrected creature is classified as a [plant](https://bg3.wiki/wiki/Plant).
- Immune to all [Frightened](https://bg3.wiki/wiki/Frightened_(status_group)) conditions, [Blinded](https://bg3.wiki/wiki/Blinded_(status_group)) conditions, [Befuddled](https://bg3.wiki/wiki/Befuddled_(Timmask_Spores)), [Charmed](https://bg3.wiki/wiki/Charmed), [Crown of Madness](https://bg3.wiki/wiki/Crown_of_Madness_(condition)), [Friends](https://bg3.wiki/wiki/Friends_(condition)), [Hideous Laughter](https://bg3.wiki/wiki/Hideous_Laughter), [Hold Person](https://bg3.wiki/wiki/Hold_Person_(condition)), [Mind Mastery](https://bg3.wiki/wiki/Mind_Mastery_(condition)), [Noxious Fumes](https://bg3.wiki/wiki/Noxious_Fumes_(Bibberbang,_condition)), [Paralysed](https://bg3.wiki/wiki/Paralysed), and [Sleeping](https://bg3.wiki/wiki/Sleeping).
- Creature is resistant to [Poison](https://bg3.wiki/wiki/Poison) damage.
- Creature is unable to cast spells or wild shape.

## How to learn

Used by creatures: [Glut](https://bg3.wiki/wiki/Glut) and [Spaw](https://bg3.wiki/wiki/Spaw)

## Notes

- The targeted creature is reanimated with 65% hit points.
- Only one creature can be animated at once with this action. Reanimating a new one kills the already existing one.
- A corpse can only be reanimated once with this action.
- While [Glut](https://bg3.wiki/wiki/Glut) is a temporary companion, this action allows player characters to take direct control of some powerful monsters by reanimating them. The most notable example is the [Bulette](https://bg3.wiki/wiki/Bulette_(creature)) with some other examples including [Minotaurs](https://bg3.wiki/wiki/Minotaur) and [Hook Horrors](https://bg3.wiki/wiki/Hook_Horror_(creature)).
  - Additionally, corpses from outside the Underdark can be brought to Glut to reanimate. A notable example is [Dror Ragzlin](https://bg3.wiki/wiki/Dror_Ragzlin) who even retains his legendary action in [Honour](https://bg3.wiki/wiki/Honour) mode. For this to work, corpses must be light enough to pick up, so heavier monsters like the [Owlbear](https://bg3.wiki/wiki/Owlbear) or [Phase Spider Matriarch](https://bg3.wiki/wiki/Phase_Spider_Matriarch) will not work.
  - The description does not state it, but this cannot be used on [Fiends](https://bg3.wiki/wiki/Fiend), (excluding [Flind](https://bg3.wiki/wiki/Flind), who is also affected by spells which only work on [humanoids](https://bg3.wiki/wiki/Humanoids) such as [Hold Person](https://bg3.wiki/wiki/Hold_Person)).
