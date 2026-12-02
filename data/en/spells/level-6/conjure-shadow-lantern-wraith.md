---
id: conjure-shadow-lantern-wraith
title_en: Conjure Shadow Lantern Wraith
section: spells/level-6
source_url: https://bg3.wiki/wiki/Conjure_Shadow_Lantern_Wraith
source_revision: 389858
source_lastmod: '2026-11-28T13:24:51Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells that last until long rest
- Spells
- Level 6 Spells
- Necromancy spells
- Actions
- Bugs
- Summoning actions
uids:
- Target_ORI_Gale_ShadowSummon
properties:
  Cost: Action
  Details: 'Range: 3 m (10 ft)'
---

# Conjure Shadow Lantern Wraith

**Conjure Shadow Lantern Wraith** is a [level 6 necromancy spell](../spells.md). Summon a [Shadow](../../races/shadow.md) to fight by your side.

## Description

Pull an undead creature from the depths of the Shadow Lantern's depraved magic to join your side in combat.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**: Range: 3 m (10 ft)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_ORI_Gale_ShadowSummon`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag))

## Creature: Shadow

| [STR](../../core-rules/abilities/strength.md) **6** (-2) | [DEX](../../core-rules/abilities/dexterity.md) **16** (+3) | [CON](../../core-rules/abilities/constitution.md) **13** (+1) | [INT](../../core-rules/abilities/intelligence.md) **6** (-2) | [WIS](../../core-rules/abilities/wisdom.md) **10** | [CHA](../../core-rules/abilities/charisma.md) **8** (-1) |
|---|---|---|---|---|---|
| Duration | Duration | Duration | Until [long rest](../../core-rules/resting.md) | Until [long rest](../../core-rules/resting.md) | Until [long rest](../../core-rules/resting.md) |
| Hit Points | Hit Points | Hit Points | 24 | 24 | 24 |
| Armour Class | Armour Class | Armour Class | 13 | 13 | 13 |
| Movement Speed | Movement Speed | Movement Speed | 10 m (33 ft) | 10 m (33 ft) | 10 m (33 ft) |

- **[Necrotic Claws](https://bg3.wiki/wiki/Necrotic_Claws_(Shadow)) (Action)**: Lash out with cursed claws.

- **[Strength Drain](https://bg3.wiki/wiki/Strength_Drain) (Action)**: Claw a foe's heart and possibly leech its [Strength](../../core-rules/abilities/strength.md) by 3. The target dies if its Strength is reduced to 0.

## How to learn

Granted by items:

- [Shadow Lantern](../../equipment/weapons/shadow-lantern.md) (Recharge: [Long rest](../../core-rules/resting.md))

## Bugs

- The ingame tooltip states "The target must be a Medium or Small corpse", but a corpse is not required; the spell conjures a creature from within the lantern.
- Despite this spell's name, the creature summoned is a [Shadow](../../creatures/shadow-creature.md), not the more powerful [Wraith](https://bg3.wiki/wiki/Wraith_(creature)). It is unable to climb surfaces such as ladders and knotted roots, and is unable to [Jump](../../features/actions/jump.md), [Fly](../../features/actions/fly-class-action.md), or [Warp](https://bg3.wiki/wiki/Elemental_Warp), meaning it may be unable to follow the party to certain areas. Regrouping is possible by entering a new area or using [Waypoints](https://bg3.wiki/wiki/Ancient_Sigil_Circle).
