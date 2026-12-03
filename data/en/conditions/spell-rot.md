---
id: spell-rot
title_en: Spell Rot
section: conditions
source_url: https://bg3.wiki/wiki/Spell_Rot
source_revision: 449335
source_lastmod: '2026-11-28T13:54:59Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack priority (temp)
- No status properties (temp)
- Has status groups
- Has stack type
- Conditions
uids:
- LOW_ANCIENTLAIR_CURSE
- LOW_ANCIENTLAIR_CURSE_HARDCORE
- LOW_ANCIENTLAIR_CURSE
---

# Spell Rot

**Spell Rot**

- Unless you are [Undead](../races/undead.md), each time you cast a spell you receive 2d6 [Necrotic](../core-rules/damage-types/necrotic.md) (3d6 [Necrotic](../core-rules/damage-types/necrotic.md) on [Tactician](../core-rules/difficulty.md) and above) damage per spell level.

[Cursed](technical/cursed-status-group.md)

## Technical details

UIDs

`LOW_ANCIENTLAIR_CURSE`

`LOW_ANCIENTLAIR_CURSE_HARDCORE`

Tactician version

[Stack ID](../core-rules/conditions.md): `LOW_ANCIENTLAIR_CURSE`

[Status groups](../core-rules/status-groups.md): [SG_Cursed](https://bg3.wiki/wiki/SG_Cursed)

[If already applied](../core-rules/conditions.md): replace current

## Condition: Spell Rot Necrosis

**[Spell Rot Necrosis](spell-rot-necrosis.md)**

Duration: 1 turn

- You received 2d6 [Necrotic](../core-rules/damage-types/necrotic.md) (2d6 [Necrotic](../core-rules/damage-types/necrotic.md) on [Tactician](../core-rules/difficulty.md) and above) per level for casting a spell while you have Spell Rot.

## Sources of Spell Rot

- Affects characters while they are in the [Ancient Lair](../locations/ancient-lair.md).

## Notes

- Removed automatically on exiting the [Ancient Lair](../locations/ancient-lair.md) through the passageway. Fast traveling to another area before leaving the Lair does not remove this condition.
- [Remove Curse](../spells/level-3/remove-curse.md) removes this condition – if it self cast, the caster takes (final) damage on casting
- [Astarion](../creatures/astarion.md) – although Astarion is not generally considered Undead with respect to most effects, this appears to be an exception – and [Jaheira](../creatures/jaheira.md) (if she is wearing [Khalid's Gift](../equipment/amulets/khalids-gift.md)) are immune to this condition.
- Cantrips and spells that use class resources (such as [Radiance of the Dawn](../features/actions/radiance-of-the-dawn.md)) do not trigger the damage, as they inherently do not have levels.
- [Shield](../spells/level-1/shield-spell.md) does not trigger damage.
- Abilities that the player may not expect to trigger damage, but still do include:
  - [Luminous Arrow](../spells/level-1/luminous-arrow.md) from [Circle of the Stars](../classes/subclasses/circle-of-the-stars.md) [Druid](../classes/druid.md), which counts as a level 1 spell
  - [Divine Smite](../features/actions/divine-smite.md), which triggers the damage even if the associated attack misses
  - Spells cast for free thanks to features like [Arcane Battery](../features/passive/arcane-battery.md)
