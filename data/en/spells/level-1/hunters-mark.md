---
id: hunters-mark
title_en: Hunter's Mark
section: spells/level-1
source_url: https://bg3.wiki/wiki/Hunter's_Mark
source_revision: 380615
source_lastmod: '2026-11-28T13:22:03Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Divination spells
- Bonus actions
- Recastable spells
uids:
- Target_HuntersMark
properties:
  Cost: Bonus Action + Level 1 Spell Slot
  'Damage: 1~6': 1d6 Weapon (Per weapon attack)
  Details:
  - 'Range: 18 m (60 ft)'
  - Concentration
---

# Hunter's Mark

**Hunter's Mark** is a [level 1 divination spell](../spells.md). It allows spellcasters to mark a creature as their prey and deal additional [Weapon](../../equipment/weapons/weapons.md) damage to the targeted creature.

## Description

Mark a creature as your quarry to deal an additional 1d6 [Weapon](../../equipment/weapons/weapons.md) damage whenever you hit it with a weapon attack.

If the target dies before the spell ends, you can use [Reapply Hunter's Mark](https://bg3.wiki/wiki/Reapply_Hunter's_Mark) to mark a new creature.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md) + [Level 1 Spell Slot](../spells.md)
- **Damage: 1~6**: 1d6 [Weapon](../../equipment/weapons/weapons.md) (Per weapon attack)
- **Details**
  - Range: 18 m (60 ft)
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_HuntersMark`

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Grants:

- [Reapply Hunter's Mark](https://bg3.wiki/wiki/Reapply_Hunter's_Mark)

## Condition: Hunter's Mark Quarry

**[Hunter's Mark Quarry](../../conditions/hunters-mark-quarry.md)**

Duration: Until [long rest](../../core-rules/resting.md)

- Affected entity suffers an additional 1d6 [Weapon](../../equipment/weapons/weapons.md) damage if the spellcaster hits it with a weapon attack.

## Condition: Hunt Completed

**[Hunt Completed](https://bg3.wiki/wiki/Hunt_Completed)**

- Can use a bonus action to reapply Hunter's Mark to another target.

## How to learn

Classes:

- Class level 2: [Ranger](../../classes/ranger.md)
- Class level 3: [Oath of Vengeance](../../classes/subclasses/oath-of-vengeance.md)
- Class level 6: [College of Lore](../../classes/subclasses/college-of-lore.md) (via [Magical Secrets](../../features/other/magical-secrets.md))
- Class level 10: [Bard](../../classes/bard.md) (via [Magical Secrets](../../features/other/magical-secrets.md))

Granted by items:

- [Grymskull Helm](../../equipment/headwear/grymskull-helm.md) (Recharge: [Long rest](../../core-rules/resting.md))
- [Hunting Shortbow](../../equipment/weapons/hunting-shortbow.md) (Recharge: [Long rest](../../core-rules/resting.md))

Used by creatures: [Charismatic Sentinel](https://bg3.wiki/wiki/Charismatic_Sentinel), [Gandrel](../../creatures/gandrel.md), [Dominica Arsetz](https://bg3.wiki/wiki/Dominica_Arsetz), [Drar](https://bg3.wiki/wiki/Drar), [Ellyka](https://bg3.wiki/wiki/Ellyka), [Fuffi Fuffers](https://bg3.wiki/wiki/Fuffi_Fuffers), [Geraldus](../../creatures/geraldus.md), [Grundril](https://bg3.wiki/wiki/Grundril), [Holvik](https://bg3.wiki/wiki/Holvik), [Kaldani](https://bg3.wiki/wiki/Kaldani), [Lord Shattershield's Attendant](https://bg3.wiki/wiki/Lord_Shattershield's_Attendant), [Manus](https://bg3.wiki/wiki/Manus), [Murmath](https://bg3.wiki/wiki/Murmath), [Old Flake-Eyes](https://bg3.wiki/wiki/Old_Flake-Eyes), [Rahir](https://bg3.wiki/wiki/Rahir), and [Trynn](https://bg3.wiki/wiki/Trynn)

## Notes

- [Beast companions](../../features/actions/rangers-companion.md) for [Beast Masters](../../classes/subclasses/beast-master.md) and [Gathered Swarm](../../classes/subclasses/swarmkeeper.md) for [Swarmkeepers](../../classes/subclasses/swarmkeeper.md) both have a passive feature, [Prey's Scent](../../features/passive/preys-scent.md) and [Prey's Scent (Swarmkeeper)](../../features/passive/preys-scent-swarmkeeper.md) respectively, which causes this spell to improve their damage as well when their Ranger casts it.
  - Otherwise, only the caster benefits from the extra weapon damage.
- The damage provided by this spell functions more like [Sneak Attack](../../disambiguation/sneak-attack-disambiguation.md) than spell damage; as such, it does not provoke effects that activate on spell damage such as [The Spellsparkler](../../equipment/weapons/the-spellsparkler.md).
- Unlike in *Dungeons & Dragons* 5th Edition, unarmed attacks in *Baldur's Gate 3* are not counted as "weapon attacks" and do not benefit from Hunter's Mark.
- The Latin incantations for Hunter's Mark are **Es Praedae Mei** (*"You are my prey"*) and **Mors Certa** (*"Certain death"*).
