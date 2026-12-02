---
id: duellists-prerogative
title_en: Duellist's Prerogative
section: equipment/weapons
source_url: https://bg3.wiki/wiki/Duellist's_Prerogative
source_revision: 418009
source_lastmod: '2026-11-14T20:45:11Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon pages with galleries
- Bugs
- Equipment
- Weapons
- Melee weapons
- Martial weapons
- Rapiers
- Legendary items
- Sources of Piercing damage
- Sources of Necrotic damage
- Necrotic set
uids:
- MAG_TheDueller_Rapier
- d49bf05e-4f94-4860-bd8c-ae63dae811be
- MAG_TheDueller_Rapier
properties:
  Damage: 1d8 + 3 (4~11) + Strength or Dexterity modifier Piercing
  Extra damage: 1d4 (1~4) Necrotic
  Details:
  - Rapiers
  - 'Rarity: Legendary'
  - 'Enchantment: + 3'
  - One-Handed
  - Finesse
  - Dippable
  - 'Melee: 1.5 m (5 ft)'
  - 'Weight: 0.9 kg (1.8 lb)'
  - 'Price: 1300 gp'
  - UID MAG_TheDueller_Rapier UUID d49bf05e-4f94-4860-bd8c-ae63dae811be Stats MAG_TheDueller_Rapier
---

# Duellist's Prerogative

Duellist's Prerogative is a legendary +3 [Rapier](../other/rapiers.md) that grants the wielder a greater chance of critical hits, and an extra [reaction](../../core-rules/resources.md) provided their off-hand is empty. The wielder can also use a reaction to grant additional Necrotic damage on a hit.

A blade gifted to [Lora](https://bg3.wiki/wiki/Lora_Bergauz) by her own mother, Lenore the Fleet. When challenged to duels, Lenore's opponents assumed she had received this nickname from some naval exploit. They found out how wrong they were when her blade blurred faster than the eye could follow.

## Properties

- **Damage**: 1d8 + 3 (4~11) + [Strength or Dexterity modifier](../../core-rules/damage.md) [Piercing](../../core-rules/damage-types/piercing.md)
- **Extra damage**: 1d4 (1~4) [Necrotic](../../core-rules/damage-types/necrotic.md)
- **Details**
  - [Rapiers](../other/rapiers.md)
  - Rarity: Legendary
  - Enchantment: **+ 3**
  - One-Handed
  - [Finesse](../weapon-properties/finesse.md)
  - [Dippable](../../features/actions/dip.md)
  - Melee: 1.5 m (5 ft)
  - Weight: 0.9 kg (1.8 lb)
  - Price: 1300 gp
  - UID `MAG_TheDueller_Rapier` UUID `d49bf05e-4f94-4860-bd8c-ae63dae811be` Stats `MAG_TheDueller_Rapier`

### Special

**The holder of this item gains:**

- **[Challenge to Duel](../../features/actions/challenge-to-duel.md) (Bonus Action)**: Challenge an enemy to attack only you, inflicting [Bleeding](../../conditions/bleeding.md) on the target.

- **[Elegant Duellist](../../features/passive/elegant-duellist.md)**: While your off-hand is empty, you score a [Critical Hit](../../core-rules/critical-hit.md) when rolling a 19. Moreover, you gain an additional [Reaction](../../core-rules/resources.md) per turn.

- **[Withering Cut](../../features/passive/withering-cut.md)**: On a hit with a melee weapon, use a [Reaction](../../core-rules/resources.md) to deal additional [Necrotic](../../core-rules/damage-types/necrotic.md) damage equal to your [Proficiency Bonus](../../core-rules/proficiency.md).

### Weapon actions

*If you have [proficiency](../../core-rules/proficiency.md), equip in **main hand** to gain:*

- **[Flourish](../../features/actions/flourish.md) (Bonus Action)**: Feint an attack to possibly throw your opponent [Off Balance](https://bg3.wiki/wiki/Off_Balance_(Condition)). (Recharge: [Short rest](../../core-rules/resting.md).)

- **[Piercing Strike](../../features/actions/piercing-strike.md) (Action)**: Stab an enemy and possibly inflict [Gaping Wounds](https://bg3.wiki/wiki/Gaping_Wounds_(Condition)). (Recharge: [Short rest](../../core-rules/resting.md).)

- **[Weakening Strike](../../features/actions/weakening-strike.md) (Action)**: Target an enemy's hands with a non-lethal attack and possibly inflict [Weak Grip](https://bg3.wiki/wiki/Weak_Grip_(Condition)). (Recharge: [Short rest](../../core-rules/resting.md).)

### Special weapon actions

This weapon also grants the following:

- **[Dueller's Enthusiasm](../../features/actions/duellers-enthusiasm.md) (Bonus Action)**: While you are not dual-wielding and your off hand is empty, you can make an additional melee attack with The Dueller. (Recharge: Per turn.)

## Where to find

- [Lora's House](https://bg3.wiki/wiki/Lora's_House) X: -65 Y: -89: Reward from [Lora Bergauz](https://bg3.wiki/wiki/Lora_Bergauz) for completing the quest [Save Vanra](https://bg3.wiki/wiki/Save_Vanra)

## Notes

- Wielding an off-hand weapon *or* a shield disables Elegant Duellist and Dueller's Enthusiasm.
- Lora does *not* reward the party with the Duelist's Prerogative if the quest [Save Vanra](https://bg3.wiki/wiki/Save_Vanra) is not picked up prior to freeing Vanra from the [Hag's Lair](../../locations/the-blushing-mermaid.md); she must first be spoken with at the [Basilisk Gate Barracks](https://bg3.wiki/wiki/Basilisk_Gate_Barracks) to receive this item.
- Although Challenge to Duel is described as a spell and not as a weapon action, it still receives a bonus from the [Heightened Manoeuvre](https://bg3.wiki/wiki/Heightened_Manoeuvre) passive feature.

*Notes included from [Elegant Duellist](../../features/passive/elegant-duellist.md):*

- Although not explicitly stated as with most other critical threshold reducing items, the critical hit reduction provided here stacks with all other sources (of increased critical hit range).
- This passive only applies [Bleeding](../../conditions/bleeding.md) to targets with the [Compelled to Duel](https://bg3.wiki/wiki/Compelled_to_Duel_(condition)) condition, applied by [Challenge to Duel](../../features/actions/challenge-to-duel.md) from Duellist's Prerogative.

## Bugs

*Bugs included from [Withering Cut](../../features/passive/withering-cut.md):*

- The reaction triggers on attacks that are already killing blows, wasting a reaction point for no additional damage benefit.
- A hidden technical condition, which is responsible for applying a visual effect to struck targets, triggers the passives from [Boots of Stormy Clamour](../footwear/boots-of-stormy-clamour.md), [Coldbrim Hat](../headwear/coldbrim-hat.md), and [Diadem of Arcane Synergy](../headwear/diadem-of-arcane-synergy.md).
