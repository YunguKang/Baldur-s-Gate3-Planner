---
id: barbed-arrow
title_en: Barbed Arrow
section: items/consumables
source_url: https://bg3.wiki/wiki/Barbed_Arrow
source_revision: 431637
source_lastmod: '2026-11-26T20:46:12Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Arrows
- Common items
- Sources of Piercing damage
uids:
- ARR_Barbed_Arrow
- 682364ab-2849-4625-be84-5ca1900834ff
- OBJ_BarbedArrow
---

# Barbed Arrow

**Barbed Arrow** is a [Consumable](consumables.md) ([Arrow](arrows.md)) item that can be fired from a Ranged [Weapon](../../equipment/weapons/weapons.md).

The top of this arrow is wickedly sharp and designed to lodge in the flesh.

## Properties

- [Arrows](arrows.md)
- Single Use
- Rarity: Common
- Weight: 0.1 kg (0.2 lb)
- Price: 10 gp
- UID `ARR_Barbed_Arrow` UUID `682364ab-2849-4625-be84-5ca1900834ff` Stats `OBJ_BarbedArrow`

### Effect

[Action](../../core-rules/resources.md)

- Deals Weapon Damage
  - Range: 18 m (60 ft)
  - Inflicts [Ruptured](../../conditions/ruptured.md)

## Condition: Ruptured

**[Ruptured](../../conditions/ruptured.md)**

Duration: 5 turns

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 12)

- Take 1d4 [Piercing](../../core-rules/damage-types/piercing.md) for each 1 m (3 ft) movement. Each time the damage is triggered, reduce the condition duration by 1.

## Where to find

- Carried by:
  - ['Timothy'](../../creatures/timothy.md) and ['Tomelia'](../../creatures/tomelia.md) on the main floor of [Moonrise Towers](../../locations/moonrise-towers.md)
  - [The Warden](../../creatures/the-warden.md) in [Moonrise Towers Prison](../../locations/moonrise-towers-prison.md)

## Notes

- When fired, the arrow is referred to as 'Barbed Bodkin' by the combat log.

## Bugs

- If this arrow misses, the target still makes a saving throw against [Ruptured](../../conditions/ruptured.md), and becomes Ruptured if the save failed.
