---
id: speedy-reply
title_en: Speedy Reply
section: equipment/weapons
source_url: https://bg3.wiki/wiki/Speedy_Reply
source_revision: 423435
source_lastmod: '2026-11-26T20:32:08Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon pages with galleries
- Bugs
- Equipment
- Weapons
- Melee weapons
- Martial weapons
- Scimitars
- Uncommon items
- Sources of Slashing damage
uids:
- MAG_Mobility_MomentumOnAttack_Scimitar
- 4456e2ec-ba1f-4f53-aab8-847249cabc09
- MAG_Mobility_MomentumOnAttack_Scimitar
properties:
  Damage: 1d6 (1~6) + Strength or Dexterity modifier Slashing
  Details:
  - Scimitars
  - 'Rarity: Uncommon'
  - 'Enchantment: None'
  - One-Handed
  - Finesse
  - Light
  - Dippable
  - Consumable by Gale
  - 'Melee: 1.5 m (5 ft)'
  - 'Weight: 1.35 kg (2.7 lb)'
  - 'Price: 65 gp'
  - UID MAG_Mobility_MomentumOnAttack_Scimitar UUID 4456e2ec-ba1f-4f53-aab8-847249cabc09 Stats MAG_Mobility_MomentumOnAttack_Scimitar
---

# Speedy Reply

Speedy Reply is an uncommon [Scimitar](../other/scimitars.md) that grants the wielder 2 turns of [Momentum](../../conditions/momentum.md) whenever they hit an enemy.

A heavy haft and wide blade belie the speed of this weapon. It parts the air as swiftly as any dueling sabre.

## Properties

- **Damage**: 1d6 (1~6) + [Strength or Dexterity modifier](../../core-rules/damage.md) [Slashing](../../core-rules/damage-types/slashing.md)
- **Details**
  - [Scimitars](../other/scimitars.md)
  - Rarity: Uncommon
  - Enchantment: None
  - One-Handed
  - [Finesse](../weapon-properties/finesse.md)
  - [Light](../weapon-properties/light-weapon-property.md)
  - [Dippable](../../features/actions/dip.md)
  - [Consumable](https://bg3.wiki/wiki/List_of_Items_consumable_by_Gale) by [Gale](https://bg3.wiki/wiki/Gale)
  - Melee: 1.5 m (5 ft)
  - Weight: 1.35 kg (2.7 lb)
  - Price: 65 gp
  - UID `MAG_Mobility_MomentumOnAttack_Scimitar` UUID `4456e2ec-ba1f-4f53-aab8-847249cabc09` Stats `MAG_Mobility_MomentumOnAttack_Scimitar`

### Special

**The holder of this item gains:**

- **[Nimble Attack](../../features/passive/nimble-attack.md)**: When the wielder hits an enemy with this weapon, they gain [Momentum](../../conditions/momentum.md) for 2 turns.

### Weapon actions

*If you have [proficiency](../../core-rules/proficiency.md), equip in **main hand** to gain:*

- **[Lacerate](../../features/actions/lacerate.md) (Action)**: Slash at your target's vital points to make it [Bleed](../../conditions/bleeding.md). (Recharge: [Short rest](../../core-rules/resting.md).)

- **[Flourish](../../features/actions/flourish.md) (Bonus Action)**: Feint an attack to possibly throw your opponent [Off Balance](https://bg3.wiki/wiki/Off_Balance_(Condition)). (Recharge: [Short rest](../../core-rules/resting.md).)

## Condition: Momentum

**[Momentum](../../conditions/momentum.md)**

Duration: 2 turns

- Spurred on by a sense of urgency. [Movement Speed](../../core-rules/resources.md) increased by 1.5 m (5 ft) per remaining duration of this effect.
- Removed when [Restrained](../../conditions/restrained.md), [Incapacitated](../../conditions/technical/incapacitated-status-group.md), [Prone](../../conditions/technical/prone-status-group.md), or slowed down.
- **Momentum** has a maximum Duration: 5 turns.

## Where to find

- [The Risen Road](../../locations/the-risen-road.md) X: 25 Y: 603: on the body of a dead caravan agent, near the cave where gnolls are attacking the caravan's survivors

## Bugs

*Bugs included from [Nimble Attack](../../features/passive/nimble-attack.md):*

- Momentum applies multiple times per attack with spells that are considered weapon attacks and include multiple `DealDamage` functions, such as [Booming Blade](../../spells/level-0/booming-blade.md) and the various [Smite](../../spells/other/smite.md) spells.
