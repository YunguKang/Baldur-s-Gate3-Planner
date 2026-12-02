---
id: adrip-with-kereskas-acid
title_en: Adrip with Kereska's Acid
section: conditions
source_url: https://bg3.wiki/wiki/Adrip_with_Kereska's_Acid
source_revision: 445752
source_lastmod: '2026-11-28T13:54:21Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No stack priority (temp)
- No status properties (temp)
- Damage Rider As Source
- Has tick type
- Has stack type
- Bugs
- Conditions with shared stack IDs
- Conditions
- Dexterity saving throws
uids:
- MAG_LEGENDARY_CHROMATIC_ATTUNEMENT_ACID
- MAG_LEGENDARY_CHROMATIC_ATTUNEMENT_FIRE
---

# Adrip with Kereska's Acid

**Adrip with Kereska's Acid**

- Affected entity has [resistance](https://bg3.wiki/wiki/Resistance) to [Acid](https://bg3.wiki/wiki/Acid) damage.
- Its acid spells deal additional damage equal to its [proficiency bonus](https://bg3.wiki/wiki/Proficiency_bonus).
- When it deals spell damage, it possibly inflict 3 turns of [Noxious Fumes](https://bg3.wiki/wiki/Noxious_Fumes_(acid,_condition)) upon the target.
- While attuned to Kereska's acid it can cast [Melf's Acid Arrow](https://bg3.wiki/wiki/Melf%27s_Acid_Arrow) and [Hunger of Hadar](https://bg3.wiki/wiki/Hunger_of_Hadar) at 5th level once per short rest.

## Technical details

UID

`MAG_LEGENDARY_CHROMATIC_ATTUNEMENT_ACID`

[Stack ID](https://bg3.wiki/wiki/Stack_ID): `MAG_LEGENDARY_CHROMATIC_ATTUNEMENT_FIRE`

[Loses duration](https://bg3.wiki/wiki/Conditions#Duration): start of turn

[If already applied](https://bg3.wiki/wiki/Conditions#Stack_type): replace current

## Grants:

- **[Hunger of Hadar](https://bg3.wiki/wiki/Hunger_of_Hadar) (Action + Level 3 Spell Slot)**: Creatures within this black sphere are [Blinded](https://bg3.wiki/wiki/Blinded_(Condition)) and take damage at the end of their turn and the start of their turn.

- **[Melf's Acid Arrow](https://bg3.wiki/wiki/Melf%27s_Acid_Arrow) (Action + Level 2 Spell Slot)**: Shoot a green arrow that bursts in a spray of acid. Deals [4d4 Acid](https://bg3.wiki/wiki/Acid) damage immediately and [2d4 Acid](https://bg3.wiki/wiki/Acid) damage at the end of the target's next turn. If the spell misses, the target still takes half the initial damage, but no damage at the end of its next turn.

## Condition: Noxious Fumes (acid, condition)

**[Noxious Fumes](https://bg3.wiki/wiki/Noxious_Fumes_(acid,_condition))**

[DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 13)

- Hostile creatures in a radius of 3 m (10 ft) take 1d4 [Acid](https://bg3.wiki/wiki/Acid)[DRS](https://bg3.wiki/wiki/Damage_rider_as_source) damage.

## Notes

- The in-game tooltip says this effect inflicts Noxious Fumes for 1 turn, but it actually inflicts it for 3 turns.
- Possibly applying Noxious Fumes can only occur once per attack. A spell hitting multiple targets will still only make a single saving throw for one of the targets to apply the condition.
- This is the only variant of [Kereska's Favour](https://bg3.wiki/wiki/Kereska%27s_Favour) that requires a saving throw to inflict its condition. The ice, thunder, and poison variants all apply their respective conditions without a saving throw.

## Bugs

- Additional damage is added solely based on the `DamageType` flag of the action used. It does *not* actually check that the action was a spell.

## Sources of Adrip with Kereska's Acid

- [Sizzling Cataclysm](https://bg3.wiki/wiki/Sizzling_Cataclysm)

## Conditions with the same stack ID

Conditions with the

stack ID

MAG_LEGENDARY_CHROMATIC_ATTUNEMENT_FIRE

, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| Adrip with Kereska's Acid | • Affected entity has [resistance](https://bg3.wiki/wiki/Resistance) to [Acid](https://bg3.wiki/wiki/Acid) damage.<br>• Its acid spells deal additional damage equal to its [proficiency bonus](https://bg3.wiki/wiki/Proficiency_bonus).<br>• When it deals spell damage, it possibly inflict 3 turns of [Noxious Fumes](https://bg3.wiki/wiki/Noxious_Fumes_(acid,_condition)) upon the target.<br>• While attuned to Kereska's acid it can cast [Melf's Acid Arrow](https://bg3.wiki/wiki/Melf%27s_Acid_Arrow) and [Hunger of Hadar](https://bg3.wiki/wiki/Hunger_of_Hadar) at 5th level once per short rest. |
| [Conduit of Kereska's Ice](https://bg3.wiki/wiki/Conduit_of_Kereska%27s_Ice) | • Affected entity has [resistance](https://bg3.wiki/wiki/Resistance) to [Cold](https://bg3.wiki/wiki/Cold) damage.<br>• Its cold spells deal additional damage equal to its [proficiency bonus](https://bg3.wiki/wiki/Proficiency_bonus).<br>• When it deals spell damage, it inflicts 2 turns of [Encrusted with Frost](https://bg3.wiki/wiki/Encrusted_with_Frost) upon the target.<br>• While attuned to Kereska's ice, it can cast [Cone of Cold](https://bg3.wiki/wiki/Cone_of_Cold) at 5th level and [Ice Storm](https://bg3.wiki/wiki/Ice_Storm) at 4th level once per short rest. |
| [Crackling with Kereska's Lightning](https://bg3.wiki/wiki/Crackling_with_Kereska%27s_Lightning) | • Affected entity has [resistance](https://bg3.wiki/wiki/Resistance) to [Lightning](https://bg3.wiki/wiki/Lightning) damage.<br>• Its lightning spells deal additional damage equal to its [proficiency bonus](https://bg3.wiki/wiki/Proficiency_bonus).<br>• When it deals spell damage, it gains 2 [Lightning Charges](https://bg3.wiki/wiki/Lightning_Charges).<br>• While attuned to Kereska's lightning, it can cast [Chain Lightning](https://bg3.wiki/wiki/Chain_Lightning) at 6th level and [Lightning Bolt](https://bg3.wiki/wiki/Lightning_Bolt) at 3rd level once per short rest. |
| [Gripped by Kereska's Flame](https://bg3.wiki/wiki/Gripped_by_Kereska%27s_Flame) | • Affected entity has [resistance](https://bg3.wiki/wiki/Resistance) to [Fire](https://bg3.wiki/wiki/Fire) damage.<br>• Its fire spells deal additional damage equal to its [proficiency bonus](https://bg3.wiki/wiki/Proficiency_bonus).<br>• When it deals spell damage, it gains 2 turns of [Heat](https://bg3.wiki/wiki/Heat).<br>• While attuned to Kereska's flame, it can cast [Fireball](https://bg3.wiki/wiki/Fireball) at 3rd level and [Wall of Fire](https://bg3.wiki/wiki/Wall_of_Fire) at 5th level once per short rest. |
| [Rumbling with Kereska's Thunder](https://bg3.wiki/wiki/Rumbling_with_Kereska%27s_Thunder) | • Affected entity has [resistance](https://bg3.wiki/wiki/Resistance) to [Thunder](https://bg3.wiki/wiki/Thunder) damage.<br>• Its thunder spells deal additional damage equal to its [proficiency bonus](https://bg3.wiki/wiki/Proficiency_bonus).<br>• When it deals spell damage, it inflicts 2 turns of [Reverberation](https://bg3.wiki/wiki/Reverberation) upon the target.<br>• While attuned to Kereska's thunder, it can cast [Shatter](https://bg3.wiki/wiki/Shatter) and [Destructive Wave](https://bg3.wiki/wiki/Destructive_Wave) at 5th level once per short rest. |
| [Vessel for Kereska's Poison](https://bg3.wiki/wiki/Vessel_for_Kereska%27s_Poison) | • Affected entity has [resistance](https://bg3.wiki/wiki/Resistance) to [Poison](https://bg3.wiki/wiki/Poison) damage.<br>• Its poison spells deal additional damage equal to its [proficiency bonus](https://bg3.wiki/wiki/Proficiency_bonus).<br>• When it deals spell damage, it inflicts 2 turns of [Poisoned](https://bg3.wiki/wiki/Poisoned) upon the target.<br>• While attuned to Kereska's poison, it can cast [Cloudkill](https://bg3.wiki/wiki/Cloudkill) and [Ray of Sickness](https://bg3.wiki/wiki/Ray_of_Sickness) at 5th level once per short rest. |
