---
id: encrusted-with-frost
title_en: Encrusted with Frost
section: conditions
source_url: https://bg3.wiki/wiki/Encrusted_with_Frost
source_revision: 442780
source_lastmod: '2026-11-28T13:54:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Conditions without UIDs
- Has stack ID
- No status groups (temp)
- No stack priority (temp)
- No status properties (temp)
- Damage Rider As Source
- Vulnerable to Bludgeoning
- Vulnerable to Thunder
- Vulnerable to Force
- Resistant to all Fire
- Has tick type
- Has stack type
- Bugs
- Conditions
- Constitution saving throws
uids:
- MAG_FROST
---

# Encrusted with Frost

**Encrusted with Frost**

- Affected entity has [Disadvantage](../core-rules/advantage.md) on [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md).
- When there are 7 or more turns remaining, the entity must succeed a [DC](../core-rules/dice-rolls.md) 12 [Constitution](../core-rules/abilities/constitution.md) [Saving Throw](../core-rules/saving-throws.md) or take 1d4 [Cold](../core-rules/damage-types/cold.md)[DRS](../core-rules/damage-mechanics.md) and become [Frozen](frozen.md). On a successful save, it only takes half damage. Afterward, the frost sloughs away.
- Removed by [Burning](burning.md).

## Technical details

[Stack ID](../core-rules/conditions.md): `MAG_FROST`

[Loses duration](../core-rules/conditions.md): start of turn

[If already applied](../core-rules/conditions.md): add to duration

## Condition: Frozen

**[Frozen](frozen.md)**

Duration: 2 turns

[CON](../core-rules/abilities/constitution.md) [Save](../core-rules/saving-throws.md) ([DC](../core-rules/dice-rolls.md) 12)

- Affected entity is utterly enamelled in ice and is [Incapacitated](technical/incapacitated-status-group.md). If it is dealt Bludgeoning, Thunder, or Force damage, the ice shatters, ending the condition.
- Gains [Vulnerability](../core-rules/resistances.md) to [Bludgeoning](../core-rules/damage-types/bludgeoning.md), [Thunder](../core-rules/damage-types/thunder.md), and [Force](../core-rules/damage-types/force.md) damage.
- Gains [Resistance](../core-rules/resistances.md) to [Fire](../core-rules/damage-types/fire.md) damage.
- Gains immunity to [Burning](burning.md) and Encrusted with Frost.

## Notes

- [Markoheshkir's](../equipment/weapons/markoheshkir.md) Encrusted with Frost condition comes from the [Frost of Dark Winter](https://bg3.wiki/wiki/Frost_of_Dark_Winter) variant of [Kereska's Favour](../spells/level-4/kereskas-favour.md).
- Testing as of Patch 7 confirms that the save is fixed DC 12, despite the combat log showing a variable DC calculation involving Proficiency and Spellcasting Ability Modifier bonuses.

## Bugs

- The in-game description is not entirely correct: failing the [DC](../core-rules/dice-rolls.md) 12 [Constitution](../core-rules/abilities/constitution.md) [Saving Throw](../core-rules/saving-throws.md) results in the entity becoming [Frozen](frozen.md), whereas succeeding it causes it to take 1d4 [Cold](../core-rules/damage-types/cold.md) damage. Contrary to what the description states, this damage is not halved.

## Sources of Encrusted with Frost

- [Coated in Oil of Freezing](https://bg3.wiki/wiki/Coated_in_Oil_of_Freezing)
- [Conduit of Kereska's Ice](https://bg3.wiki/wiki/Conduit_of_Kereska's_Ice)
- [Oil of Freezing](../items/consumables/oil-of-freezing.md)
- [Coldbrim Chill](../features/passive/coldbrim-chill.md)
- [Winter's Clutches](https://bg3.wiki/wiki/Winter's_Clutches_(passive_feature))
