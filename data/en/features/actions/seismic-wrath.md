---
id: seismic-wrath
title_en: Seismic Wrath
section: features/actions
source_url: https://bg3.wiki/wiki/Seismic_Wrath
source_revision: 367313
source_lastmod: '2026-11-28T13:25:08Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Summoning actions
uids:
- Shout_UND_Phase2_AdamantineGolem
- Shout_UND_Phase2_AdamantineGolem_Hardcore
properties:
  Cost: Action
  Details:
  - 'Range: Self'
  - 'Recharge: Per combat'
---

# Seismic Wrath

**Seismic Wrath** is an action used by [Grym](../../creatures/grym.md) after dropping to 70% hit points. If the Magma Mephits have not already been spawned by the Anvil's activation, this causes them to appear. Also, Grym starts to use [Quake](quake.md).[*verify*] Otherwise, this has no effect and merely signals "phase 2" of the fight.

In [Tactician](../../core-rules/difficulty.md) difficulty and higher, this [action](../../core-rules/actions.md) uses no [resources](../../core-rules/resources.md).

## Description

Grym makes the earth quake and the ground roar - anything to eliminate intruders.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - Range: Self
  - Recharge: Per combat

## Technical details

UIDs

`Shout_UND_Phase2_AdamantineGolem`

Normal version which costs an Action

`Shout_UND_Phase2_AdamantineGolem_Hardcore`

Tactician version which is free

Spell flags

[IgnoreSilence](../../spells/technical/ignoresilence-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md)

## Creature: Magma Mephit

| [STR](../../core-rules/abilities/strength.md) **8** (-1) | [DEX](../../core-rules/abilities/dexterity.md) **12** (+1) | [CON](../../core-rules/abilities/constitution.md) **12** (+1) | [INT](../../core-rules/abilities/intelligence.md) **7** (-2) | [WIS](../../core-rules/abilities/wisdom.md) **10** | [CHA](../../core-rules/abilities/charisma.md) **10** |
|---|---|---|---|---|---|
| Hit Points | Hit Points | Hit Points | 12 | 12 | 12 |
| Armour Class | Armour Class | Armour Class | 11 | 11 | 11 |
| Size | Size | Size | Tiny | Tiny | Tiny |

Attracts 4 magma mephits (if they have not already appeared). They have the following actions:

- **[Burning Claws](burning-claws.md) (Action)**: Lash out with burning claws, dealing 1d4 [Fire](../../core-rules/damage-types/fire.md) damage.

- **[Death Burst](death-burst-fire.md)**: Explode in a burst of fire.

- **[Fire Breath](fire-breath-magma-mephit.md) (Action)**: Exhale a cone of fire. (Recharge: Per turn.)

- **[Fly](fly-class-action.md) (Movement Speed (Half cost))**: Fly to a target position

- **[Heat Metal](../../spells/level-2/heat-metal.md) (Action)**: Cause a metal weapon or armour to glow red-hot and force the wearer to let go or receive [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md) and [Ability Checks](../../core-rules/abilities.md).

## How to learn

Used by creatures: [Grym](../../creatures/grym.md)
