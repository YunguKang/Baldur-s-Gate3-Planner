---
id: digestive-sap
title_en: Digestive Sap
section: features/actions
source_url: https://bg3.wiki/wiki/Digestive_Sap
source_revision: 348355
source_lastmod: '2026-11-28T13:27:42Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Bonus actions
uids:
- Zone_DigestiveSap_ShadowMound
properties:
  Cost: Bonus Action
  Details:
  - DEX Save (DC 15)
  - 'AoE: 5 m (17 ft) Cone'
---

# Digestive Sap

**Digestive Sap** is a class action available to the [Shadow-Cursed Shambling Mound](../../creatures/shadow-cursed-shambling-mound.md) which drenches nearby creatures in digestive juices. This allows the shambling mound to [Devour](devour-shambling-mound.md) an afflicted creature, provided it is also [restrained](../../conditions/technical/restrained-status-group.md).

## Description

Regurgitate your [Digestive Juices](../../conditions/digestive-juices.md) over nearby enemies, priming them to be [Devoured](devour-shambling-mound.md) if they are also [Restrained](../../conditions/restrained.md).

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 15)
  - AoE: 5 m (17 ft) Cone

## Technical details

UID

`Zone_DigestiveSap_ShadowMound`

Spell flags

[CanAreaDamageEvade](../../spells/technical/canareadamageevade-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Digestive Juices

**[Digestive Juices](../../conditions/digestive-juices.md)**

Duration: 5 turns

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 15)

- While doused in corrosive digestive juice, this creature takes 1d6 [Acid](../../core-rules/damage-types/acid.md) per turn, is [Vulnerable](../../core-rules/resistances.md) to Piercing and Bludgeoning damage, and can be [Devoured](devour-shambling-mound.md) if it is also [Restrained](../../conditions/restrained.md).

- Water can wash off these juices.

## How to learn

Used by creatures: [Shadow-Cursed Shambling Mound](../../creatures/shadow-cursed-shambling-mound.md)

## Notes

- The Shadow-Cursed Shambling Mound can use the potent combination of Digestive Sap and [Devour](devour-shambling-mound.md) in a single turn. It will target any restrained creature with Digestive Sap (who will roll the saving throw at [Disadvantage](../../core-rules/advantage.md) due to being restrained). If successful, it will immediately follow up with Devour and instantly kill the target. As a result, it is important to avoid being restrained in the first place. This is most easily accomplished with [Freedom of Movement](../../spells/level-4/freedom-of-movement.md) or [Ring of Free Action](../../equipment/rings/ring-of-free-action.md).
