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

The Skinburster is an uncommon +1 [Halberd](https://bg3.wiki/wiki/Halberds) that grants its wielder [Force Conduit](https://bg3.wiki/wiki/Force_Conduit) on each successful hit.

In mellow light, the halberd's curved steel head eerily resembles a grin.

## Properties

- **Damage**: 1d10 + 1 (2~11) + [Strength modifier](https://bg3.wiki/wiki/Damage_Roll#Modifiers) [Slashing](https://bg3.wiki/wiki/Slashing)
- **Details**
  - [Halberds](https://bg3.wiki/wiki/Halberds)
  - Rarity: Uncommon
  - Enchantment: **+ 1**
  - [Two-Handed](https://bg3.wiki/wiki/Two-Handed)
  - [Extra Reach](https://bg3.wiki/wiki/Extra_Reach)
  - [Dippable](https://bg3.wiki/wiki/Dip)
  - Range: 2.5 m (8 ft)
  - Weight: 2.7 kg (5.4 lb)
  - Price: 130 gp
  - UID `MAG_ZOC_ForceConduit_Halberd` UUID `64cdd668-5c09-48f3-a064-d4581156ca31` Stats `MAG_ZOC_ForceConduit_Halberd`

### Special

**The holder of this item gains:**

- **[Skinburster Force](https://bg3.wiki/wiki/Skinburster_Force)**: When the wielder deals melee damage with this weapon, they gain 2 turns of [Force Conduit](https://bg3.wiki/wiki/Force_Conduit_(condition)).

### Weapon actions

*If you have [proficiency](https://bg3.wiki/wiki/Proficiency), equip in **main hand** to gain:*

- **[Rush Attack](https://bg3.wiki/wiki/Rush_Attack) (Action)**: Charge forward and attack the first enemy in your way, possibly pushing them [Off Balance](https://bg3.wiki/wiki/Off_Balance_(Condition)). (Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest).)

- **[Lacerate](https://bg3.wiki/wiki/Lacerate) (Action)**: Slash at your target's vital points to make it [Bleed](https://bg3.wiki/wiki/Bleeding_(Condition)). (Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest).)

- **[Cleave](https://bg3.wiki/wiki/Cleave) (Action)**: Swing your weapon in a large arc to attack up to 3 enemies at once. They each take half the damage your weapon usually deals. (Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest).)

## Where to find

- [Crèche Y'llek](https://bg3.wiki/wiki/Cr%C3%A8che_Y%27llek) X: 1383 Y: -659: Leaning against a display case in the [Inquisitor's Chamber](https://bg3.wiki/wiki/Creche_Y%27llek#Inquisitor's_Chamber)

## Notes

*Notes included from [Skinburster Force](https://bg3.wiki/wiki/Skinburster_Force):*

- Skinburster Force can stack multiple times per attack when using [Cleave](https://bg3.wiki/wiki/Cleave_(Weapon_Action)) or similar multi-hit abilities.

## Bugs

*Bugs included from [Skinburster Force](https://bg3.wiki/wiki/Skinburster_Force):*

- Skinburster Force triggers multiple times per attack with spells that are considered weapon attacks and include multiple `DealDamage` functions, such as [Booming Blade](https://bg3.wiki/wiki/Booming_Blade) and the various [Smite](https://bg3.wiki/wiki/Smite) spells.
- After successfully dealing damage with an attack, this passive's code incorrectly checks the *target* of the attack for turns of Force Conduit instead of the *attacker*, and applies certain technical conditions to the target instead of the attacker. As a result, this passive triggers effects such as [Coldbrim Chill](https://bg3.wiki/wiki/Coldbrim_Chill) from [Coldbrim Hat](https://bg3.wiki/wiki/Coldbrim_Hat) against the target.
