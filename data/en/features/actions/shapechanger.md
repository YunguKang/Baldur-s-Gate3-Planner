---
id: shapechanger
title_en: Shapechanger
section: features/actions
source_url: https://bg3.wiki/wiki/Shapechanger
source_revision: 423084
source_lastmod: '2026-11-28T13:25:08Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Bugs
uids:
- Target_Polymorph_Shapechanger
properties:
  Cost: Action
  Details:
  - 'Melee: 1.5 m (5 ft)'
  - 'Targets: Self'
  - Concentration
  - 'Duration: 5 turns'
---

# Shapechanger

**Shapechanger** is a [Transmutation School](https://bg3.wiki/wiki/Transmutation_School) wizard class action that allows a wizard to transform into a blue jay at will, without expending any spell slots.

## Description

Transform into a blue jay, able to [Fly](https://bg3.wiki/wiki/Fly_(class_action)).

If the blue jay's [hit points](https://bg3.wiki/wiki/Hit_Points) drop to 0, the target reverts to its original form with its original hit points.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Details**
  - Melee: 1.5 m (5 ft)
  - Targets: Self
  - [Concentration](https://bg3.wiki/wiki/Concentration)
  - Duration: 5 turns

## Technical details

UID

`Target_Polymorph_Shapechanger`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag))

## Condition: Polymorph Self

**[Polymorph Self](https://bg3.wiki/wiki/Polymorph_Self)**

Duration: 5 turns

- Transformed into a blue jay, able to [Fly](https://bg3.wiki/wiki/Fly_(class_action)) for 5 rounds.

### Creature: Blue Jay

| [STR](https://bg3.wiki/wiki/Strength) **2** (-4) | [DEX](https://bg3.wiki/wiki/Dexterity) **15** (+2) | [CON](https://bg3.wiki/wiki/Constitution) **8** (-1) |
|---|---|---|
| Hit Points | Hit Points | 5 |
| Armour Class | Armour Class | 12 |
| Size | Size | Tiny |

- **[Beak Attack](https://bg3.wiki/wiki/Beak_Attack_(Dire_Raven)) (Action)**: Peck at a target.

- **[Fly](https://bg3.wiki/wiki/Fly_(class_action)) (Movement Speed (Half cost))**: Fly to a target position

## How to learn

Classes:

- Class level 10: [Transmutation](https://bg3.wiki/wiki/Transmutation)

## Notes

- While this action has a range, it can only target the caster so it effectively has Range: Self.

## Bugs

- Due to incorrectly coded shapeshift rules, [Beak Attack](https://bg3.wiki/wiki/Beak_Attack) cannot be used as a normal attack and can only be used as an [Opportunity Attack](https://bg3.wiki/wiki/Opportunity_Attack).
