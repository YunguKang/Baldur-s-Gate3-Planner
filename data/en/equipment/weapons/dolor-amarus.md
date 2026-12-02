---
id: dolor-amarus
title_en: Dolor Amarus
section: equipment/weapons
source_url: https://bg3.wiki/wiki/Dolor_Amarus
source_revision: 417871
source_lastmod: '2026-11-14T15:33:19Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Equipment
- Weapons
- Melee weapons
- Simple weapons
- Daggers
- Rare items
- Sources of Piercing damage
uids:
- MAG_Vicious_Dagger
- d3e121fb-09c0-4478-84f1-f4f3e28cd50f
- MAG_Vicious_Dagger
properties:
  Damage: 1d4 + 2 (3~6) + Strength or Dexterity modifier Piercing
  Details:
  - Daggers
  - 'Rarity: Rare'
  - 'Enchantment: + 2'
  - One-Handed
  - Finesse
  - Light
  - Thrown
  - 'Melee: 1.5 m (5 ft)'
  - 'Weight: 0.45 kg (0.9 lb)'
  - 'Price: 190 gp'
  - UID MAG_Vicious_Dagger UUID d3e121fb-09c0-4478-84f1-f4f3e28cd50f Stats MAG_Vicious_Dagger
---

# Dolor Amarus

> For the passive feature, see [Dolor Amarus (passive feature)](../../features/passive/dolor-amarus-passive-feature.md).

Dolor Amarus is a rare +2 [dagger](../other/daggers.md) that deals 7 additional damage on a [critical hit](../../core-rules/critical-hit.md).

Once wielded by a murderer, the weapon's handle retains an eerie, clammy warmth, as if Dolor's pre-slaughter sweat somehow crept into the leather - and lingers there still.

## Properties

- **Damage**: 1d4 + 2 (3~6) + [Strength or Dexterity modifier](../../core-rules/damage.md) [Piercing](../../core-rules/damage-types/piercing.md)
- **Details**
  - [Daggers](../other/daggers.md)
  - Rarity: Rare
  - Enchantment: **+ 2**
  - One-Handed
  - [Finesse](../weapon-properties/finesse.md)
  - [Light](../weapon-properties/light-weapon-property.md)
  - [Thrown](../weapon-properties/thrown.md)
  - Melee: 1.5 m (5 ft)
  - Weight: 0.45 kg (0.9 lb)
  - Price: 190 gp
  - UID `MAG_Vicious_Dagger` UUID `d3e121fb-09c0-4478-84f1-f4f3e28cd50f` Stats `MAG_Vicious_Dagger`

### Special

**The holder of this item gains:**

- **[Dolor Amarus](../../features/passive/dolor-amarus-passive-feature.md)**: When you land a [Critical Hit](../../core-rules/critical-hit.md) with a weapon or unarmed attack,*[[See: Bugs](../../features/passive/dolor-amarus-passive-feature.md)]* it deals an additional 7 damage.

### Weapon actions

*If you have [proficiency](../../core-rules/proficiency.md), equip in **main hand** to gain:*

- **[Flourish](../../features/actions/flourish.md) (Bonus Action)**: Feint an attack to possibly throw your opponent [Off Balance](https://bg3.wiki/wiki/Off_Balance_(Condition)). (Recharge: [Short rest](../../core-rules/resting.md).)

- **[Piercing Strike](../../features/actions/piercing-strike.md) (Action)**: Stab an enemy and possibly inflict [Gaping Wounds](https://bg3.wiki/wiki/Gaping_Wounds_(Condition)). (Recharge: [Short rest](../../core-rules/resting.md).)

- **[Lacerate](../../features/actions/lacerate.md) (Action)**: Slash at your target's vital points to make it [Bleed](../../conditions/bleeding.md). (Recharge: [Short rest](../../core-rules/resting.md).)

## Where to find

- [Highberry's Home](../../locations/highberrys-home.md) X: 20 Y: -34: Carried by [Dolor](../../creatures/dolor.md)
- [Murder Tribunal](https://bg3.wiki/wiki/Murder_Tribunal) X: -1263 Y: 511: Sold by [Echo of Abazigal](https://bg3.wiki/wiki/Echo_of_Abazigal)

## Notes

- If Dolor is not killed at Highberry's Home, he can later be found at the [Facemaker's Boutique](https://bg3.wiki/wiki/Facemaker's_Boutique).
- The player character can only *purchase* Dolor Amarus from the Echo of Abazigal if they accept becoming an [Unholy Assassin](../../creatures/bhaal.md) of [Bhaal](../../creatures/bhaal.md). However, it can also be acquired through an exploit – see notes on the [Echo of Abazigal](https://bg3.wiki/wiki/Echo_of_Abazigal#Notes) page for details.

*Notes included from [Dolor Amarus (passive feature)](../../features/passive/dolor-amarus-passive-feature.md):*

- Dolor Amarus applies to *all* weapon attacks while a weapon with the feature is equipped, and it can be activated multiple times if multiple weapons with the passive are equipped. For example, if both Dolor Amarus daggers are equipped – or one dagger and the [Vicious Battleaxe](vicious-battleaxe.md) on a character with [Dual Wielder](../../features/passive/dual-wielder.md) – together with the [Vicious Shortbow](vicious-shortbow.md), when the wielder lands a critical hit, then +21 damage will be added, instead of +7.
- Dolor Amarus also stacks on multiple damage riders, which could potentially lead to massive bonuses from different damage sources.
- The name *dolor amarus* is Latin for "harsh suffering" or "bitter sorrow".

## Bugs

- Dolor Amarus is missing a `WPN_DAGGER` tag in its root template, and as such does not function with [Bladesong](../../features/actions/bladesong.md).

*Bugs included from [Dolor Amarus (passive feature)](../../features/passive/dolor-amarus-passive-feature.md):*

- Despite the description, Dolor Amarus does not deal an additional 7 damage on unarmed attack critical hits (including [Throw](../../features/actions/throw.md) attacks).
