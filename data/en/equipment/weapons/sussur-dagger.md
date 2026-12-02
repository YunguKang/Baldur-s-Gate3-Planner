---
id: sussur-dagger
title_en: Sussur Dagger
section: equipment/weapons
source_url: https://bg3.wiki/wiki/Sussur_Dagger
source_revision: 438507
source_lastmod: '2026-11-26T21:30:44Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon pages with galleries
- Bugs
- Equipment
- Weapons
- Melee weapons
- Simple weapons
- Daggers
- Rare items
- Sources of Piercing damage
uids:
- QUEST_FOR_SussurDagger
- 8733edb7-f04e-4b6d-ad48-7d49fb782bef
- FOR_IncompleteMasterwork_SussurDagger
properties:
  Damage: 1d4 + 1 (2~5) + Strength or Dexterity modifier Piercing
  Details:
  - Daggers
  - 'Rarity: Rare'
  - 'Enchantment: + 1'
  - One-Handed
  - Finesse
  - Light
  - Thrown
  - Dippable
  - 'Melee: 1.5 m (5 ft)'
  - 'Weight: 0.45 kg (0.9 lb)'
  - 'Price: 80 gp'
  - UID QUEST_FOR_SussurDagger UUID 8733edb7-f04e-4b6d-ad48-7d49fb782bef Stats FOR_IncompleteMasterwork_SussurDagger
---

# Sussur Dagger

The Sussur Dagger is a Rare +1 [Dagger](../other/daggers.md) which can [Silence](../../conditions/silenced.md) the targets it strikes, making it very useful against spellcasters.

Smoke-like whorls of sussur sap darken the metal of this dagger's blade and silence its victims.

## Properties

- **Damage**: 1d4 + 1 (2~5) + [Strength or Dexterity modifier](../../core-rules/damage.md) [Piercing](../../core-rules/damage-types/piercing.md)
- **Details**
  - [Daggers](../other/daggers.md)
  - Rarity: Rare
  - Enchantment: **+ 1**
  - One-Handed
  - [Finesse](../weapon-properties/finesse.md)
  - [Light](../weapon-properties/light-weapon-property.md)
  - [Thrown](../weapon-properties/thrown.md)
  - [Dippable](../../features/actions/dip.md)
  - Melee: 1.5 m (5 ft)
  - Weight: 0.45 kg (0.9 lb)
  - Price: 80 gp
  - UID `QUEST_FOR_SussurDagger` UUID `8733edb7-f04e-4b6d-ad48-7d49fb782bef` Stats `FOR_IncompleteMasterwork_SussurDagger`

### Special

**The holder of this item gains:**

- [Silences](../../conditions/silenced.md) the target on hit if it fails a [DC](../../core-rules/dice-rolls.md) 12 [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md).

### Weapon actions

*If you have [proficiency](../../core-rules/proficiency.md), equip in **main hand** to gain:*

- **[Piercing Strike](../../features/actions/piercing-strike.md) (Action)**: Stab an enemy and possibly inflict [Gaping Wounds](https://bg3.wiki/wiki/Gaping_Wounds_(Condition)). (Recharge: [Short rest](../../core-rules/resting.md).)

## Condition: Silenced

**[Silenced](../../conditions/silenced.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 12)

- Creature can't speak or cast spells with a verbal component, and is immune to [Thunder](../../core-rules/damage-types/thunder.md) damage.

## Where to find

- [Blighted Village](../../meta/blighted-village.md) X: -477 Y: -378: Reward for completing the quest [Finish the Masterwork Weapon](https://bg3.wiki/wiki/Finish_the_Masterwork_Weapon)

## Notes

- To obtain this item, a [Dagger](dagger.md) must be [combined](../../core-rules/combining.md) with the [Sussur Tree Bark](https://bg3.wiki/wiki/Sussur_Tree_Bark) in the [Blacksmith's Forge](../../meta/blighted-village.md).
- Certain non-standard daggers, (the [Polished Dagger](polished-dagger.md) being a known example) cannot be used to craft this weapon.
- The [Silencing](../../conditions/silenced.md) effect only works on melee hits; not when throwing the dagger.
- Prior to Hotfix #33, the item description incorrectly omitted the mention of a saving throw.
- Sussar weapons cannot be [dyed](../../core-rules/dyes.md).

## Bugs

- The **Sussur Dagger** is missing a critical `SourceFile` from its physics template, which can cause the weapon to fall through world floors when thrown or dropped. Additionally, the weapon can only be picked up from the ground while holding the '*Alt*' key.

## See also

- [Sussur Greatsword](sussur-greatsword.md)
- [Sussur Sickle](sussur-sickle.md)
