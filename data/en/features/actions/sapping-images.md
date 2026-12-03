---
id: sapping-images
title_en: Sapping Images
section: features/actions
source_url: https://bg3.wiki/wiki/Sapping_Images
source_revision: 314654
source_lastmod: '2026-11-28T13:28:06Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Summoning actions
uids:
- Target_LOW_GithyankiProdigy_CullTheEvil
properties:
  Cost: Action
  Details:
  - 'Range: 18 m (60 ft)'
  - 'AoE: 6 m (20 ft) Radius'
  - 'Targets: All enemies in the radius'
  - 'Recharge: Per turn'
---

# Sapping Images

**Sapping Images** is an action used by [Ptaris](../../creatures/ptaris.md) that creates magical effigies that can siphon mental ability scores.

## Description

Creates [magical effigies](../../creatures/ptaris-mental-image.md) that steal 2 points of Charisma, Intelligence, and Wisdom from nearby targets.

Destroying a mental effigy restores the ability points.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - Range: 18 m (60 ft)
  - AoE: 6 m (20 ft) Radius
  - Targets: All enemies in the radius
  - Recharge: Per turn

## Technical details

UID

`Target_LOW_GithyankiProdigy_CullTheEvil`

Spell flags

[IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Creature: Ptaris' Mental Image

| [STR](../../core-rules/abilities/strength.md) **12** (+1) | [DEX](../../core-rules/abilities/dexterity.md) **12** (+1) | [CON](../../core-rules/abilities/constitution.md) **12** (+1) | [INT](../../core-rules/abilities/intelligence.md) **2** (-4) | [WIS](../../core-rules/abilities/wisdom.md) **2** (-4) | [CHA](../../core-rules/abilities/charisma.md) **2** (-4) |
|---|---|---|---|---|---|
| Hit Points | Hit Points | Hit Points | 26 | 26 | 26 |
| Armour Class | Armour Class | Armour Class | 12 | 12 | 12 |

One image is created adjacent to each target in the area of effect. Each image applies [Psionic Drain](../../conditions/psionic-drain.md) to their respective targets until defeated. They have the following actions:

- **[Astral Step](astral-step.md) (Bonus Action)**: Surrounded by silver mist, you teleport to an unoccupied space you can see.

- **[Sapping Strike](sapping-strike.md) (Action)**: Strike a foe and create a magical effigy that steal 2 points of [Charisma](../../core-rules/abilities/charisma.md), [Intelligence](../../core-rules/abilities/intelligence.md), and [Wisdom](../../core-rules/abilities/wisdom.md) from the target. Destroying a mental effigy restores the ability points.

## Condition: Psionic Drain

**[Psionic Drain](../../conditions/psionic-drain.md)**

- Your Intelligence, Wisdom, and Charisma [scores](../../core-rules/abilities.md) are reduced by 2 while Ptaris drains your mind to form a Mental Image. If any ability score reaches 0, you die. Destroying the Mental Image releases the psionic energy and ends this effect.

## How to learn

Used by creatures: [Ptaris](../../creatures/ptaris.md)
