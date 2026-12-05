---
id: sinister-lord
title_en: Sinister Lord
section: conditions
source_url: https://bg3.wiki/wiki/Sinister_Lord
source_revision: 445357
source_lastmod: '2026-11-28T13:56:25Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- Conditions without sources
- No status groups
- Has tick type
- Has stack type
- Has stack priority
- No status properties
- Conditions with shared stack IDs
- Conditions
uids:
- LOW_CAZADORSPALACE_ASCENSION_BUFF
- LOW_CAZADORSPALACE_SPAWNBUFFS
---

# Sinister Lord

**Sinister Lord**

- With the ritual complete Cazador has ascended. His [movement speed](../core-rules/resources.md) is permanently increased by 7 m (23 ft), his [Armour Class](../core-rules/armour-class.md) by 5, the damage of his attacks and spells increases by 7d10 [Necrotic](../core-rules/damage-types/necrotic.md), and he regains 100 [Hit Points](../core-rules/hit-points.md) per turn.

## Technical details

UID

`LOW_CAZADORSPALACE_ASCENSION_BUFF`

[Stack ID](../core-rules/conditions.md): `LOW_CAZADORSPALACE_SPAWNBUFFS`

[Loses duration](../core-rules/conditions.md): start of turn

[If already applied](../core-rules/conditions.md): replace current

[Stack priority](../core-rules/conditions.md): 8

## Grants:

- **[Fireball](../spells/level-3/fireball-cazador.md) (Action + Level 3 Spell Slot)**: Shoot a bright flame from your fingers that explodes upon contact, torching everything in the vicinity for 10d6 [Fire](../core-rules/damage-types/fire.md) damage.

## Notes

- Cazador ascends if no vampire spawn are dealt with by the start of Cazador's 4th turn.
- In order to ascend, all of the vampire spawn in Cazador's ritual die. This means that [Astarion](../creatures/astarion.md) permanently dies and cannot be revivified.
- When Cazador first enters this form, all his spell slots are replenished, while his [Legendary Resistance](legendary-resistance.md) charges are increased to 99.
- The granted [Fireball](../spells/level-3/fireball.md) spell deals 10d6 Fire damage, as though being cast at 5th level, despite being a 3rd-level spell.

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `LOW_CAZADORSPALACE_SPAWNBUFFS`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Ritual Sources](ritual-sources.md) | • For each ritual source, your movement increases by 1 m (3 ft), you receive 10 [temporary hit points](../core-rules/hit-points.md) and your attacks and spells deal an additional 1d10 [Necrotic](../core-rules/damage-types/necrotic.md) damage, after draining a vampire spawn's life force. |
| Sinister Lord | • With the ritual complete Cazador has ascended. His [movement speed](../core-rules/resources.md) is permanently increased by 7 m (23 ft), his [Armour Class](../core-rules/armour-class.md) by 5, the damage of his attacks and spells increases by 7d10 [Necrotic](../core-rules/damage-types/necrotic.md), and he regains 100 [Hit Points](../core-rules/hit-points.md) per turn. |
