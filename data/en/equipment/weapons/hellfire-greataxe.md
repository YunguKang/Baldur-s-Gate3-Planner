---
id: hellfire-greataxe
title_en: Hellfire Greataxe
section: equipment/weapons
source_url: https://bg3.wiki/wiki/Hellfire_Greataxe
source_revision: 438086
source_lastmod: '2026-11-23T11:32:30Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Bugs
- Equipment
- Weapons
- Melee weapons
- Martial weapons
- Greataxes
- Very rare items
- Sources of Slashing damage
- Sources of Fire damage
- Cantrip set
- Heat set
uids:
- MAG_WATCHER_Human_Greataxe
- dd0e9fa2-e012-454d-9f2d-53c0a0776015
- MAG_WATCHER_Human_Greataxe
properties:
  Damage: 1d12 + 2 (3~14) + Strength modifier Slashing
  Extra damage: 1d6 (1~6) Fire
  Details:
  - Greataxes
  - 'Rarity: Very rare'
  - 'Enchantment: + 2'
  - Two-Handed
  - 'Melee: 1.5 m (5 ft)'
  - 'Weight: 3.15 kg (6.3 lb)'
  - 'Price: 960 gp'
  - UID MAG_WATCHER_Human_Greataxe UUID dd0e9fa2-e012-454d-9f2d-53c0a0776015 Stats MAG_WATCHER_Human_Greataxe
---

# Hellfire Greataxe

Hellfire Greataxe is a very rare +2 [Greataxe](../other/greataxes.md) that deals additional Fire damage, afflicts its wielder with [Heat](../../conditions/heat.md) on each successful hit, and grants the [Hellflame Cleave](../../spells/level-0/hellflame-cleave.md) weapon action.

Anything hit by this has the life expectancy of a glass hammer.

## Properties

- **Damage**: 1d12 + 2 (3~14) + [Strength modifier](../../core-rules/damage.md) [Slashing](../../core-rules/damage-types/slashing.md)
- **Extra damage**: 1d6 (1~6) [Fire](../../core-rules/damage-types/fire.md)
- **Details**
  - [Greataxes](../other/greataxes.md)
  - Rarity: Very rare
  - Enchantment: **+ 2**
  - [Two-Handed](../weapon-properties/two-handed.md)
  - Melee: 1.5 m (5 ft)
  - Weight: 3.15 kg (6.3 lb)
  - Price: 960 gp
  - UID `MAG_WATCHER_Human_Greataxe` UUID `dd0e9fa2-e012-454d-9f2d-53c0a0776015` Stats `MAG_WATCHER_Human_Greataxe`

### Special

**The holder of this item gains:**

- **[Thermodynamo](../../features/passive/thermodynamo.md)**: Whenever you deal damage with this weapon, you gain 2 turns of [Heat](../../conditions/heat.md).

### Weapon actions

*If you have [proficiency](../../core-rules/proficiency.md), equip in **main hand** to gain:*

- **[Cleave](../../features/actions/cleave.md) (Action)**: Swing your weapon in a large arc to attack up to 3 enemies at once. They each take half the damage your weapon usually deals. (Recharge: [Short rest](../../core-rules/resting.md).)

- **[Lacerate](../../features/actions/lacerate.md) (Action)**: Slash at your target's vital points to make it [Bleed](../../conditions/bleeding.md). (Recharge: [Short rest](../../core-rules/resting.md).)

- **[Prepare](../../features/actions/prepare.md) (Movement Speed)**: Spend 6 m (20 ft) of your [movement](../../core-rules/resources.md) to deal an additional Strength modifier [Physical](../../core-rules/damage.md)[DRS](../../core-rules/damage-mechanics.md) damage (minimum 1) on each successful melee weapon attack for the rest of the turn. (Recharge: [Short rest](../../core-rules/resting.md).)

### Special weapon actions

This weapon also grants the following:

- **[Hellflame Cleave](../../spells/level-0/hellflame-cleave.md) (Action)**: Spew hellish flames and strike your foes. (Recharge: [Short rest](../../core-rules/resting.md).)

## Where to find

- [Sorcerous Vault](../../locations/sorcerous-vault.md) X: 366 Y: 941: In a gilded chest in the "Illusion" section

## Notes

- Once in the vault, upon finding the named doors, the party must go through the "Silverhand" door and in the next area destroy the door labeled "Illusion" (trying to enter the door normally will not work). Through the door is the room with the chest.
- This is one of very few non-[Dippable](../../features/actions/dip.md) weapons in the game, as its special property functions largely the same as being dipped in [Fire](../../core-rules/surfaces/fire-surface.md).

*Notes included from [Thermodynamo](../../features/passive/thermodynamo.md):*

- It is not listed in-game, but Thermodynamo can only activate once per attack, even when hitting multiple targets with [Cleave](../../features/actions/cleave.md) or similar abilities.

*Notes included from [Hellflame Cleave](../../spells/level-0/hellflame-cleave.md):*

- This weapon action does not count as an attack for the purposes of [Extra Attack](../../features/passive/extra-attack.md) and requires a full [Action](../../core-rules/resources.md) to use.
- Instead, this is actually classified as a cantrip which results in some unexpected interactions.
  - It can be [Counterspelled](../../spells/level-3/counterspell.md).
  - A [sorcerer](../../classes/sorcerer.md) can apply [Metamagic](../../features/other/metamagic.md) to it. The applicable options are [Careful Spell](../../features/passive/metamagic-careful-spell.md), [Extended Spell](../../features/passive/metamagic-extended-spell.md), [Heightened Spell](../../features/passive/metamagic-heightened-spell.md), [Subtle Spell](../../features/passive/metamagic-subtle-spell.md), and perhaps most importantly, [Quickened Spell](../../features/passive/metamagic-quickened-spell.md).
  - It benefits from spell and cantrip specific damage bonuses like [Elemental Affinity: Damage](../../features/passive/elemental-affinity-damage.md) and [Necklace of Elemental Augmentation](../amulets/necklace-of-elemental-augmentation.md).
  - It activates [Eldritch Knight's](../../classes/subclasses/eldritch-knight.md) [War Magic](../../features/passive/war-magic.md).
  - It can still be cast while [Silenced](../../conditions/silenced.md).
  - It cannot be cast while [Raging](../../features/actions/rage.md).
- The Roiling Hellfire condition is applied by both the weapon action itself and the [Hellfire](../../core-rules/surfaces/hellfire.md) surface it creates. Even if a target saves against the attack, it will still be inflicted with Roiling Hellfire cause by the surface.

## Bugs

- This weapon has a hidden condition `MAG_FIRE_DIPPED_HELLFIRE` which is supposed to make its 1d6 [Fire](../../core-rules/damage-types/fire.md) damage ignore fire resistance. Additionally, Hellflame Cleave and the Hellfire surface it creates are also both supposed to ignore fire resistance. Neither of these effects are currently ignoring fire resistance.

*Bugs included from [Hellflame Cleave](../../spells/level-0/hellflame-cleave.md):*

- Despite the tooltip saying that Hellfire ignores resistances and immunities, it does not.
- Since this attack does not involve an attack roll, it does not benefit from certain bonus damage sources which check the attack roll type despite listing the additional damage on the tooltip. These include:
  - [Arcane Synergy](https://bg3.wiki/wiki/Arcane_Synergy_(Condition))
  - [Great Weapon Master: All In](../../features/passive/great-weapon-master-all-in.md)
  - [Hunter's Mark](../../spells/level-1/hunters-mark.md)
  - [Prepare](../../features/actions/prepare.md)
  - [Wrath](https://bg3.wiki/wiki/Wrath_(Condition))
