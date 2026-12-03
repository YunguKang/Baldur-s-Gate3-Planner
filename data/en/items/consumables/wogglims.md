---
id: wogglims
title_en: Wogglims
section: items/consumables
source_url: https://bg3.wiki/wiki/Wogglims
source_revision: 429227
source_lastmod: '2026-11-24T21:04:12Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Item pages with galleries
- Bugs
- Grenades
- Common items
uids:
- DEC_GEN_Fireworks_Rocket_C
- 2f900203-cbe9-4b6c-8d63-1a9a873a13ff
- OBJ_Fireworks_Rocket_C
---

# Wogglims

**Wogglims** are a common [Consumable](consumables.md) item that can be thrown.

One of Oddfire's better inventions, this firework bursts with a gorgeous crackle.

## Properties

- [Grenades](grenades.md)
- Single Use
- Rarity: Common
- Weight: 2.4 kg (4.8 lb)
- Price: 200 gp
- UID `DEC_GEN_Fireworks_Rocket_C` UUID `2f900203-cbe9-4b6c-8d63-1a9a873a13ff` Stats `OBJ_Fireworks_Rocket_C`

### Effect

[Action](../../core-rules/resources.md)

- Send a small rocket at a foe, blasting the target and inflicting [Colour Spray](../../spells/level-1/colour-spray.md).
  - 3d6 (3~18) [Fire](../../core-rules/damage-types/fire.md)

## Condition: Colour Spray

**[Colour Spray](../../conditions/colour-spray-condition.md)**

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 12)

- Has [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md). Range of attacks and spells reduced to 3 m (10 ft).

- Attack Rolls against Blinded creatures have [Advantage](../../core-rules/advantage.md).

## Where to find

- In [Felogyr's Fireworks](../../locations/felogyrs-fireworks.md)

## Bugs

- The fire damage dealt is multiplied based on the number of [damage rider sources](https://bg3.wiki/wiki/DRS) when this item is struck by an attack.
- When right-clicked in the inventory, this item has two menu options labeled "Throw", with the first option also including the name of the character in parenthesis. Using this option will ignite the firework and allow the character to "throw" it seemingly without a range limitation due to a missing `TargetRadius` field in the spell data.
  - When thrown via this method, Wogglims incorrectly uses the item model of [Popdrakes](popdrakes.md).
  - The second option has a range limit of 18 m (60 ft).
