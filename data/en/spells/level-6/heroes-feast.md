---
id: heroes-feast
title_en: Heroes' Feast
section: spells/level-6
source_url: https://bg3.wiki/wiki/Heroes'_Feast
source_revision: 413392
source_lastmod: '2026-11-28T13:24:18Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells that last until long rest
- Spells
- Level 6 Spells
- Conjuration spells
- Actions
- Item summoning actions
uids:
- Shout_HeroesFeast
properties:
  Cost: Action + Level 6 Spell Slot
  Details:
  - 'Range: Self'
  - 'AoE: 18 m (60 ft) Radius'
---

# Heroes' Feast

**Heroes' Feast** is a [level 6 conjuration spell](../spells.md). It allows spellcasters to summon a bountiful smorgasbord to bolster themselves and their allies and strengthen their resolve.

## Description

You and everyone around can't be [Poisoned](../../conditions/technical/poisoned-status-group.md), [Diseased](../../conditions/technical/diseased-status-group.md), or [Frightened (status group)](../../conditions/technical/frightened-status-group.md). Everyone's maximum [Hit Points](../../core-rules/hit-points.md) increases by 12, and they make [Wisdom](../../core-rules/abilities/wisdom.md) [Saving Throws](../../core-rules/saving-throws.md) with [Advantage](../../core-rules/advantage.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 6 Spell Slot](../spells.md)
- **Details**
  - Range: Self
  - AoE: 18 m (60 ft) Radius

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Shout_HeroesFeast`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), UnavailableInDialogs

## Item: Feast Supplies

**[Feast Supplies](https://bg3.wiki/wiki/Feast_Supplies)** (1x) – Duration: 10 turns

**Properties**

- [Miscellaneous](../../items/other/miscellaneous.md)
- Price: 22 gp
- Weight: 2.5 kg (5 lb)

## Condition: Thoroughly Stuffed

**[Thoroughly Stuffed](../../conditions/thoroughly-stuffed.md)**

Duration: Until [long rest](../../core-rules/resting.md)

- Immune to [Diseased](../../conditions/technical/diseased-status-group.md), [Poisoned](../../conditions/technical/poisoned-status-group.md), and [Frightened](../../conditions/technical/frightened-status-group.md)
- All [Wisdom](../../core-rules/abilities/wisdom.md) [Saving Throws](../../core-rules/saving-throws.md) are made with [Advantage](../../core-rules/advantage.md)
- Maximum [Hit Points](../../core-rules/hit-points.md) are increased by 12

## How to learn

Classes:

- Class level 11: [Cleric](../../classes/cleric.md) and [Druid](../../classes/druid.md)

## Notes

- Creates a temporary *Feast Supplies* container for 10 turns that contains 46-58 [Camp Supplies](../../items/consumables/camp-supplies.md) and 1 bottle of [Water](https://bg3.wiki/wiki/Water) from the [Heroes' Feast Table](https://bg3.wiki/wiki/Heroes'_Feast_Table). These items drop on the floor when the container expires.
- The buff from this spell disappears if the caster unprepares the spell.
- Heroes' Feast buffs all party members within range and line of sight, including familiars and summons, meaning that Heroes' Feast should generally be cast after any summons.
- The 12 HP from Heroes' Feast stacks with other separate bonuses to maximum hit points, such as [Aid](../level-2/aid.md).
- While this spell does not make affected creatures immune to [Poison](../../core-rules/damage-types/poison.md) damage in general, [Cloudkill](../level-5/cloudkill.md) deals its damage through the [Cloudkill](https://bg3.wiki/wiki/Cloudkill_(condition)) condition which falls under the [poisoned condition type](../../conditions/technical/poisoned-status-group.md). Heroes' Feast *does* make creatures immune to this condition, and thus Cloudkill as a whole.
- The incantation for Heroes' Feast is **Maior Et Fortior**, Latin for *"Bigger and stronger"*.
