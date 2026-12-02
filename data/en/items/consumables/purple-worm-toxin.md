---
id: purple-worm-toxin
title_en: Purple Worm Toxin
section: items/consumables
source_url: https://bg3.wiki/wiki/Purple_Worm_Toxin
source_revision: 422048
source_lastmod: '2026-11-26T19:31:28Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Item pages with galleries
- Bugs
- Coatings
- Very rare items
- Sources of Poison damage
uids:
- CONS_Poison_Purple_Worm
- 56e531e9-78e4-430b-bc98-611c1b1ccd08
- OBJ_PurpleWormPoison
---

# Purple Worm Toxin

Purple Worm Toxin is a [Consumable](consumables.md) ([Coating](coatings.md)). It can be applied to a weapon to give it special properties for ten turns or [thrown](../../features/actions/throw.md) as a [Grenade](grenades.md) to inflict its effects in an area.

If the poison is [potent enough](https://forgottenrealms.fandom.com/wiki/Purple_worm_toxin), even the smallest pinprick can fugue the brain and turn the capillaries to shrivelled tubes.

## Properties

- [Coatings](coatings.md)
- Single Use
- Rarity: Very rare
- Weight: 0.2 kg (0.4 lb)
- Price: 160 gp
- UID `CONS_Poison_Purple_Worm` UUID `56e531e9-78e4-430b-bc98-611c1b1ccd08` Stats `OBJ_PurpleWormPoison`

### Effect

[Bonus Action](../../core-rules/resources.md)

- Coat your active weapon with Purple Worm Toxin.

[Action](../../core-rules/resources.md)

- [Throw](../../features/actions/throw.md) the poison
  - Range: 18 m (60 ft)
  - Creates area: Purple Worm Poison

## Condition: Coated in Purple Worm Toxin

**[Coated in Purple Worm Toxin](https://bg3.wiki/wiki/Coated_in_Purple_Worm_Toxin)**

Duration: 10 turns

- Targets take 1d10 [Poison](../../core-rules/damage-types/poison.md) damage at the end of their next turn, unless they succeed a [DC](../../core-rules/dice-rolls.md) 19 [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md).

## Area: Purple Worm Poison

**[Purple Worm Poison](https://bg3.wiki/wiki/Purple_Worm_Poison)**AoE: 1 m (3 ft) Radius Deals Poisoned damage. Type: [Surface](../../core-rules/areas.md) Condition: Purple Worm Toxin **[Purple Worm Toxin](https://bg3.wiki/wiki/Purple_Worm_Toxin_(condition))**Duration: 1 turn[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 19) • Affected entity takes 1d10 [Poison](../../core-rules/damage-types/poison.md) damage at the end of its next turn.

## Where to find

- Sold by:
  - [Derryth Bonecloak](../../creatures/derryth-bonecloak.md) in the [Myconid Colony](../../unsorted/ebonlake-grotto.md) in the [Underdark](../../locations/underdark.md)
  - [Ferg Drogher](https://bg3.wiki/wiki/Ferg_Drogher) in [Rivington](../../locations/rivington.md)
  - [Sister Lidwin](../../creatures/anna-lidwin.md) in the [House of Healing](https://bg3.wiki/wiki/House_of_Healing)
  - [Araj Oblodra](../../creatures/araj-oblodra.md) on the main floor of [Moonrise Towers](../../locations/moonrise-towers.md)
- Crafted by combining [Suspension of Purple Worm Slime](../other/suspension-of-purple-worm-slime.md) procured from [Purple Worm Gullet](../other/purple-worm-gullet.md) and any [Vitriol](../../core-rules/alchemy.md)

## Notes

- When multiple targets are struck at the same time by an AoE attack that uses a weapon coated in this toxin, only a single target can be affected by the toxin at a time.

## Bugs

- Due to an incorrect line of code, [Advantage](../../core-rules/advantage.md) on [Saving Throws](../../core-rules/saving-throws.md) against being [Poisoned](../../conditions/poisoned.md), such as from [Dwarven Resilience](../../features/passive/dwarven-resilience.md), [Strongheart Resilience](../../features/passive/strongheart-resilience.md) and [Protection from Poison](https://bg3.wiki/wiki/Protection_from_Poison_(condition)), has no effect on the saving throw against being affected by this toxin.
- On damaging a target with a weapon coated by this toxin, the description of a hidden technical passive states in the combat log that the affected entity takes half damage if it succeeds a Constitution saving throw. This is not true; on a successful throw, it does not receive the damage-applying condition at all.
