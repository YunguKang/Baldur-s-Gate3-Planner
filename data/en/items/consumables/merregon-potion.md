---
id: merregon-potion
title_en: Merregon Potion
section: items/consumables
source_url: https://bg3.wiki/wiki/Merregon_Potion
source_revision: 442173
source_lastmod: '2026-11-24T21:04:55Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Grenades
- Uncommon items
uids:
- UNI_Throwable_Grenade_MerregonPotion
- 11600b5b-999b-4444-b9a1-f3aa110c7604
---

# Merregon Potion

Merregon Potion is a [Consumable](consumables.md) ([Grenade](grenades.md)) item that can be thrown using the [Throw](../../features/actions/throw.md) action.

A potion brewed by the merregons to charm a displacer beast. This batch seems weaker and might only addle the mind.

## Properties

- [Grenades](grenades.md)
- Single Use
- Rarity: Uncommon
- Weight: 0.3 kg (0.6 lb)
- Price: 9 gp
- UID `UNI_Throwable_Grenade_MerregonPotion` UUID `11600b5b-999b-4444-b9a1-f3aa110c7604`

### Effect

[Action](../../core-rules/resources.md)

- Lob this vaporous decoction to Befuddle nearby foes

- • Range: 18 m (60 ft)<br>• Creates area: Timmask Spores

## Condition: Befuddled (Timmask Spores)

**[Befuddled](../../conditions/befuddled-timmask-spores.md)**

Duration: 1 turn

- Affected entity can't control its actions and wanders around without direction.

## Area: Timmask Spores

**[Timmask Spores](../../core-rules/surfaces/timmask-spores-cloud.md)**Duration: 2 turnsAoE: 2 m (7 ft) Radius Chance to [Befuddle](../../conditions/befuddled-timmask-spores.md) creatures. Type: [Cloud](../../core-rules/areas.md) Condition: Befuddled (Timmask Spores) **[Befuddled](../../conditions/befuddled-timmask-spores.md)**Duration: 1 turn[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 10) • Affected entity can't control its actions and wanders around without direction.

## Where to find

- Obtained by passing a DC 11 [Detect Thoughts](../../spells/level-2/detect-thoughts.md) [Check](../../core-rules/abilities.md) on the [Hoarding Merregon](../../creatures/hoarding-merregon.md) and telling it that you're in charge of feeding the [displacer beast](../../creatures/nessa.md).

## Notes

- The ingame tooltip states that the duration is 2 turns, but it is actually 1 turn.
- When the grenade explodes, there is also a blast which can do 2d4 + 1 [Poison](../../core-rules/damage-types/poison.md) damage. This attack is spell attack.
- Characters already in Tinmask Spore cloud are not affected by Befuddled from another grenade. The blast damage will still affect them. However, if they move away from the cloud, they can be affected by Befuddled from another grenade.
- Save is made both at the end and at the beginning of the turn, and either roll can cause Befuddled.
