---
id: the-skinburster
title_en: The Skinburster
section: equipment/weapons
source_url: https://bg3.wiki/wiki/The_Skinburster
source_revision: 424105
source_lastmod: '2026-11-23T11:32:30Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Equipment
- Weapons
- Melee weapons
- Martial weapons
- Halberds
- Uncommon items
- Sources of damage reduction
- Sources of Slashing damage
- Force set
uids:
- MAG_ZOC_ForceConduit_Halberd
- 64cdd668-5c09-48f3-a064-d4581156ca31
- MAG_ZOC_ForceConduit_Halberd
properties:
  Damage: 1d10 + 1 (2~11) + Strength modifier Slashing
  Details:
  - Halberds
  - 'Rarity: Uncommon'
  - 'Enchantment: + 1'
  - Two-Handed
  - Extra Reach
  - Dippable
  - 'Range: 2.5 m (8 ft)'
  - 'Weight: 2.7 kg (5.4 lb)'
  - 'Price: 130 gp'
  - UID MAG_ZOC_ForceConduit_Halberd UUID 64cdd668-5c09-48f3-a064-d4581156ca31 Stats MAG_ZOC_ForceConduit_Halberd
---

# The Skinburster

The Skinburster is an uncommon +1 [Halberd](../other/halberds.md) that grants its wielder [Force Conduit](../../conditions/force-conduit.md) on each successful hit.

In mellow light, the halberd's curved steel head eerily resembles a grin.

## Properties

- **Damage**: 1d10 + 1 (2~11) + [Strength modifier](../../core-rules/damage.md) [Slashing](../../core-rules/damage-types/slashing.md)
- **Details**
  - [Halberds](../other/halberds.md)
  - Rarity: Uncommon
  - Enchantment: **+ 1**
  - [Two-Handed](../weapon-properties/two-handed.md)
  - [Extra Reach](../weapon-properties/extra-reach.md)
  - [Dippable](../../features/actions/dip.md)
  - Range: 2.5 m (8 ft)
  - Weight: 2.7 kg (5.4 lb)
  - Price: 130 gp
  - UID `MAG_ZOC_ForceConduit_Halberd` UUID `64cdd668-5c09-48f3-a064-d4581156ca31` Stats `MAG_ZOC_ForceConduit_Halberd`

### Special

**The holder of this item gains:**

- **[Skinburster Force](../../features/passive/skinburster-force.md)**: When the wielder deals melee damage with this weapon, they gain 2 turns of [Force Conduit](../../conditions/force-conduit.md).

### Weapon actions

*If you have [proficiency](../../core-rules/proficiency.md), equip in **main hand** to gain:*

- **[Rush Attack](../../features/actions/rush-attack.md) (Action)**: Charge forward and attack the first enemy in your way, possibly pushing them [Off Balance](https://bg3.wiki/wiki/Off_Balance_(Condition)). (Recharge: [Short rest](../../core-rules/resting.md).)

- **[Lacerate](../../features/actions/lacerate.md) (Action)**: Slash at your target's vital points to make it [Bleed](../../conditions/bleeding.md). (Recharge: [Short rest](../../core-rules/resting.md).)

- **[Cleave](../../features/actions/cleave.md) (Action)**: Swing your weapon in a large arc to attack up to 3 enemies at once. They each take half the damage your weapon usually deals. (Recharge: [Short rest](../../core-rules/resting.md).)

## Where to find

- [Crèche Y'llek](../../locations/creche-yllek.md) X: 1383 Y: -659: Leaning against a display case in the [Inquisitor's Chamber](https://bg3.wiki/wiki/Creche_Y'llek#Inquisitor's_Chamber)

## Notes

*Notes included from [Skinburster Force](../../features/passive/skinburster-force.md):*

- Skinburster Force can stack multiple times per attack when using [Cleave](https://bg3.wiki/wiki/Cleave_(Weapon_Action)) or similar multi-hit abilities.

## Bugs

*Bugs included from [Skinburster Force](../../features/passive/skinburster-force.md):*

- Skinburster Force triggers multiple times per attack with spells that are considered weapon attacks and include multiple `DealDamage` functions, such as [Booming Blade](../../spells/level-0/booming-blade.md) and the various [Smite](../../spells/other/smite.md) spells.
- After successfully dealing damage with an attack, this passive's code incorrectly checks the *target* of the attack for turns of Force Conduit instead of the *attacker*, and applies certain technical conditions to the target instead of the attacker. As a result, this passive triggers effects such as [Coldbrim Chill](../../features/passive/coldbrim-chill.md) from [Coldbrim Hat](../headwear/coldbrim-hat.md) against the target.
