---
id: popdrakes
title_en: Popdrakes
section: items/consumables
source_url: https://bg3.wiki/wiki/Popdrakes
source_revision: 429226
source_lastmod: '2026-11-24T21:04:12Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Item pages with galleries
- Bugs
- Consumables
- Common items
uids:
- DEC_GEN_Fireworks_Rocket_A
- db1675d9-5147-4201-b243-a9ee9540cbb8
- OBJ_Fireworks_Rocket_A
---

# Popdrakes

**Popdrakes** are a common [Consumable](https://bg3.wiki/wiki/Consumables) item that can thrown.

Jimmied up to the throat with dark powder, popdrakes give off a smell like singeing dragon breath.

## Properties

- [consumables](https://bg3.wiki/wiki/Consumables)
- Single Use
- Rarity: Common
- Weight: 2.4 kg (4.8 lb)
- Price: 200 gp
- UID `DEC_GEN_Fireworks_Rocket_A` UUID `db1675d9-5147-4201-b243-a9ee9540cbb8` Stats `OBJ_Fireworks_Rocket_A`

### Effect

[Action](https://bg3.wiki/wiki/Resources#Action)

- Send a small rocket at a foe, blasting the target and inflicting [Colour Spray](https://bg3.wiki/wiki/Colour_Spray).
  - 3d6 (3~18) [Fire](https://bg3.wiki/wiki/Fire)

## Condition: Colour Spray

**[Colour Spray](https://bg3.wiki/wiki/Colour_Spray_(condition))**

[DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 12)

- Has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll). Range of attacks and spells reduced to 3 m (10 ft).

- Attack Rolls against Blinded creatures have [Advantage](https://bg3.wiki/wiki/Advantage).

## Where to find

- In [Felogyr's Fireworks](https://bg3.wiki/wiki/Felogyr%27s_Fireworks)

## Bugs

- The fire damage dealt is multiplied based on the number of [damage rider sources](https://bg3.wiki/wiki/DRS) when this item is struck by an attack.
- When right-clicked in the inventory, this item has two menu options labeled "Throw", with the first option also including the name of the character in parenthesis. Using this option will ignite the firework and allow the character to "throw" it seemingly without a range limitation due to a missing `TargetRadius` field in the spell data.
  - The second option has a range limit of 18 m (60 ft).
