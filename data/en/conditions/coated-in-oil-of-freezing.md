---
id: coated-in-oil-of-freezing
title_en: Coated in Oil of Freezing
section: conditions
source_url: https://bg3.wiki/wiki/Coated_in_Oil_of_Freezing
source_revision: 446380
source_lastmod: '2026-11-28T13:55:31Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- No status properties (temp)
- Damage Rider As Source
- Has status groups
- Bugs
- Conditions with shared stack IDs
- Conditions
uids:
- ALCH_OIL_FROST_DIPPED
- DIPPED
---

# Coated in Oil of Freezing

**Coated in Oil of Freezing**

- Targets receive [Encrusted with Frost](encrusted-with-frost.md) for 2 turns.

## Technical details

UID

`ALCH_OIL_FROST_DIPPED`

[Stack ID](../core-rules/conditions.md): `DIPPED`

[Status groups](../core-rules/status-groups.md): [SG_WeaponCoating](technical/sg-weaponcoating.md)

## Condition: Encrusted with Frost

**[Encrusted with Frost](encrusted-with-frost.md)**

Duration: 2 turns

- Affected entity has [Disadvantage](../core-rules/advantage.md) on [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md).
- When there are 7 or more turns remaining, the entity must succeed a [DC](../core-rules/dice-rolls.md) 12 [Constitution](../core-rules/abilities/constitution.md) [Saving Throw](../core-rules/saving-throws.md) or take 1d4 [Cold](../core-rules/damage-types/cold.md)[DRS](../core-rules/damage-mechanics.md) and become [Frozen](frozen.md). On a successful save, it only takes half damage. Afterward, the frost sloughs away.
- Removed by [Burning](burning.md).

## Bugs

- Encrusted with Frost applies multiple times per attack with spells that are considered weapon attacks and include multiple `DealDamage` functions, such as [Booming Blade](../spells/level-0/booming-blade.md) and the various [Smite](../spells/other/smite.md) spells.

## Sources of Coated in Oil of Freezing

- [Oil of Freezing](../items/consumables/oil-of-freezing.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `DIPPED`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Coated in Arsonist's Oil](coated-in-arsonists-oil.md) | • Coated in an oil that strips targets that are [Resistant](../core-rules/resistances.md) to [Fire](../core-rules/damage-types/fire.md) damage of their Resistance.<br>• Targets that are [Immune](../core-rules/resistances.md) to Fire damage are unaffected. |
| [Coated in Basic Poison](coated-in-basic-poison.md) | • Targets must succeed a [DC](../core-rules/dice-rolls.md) 11 [Constitution](../core-rules/abilities/constitution.md) [Saving Throw](../core-rules/saving-throws.md) or become [Poisoned](poisoned.md).<br>• On a successful save, target receives [Inoculated: Basic Poison](inoculated-basic-poison.md) for 2 turns. |
| [Coated in Brewed-Up Bellyglummer](coated-in-brewed-up-bellyglummer.md) | • Weapon is coated in Brewed-Up Bellyglummer. Targets must succeed a [DC](../core-rules/dice-rolls.md) 17 [Constitution](../core-rules/abilities/constitution.md) [Saving Throw](../core-rules/saving-throws.md) or become [Poisoned](brewed-up-bellyglummer.md). |
| [Coated in Crawler Mucus](coated-in-crawler-mucus.md) | • Targets must succeed a [DC](../core-rules/dice-rolls.md) 13 [Constitution](../core-rules/abilities/constitution.md) [Saving Throw](../core-rules/saving-throws.md) or become [Stricken with Crawler Mucus](stricken-with-crawler-mucus.md).<br>• On a successful save, targets receive [Inoculated: Crawler Mucus](inoculated-crawler-mucus.md) for 2 turns |
| [Coated in Diluted Oil of Sharpness](coated-in-diluted-oil-of-sharpness.md) | • The arcane oil coating this weapon grants it a +1 bonus to Damage and [Attack Rolls](../core-rules/attacks.md). The weapon has become magical, so it can damage creatures that are immune to non-magical attacks. |
| [Coated in Drow Poison](coated-in-drow-poison.md) | • Targets must succeed a [DC](../core-rules/dice-rolls.md) 13 [Constitution](../core-rules/abilities/constitution.md) [Saving Throw](../core-rules/saving-throws.md) or become [Poisoned](poisoned.md) and fall [Asleep](sleeping.md).<br>• On a successful save, targets receive [Inoculated: Drow Poison](inoculated-drow-poison.md) for 2 turns. |
| [Coated in Malice](coated-in-malice.md) | • Targets must succeed a [DC](../core-rules/dice-rolls.md) 15 [Constitution](../core-rules/abilities/constitution.md) [Saving Throw](../core-rules/saving-throws.md) or become [Blinded](blinded.md) and [Poisoned](poisoned.md).<br>• Targets that succeed the saving throw are granted the [Inoculated: Malice](inoculated-malice.md) condition for 2 turns. |
| [Coated in Oil of Bane](coated-in-oil-of-bane.md) | • Targets become [Baned](bane-condition.md) for 2 turns unless they succeed a [DC](../core-rules/dice-rolls.md) 11 [Charisma](../core-rules/abilities/charisma.md) [Saving Throw](../core-rules/saving-throws.md). |
| [Coated in Oil of Combustion](coated-in-oil-of-combustion.md) | • Coated in flammable oil.<br>• On a hit, the target is doused in oil for 2 turns. If it takes [Fire](../core-rules/damage-types/fire.md) damage, the oil immolates, dealing 3d6 [Fire](../core-rules/damage-types/fire.md) damage in an area around it. |
| [Coated in Oil of Diminution](coated-in-oil-of-diminution.md) | • Targets must succeed a [DC](../core-rules/dice-rolls.md) 11 [Constitution](../core-rules/abilities/constitution.md) [Saving Throw](../core-rules/saving-throws.md) or receive [Disadvantage](../core-rules/advantage.md) on [Strength](../core-rules/abilities/strength.md) [Checks](../core-rules/abilities.md) and [Strength](../core-rules/abilities/strength.md) [Saving Throws](../core-rules/saving-throws.md), as well as a -1d4 penalty to damage on melee attacks for 2 turns. |
| Coated in Oil of Freezing | • Targets receive [Encrusted with Frost](encrusted-with-frost.md) for 2 turns. |
| [Coated in Purple Worm Toxin](coated-in-purple-worm-toxin.md) | • Targets take 1d10 [Poison](../core-rules/damage-types/poison.md) damage at the end of their next turn, unless they succeed a [DC](../core-rules/dice-rolls.md) 19 [Constitution](../core-rules/abilities/constitution.md) [Saving Throw](../core-rules/saving-throws.md). |
| [Coated in Serpent Venom Toxin](coated-in-serpent-venom-toxin.md) | • Targets take 1d6 [Poison](../core-rules/damage-types/poison.md) damage at the end of their next turn, unless they succeed a [DC](../core-rules/dice-rolls.md) 13 [Constitution](../core-rules/abilities/constitution.md) [Saving Throw](../core-rules/saving-throws.md). |
| [Coated in Toxin](coated-in-toxin.md) | • Targets take 1d4 [Poison](../core-rules/damage-types/poison.md) damage at the end of their next turn, unless they succeed a [DC](../core-rules/dice-rolls.md) 11 [Constitution](../core-rules/abilities/constitution.md) [Saving Throw](../core-rules/saving-throws.md). |
| [Coated in Wizardsbane Oil](coated-in-wizardsbane-oil.md) | • Severely dampens the power of any spellcaster struck with this weapon.<br>• Targets receive a -3 penalty to spell [Attack Rolls](../core-rules/attacks.md) and [Spell Save DC](../core-rules/dice-rolls.md), and [Disadvantage](../core-rules/advantage.md) on [Saving Throws](../core-rules/saving-throws.md) for maintaining [Concentration](../core-rules/concentration.md) for 2 turns. |
| [Coated in Wyvern Toxin](coated-in-wyvern-toxin.md) | • Targets take 1d8 [Poison](../core-rules/damage-types/poison.md) damage at the end of their next turn, unless they succeed a [DC](../core-rules/dice-rolls.md) 15 [Constitution](../core-rules/abilities/constitution.md) [Saving Throw](../core-rules/saving-throws.md). |
| [Dipped in Fire](dipped-in-fire.md) | • Weapon deals additional 1d4 [Fire](../core-rules/damage-types/fire.md) damage. |
| [Dipped in Poison](dipped-in-poison.md) | • Weapon deals an additional 1d6 [Poison](../core-rules/damage-types/poison.md) damage. |
| [Oil of Accuracy](oil-of-accuracy-condition.md) | • Has a +2 bonus to [Attack Rolls](../core-rules/attacks.md) with the oiled weapon |
