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

- Affected entity has [Disadvantage](../core-rules/advantage.md) on [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- When there are 7 or more turns remaining, the entity must succeed a [DC](../core-rules/dice-rolls.md) 12 [Constitution](../core-rules/abilities/constitution.md) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) or take 1d4 [Cold](../unsorted/cold.md)[DRS](../core-rules/damage-mechanics.md) and become [Frozen](https://bg3.wiki/wiki/Frozen). On a successful save, it only takes half damage. Afterward, the frost sloughs away.
- Removed by [Burning](burning.md).

## Technical details

[Stack ID](https://bg3.wiki/wiki/Stack_ID): `MAG_FROST`

[Loses duration](../core-rules/conditions.md): start of turn

[If already applied](../core-rules/conditions.md): add to duration

## Condition: Frozen

**[Frozen](https://bg3.wiki/wiki/Frozen)**

Duration: 2 turns

[CON](../core-rules/abilities/constitution.md) [Save](../core-rules/saving-throws.md) ([DC](../core-rules/dice-rolls.md) 12)

- Affected entity is utterly enamelled in ice and is [Incapacitated](https://bg3.wiki/wiki/Incapacitated_(status_group)). If it is dealt Bludgeoning, Thunder, or Force damage, the ice shatters, ending the condition.
- Gains [Vulnerability](https://bg3.wiki/wiki/Vulnerability) to [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning), [Thunder](https://bg3.wiki/wiki/Thunder), and [Force](https://bg3.wiki/wiki/Force) damage.
- Gains [Resistance](https://bg3.wiki/wiki/Resistance) to [Fire](../unsorted/fire.md) damage.
- Gains immunity to [Burning](burning.md) and Encrusted with Frost.

## Notes

- [Markoheshkir's](https://bg3.wiki/wiki/Markoheshkir) Encrusted with Frost condition comes from the [Frost of Dark Winter](https://bg3.wiki/wiki/Frost_of_Dark_Winter) variant of [Kereska's Favour](https://bg3.wiki/wiki/Kereska's_Favour).
- Testing as of Patch 7 confirms that the save is fixed DC 12, despite the combat log showing a variable DC calculation involving Proficiency and Spellcasting Ability Modifier bonuses.

## Bugs

- The in-game description is not entirely correct: failing the [DC](../core-rules/dice-rolls.md) 12 [Constitution](../core-rules/abilities/constitution.md) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) results in the entity becoming [Frozen](https://bg3.wiki/wiki/Frozen), whereas succeeding it causes it to take 1d4 [Cold](../unsorted/cold.md) damage. Contrary to what the description states, this damage is not halved.

## Sources of Encrusted with Frost

- [Coated in Oil of Freezing](https://bg3.wiki/wiki/Coated_in_Oil_of_Freezing)
- [Conduit of Kereska's Ice](https://bg3.wiki/wiki/Conduit_of_Kereska's_Ice)
- [Oil of Freezing](https://bg3.wiki/wiki/Oil_of_Freezing)
- [Coldbrim Chill](https://bg3.wiki/wiki/Coldbrim_Chill)
- [Winter's Clutches](https://bg3.wiki/wiki/Winter's_Clutches_(passive_feature))
