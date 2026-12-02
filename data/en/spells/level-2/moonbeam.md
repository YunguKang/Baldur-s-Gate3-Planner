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

**Moonbeam** is a [level 2 evocation spell](../spells.md). It allows spellcasters to call down a beam of moonlight which deals Radiant damage to any creature that enters the beam or starts its turn there.

## Description

Call down a beam of light that damages any creatures that enters the beam or starts its turn in the light. You can use an [Action](../../core-rules/resources.md) to move the beam 18 m (60 ft).

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 2 Spell Slot](../spells.md)
- **Damage: 2~20**: 2d10 [Radiant](../../core-rules/damage-types/radiant.md) (Per turn)
- **Details**
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) (On Save: Targets still take half damage.)
  - Range: 18 m (60 ft)
  - AoE: 1 m (3 ft) Radius
  - Creates Area: Moonbeam
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

[Upcasting](../../core-rules/upcasting.md): When the spell is cast at 3rd level or higher, damage increases by 1d10 [Radiant](../../core-rules/damage-types/radiant.md) for each spell slot level above 2nd.

## Technical details

UID

`Target_Moonbeam`

Spell flags

CannotTargetItems, [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Grants:

- [Move Moonbeam](https://bg3.wiki/wiki/Move_Moonbeam)

## Area: Moonbeam

**[Moonbeam](https://bg3.wiki/wiki/Moonbeam_(area))**Duration: 10 turnsAoE: 1 m (3 ft) Radius Type: [Summoned](../../core-rules/areas.md) Condition: Moonbeam (aura) **[Moonbeam](https://bg3.wiki/wiki/Moonbeam_(aura))**[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) • Ghostly flames engulf any creature that enters this silvery light or starts its turn inside the light. They deal 2d10 [Radiant](../../core-rules/damage-types/radiant.md). On a successful save, targets still take half damage.

## How to learn

Classes:

- Class level 3: [Druid](../../classes/druid.md)
- Class level 5: [Oath of the Ancients](../../classes/subclasses/oath-of-the-ancients.md) (Oath Spell)

Granted by items:

- [Selûne's Spear of Night](../../equipment/weapons/selunes-spear-of-night.md) (Recharge: [Long rest](../../core-rules/resting.md))

Other ways to learn:

- There are no scrolls available for [wizards](../../classes/wizard.md) to [transcribe](../../core-rules/transcribing-scrolls.md) to their spellbooks. [Scroll of Moonbeam](https://bg3.wiki/wiki/Scroll_of_Moonbeam) has been entirely removed from the game.

## Notes

- The Moonbeam is considered a summoned entity, separate from the caster. This has the following implications:
  - Casting Moonbeam or [Move Moonbeam](https://bg3.wiki/wiki/Move_Moonbeam) does not break [Sanctuary](../level-1/sanctuary.md), even if damage is successfully dealt.
  - [Radiant Retort](https://bg3.wiki/wiki/Radiant_Retort) targets the beam itself, leaving the caster unharmed; as the Moonbeam does not actually have hit points, it will not be damaged either.
  - Passives like [Radiating Orb Gloves](https://bg3.wiki/wiki/Radiating_Orb_Gloves) and [Radiating Shockwave](../../features/passive/radiating-shockwave.md) are not triggered by Moonbeam.
- Since Patch 6, casting Moonbeam on a blighted area in the [Shadow-Cursed Lands](../../locations/shadow-cursed-lands.md) leads to the caster losing [Concentration](../../core-rules/concentration.md) over the spell and dispelling it, but damage is still done.
- [Move Moonbeam](https://bg3.wiki/wiki/Move_Moonbeam) is a "granted" spell. *Granted* spells are issued to the caster after casting the original, and can be recast without spending another spell slot as long as [Concentration](../../core-rules/concentration.md) is not broken. Granted spells such as this are not directly tied to the casters' repertoire of known spells (i.e., their spellbook icon in the game). Therefore, if a granted spell is cast when multiclassing, subsequent recasts (in this case, [Move Moonbeam](https://bg3.wiki/wiki/Move_Moonbeam)) use the spellcasting modifier of the most recently acquired spellcasting class rather than the spellcasting modifier that was used for the initial casting of Moonbeam. In this case, it may result in an unexpectedly low spell save DC.
- The incantation for Moonbeam is **Ex Textura**, Latin for *"From the weave"*.

## Bugs

- Despite being an Evocation spell, Moonbeam does not interact with [Sculpt Spells](../../features/passive/sculpt-spells.md).
