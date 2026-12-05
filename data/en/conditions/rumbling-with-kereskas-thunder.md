---
id: rumbling-with-kereskas-thunder
title_en: Rumbling with Kereska's Thunder
section: conditions
source_url: https://bg3.wiki/wiki/Rumbling_with_Kereska's_Thunder
source_revision: 447760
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
uids:
- MAG_LEGENDARY_CHROMATIC_ATTUNEMENT_THUNDER
- MAG_LEGENDARY_CHROMATIC_ATTUNEMENT_FIRE
---

# Rumbling with Kereska's Thunder

**Rumbling with Kereska's Thunder**

- Affected entity has [resistance](../core-rules/resistances.md) to [Thunder](../core-rules/damage-types/thunder.md) damage.
- Its thunder spells deal additional damage equal to its [proficiency bonus](../core-rules/proficiency.md).
- When it deals spell damage, it inflicts 2 turns of [Reverberation](reverberation.md) upon the target.
- While attuned to Kereska's thunder, it can cast [Shatter](../spells/level-2/shatter.md) and [Destructive Wave](../spells/level-5/destructive-wave.md) at 5th level once per short rest.

## Technical details

UID

`MAG_LEGENDARY_CHROMATIC_ATTUNEMENT_THUNDER`

[Stack ID](../core-rules/conditions.md): `MAG_LEGENDARY_CHROMATIC_ATTUNEMENT_FIRE`

[Loses duration](../core-rules/conditions.md): start of turn

[If already applied](../core-rules/conditions.md): replace current

## Condition: Reverberation

**[Reverberation](reverberation.md)**

Duration: 2 turns

- Affected entity has a -1 penalty to [Strength](../core-rules/abilities/strength.md), [Dexterity](../core-rules/abilities/dexterity.md), and [Constitution](../core-rules/abilities/constitution.md) [Saving Throws](../core-rules/saving-throws.md) per remaining turn.

- When the entity has 5 or more turns of Reverberation, it takes 1d4 [Thunder](../core-rules/damage-types/thunder.md)[DRS](../core-rules/damage-mechanics.md) damage and must succeed a [DC](../core-rules/dice-rolls.md) 10 [Constitution](../core-rules/abilities/constitution.md) [Saving Throw](../core-rules/saving-throws.md) or fall [Prone](prone.md). The condition is removed afterward.

- Creatures [Immune](../core-rules/damage.md) to [Thunder](../core-rules/damage-types/thunder.md) damage can't receive Reverberation.

## Notes

- The in-game tooltip says this effect inflicts 1 turn of Reverberation, but it actually inflicts 2 turns.
- Applying Reverberation can only occur once per attack. A spell hitting multiple targets like [Shatter](../spells/level-2/shatter.md) will only apply the condition to a single target.

## Bugs

- Additional damage is added solely based on the `DamageType` flag of the action used. It does *not* actually check that the action was a spell.

## Sources of Rumbling with Kereska's Thunder

- [Bone-shaking Thunder](../spells/level-4/bone-shaking-thunder.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `MAG_LEGENDARY_CHROMATIC_ATTUNEMENT_FIRE`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Adrip with Kereska's Acid](adrip-with-kereskas-acid.md) | • Affected entity has [resistance](../core-rules/resistances.md) to [Acid](../core-rules/damage-types/acid.md) damage.<br>• Its acid spells deal additional damage equal to its [proficiency bonus](../core-rules/proficiency.md).<br>• When it deals spell damage, it possibly inflict 3 turns of [Noxious Fumes](noxious-fumes-acid-condition.md) upon the target.<br>• While attuned to Kereska's acid it can cast [Melf's Acid Arrow](../spells/level-2/melfs-acid-arrow.md) and [Hunger of Hadar](../spells/level-3/hunger-of-hadar.md) at 5th level once per short rest. |
| [Conduit of Kereska's Ice](conduit-of-kereskas-ice.md) | • Affected entity has [resistance](../core-rules/resistances.md) to [Cold](../core-rules/damage-types/cold.md) damage.<br>• Its cold spells deal additional damage equal to its [proficiency bonus](../core-rules/proficiency.md).<br>• When it deals spell damage, it inflicts 2 turns of [Encrusted with Frost](encrusted-with-frost.md) upon the target.<br>• While attuned to Kereska's ice, it can cast [Cone of Cold](../spells/level-5/cone-of-cold.md) at 5th level and [Ice Storm](../spells/level-4/ice-storm.md) at 4th level once per short rest. |
| [Crackling with Kereska's Lightning](crackling-with-kereskas-lightning.md) | • Affected entity has [resistance](../core-rules/resistances.md) to [Lightning](../core-rules/damage-types/lightning.md) damage.<br>• Its lightning spells deal additional damage equal to its [proficiency bonus](../core-rules/proficiency.md).<br>• When it deals spell damage, it gains 2 [Lightning Charges](lightning-charges.md).<br>• While attuned to Kereska's lightning, it can cast [Chain Lightning](../spells/level-6/chain-lightning.md) at 6th level and [Lightning Bolt](../spells/level-3/lightning-bolt.md) at 3rd level once per short rest. |
| [Gripped by Kereska's Flame](gripped-by-kereskas-flame.md) | • Affected entity has [resistance](../core-rules/resistances.md) to [Fire](../core-rules/damage-types/fire.md) damage.<br>• Its fire spells deal additional damage equal to its [proficiency bonus](../core-rules/proficiency.md).<br>• When it deals spell damage, it gains 2 turns of [Heat](heat.md).<br>• While attuned to Kereska's flame, it can cast [Fireball](../spells/level-3/fireball.md) at 3rd level and [Wall of Fire](../spells/level-4/wall-of-fire.md) at 5th level once per short rest. |
| Rumbling with Kereska's Thunder | • Affected entity has [resistance](../core-rules/resistances.md) to [Thunder](../core-rules/damage-types/thunder.md) damage.<br>• Its thunder spells deal additional damage equal to its [proficiency bonus](../core-rules/proficiency.md).<br>• When it deals spell damage, it inflicts 2 turns of [Reverberation](reverberation.md) upon the target.<br>• While attuned to Kereska's thunder, it can cast [Shatter](../spells/level-2/shatter.md) and [Destructive Wave](../spells/level-5/destructive-wave.md) at 5th level once per short rest. |
| [Vessel for Kereska's Poison](vessel-for-kereskas-poison.md) | • Affected entity has [resistance](../core-rules/resistances.md) to [Poison](../core-rules/damage-types/poison.md) damage.<br>• Its poison spells deal additional damage equal to its [proficiency bonus](../core-rules/proficiency.md).<br>• When it deals spell damage, it inflicts 2 turns of [Poisoned](poisoned.md) upon the target.<br>• While attuned to Kereska's poison, it can cast [Cloudkill](../spells/level-5/cloudkill.md) and [Ray of Sickness](../spells/level-1/ray-of-sickness.md) at 5th level once per short rest. |
