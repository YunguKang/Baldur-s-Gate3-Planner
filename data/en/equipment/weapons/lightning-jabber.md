---
id: lightning-jabber
title_en: Lightning Jabber
section: equipment/weapons
source_url: https://bg3.wiki/wiki/Lightning_Jabber
source_revision: 420489
source_lastmod: '2026-11-26T21:29:09Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon pages with galleries
- Bugs
- Equipment
- Weapons
- Melee weapons
- Simple weapons
- Spears
- Uncommon items
- Sources of Piercing damage
- Sources of Lightning damage
- Lightning set
uids:
- MAG_Kuotoa_Lightning_Spear
- 5dc55fa5-40df-4e67-ab78-d9320176e614
- MAG_Kuotoa_Lightning_Spear
properties:
  One-handed damage: 1d6 + 1 (2~7) + Strength modifier Piercing
  Two-handed damage: 1d8 + 1 (2~9) + Strength modifier Piercing
  Extra damage: 1d4 (1~4) Lightning
  Details:
  - Spears
  - 'Rarity: Uncommon'
  - 'Enchantment: + 1'
  - Versatile
  - Thrown
  - Dippable
  - 'Melee: 1.5 m (5 ft)'
  - 'Weight: 1.35 kg (2.7 lb)'
  - 'Price: 65 gp'
  - UID MAG_Kuotoa_Lightning_Spear UUID 5dc55fa5-40df-4e67-ab78-d9320176e614 Stats MAG_Kuotoa_Lightning_Spear
---

# Lightning Jabber

Lightning Jabber is an uncommon +1 [Spear](../other/spears.md) that deals extra Lightning damage when thrown, and also has a chance to [Shock](../../conditions/shocking-grasp-condition.md) a target on hit.

A makeshift spear fashioned from a giant crab's claw and the charged imagination of [kuo-toa](../../races/kuo-toa.md) fishfolk.

## Properties

- **One-handed damage**: 1d6 + 1 (2~7) + [Strength modifier](../../core-rules/damage.md) [Piercing](../../core-rules/damage-types/piercing.md)
- **Two-handed damage**: 1d8 + 1 (2~9) + [Strength modifier](../../core-rules/damage.md) [Piercing](../../core-rules/damage-types/piercing.md)
- **Extra damage**: 1d4 (1~4) [Lightning](../../core-rules/damage-types/lightning.md)
- **Details**
  - [Spears](../other/spears.md)
  - Rarity: Uncommon
  - Enchantment: **+ 1**
  - [Versatile](../weapon-properties/versatile.md)
  - [Thrown](../weapon-properties/thrown.md)
  - [Dippable](../../features/actions/dip.md)
  - Melee: 1.5 m (5 ft)
  - Weight: 1.35 kg (2.7 lb)
  - Price: 65 gp
  - UID `MAG_Kuotoa_Lightning_Spear` UUID `5dc55fa5-40df-4e67-ab78-d9320176e614` Stats `MAG_Kuotoa_Lightning_Spear`

### Special

**The holder of this item gains:**

- **[Shocking Sting](../../features/passive/shocking-sting.md)**: On a hit, possibly [Shock](../../conditions/shocking-grasp-condition.md)*[[See: Bugs](../../features/passive/shocking-sting.md)]* your target.

- **[Throwing: Lightning Damage](../../features/passive/throwing-lightning-damage.md)**: When launched at a target, deal an additional 1d4 [Lightning](../../core-rules/damage-types/lightning.md) damage.

### Weapon actions

*If you have [proficiency](../../core-rules/proficiency.md), equip in **main hand** to gain:*

- **[Rush Attack](../../features/actions/rush-attack.md) (Action)**: Charge forward and attack the first enemy in your way, possibly pushing them [Off Balance](https://bg3.wiki/wiki/Off_Balance_(Condition)). (Recharge: [Short rest](../../core-rules/resting.md).)

## Condition: Shocking Grasp

**[Shocking Grasp](../../conditions/shocking-grasp-condition.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 13)

- Cannot take [Reactions](../../core-rules/reactions.md).

## Where to find

- [Reithwin Town](https://bg3.wiki/wiki/Reithwin_Town) X: -148 Y: 115: Carried by the [Cursed Kuo-Toa Chief](https://bg3.wiki/wiki/Cursed_Kuo-Toa_Chief) in the Cursed Kuo-toa ambush North East of the [Grand Mausoleum](https://bg3.wiki/wiki/Grand_Mausoleum) entrance

## Notes

- The description of Throwing: Lightning Damage is somewhat misleading, as the spear does the same 1d4 [Lightning](../../core-rules/damage-types/lightning.md) damage when thrown as when used in a melee attack. However most thrown weapons do not apply their extra damage when thrown, which is what the passive enables.
- When the Lightning Jabber is [dipped](../../features/actions/dip.md) into a dippable [surface](../../core-rules/surfaces/surfaces.md), it receives the coating but it also removes the dippable surface.

*Notes included from [Throwing: Lightning Damage](../../features/passive/throwing-lightning-damage.md):*

- This 1d4 [Lightning](../../core-rules/damage-types/lightning.md) bonus damage is dealt when thrown even on miss.

## Bugs

- Despite being labelled as a Spear, the `Root Template` is erroneously tagged as a Javelin and as such does not work with the [Polearm Master](../../feats/feats.md) feat.

*Bugs included from [Shocking Sting](../../features/passive/shocking-sting.md):*

- The in-game tooltip for Shocking Sting says it has chance to apply [Shocked](../../conditions/shocked.md), but the condition actually applied is the similar but less potent [Shocking Grasp](../../conditions/shocking-grasp-condition.md).
- There is a saving throw for the Shocking Grasp condition, but the combat log does not show it.
