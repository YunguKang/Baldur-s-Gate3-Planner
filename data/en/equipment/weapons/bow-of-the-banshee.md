---
id: bow-of-the-banshee
title_en: Bow of the Banshee
section: equipment/weapons
source_url: https://bg3.wiki/wiki/Bow_of_the_Banshee
source_revision: 437921
source_lastmod: '2026-11-16T16:56:52Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Equipment
- Weapons
- Ranged weapons
- Simple weapons
- Shortbows
- Rare items
- Sources of Piercing damage
uids:
- MAG_BG_OfTheBanshee_Bow
- c040d1fc-4804-4774-8367-6dfa397e27e2
- MAG_BG_OfTheBanshee_Bow
properties:
  Damage: 1d6 + 1 (2~7) + Dexterity modifier Piercing
  Details:
  - Shortbows
  - 'Rarity: Rare'
  - 'Enchantment: + 1'
  - Two-Handed
  - Dippable
  - 'Range: 18 m (60 ft)'
  - 'Weight: 0.9 kg (1.8 lb)'
  - 'Price: 190 gp'
  - UID MAG_BG_OfTheBanshee_Bow UUID c040d1fc-4804-4774-8367-6dfa397e27e2 Stats MAG_BG_OfTheBanshee_Bow
---

# Bow of the Banshee

Bow of the Banshee is a rare +1 [shortbow](../other/shortbows.md) which can [frighten](../../conditions/frightened.md) targets on hit and grants bonuses to weapon damage and [attack rolls](../../core-rules/dice-rolls.md) against **Frightened** creatures.

The impression of an elven face screams silently from the finely curved bow - the image becomes even more disturbing when the bowstring snaps forward on release, emitting a blood-curdling wail.

## Properties

- **Damage**: 1d6 + 1 (2~7) + [Dexterity modifier](../../core-rules/damage.md) [Piercing](../../core-rules/damage-types/piercing.md)
- **Details**
  - [Shortbows](../other/shortbows.md)
  - Rarity: Rare
  - Enchantment: **+ 1**
  - [Two-Handed](../weapon-properties/two-handed.md)
  - [Dippable](../../features/actions/dip.md)
  - Range: 18 m (60 ft)
  - Weight: 0.9 kg (1.8 lb)
  - Price: 190 gp
  - UID `MAG_BG_OfTheBanshee_Bow` UUID `c040d1fc-4804-4774-8367-6dfa397e27e2` Stats `MAG_BG_OfTheBanshee_Bow`

### Special

**The holder of this item gains:**

- **[Blood-Curdling Emission](../../features/passive/blood-curdling-emission.md)**: On a hit, possibly inflict [Frightened](../../conditions/frightened.md) ([DC](../../core-rules/dice-rolls.md) 12 [Wisdom](../../core-rules/abilities/wisdom.md) [Saving Throw](../../core-rules/saving-throws.md)). Gain a +1d4 bonus to attack and damage against Frightened creatures.

### Weapon actions

*If you have [proficiency](../../core-rules/proficiency.md), equip in **main hand** to gain:*

- **[Hamstring Shot](../../features/actions/hamstring-shot.md) (Action)**: Shoot an enemy in the thigh and possibly reduce their [movement speed](../../core-rules/resources.md) by 50%. (Recharge: [Short rest](../../core-rules/resting.md).)

## Condition: Frightened

**[Frightened](../../conditions/frightened.md)**

Duration: 2 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 12)

- Cannot move. Frightened entities also have [Disadvantage](../../core-rules/advantage.md) on [Ability Checks](../../core-rules/abilities.md) and [Attack Rolls](../../core-rules/attacks.md).

## Where to find

- Carried by [Corsair Greymon](https://bg3.wiki/wiki/Greymon) while the party first travel on [Gekh's](../../creatures/gekh-coal.md) raft across the lake to [Grymforge](../../locations/grymforge.md)
- Sold by Corsair Greymon at Grymforge at X: -120 Y: -95 after the party sail there for the first time

## Notes

- If he is not shoved off the party's raft, Greymon sells this item at his trader spot in the Duergar encampment. If he drowns *after* turning hostile on the raft, his body washes up on the beach near the southern pier at the [Decrepit Village](https://bg3.wiki/wiki/Decrepit_Village), from which this weapon can be looted.
- The [Bow of the Banshee](https://baldursgate.fandom.com/wiki/Bow_of_the_Banshee) is also found in *[Baldur's Gate: Siege of Dragonspear](https://baldursgate.fandom.com/wiki/Baldur%27s_Gate:_Siege_of_Dragonspear)*. The description of the items are similar; they can both inflict a fear effect and deal extra damage to targets under that effect.

*Notes included from [Blood-Curdling Emission](../../features/passive/blood-curdling-emission.md):*

- Blood-Curdling Emission grants different effects depending on how the wielder attacks:
  - Attacks made with the shortbow have a chance to inflict [Frightened](../../conditions/frightened.md).
  - All *weapon* attacks (not just from the shortbow itself) against Frightened creatures gain +1d4 to damage rolls.
  - All attacks (including unarmed and spell attacks) against Frightened creatures gain +1d4 to attack rolls.
- The Frightened condition is not actually applied by the passive feature, but by the Bow of the Banshee itself.

## Bugs

- Pushing Greymon off the party's raft via the [Athletics](../../core-rules/skills/athletics.md) dialogue option during the initial cutscene results in his loot being permanently lost, as his body does not wash ashore. To guarantee this item and the rest of his gear is recoverable, it is recommended to initiate combat and shove him into the water manually during the ship-to-ship battle.

*Bugs included from [Blood-Curdling Emission](../../features/passive/blood-curdling-emission.md):*

- The combat log erroneously references the [spell save DC](../../core-rules/dice-rolls.md) of the wielder; it still uses the fixed DC of 12.
- This ability is not affected by effects providing advantage or disadvantage on saving throws against being [Frightened](../../conditions/frightened.md), such as [Countercharm](../../features/actions/countercharm.md) or [Shield of the Undevout](https://bg3.wiki/wiki/Shield_of_the_Undevout).
