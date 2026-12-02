---
id: staff-of-cherished-necromancy
title_en: Staff of Cherished Necromancy
section: equipment/weapons
source_url: https://bg3.wiki/wiki/Staff_of_Cherished_Necromancy
source_revision: 423534
source_lastmod: '2026-11-28T06:52:18Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Equipment
- Weapons
- Melee weapons
- Simple weapons
- Quarterstaves
- Very rare items
- Sources of Bludgeoning damage
- Sources of Necrotic damage
- Necrotic set
uids:
- MAG_GreaterNecromancy_Staff
- ecb02247-a407-445e-8046-856133d198bf
- MAG_GreaterNecromancy_Staff
properties:
  One-handed damage: 1d6 + 2 (3~8) + Strength modifier Bludgeoning
  Two-handed damage: 1d8 + 2 (3~10) + Strength modifier Bludgeoning
  Extra damage: 1d4 (1~4) Necrotic
  Details:
  - Quarterstaves
  - 'Rarity: Very rare'
  - 'Enchantment: + 2'
  - Versatile
  - Dippable
  - 'Melee: 1.5 m (5 ft)'
  - 'Weight: 1.8 kg (3.6 lb)'
  - 'Price: 480 gp'
  - UID MAG_GreaterNecromancy_Staff UUID ecb02247-a407-445e-8046-856133d198bf Stats MAG_GreaterNecromancy_Staff
---

# Staff of Cherished Necromancy

Staff of Cherished Necromancy is a very rare +2 [Quarterstaff](../other/quarterstaves.md) which greatly enhances [Necromancy](../../lists/necromancy.md) spells and can use a dead creature's essence to cast a Necromancy spell without costing a [spell slot](../../spells/spells.md).

Unlike their father, Thibault, Cherish Hollow was not afraid of zombies. Cherish was afraid of sharks, liquorice, wallpaper, Netherese artifacts, hats (large), the outdoors, the indoors, hats (small), and milk pails. Zombies were a bloody picnic.

## Properties

- **One-handed damage**: 1d6 + 2 (3~8) + [Strength modifier](../../core-rules/damage.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Two-handed damage**: 1d8 + 2 (3~10) + [Strength modifier](../../core-rules/damage.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Extra damage**: 1d4 (1~4) [Necrotic](../../core-rules/damage-types/necrotic.md)
- **Details**
  - [Quarterstaves](../other/quarterstaves.md)
  - Rarity: Very rare
  - Enchantment: **+ 2**
  - [Versatile](../weapon-properties/versatile.md)
  - [Dippable](../../features/actions/dip.md)
  - Melee: 1.5 m (5 ft)
  - Weight: 1.8 kg (3.6 lb)
  - Price: 480 gp
  - UID `MAG_GreaterNecromancy_Staff` UUID `ecb02247-a407-445e-8046-856133d198bf` Stats `MAG_GreaterNecromancy_Staff`

### Special

**The holder of this item gains:**

- **[Heightened Necromancy](../../features/passive/heightened-necromancy.md)**: Creatures have [Disadvantage](../../core-rules/advantage.md) on [Saving Throws](../../core-rules/saving-throws.md) against your [necromancy spells](../../lists/necromancy.md).

- **[Life Essence Harvest](../../features/passive/life-essence-harvest.md)**: When the wielder kills a hostile creature with a spell, they greedily absorb its energy and gain [Life Essence](../../conditions/life-essence.md) until their next Long Rest.

### Weapon actions

*If you have [proficiency](../../core-rules/proficiency.md), equip in **main hand** to gain:*

- **[Topple](../../features/actions/topple.md) (Action)**: Swipe at a creature to knock it [Prone](../../conditions/prone.md). (Recharge: [Short rest](../../core-rules/resting.md).)

## Where to find

- [Philgrave's Mansion](https://bg3.wiki/wiki/Philgrave's_Mansion) X: 14 Y: -160: Carried by [Mystic Carrion](../../creatures/mystic-carrion.md)

## Notes

*Notes included from [Heightened Necromancy](../../features/passive/heightened-necromancy.md):*

- Any Necromancy spell that has a saving throw benefits from Heightened Necromancy. These are:
  - [Bursting Sinew](../../spells/level-0/bursting-sinew.md)
  - [Toll the Dead](../../spells/level-0/toll-the-dead.md)
  - [Ray of Sickness](../../spells/level-1/ray-of-sickness.md)
  - [Blindness](../../spells/level-2/blindness.md)
  - [Ethel's Ray of Sickness](https://bg3.wiki/wiki/Ethel's_Ray_of_Sickness)
  - [Bestow Curse](../../spells/level-3/bestow-curse.md)
  - [Paralyzing Ray](../../spells/level-3/paralyzing-ray.md)
  - [Ray of Fear](../../spells/level-3/ray-of-fear.md)
  - [Wounding Ray](../../spells/level-3/wounding-ray.md)
  - [Beckoning Darkness](../../spells/level-4/beckoning-darkness.md)
  - [Blight](../../spells/level-4/blight.md)
  - [Dethrone](../../spells/level-5/dethrone.md)
  - [Circle of Death](../../spells/level-6/circle-of-death.md)
  - [Eyebite](../../spells/level-6/eyebite.md)
  - [Harm](../../spells/level-6/harm.md)

*Notes included from [Life Essence Harvest](../../features/passive/life-essence-harvest.md):*

- Life Essence Harvest has no cooldown and can be triggered without limit.
- Killing a creature with a spell granted from [Life Essence](../../conditions/life-essence.md) does not provide a new charge of [Life Essence](../../conditions/life-essence.md).
- Indirect spell damage from sources like [Spirit Guardians](../../spells/level-3/spirit-guardians.md) does not provide a charge of [Life Essence](../../conditions/life-essence.md) when killing a hostile creature.
- Per the `GreaterNecromancySpellFilter()` script in `Mods/Shared/Scripts/thoth/helpers/CommonConditions.khn`, this effect is intended to allow the casting of an extra Necromancy spell only if the spell level is equal to or lower than the number of Life Essence turns the wielder has. However, this restriction is currently non-functional, and any level of Necromancy spell can be cast using the effect. Though none of the tooltips explicitly mention this functionality, Life Essence displays the number of turns the wielder has on its tooltip.

## Bugs

*Bugs included from [Life Essence Harvest](../../features/passive/life-essence-harvest.md):*

- Casting a Necromancy cantrip consumes the Life Essence Harvest charge, even though the character's cast bar does not highlight the cantrip to indicate it will use the effect.
