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

- Affected entity has [resistance](../core-rules/resistances.md) to [Acid](../core-rules/damage-types/acid.md) damage.
- Its acid spells deal additional damage equal to its [proficiency bonus](../core-rules/proficiency.md).
- When it deals spell damage, it possibly inflict 3 turns of [Noxious Fumes](noxious-fumes-acid-condition.md) upon the target.
- While attuned to Kereska's acid it can cast [Melf's Acid Arrow](../spells/level-2/melfs-acid-arrow.md) and [Hunger of Hadar](../spells/level-3/hunger-of-hadar.md) at 5th level once per short rest.

## Technical details

UID

`MAG_LEGENDARY_CHROMATIC_ATTUNEMENT_ACID`

[Stack ID](../core-rules/conditions.md): `MAG_LEGENDARY_CHROMATIC_ATTUNEMENT_FIRE`

[Loses duration](../core-rules/conditions.md): start of turn

[If already applied](../core-rules/conditions.md): replace current

## Grants:

- **[Hunger of Hadar](../spells/level-3/hunger-of-hadar.md) (Action + Level 3 Spell Slot)**: Creatures within this black sphere are [Blinded](blinded.md) and take damage at the end of their turn and the start of their turn.

- **[Melf's Acid Arrow](../spells/level-2/melfs-acid-arrow.md) (Action + Level 2 Spell Slot)**: Shoot a green arrow that bursts in a spray of acid. Deals [4d4 Acid](../core-rules/damage-types/acid.md) damage immediately and [2d4 Acid](../core-rules/damage-types/acid.md) damage at the end of the target's next turn. If the spell misses, the target still takes half the initial damage, but no damage at the end of its next turn.

## Condition: Noxious Fumes (acid, condition)

**[Noxious Fumes](noxious-fumes-acid-condition.md)**

[DEX](../core-rules/abilities/dexterity.md) [Save](../core-rules/saving-throws.md) ([DC](../core-rules/dice-rolls.md) 13)

- Hostile creatures in a radius of 3 m (10 ft) take 1d4 [Acid](../core-rules/damage-types/acid.md)[DRS](../core-rules/damage-mechanics.md) damage.

## Notes

- The in-game tooltip says this effect inflicts Noxious Fumes for 1 turn, but it actually inflicts it for 3 turns.
- Possibly applying Noxious Fumes can only occur once per attack. A spell hitting multiple targets will still only make a single saving throw for one of the targets to apply the condition.
- This is the only variant of [Kereska's Favour](../spells/level-4/kereskas-favour.md) that requires a saving throw to inflict its condition. The ice, thunder, and poison variants all apply their respective conditions without a saving throw.

## Bugs

- Additional damage is added solely based on the `DamageType` flag of the action used. It does *not* actually check that the action was a spell.

## Sources of Adrip with Kereska's Acid

- [Sizzling Cataclysm](../spells/level-4/sizzling-cataclysm.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `MAG_LEGENDARY_CHROMATIC_ATTUNEMENT_FIRE`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| Adrip with Kereska's Acid | • Affected entity has [resistance](../core-rules/resistances.md) to [Acid](../core-rules/damage-types/acid.md) damage.<br>• Its acid spells deal additional damage equal to its [proficiency bonus](../core-rules/proficiency.md).<br>• When it deals spell damage, it possibly inflict 3 turns of [Noxious Fumes](noxious-fumes-acid-condition.md) upon the target.<br>• While attuned to Kereska's acid it can cast [Melf's Acid Arrow](../spells/level-2/melfs-acid-arrow.md) and [Hunger of Hadar](../spells/level-3/hunger-of-hadar.md) at 5th level once per short rest. |
| [Conduit of Kereska's Ice](conduit-of-kereskas-ice.md) | • Affected entity has [resistance](../core-rules/resistances.md) to [Cold](../core-rules/damage-types/cold.md) damage.<br>• Its cold spells deal additional damage equal to its [proficiency bonus](../core-rules/proficiency.md).<br>• When it deals spell damage, it inflicts 2 turns of [Encrusted with Frost](encrusted-with-frost.md) upon the target.<br>• While attuned to Kereska's ice, it can cast [Cone of Cold](../spells/level-5/cone-of-cold.md) at 5th level and [Ice Storm](../spells/level-4/ice-storm.md) at 4th level once per short rest. |
| [Crackling with Kereska's Lightning](crackling-with-kereskas-lightning.md) | • Affected entity has [resistance](../core-rules/resistances.md) to [Lightning](../core-rules/damage-types/lightning.md) damage.<br>• Its lightning spells deal additional damage equal to its [proficiency bonus](../core-rules/proficiency.md).<br>• When it deals spell damage, it gains 2 [Lightning Charges](lightning-charges.md).<br>• While attuned to Kereska's lightning, it can cast [Chain Lightning](../spells/level-6/chain-lightning.md) at 6th level and [Lightning Bolt](../spells/level-3/lightning-bolt.md) at 3rd level once per short rest. |
| [Gripped by Kereska's Flame](gripped-by-kereskas-flame.md) | • Affected entity has [resistance](../core-rules/resistances.md) to [Fire](../core-rules/damage-types/fire.md) damage.<br>• Its fire spells deal additional damage equal to its [proficiency bonus](../core-rules/proficiency.md).<br>• When it deals spell damage, it gains 2 turns of [Heat](heat.md).<br>• While attuned to Kereska's flame, it can cast [Fireball](../spells/level-3/fireball.md) at 3rd level and [Wall of Fire](../spells/level-4/wall-of-fire.md) at 5th level once per short rest. |
| [Rumbling with Kereska's Thunder](rumbling-with-kereskas-thunder.md) | • Affected entity has [resistance](../core-rules/resistances.md) to [Thunder](../core-rules/damage-types/thunder.md) damage.<br>• Its thunder spells deal additional damage equal to its [proficiency bonus](../core-rules/proficiency.md).<br>• When it deals spell damage, it inflicts 2 turns of [Reverberation](reverberation.md) upon the target.<br>• While attuned to Kereska's thunder, it can cast [Shatter](../spells/level-2/shatter.md) and [Destructive Wave](../spells/level-5/destructive-wave.md) at 5th level once per short rest. |
| [Vessel for Kereska's Poison](vessel-for-kereskas-poison.md) | • Affected entity has [resistance](../core-rules/resistances.md) to [Poison](../core-rules/damage-types/poison.md) damage.<br>• Its poison spells deal additional damage equal to its [proficiency bonus](../core-rules/proficiency.md).<br>• When it deals spell damage, it inflicts 2 turns of [Poisoned](poisoned.md) upon the target.<br>• While attuned to Kereska's poison, it can cast [Cloudkill](../spells/level-5/cloudkill.md) and [Ray of Sickness](../spells/level-1/ray-of-sickness.md) at 5th level once per short rest. |
