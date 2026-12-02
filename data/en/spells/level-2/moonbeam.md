---
id: moonbeam
title_en: Moonbeam
section: spells/level-2
source_url: https://bg3.wiki/wiki/Moonbeam
source_revision: 421069
source_lastmod: '2026-11-28T13:23:16Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Evocation spells
- Spells that gain benefits at higher levels
- Constitution saving throws
- Actions
- Sources of Radiant damage
- Bugs
- Recastable spells
uids:
- Target_Moonbeam
properties:
  Cost: Action + Level 2 Spell Slot
  'Damage: 2~20': 2d10 Radiant (Per turn)
  Details:
  - 'CON Save (On Save: Targets still take half damage.)'
  - 'Range: 18 m (60 ft)'
  - 'AoE: 1 m (3 ft) Radius'
  - 'Creates Area: Moonbeam'
  - Concentration
---

# Moonbeam

**Moonbeam** is a [level 2 evocation spell](https://bg3.wiki/wiki/Spells). It allows spellcasters to call down a beam of moonlight which deals Radiant damage to any creature that enters the beam or starts its turn there.

## Description

Call down a beam of light that damages any creatures that enters the beam or starts its turn in the light. You can use an [Action](https://bg3.wiki/wiki/Action) to move the beam 18 m (60 ft).

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 2 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Damage: 2~20**: 2d10 [Radiant](https://bg3.wiki/wiki/Radiant) (Per turn)
- **Details**
  - [CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) (On Save: Targets still take half damage.)
  - Range: 18 m (60 ft)
  - AoE: 1 m (3 ft) Radius
  - Creates Area: Moonbeam
  - [Concentration](https://bg3.wiki/wiki/Concentration)

## At higher levels

[Upcasting](https://bg3.wiki/wiki/Upcasting): When the spell is cast at 3rd level or higher, damage increases by 1d10 [Radiant](https://bg3.wiki/wiki/Radiant) for each spell slot level above 2nd.

## Technical details

UID

`Target_Moonbeam`

Spell flags

CannotTargetItems, [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Grants:

- [Move Moonbeam](https://bg3.wiki/wiki/Move_Moonbeam)

## Area: Moonbeam

**[Moonbeam](https://bg3.wiki/wiki/Moonbeam_(area))**Duration: 10 turnsAoE: 1 m (3 ft) Radius Type: [Summoned](https://bg3.wiki/wiki/Area#Summoned) Condition: Moonbeam (aura) **[Moonbeam](https://bg3.wiki/wiki/Moonbeam_(aura))**[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC)) • Ghostly flames engulf any creature that enters this silvery light or starts its turn inside the light. They deal 2d10 [Radiant](https://bg3.wiki/wiki/Radiant). On a successful save, targets still take half damage.

## How to learn

Classes:

- Class level 3: [Druid](https://bg3.wiki/wiki/Druid)
- Class level 5: [Oath of the Ancients](https://bg3.wiki/wiki/Oath_of_the_Ancients) (Oath Spell)

Granted by items:

- [Selûne's Spear of Night](https://bg3.wiki/wiki/Sel%C3%BBne%27s_Spear_of_Night) (Recharge: [Long rest](https://bg3.wiki/wiki/Long_rest))

Other ways to learn:

- There are no scrolls available for [wizards](https://bg3.wiki/wiki/Wizard) to [transcribe](https://bg3.wiki/wiki/Transcribing_scrolls) to their spellbooks. [Scroll of Moonbeam](https://bg3.wiki/wiki/Scroll_of_Moonbeam) has been entirely removed from the game.

## Notes

- The Moonbeam is considered a summoned entity, separate from the caster. This has the following implications:
  - Casting Moonbeam or [Move Moonbeam](https://bg3.wiki/wiki/Move_Moonbeam) does not break [Sanctuary](https://bg3.wiki/wiki/Sanctuary), even if damage is successfully dealt.
  - [Radiant Retort](https://bg3.wiki/wiki/Radiant_Retort) targets the beam itself, leaving the caster unharmed; as the Moonbeam does not actually have hit points, it will not be damaged either.
  - Passives like [Radiating Orb Gloves](https://bg3.wiki/wiki/Radiating_Orb_Gloves) and [Radiating Shockwave](https://bg3.wiki/wiki/Radiating_Shockwave) are not triggered by Moonbeam.
- Since Patch 6, casting Moonbeam on a blighted area in the [Shadow-Cursed Lands](https://bg3.wiki/wiki/Shadow-Cursed_Lands) leads to the caster losing [Concentration](https://bg3.wiki/wiki/Concentration) over the spell and dispelling it, but damage is still done.
- [Move Moonbeam](https://bg3.wiki/wiki/Move_Moonbeam) is a "granted" spell. *Granted* spells are issued to the caster after casting the original, and can be recast without spending another spell slot as long as [Concentration](https://bg3.wiki/wiki/Concentration) is not broken. Granted spells such as this are not directly tied to the casters' repertoire of known spells (i.e., their spellbook icon in the game). Therefore, if a granted spell is cast when multiclassing, subsequent recasts (in this case, [Move Moonbeam](https://bg3.wiki/wiki/Move_Moonbeam)) use the spellcasting modifier of the most recently acquired spellcasting class rather than the spellcasting modifier that was used for the initial casting of Moonbeam. In this case, it may result in an unexpectedly low spell save DC.
- The incantation for Moonbeam is **Ex Textura**, Latin for *"From the weave"*.

## Bugs

- Despite being an Evocation spell, Moonbeam does not interact with [Sculpt Spells](https://bg3.wiki/wiki/Sculpt_Spells).
