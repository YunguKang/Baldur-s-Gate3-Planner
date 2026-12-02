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

**Danse Macabre** is a [level 5 necromancy spell](https://bg3.wiki/wiki/Spells). It summons 4 uncontrollable [Ghouls](https://bg3.wiki/wiki/Ghoul_(Danse_Macabre)) to fight for the caster.

## Description

Create 4 ghouls that fight alongside you.*[See Notes]*

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Details**
  - Range: 9 m (30 ft)
  - Recharge: [Long rest](https://bg3.wiki/wiki/Long_rest)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_CursedTome_WakeTheDead`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IgnorePreviouslyPickedEntities](https://bg3.wiki/wiki/IgnorePreviouslyPickedEntities_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Creature: Ghoul (Danse Macabre)

| [STR](https://bg3.wiki/wiki/Strength) **16** (+3) | [DEX](https://bg3.wiki/wiki/Dexterity) **17** (+3) | [CON](https://bg3.wiki/wiki/Constitution) **10** | [INT](https://bg3.wiki/wiki/Intelligence) **11** | [WIS](https://bg3.wiki/wiki/Wisdom) **10** | [CHA](https://bg3.wiki/wiki/Charisma) **8** (-1) |
|---|---|---|---|---|---|
| Duration | Duration | Duration | Until [long rest](https://bg3.wiki/wiki/Long_rest) | Until [long rest](https://bg3.wiki/wiki/Long_rest) | Until [long rest](https://bg3.wiki/wiki/Long_rest) |
| Hit Points | Hit Points | Hit Points | 20 | 20 | 20 |
| Armour Class | Armour Class | Armour Class | 17 | 17 | 17 |

- **[Claws](https://bg3.wiki/wiki/Claws_(Danse_Macabre)) (Action)**: Lash out with deadly claws and possibly [Paralyse](https://bg3.wiki/wiki/Paralysed_(Condition)) the target.

- **[Death Burst](https://bg3.wiki/wiki/Death_Burst_(Ghoul))**: Explode and deal 6d6 [Necrotic](https://bg3.wiki/wiki/Necrotic) to all creatures within 3 m (10 ft).

- **[Devour](https://bg3.wiki/wiki/Devour_(Animate_Dead_Ghoul)) (Action)**: Bite a knocked down, prone, or sleeping target, and deal 3d10 + Strength Modifier [Slashing](https://bg3.wiki/wiki/Slashing) damage. Heal that many hit points.

## How to learn

Granted by items:

- [Necromancy of Thay](https://bg3.wiki/wiki/Necromancy_of_Thay)

## Notes

- This spell can only be acquired by completing the quest [Unlock the Ancient Tome](https://bg3.wiki/wiki/Unlock_the_Ancient_Tome), in [Act Three](https://bg3.wiki/wiki/Act_Three), which fully unlocks the secrets of the [Necromancy of Thay](https://bg3.wiki/wiki/Necromancy_of_Thay).
- The [Necromancy School](https://bg3.wiki/wiki/Necromancy_School) features [Undead Thralls: Additional Undead](https://bg3.wiki/wiki/Undead_Thralls:_Additional_Undead) and [Undead Thralls: Better Summons](https://bg3.wiki/wiki/Undead_Thralls:_Better_Summons) apply to Danse Macabre. With these features, it can summon up to 5 ghouls each with more hit points and damage.
- Unlike [Animate Dead: Ghoul Pack](https://bg3.wiki/wiki/Animate_Dead:_Ghoul_Pack) (or other Animate Dead spells), this spell does not require corpses to cast.
- [Ghouls](https://bg3.wiki/wiki/Ghoul_(Danse_Macabre)) summoned by this spell:
  - Explode with a [Death Burst](https://bg3.wiki/wiki/Death_Burst_(Ghoul)) when killed, dealing [Necrotic](https://bg3.wiki/wiki/Necrotic) area-of-effect damage. This can destroy other ghouls as a chain reaction and hurt nearby party members as well.
  - Are immune to [Demonspirit Madness](https://bg3.wiki/wiki/Demonspirit_Madness). This prevents them from being driven mad due to a failed Wisdom saving throw when the summoner wears [Abyss Beckoners](https://bg3.wiki/wiki/Abyss_Beckoners).
  - Cannot be controlled by the player. Each ghoul rolls initiative individually, meaning they can be split across different positions in the initiative order if their rolls differ or if other characters (both party members and enemies) land between them.
  - Act simultaneously only if their individual initiative rolls group them together contiguously without other turns intervening.
  - Can insert themselves between party members in the initiative order. This prevents turn-swapping between party members positioned before and after the ghouls (e.g., Player character / Gale / Ghoul / Shadowheart prevents Shadowheart from casting [Create Water](https://bg3.wiki/wiki/Create_Water) before Gale). This is a potentially large downside to using Danse Macabre if the active party members do not typically go first (e.g., by means of high [dexterity](https://bg3.wiki/wiki/Dexterity) and / or the [Alert](https://bg3.wiki/wiki/Alert_(feat)) feat).
  - Extend total combat round duration by introducing up to 5 additional game-controlled entities to the battlefield, though speed is increased somewhat if all the summoned ghouls happen to be grouped side by side.
  - Continue to attack a [Knocked Out](https://bg3.wiki/wiki/Knocked_Out) target for 0 damage and do not switch targets so long as the target remains knocked out.
- The incantation for Danse Macabre is **Surgē**, the Latin command *"Rise!"*

## Bugs

- The tooltip incorrectly states it costs a [Level 5 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots).
