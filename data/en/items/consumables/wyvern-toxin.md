---
id: wyvern-toxin
title_en: Wyvern Toxin
section: items/consumables
source_url: https://bg3.wiki/wiki/Wyvern_Toxin
source_revision: 425037
source_lastmod: '2026-11-26T19:20:57Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Item pages with galleries
- Resistant to all Piercing
- Resistant to all Necrotic
- Immune to all Poison
- Immune to all Psychic
- Resistant to all Radiant
- Bugs
- Coatings
- Rare items
- Sources of Poison damage
uids:
- CONS_Poison_Wyvern
- eca393b0-3f8e-4862-814b-9e236a0d4129
- OBJ_WyvernPoison
---

# Wyvern Toxin

Wyvern Toxin is a [Consumable](consumables.md) ([Coating](coatings.md)). It can be applied to a weapon to give it special properties for ten turns or [thrown](../../features/actions/throw.md) as a [Grenade](grenades.md) to inflict its effects in an area.

Shifting mercurially within its vial, the toxin holds a promise of swift and delectable death.

## Properties

- [Coatings](coatings.md)
- Single Use
- Rarity: Rare
- Weight: 0.2 kg (0.4 lb)
- Price: 65 gp
- Hit points: 1
- UID `CONS_Poison_Wyvern` UUID `eca393b0-3f8e-4862-814b-9e236a0d4129` Stats `OBJ_WyvernPoison`

### Effect

[Bonus Action](../../core-rules/resources.md)

- Coat your active weapon with Wyvern Toxin.

[Action](../../core-rules/resources.md)

- [Throw](../../features/actions/throw.md) the poison
  - Range: 18 m (60 ft)
  - Creates area: Wyvern Poison

## Condition: Coated in Wyvern Toxin

**[Coated in Wyvern Toxin](https://bg3.wiki/wiki/Coated_in_Wyvern_Toxin)**

Duration: 10 turns

- Targets take 1d8 [Poison](../../core-rules/damage-types/poison.md) damage at the end of their next turn, unless they succeed a [DC](../../core-rules/dice-rolls.md) 15 [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md).

## Area: Wyvern Poison

**[Wyvern Poison](https://bg3.wiki/wiki/Wyvern_Poison_(surface))**Duration: PermanentAoE: 1 m (3 ft) Radius Applies Poisoned. Type: [Surface](../../core-rules/areas.md) Condition: Wyvern Toxin **[Wyvern Toxin](https://bg3.wiki/wiki/Wyvern_Toxin_(condition))**Duration: 1 turn[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 15) • Affected entity takes 1d8 [Poison](../../core-rules/damage-types/poison.md) damage at the end of its next turn.

## Where to find

- Sold by [Sister Lidwin](../../creatures/anna-lidwin.md) in the [House of Healing](https://bg3.wiki/wiki/House_of_Healing)
- Given to the player character by [Nettie](../../creatures/nettie.md) in the [Emerald Grove](../../locations/emerald-grove.md)
- In a wooden crate in the [Hidden Vault](https://bg3.wiki/wiki/Hidden_Vault), accessible through Enclave Library, next to Nettie's laboratory
- Crafted via [Alchemy](../../core-rules/alchemy.md) by combining [Ashes of Wyvern Stinger](../other/ashes-of-wyvern-stinger.md) (procured from [Wyvern Stinger](../other/wyvern-stinger.md)) and any [Sublimate](../../core-rules/alchemy.md).

## Notes

- In [Early Access](../../meta/early-access.md), Wyvern Toxin was called [Wyvern Poison](https://bg3.wiki/wiki/Wyvern_Poison) and had far more potent effects.
- Crafting this item is substantially more expensive than purchasing the toxin directly from a merchant.
- When multiple targets are struck at the same time by an AoE attack that uses a weapon coated in this toxin, only a single target can be affected by the toxin at a time.

## Bugs

- Due to an incorrect line of code, [Advantage](../../core-rules/advantage.md) on [Saving Throws](../../core-rules/saving-throws.md) against being [Poisoned](../../conditions/poisoned.md), such as from [Dwarven Resilience](../../features/passive/dwarven-resilience.md), [Strongheart Resilience](../../features/passive/strongheart-resilience.md) and [Protection from Poison](https://bg3.wiki/wiki/Protection_from_Poison_(condition)), has no effect on the saving throw against being affected by this toxin.
- On damaging a target with a weapon coated by this toxin, the description of a hidden technical passive states in the combat log that the affected entity takes half damage if it succeeds a Constitution saving throw. This is not true; on a successful throw, it does not receive the damage-applying condition at all.
