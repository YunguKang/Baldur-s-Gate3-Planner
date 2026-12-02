---
id: danse-macabre
title_en: Danse Macabre
section: spells/level-5
source_url: https://bg3.wiki/wiki/Danse_Macabre
source_revision: 439295
source_lastmod: '2026-11-28T13:24:36Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells that last until long rest
- Spells
- Level 5 Spells
- Necromancy spells
- Actions
- Bugs
- Summoning actions
uids:
- Target_CursedTome_WakeTheDead
properties:
  Cost: Action
  Details:
  - 'Range: 9 m (30 ft)'
  - 'Recharge: Long rest'
---

# Danse Macabre

**Danse Macabre** is a [level 5 necromancy spell](../spells.md). It summons 4 uncontrollable [Ghouls](https://bg3.wiki/wiki/Ghoul_(Danse_Macabre)) to fight for the caster.

## Description

Create 4 ghouls that fight alongside you.*[See Notes]*

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - Range: 9 m (30 ft)
  - Recharge: [Long rest](../../core-rules/resting.md)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_CursedTome_WakeTheDead`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IgnorePreviouslyPickedEntities](https://bg3.wiki/wiki/IgnorePreviouslyPickedEntities_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Creature: Ghoul (Danse Macabre)

| [STR](../../core-rules/abilities/strength.md) **16** (+3) | [DEX](../../core-rules/abilities/dexterity.md) **17** (+3) | [CON](../../core-rules/abilities/constitution.md) **10** | [INT](../../core-rules/abilities/intelligence.md) **11** | [WIS](../../core-rules/abilities/wisdom.md) **10** | [CHA](../../core-rules/abilities/charisma.md) **8** (-1) |
|---|---|---|---|---|---|
| Duration | Duration | Duration | Until [long rest](../../core-rules/resting.md) | Until [long rest](../../core-rules/resting.md) | Until [long rest](../../core-rules/resting.md) |
| Hit Points | Hit Points | Hit Points | 20 | 20 | 20 |
| Armour Class | Armour Class | Armour Class | 17 | 17 | 17 |

- **[Claws](https://bg3.wiki/wiki/Claws_(Danse_Macabre)) (Action)**: Lash out with deadly claws and possibly [Paralyse](../../conditions/paralysed.md) the target.

- **[Death Burst](https://bg3.wiki/wiki/Death_Burst_(Ghoul))**: Explode and deal 6d6 [Necrotic](../../core-rules/damage-types/necrotic.md) to all creatures within 3 m (10 ft).

- **[Devour](https://bg3.wiki/wiki/Devour_(Animate_Dead_Ghoul)) (Action)**: Bite a knocked down, prone, or sleeping target, and deal 3d10 + Strength Modifier [Slashing](../../core-rules/damage-types/slashing.md) damage. Heal that many hit points.

## How to learn

Granted by items:

- [Necromancy of Thay](../../items/books/necromancy-of-thay.md)

## Notes

- This spell can only be acquired by completing the quest [Unlock the Ancient Tome](../../quests/unlock-the-ancient-tome.md), in [Act Three](../../quests/acts/act-three.md), which fully unlocks the secrets of the [Necromancy of Thay](../../items/books/necromancy-of-thay.md).
- The [Necromancy School](../../classes/subclasses/necromancy-school.md) features [Undead Thralls: Additional Undead](../../features/passive/undead-thralls-additional-undead.md) and [Undead Thralls: Better Summons](../../features/passive/undead-thralls-better-summons.md) apply to Danse Macabre. With these features, it can summon up to 5 ghouls each with more hit points and damage.
- Unlike [Animate Dead: Ghoul Pack](https://bg3.wiki/wiki/Animate_Dead:_Ghoul_Pack) (or other Animate Dead spells), this spell does not require corpses to cast.
- [Ghouls](https://bg3.wiki/wiki/Ghoul_(Danse_Macabre)) summoned by this spell:
  - Explode with a [Death Burst](https://bg3.wiki/wiki/Death_Burst_(Ghoul)) when killed, dealing [Necrotic](../../core-rules/damage-types/necrotic.md) area-of-effect damage. This can destroy other ghouls as a chain reaction and hurt nearby party members as well.
  - Are immune to [Demonspirit Madness](../../conditions/demonspirit-madness.md). This prevents them from being driven mad due to a failed Wisdom saving throw when the summoner wears [Abyss Beckoners](https://bg3.wiki/wiki/Abyss_Beckoners).
  - Cannot be controlled by the player. Each ghoul rolls initiative individually, meaning they can be split across different positions in the initiative order if their rolls differ or if other characters (both party members and enemies) land between them.
  - Act simultaneously only if their individual initiative rolls group them together contiguously without other turns intervening.
  - Can insert themselves between party members in the initiative order. This prevents turn-swapping between party members positioned before and after the ghouls (e.g., Player character / Gale / Ghoul / Shadowheart prevents Shadowheart from casting [Create Water](../level-1/create-water.md) before Gale). This is a potentially large downside to using Danse Macabre if the active party members do not typically go first (e.g., by means of high [dexterity](../../core-rules/abilities/dexterity.md) and / or the [Alert](../../feats/feats.md) feat).
  - Extend total combat round duration by introducing up to 5 additional game-controlled entities to the battlefield, though speed is increased somewhat if all the summoned ghouls happen to be grouped side by side.
  - Continue to attack a [Knocked Out](../../conditions/knocked-out.md) target for 0 damage and do not switch targets so long as the target remains knocked out.
- The incantation for Danse Macabre is **Surgē**, the Latin command *"Rise!"*

## Bugs

- The tooltip incorrectly states it costs a [Level 5 Spell Slot](../spells.md).
