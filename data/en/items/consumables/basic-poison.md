---
id: basic-poison
title_en: Basic Poison
section: items/consumables
source_url: https://bg3.wiki/wiki/Basic_Poison
source_revision: 416327
source_lastmod: '2026-11-26T18:32:38Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Item pages with galleries
- Resistant to all Piercing
- Resistant to all Necrotic
- Immune to all Poison
- Immune to all Psychic
- Resistant to all Radiant
- Coatings
- Common items
uids:
- CONS_Poison_Basic
- 28645376-e6e8-436a-8e9a-c62877fae07d
- OBJ_BasicPoison
---

# Basic Poison

**Basic Poison** is a [Consumable](consumables.md) ([Coating](coatings.md)). It can be applied to a weapon to give it special properties for ten turns or thrown as a [Grenade](grenades.md) to apply its effects in an area.

Even when closed, a choking acrid smell emanates from this bottle.

## Properties

- [Coatings](coatings.md)
- Single Use
- Rarity: Common
- Weight: 0.2 kg (0.4 lb)
- Price: 20 gp
- Hit points: 1
- UID `CONS_Poison_Basic` UUID `28645376-e6e8-436a-8e9a-c62877fae07d` Stats `OBJ_BasicPoison`

### Effect

[Bonus Action](../../core-rules/resources.md)

- Applies [Coated in Basic Poison](https://bg3.wiki/wiki/Coated_in_Basic_Poison) to your active weapon.

[Action](../../core-rules/resources.md)

- [Throw](../../features/actions/throw.md) the poison.
  - Range: 18 m (60 ft)
  - Creates area: [Poison Cloud](../../core-rules/surfaces/poison-cloud.md)

## Condition: Coated in Basic Poison

**[Coated in Basic Poison](https://bg3.wiki/wiki/Coated_in_Basic_Poison)**

Duration: 10 turns

- Targets must succeed a [DC](../../core-rules/dice-rolls.md) 11 [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md) or become [Poisoned](../../conditions/poisoned.md).
- On a successful save, target receives [Inoculated: Basic Poison](https://bg3.wiki/wiki/Inoculated:_Basic_Poison) for 2 turns.

## Area: Poison Cloud

**[Poison Cloud](../../core-rules/surfaces/poison-cloud.md)**Duration: 1 turnAoE: 1 m (3 ft) Radius Chance to set Poisoned. Type: [Cloud](../../core-rules/areas.md) Condition: Poisoned **[Poisoned](../../conditions/poisoned.md)**Duration: 1 turn[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 11) • Suffers [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md) and [Ability Checks](../../core-rules/abilities.md).

## Where to find

- Obtainable from various merchants, enemies, and locations throughout the game
- Crafted via [Alchemy](../../core-rules/alchemy.md) by combining [Vitriol of Bonecap](../other/vitriol-of-bonecap.md) (procured from [Bonecap](../other/bonecap.md)) and any [Ashes](../../core-rules/alchemy.md)

## Notes

- If the [Poisoned](../../conditions/poisoned.md) condition is applied using a coated weapon, the condition has the following properties:
  - In addition to the original save upon application, an additional save is made at the end of each turn.
  - The condition lasts until a successful (DC 11) save is made.
- Throwing this potion can cause two different kinds of Poisoned conditions:
  - The Poison Cloud can cause Poisoned condition with duration 1 which loses duration at the beginning of the turn (using DC 11).
  - The blast can cause similar Poisoned condition as hitting an enemy with a weapon coated with Basic Poison. In this case, battle log erroneously shows in calculations (but not in result) as if the character's DC was used. However, the result is always shown as 11, which is the correct value.
  - Both conditions use the same icon, but the one from Poison Cloud shows also the duration number (1) and timer (brown arc around the icon), while the other does not.
- Under most circumstances, purchasing the ingredients is substantially more expensive than purchasing the poison directly from a merchant.
