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

> This article is about the version of the ability given to ghouls conjured with Danse Macabre. For the versions used by mephits, see [Death Burst](https://bg3.wiki/wiki/Death_Burst).

**Death Burst** is a free action used by [ghouls](https://bg3.wiki/wiki/Ghoul_(Danse_Macabre)) summoned with [Danse Macabre](https://bg3.wiki/wiki/Danse_Macabre). On death, these ghouls will explode, damaging everything nearby with 6d6 [Necrotic](https://bg3.wiki/wiki/Necrotic).

## Description

Explode and deal 6d6 [Necrotic](https://bg3.wiki/wiki/Necrotic) to all creatures within 3 m (10 ft).

## Properties

Damage: 6~366d6 [Necrotic](https://bg3.wiki/wiki/Necrotic)

- **Details**
  - [DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 15) (On Save: Targets still take half damage.)
  - AoE: 3 m (10 ft) Radius

## Technical details

UID

`Projectile_DeathBurst_Ghoul`

Spell flags

[CanAreaDamageEvade](https://bg3.wiki/wiki/CanAreaDamageEvade_(spell_flag)), [IsTrap](https://bg3.wiki/wiki/IsTrap_(spell_flag))

## How to learn

Used by creatures: [Ghoul (Danse Macabre)](https://bg3.wiki/wiki/Ghoul_(Danse_Macabre))

## Notes

- This ability is not shown anywhere on the summoned ghoul's character sheet, but it is nonetheless granted.[1]

## References

1. ↑ This ability is applied the ghouls with the `DB_Combat_ExplodeOnDeath` function in `Mods/Shared/Story/RawFiles/Goals/GLO_CombatNPCs.txt`.
