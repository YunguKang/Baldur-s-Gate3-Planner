---
id: kings-knife
title_en: King's Knife
section: equipment/weapons
source_url: https://bg3.wiki/wiki/King's_Knife
source_revision: 420129
source_lastmod: '2026-11-23T11:29:42Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon pages with galleries
- Item multi-id listings
- Bugs
- Equipment
- Weapons
- Melee weapons
- Martial weapons
- Longswords
- Common items
- Sources of Slashing damage
uids:
- WPN_Duergar_Sword_KingsKnife
- 5908898d-5d9e-40de-ab07-3f8fb5f0174c
- WPN_KingsKnife
- WPN_Duergar_Sword_KingsKnife
- 5908898d-5d9e-40de-ab07-3f8fb5f0174c
- MAG_Duergar_Sword_KingsKnife
properties:
  One-handed damage: 1d8 (1~8) + Strength modifier Slashing
  Two-handed damage: 1d10 (1~10) + Strength modifier Slashing
  Details:
  - Longswords
  - 'Rarity: Common'
  - 'Enchantment: None'
  - Versatile
  - Dippable
  - 'Melee: 1.5 m (5 ft)'
  - 'Weight: 1.35 kg (2.7 lb)'
  - 'Price: 40 gp'
  - UID WPN_Duergar_Sword_KingsKnife UUID 5908898d-5d9e-40de-ab07-3f8fb5f0174c Stats WPN_KingsKnife
  - UID WPN_Duergar_Sword_KingsKnife UUID 5908898d-5d9e-40de-ab07-3f8fb5f0174c Stats MAG_Duergar_Sword_KingsKnife
---

# King's Knife

**King's Knife** is a [Duergar](https://bg3.wiki/wiki/Duergar) variant of the common [Longsword](https://bg3.wiki/wiki/Longsword). It is identical to a [Longsword](https://bg3.wiki/wiki/Longsword) in all but appearance.

Crudely forged with mismatched components, nearly rusted through, and plenty sharp.

## Properties

- **One-handed damage**: 1d8 (1~8) + [Strength modifier](https://bg3.wiki/wiki/Damage_Roll#Modifiers) [Slashing](https://bg3.wiki/wiki/Slashing)
- **Two-handed damage**: 1d10 (1~10) + [Strength modifier](https://bg3.wiki/wiki/Damage_Roll#Modifiers) [Slashing](https://bg3.wiki/wiki/Slashing)
- **Details**
  - [Longswords](https://bg3.wiki/wiki/Longswords)
  - Rarity: Common
  - Enchantment: None
  - [Versatile](https://bg3.wiki/wiki/Versatile)
  - [Dippable](https://bg3.wiki/wiki/Dip)
  - Melee: 1.5 m (5 ft)
  - Weight: 1.35 kg (2.7 lb)
  - Price: 40 gp
  - UID `WPN_Duergar_Sword_KingsKnife` UUID `5908898d-5d9e-40de-ab07-3f8fb5f0174c` Stats `WPN_KingsKnife`
  - UID `WPN_Duergar_Sword_KingsKnife` UUID `5908898d-5d9e-40de-ab07-3f8fb5f0174c` Stats `MAG_Duergar_Sword_KingsKnife`

### Weapon actions

*If you have [proficiency](https://bg3.wiki/wiki/Proficiency), equip in **main hand** to gain:*

- **[Pommel Strike](https://bg3.wiki/wiki/Pommel_Strike) (Bonus Action)**: Make a non-lethal attack against an enemy and possibly [Daze](https://bg3.wiki/wiki/Dazed) them. (Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest).)

- **[Lacerate](https://bg3.wiki/wiki/Lacerate) (Action)**: Slash at your target's vital points to make it [Bleed](https://bg3.wiki/wiki/Bleeding_(Condition)). (Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest).)

- **[Rush Attack](https://bg3.wiki/wiki/Rush_Attack) (Action)**: Charge forward and attack the first enemy in your way, possibly pushing them [Off Balance](https://bg3.wiki/wiki/Off_Balance_(Condition)). (Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest).)

## Where to find

- [Grymforge](https://bg3.wiki/wiki/Grymforge) X: -643 Y: 411: Carried by [Stone Guard Orgarth](https://bg3.wiki/wiki/Orgarth)

## Bugs

- In the game files, the *root template* of this sword (UUID `5908898d-5d9e-40de-ab07-3f8fb5f0174c`) actually describes a shortsword, which is also used as the basis for the [Knife of the Undermountain King](https://bg3.wiki/wiki/Knife_of_the_Undermountain_King). In fact, the magical properties of that sword are also added to this root template (via the `<Stats>` tag), meaning that this item should have those properties as well, and will do so if spawned via the console. However, the weapon that's spawned in-game is not directly based on the *root template* but rather on a *stat entry* called `WPN_KingsKnife` which inherits properties from `WPN_Longsword`. This ends up making this item functionally identical to a common longsword.
- Equipping a hireling with this weapon, then dismissing and re-hiring them, changes this weapon's stats and weapon actions to those of [Knife of the Undermountain King](https://bg3.wiki/wiki/Knife_of_the_Undermountain_King), as its root template has the same stats.
