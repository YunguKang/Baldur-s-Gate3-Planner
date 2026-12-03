---
id: incubate-death
title_en: Incubate Death
section: features/actions
source_url: https://bg3.wiki/wiki/Incubate_Death
source_revision: 340896
source_lastmod: '2026-11-28T13:27:36Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Bonus actions
- Sources of Necrotic damage
- Summoning actions
uids:
- Target_MOO_MasterOfSouls_SpawnDeathBloom
- Target_MOO_Ketheric_SpawnDeathBloom
properties:
  Cost: Bonus Action
  'Damage: 6~27': 3d8 + 3 Necrotic
  Details:
  - 'DEX Save (On Save: Target still takes half damage)'
  - 'Range: 24 m (80 ft)'
  - 'Duration: Until long rest'
---

# Incubate Death

**Incubate Death** is an action used by necromancers in the service of [Myrkul](../../creatures/myrkul.md), including [Ketheric Thorm](../../creatures/ketheric-thorm.md). It spawns a skeletal involucre which explodes shortly after, creating a [Necromite](../../creatures/necromite.md). If destroyed before its turn, the necromite is prevented from spawning, as is the skeletal involucre's damage.

## Description

Spawn a skeletal involucre. After 1 turn, the involucre explodes, dealing 3d8 [Necrotic](../../core-rules/damage-types/necrotic.md) damage and birthing a necromite.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Damage: 6~27**: 3d8 + 3 [Necrotic](../../core-rules/damage-types/necrotic.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) (On Save: Target still takes half damage)
  - Range: 24 m (80 ft)
  - Duration: Until [long rest](../../core-rules/resting.md)

## Technical details

UIDs

`Target_MOO_MasterOfSouls_SpawnDeathBloom`

`Target_MOO_Ketheric_SpawnDeathBloom`

Spell flags

CannotTargetCharacter, [HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../../spells/technical/hasverbalcomponent-spell-flag.md)

## Creature: Necromite

| [STR](../../core-rules/abilities/strength.md) **10** | [DEX](../../core-rules/abilities/dexterity.md) **11** | [CON](../../core-rules/abilities/constitution.md) **15** (+2) | [INT](../../core-rules/abilities/intelligence.md) **15** (+2) | [WIS](../../core-rules/abilities/wisdom.md) **7** (-2) | [CHA](../../core-rules/abilities/charisma.md) **6** (-2) |
|---|---|---|---|---|---|
| Hit Points | Hit Points | Hit Points | 18 | 18 | 18 |
| Armour Class | Armour Class | Armour Class | 11 | 11 | 11 |

Creates a **Skeletal Involucre** from which the necromite emerges after a 1 round delay. This object can be destroyed before this happens. It has 14 hit points with the following resistances:

After the 1 round delay, the necromite will burst from the skeletal involucre, dealing 3d8+3 [Necrotic](../../core-rules/damage-types/necrotic.md) damage to nearby creatures. The necromite has the following features:

- **[Reach from Beyond](../../spells/level-0/reach-from-beyond.md) (Action)**: Defile a target with Myrkul's decaying magic. (Recharge: Per turn.)

- **[For the Lord of Bones!](for-the-lord-of-bones.md) (Action)**: Grants the Apostle [Reaper's Reward](../../conditions/reapers-rewards.md).

**Tactician difficulty and above only:**

- **[Armour of Agathys](../../conditions/armour-of-agathys-condition.md)**: Has 10 [temporary hit points](../../core-rules/hit-points.md) and deals 10 [Cold](../../core-rules/damage-types/cold.md) damage to melee attackers for as long as the temporary hit points last.

## Condition: Incubating

**[Incubating](../../conditions/incubating.md)**

Duration: 1 turn

Skeletal involucre will explode on its next turn, dealing 6~27 [Necrotic](../../core-rules/damage-types/necrotic.md) damage and birthing a necromite.

## How to learn

Used by creatures: [Duckie Verish](../../creatures/duckie-verish.md), [Ketheric Thorm](../../creatures/ketheric-thorm.md), [Kressa Bonedaughter](../../creatures/kressa-bonedaughter.md), [Radija](../../creatures/radija.md), [Sarabayle](../../creatures/sarabayle.md), [Susdera](../../creatures/susdera.md), and [Willinx Jindlebee](../../creatures/willinx-jindlebee.md)

## Notes

- Skeletal Involucres are not affected by [Seismic Strike](seismic-strike.md).
