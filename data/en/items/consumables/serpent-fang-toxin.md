---
id: serpent-fang-toxin
title_en: Serpent Fang Toxin
section: items/consumables
source_url: https://bg3.wiki/wiki/Serpent_Fang_Toxin
source_revision: 422997
source_lastmod: '2026-11-26T21:10:34Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Item pages with galleries
- Bugs
- Coatings
- Uncommon items
- Sources of Poison damage
uids:
- CONS_Poison_Serpent_Venom
- b0385b93-f525-4740-8126-471a76fa31a2
- OBJ_SerpentVenom
---

# Serpent Fang Toxin

Serpent Fang Toxin is a [Consumable](consumables.md) ([Coating](coatings.md)). It can be applied to a weapon to give it special properties for ten turns or [thrown](../../features/actions/throw.md) as a [Grenade](grenades.md) to inflict its effects in an area.

From political assassinations to marital dysfunction, [poison's](https://forgottenrealms.fandom.com/wiki/Poison) got you covered.

## Properties

- [Coatings](coatings.md)
- Single Use
- Rarity: Uncommon
- Weight: 0.2 kg (0.4 lb)
- Price: 40 gp
- UID `CONS_Poison_Serpent_Venom` UUID `b0385b93-f525-4740-8126-471a76fa31a2` Stats `OBJ_SerpentVenom`

### Effect

[Bonus Action](../../core-rules/resources.md)

- Coat your active weapon with Serpent Venom Toxin.

[Action](../../core-rules/resources.md)

- [Throw](../../features/actions/throw.md) the toxin.
  - Range: 18 m (60 ft)
  - Creates area: Serpent Venom

## Condition: Coated in Serpent Venom Toxin

**[Coated in Serpent Venom Toxin](https://bg3.wiki/wiki/Coated_in_Serpent_Venom_Toxin)**

Duration: 10 turns

- Targets take 1d6 [Poison](../../core-rules/damage-types/poison.md) damage at the end of their next turn, unless they succeed a [DC](../../core-rules/dice-rolls.md) 13 [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md).

## Area: Serpent Venom

**[Serpent Venom](https://bg3.wiki/wiki/Serpent_Venom)**AoE: 1 m (3 ft) Radius Deals poison damage. Type: [Surface](../../core-rules/areas.md) Condition: Serpent Fang Toxin **[Serpent Fang Toxin](https://bg3.wiki/wiki/Serpent_Fang_Toxin_(condition))**Duration: 1 turn[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 13) • Affected entity takes 1d6 [Poison](../../core-rules/damage-types/poison.md) damage at the end of its next turn.

## Where to find

- Crafted by combining [Suspension of Snake Venom](../other/suspension-of-snake-venom.md) (procured from [Venomous Fang](../other/venomous-fang.md)) and any [Vitriol](../../core-rules/alchemy.md)

## Notes

- When multiple targets are struck at the same time by an AoE attack that uses a weapon coated in this toxin, only a single target can be affected by the toxin at a time.

## Bugs

- Due to an incorrect line of code, [Advantage](../../core-rules/advantage.md) on [Saving Throws](../../core-rules/saving-throws.md) against being [Poisoned](../../conditions/poisoned.md), such as from [Dwarven Resilience](../../features/passive/dwarven-resilience.md), [Strongheart Resilience](../../features/passive/strongheart-resilience.md) and [Protection from Poison](https://bg3.wiki/wiki/Protection_from_Poison_(condition)), has no effect on the saving throw against being affected by this toxin.
- On damaging a target with a weapon coated by this toxin, the description of a hidden technical passive states in the combat log that the affected entity takes half damage if it succeeds a Constitution saving throw. This is not true; on a successful throw, it does not receive the damage-applying condition at all.
