---
id: the-undead-bane
title_en: The Undead Bane
section: equipment/weapons
source_url: https://bg3.wiki/wiki/The_Undead_Bane
source_revision: 433151
source_lastmod: '2026-11-23T11:32:30Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon pages with galleries
- Damage Rider As Source
- Bugs
- Equipment
- Weapons
- Melee weapons
- Martial weapons
- Greataxes
- Uncommon items
- Sources of Slashing damage
uids:
- MAG_WYRM_UndeadBane_GreatAxe
- 9a81cb70-6a5c-465b-b4b9-0931d544095c
- MAG_WYRM_UndeadBane_GreatAxe
properties:
  Damage: 1d12 + 1 (2~13) + Strength modifier Slashing
  Details:
  - Greataxes
  - 'Rarity: Uncommon'
  - 'Enchantment: + 1'
  - Two-Handed
  - Dippable
  - 'Melee: 1.5 m (5 ft)'
  - 'Weight: 3.15 kg (6.3 lb)'
  - 'Price: 130 gp'
  - UID MAG_WYRM_UndeadBane_GreatAxe UUID 9a81cb70-6a5c-465b-b4b9-0931d544095c Stats MAG_WYRM_UndeadBane_GreatAxe
---

# The Undead Bane

The Undead Bane is an uncommon +1 [Greataxe](../other/greataxes.md) that deals additional Slashing damage against [Fiends](../../races/fiend.md) and [Undead](../../races/undead.md) and grants its wielder the [Profane Scourge](../../features/actions/profane-scourge.md) weapon action.

Wielded by the indomitable Ser Lexia. Although her eagerness to destroy evil in all its forms was constant, she often took time to make little gifts for her friends.

## Properties

- **Damage**: 1d12 + 1 (2~13) + [Strength modifier](../../core-rules/damage.md) [Slashing](../../core-rules/damage-types/slashing.md)
- **Details**
  - [Greataxes](../other/greataxes.md)
  - Rarity: Uncommon
  - Enchantment: **+ 1**
  - [Two-Handed](../weapon-properties/two-handed.md)
  - [Dippable](../../features/actions/dip.md)
  - Melee: 1.5 m (5 ft)
  - Weight: 3.15 kg (6.3 lb)
  - Price: 130 gp
  - UID `MAG_WYRM_UndeadBane_GreatAxe` UUID `9a81cb70-6a5c-465b-b4b9-0931d544095c` Stats `MAG_WYRM_UndeadBane_GreatAxe`

### Special

**The holder of this item gains:**

- **[Slay the Wicked](../../features/passive/slay-the-wicked-slashing.md)**: This weapon deals an additional 1d6 [Slashing](../../core-rules/damage-types/slashing.md) damage against [Fiends](../../races/fiend.md) and [Undead](../../races/undead.md).

### Weapon actions

*If you have [proficiency](../../core-rules/proficiency.md), equip in **main hand** to gain:*

- **[Cleave](../../features/actions/cleave.md) (Action)**: Swing your weapon in a large arc to attack up to 3 enemies at once. They each take half the damage your weapon usually deals. (Recharge: [Short rest](../../core-rules/resting.md).)

- **[Lacerate](../../features/actions/lacerate.md) (Action)**: Slash at your target's vital points to make it [Bleed](../../conditions/bleeding.md). (Recharge: [Short rest](../../core-rules/resting.md).)

- **[Prepare](../../features/actions/prepare.md) (Movement Speed)**: Spend 6 m (20 ft) of your [movement](../../core-rules/resources.md) to deal an additional Strength modifier [Physical](../../core-rules/damage.md)[DRS](../../core-rules/damage-mechanics.md) damage (minimum 1) on each successful melee weapon attack for the rest of the turn. (Recharge: [Short rest](../../core-rules/resting.md).)

### Special weapon actions

This weapon also grants the following:

- **[Profane Scourge](../../features/actions/profane-scourge.md) (Action)**: Strike with subjugating fury, adding your [proficiency bonus](../../core-rules/proficiency.md) to the damage roll. If you hit a [fiend](../../races/fiend.md) or [undead](../../races/undead.md) creature, deal an additional 2d6 [Slashing](../../core-rules/damage-types/slashing.md)[DRS](../../core-rules/damage-mechanics.md) damage and possibly [Bane](../../conditions/bane-condition.md) it. (Recharge: [Short rest](../../core-rules/resting.md).)

## Where to find

- [Gur Camp](https://bg3.wiki/wiki/Gur_Camp) X: 100 Y: -17: Carried by [Ulma](https://bg3.wiki/wiki/Ulma)
- [Cazador's Dungeon](https://bg3.wiki/wiki/Cazador's_Dungeon) X: -1925 Y: 836: Carried by Ulma if she approaches the party after dealing with [Cazador Szarr](../../creatures/cazador-szarr.md)

## Notes

*Notes included from [Slay the Wicked (Slashing)](../../features/passive/slay-the-wicked-slashing.md):*

- Slay the Wicked is applied to all melee weapon attacks while having the source weapon equipped.

*Notes included from [Profane Scourge](../../features/actions/profane-scourge.md):*

- Against targets other than fiends or undead, you still get the [proficiency bonus](../../core-rules/proficiency.md) [Slashing](../../core-rules/damage-types/slashing.md) damage, but neither the 2d6 [Slashing](../../core-rules/damage-types/slashing.md) damage, nor the [Bane](../../conditions/bane-condition.md) effect.

## Bugs

*Bugs included from [Slay the Wicked (Slashing)](../../features/passive/slay-the-wicked-slashing.md):*

- Due to the way the bonus damage is applied to attacks against Fiends and Undead, the bonus damage can never critically hit even if the attack itself does.

*Bugs included from [Profane Scourge](../../features/actions/profane-scourge.md):*

- A saving throw roll is still made by non-fiend/non-undead creatures, but otherwise has no effect.
  - Due to a bug in the reactions processing, [Bane](../../conditions/bane-condition.md) is applied even if the target is neither fiend or undead when the target fails this saving throw because of a [Bend Luck](../../features/actions/bend-luck.md), [Cosmic Omen of Woe: Saving Throw](https://bg3.wiki/wiki/Cosmic_Omen_of_Woe:_Saving_Throw), [Cutting Words](../../features/passive/cutting-words.md), or [Portent](../../features/passive/portent.md) reaction.
