---
id: death-burst-ghoul
title_en: Death Burst (Ghoul)
section: features/actions
source_url: https://bg3.wiki/wiki/Death_Burst_(Ghoul)
source_revision: 417598
source_lastmod: '2026-11-28T13:28:53Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Sources of Necrotic damage
uids:
- Projectile_DeathBurst_Ghoul
properties:
  Details:
  - 'DEX Save (DC 15) (On Save: Targets still take half damage.)'
  - 'AoE: 3 m (10 ft) Radius'
---

# Death Burst (Ghoul)

> This article is about the version of the ability given to ghouls conjured with Danse Macabre. For the versions used by mephits, see [Death Burst](../passive/death-burst.md).

**Death Burst** is a free action used by [ghouls](../../creatures/ghoul-danse-macabre.md) summoned with [Danse Macabre](../../spells/level-5/danse-macabre.md). On death, these ghouls will explode, damaging everything nearby with 6d6 [Necrotic](../../core-rules/damage-types/necrotic.md).

## Description

Explode and deal 6d6 [Necrotic](../../core-rules/damage-types/necrotic.md) to all creatures within 3 m (10 ft).

## Properties

Damage: 6~366d6 [Necrotic](../../core-rules/damage-types/necrotic.md)

- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 15) (On Save: Targets still take half damage.)
  - AoE: 3 m (10 ft) Radius

## Technical details

UID

`Projectile_DeathBurst_Ghoul`

Spell flags

[CanAreaDamageEvade](../../spells/technical/canareadamageevade-spell-flag.md), [IsTrap](../../spells/technical/istrap-spell-flag.md)

## How to learn

Used by creatures: [Ghoul (Danse Macabre)](../../creatures/ghoul-danse-macabre.md)

## Notes

- This ability is not shown anywhere on the summoned ghoul's character sheet, but it is nonetheless granted.[1]

## References

1. ↑ This ability is applied the ghouls with the `DB_Combat_ExplodeOnDeath` function in `Mods/Shared/Story/RawFiles/Goals/GLO_CombatNPCs.txt`.
