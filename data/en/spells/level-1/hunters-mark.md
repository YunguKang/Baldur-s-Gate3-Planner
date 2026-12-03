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

If the target dies before the spell ends, you can use [Reapply Hunter's Mark](reapply-hunters-mark.md) to mark a new creature.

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

[HasHighGroundRangeExtension](../technical/hashighgroundrangeextension-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsConcentration](../technical/isconcentration-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Grants:

- [Reapply Hunter's Mark](reapply-hunters-mark.md)

## Condition: Hunter's Mark Quarry

**[Hunter's Mark Quarry](../../conditions/hunters-mark-quarry.md)**

Duration: Until [long rest](../../core-rules/resting.md)

- Affected entity suffers an additional 1d6 [Weapon](../../equipment/weapons/weapons.md) damage if the spellcaster hits it with a weapon attack.

## Condition: Hunt Completed

**[Hunt Completed](../../conditions/hunt-completed.md)**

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

Used by creatures: [Charismatic Sentinel](../../creatures/charismatic-sentinel.md), [Gandrel](../../creatures/gandrel.md), [Dominica Arsetz](../../creatures/dominica-arsetz.md), [Drar](../../creatures/drar.md), [Ellyka](../../creatures/ellyka.md), [Fuffi Fuffers](../../creatures/fuffi-fuffers.md), [Geraldus](../../creatures/geraldus.md), [Grundril](../../creatures/grundril.md), [Holvik](../../creatures/holvik.md), [Kaldani](../../creatures/kaldani.md), [Lord Shattershield's Attendant](../../creatures/lord-shattershields-attendant.md), [Manus](../../creatures/manus.md), [Murmath](../../creatures/murmath.md), [Old Flake-Eyes](../../creatures/old-flake-eyes.md), [Rahir](../../creatures/rahir.md), and [Trynn](../../creatures/trynn.md)

## Notes

- [Beast companions](../../features/actions/rangers-companion.md) for [Beast Masters](../../classes/subclasses/beast-master.md) and [Gathered Swarm](../../classes/subclasses/swarmkeeper.md) for [Swarmkeepers](../../classes/subclasses/swarmkeeper.md) both have a passive feature, [Prey's Scent](../../features/passive/preys-scent.md) and [Prey's Scent (Swarmkeeper)](../../features/passive/preys-scent-swarmkeeper.md) respectively, which causes this spell to improve their damage as well when their Ranger casts it.
  - Otherwise, only the caster benefits from the extra weapon damage.
- The damage provided by this spell functions more like [Sneak Attack](../../disambiguation/sneak-attack-disambiguation.md) than spell damage; as such, it does not provoke effects that activate on spell damage such as [The Spellsparkler](../../equipment/weapons/the-spellsparkler.md).
- Unlike in *Dungeons & Dragons* 5th Edition, unarmed attacks in *Baldur's Gate 3* are not counted as "weapon attacks" and do not benefit from Hunter's Mark.
- The Latin incantations for Hunter's Mark are **Es Praedae Mei** (*"You are my prey"*) and **Mors Certa** (*"Certain death"*).
