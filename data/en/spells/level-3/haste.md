---
id: haste
title_en: Haste
section: spells/level-3
source_url: https://bg3.wiki/wiki/Haste
source_revision: 377239
source_lastmod: '2026-11-28T13:23:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Transmutation spells
- Spells that can be transcribed
- Actions
uids:
- Target_Haste
properties:
  Cost: Action + Level 3 Spell Slot
  Details:
  - 'Range: 9 m (30 ft)'
  - Concentration
---

# Haste

**Haste** is a [level 3 transmutation spell](../spells.md). It allows spellcasters to allow their allies to become [Hastened](../../conditions/hastened-condition.md).

## Description

Target yourself or an ally to become [Hastened](../../conditions/hastened-condition.md). The creature has a +2 bonus to [Armour Class](../../core-rules/armour-class.md), [Advantage](../../core-rules/advantage.md) on [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md), its [Movement Speed](../../core-rules/resources.md) is doubled, and can take one additional [Action](../../core-rules/resources.md) per turn.

When the condition ends, the creature becomes [Lethargic](../../conditions/lethargic.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 3 Spell Slot](../spells.md)
- **Details**
  - Range: 9 m (30 ft)
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_Haste`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Hastened

**[Hastened](../../conditions/hastened-condition.md)**

Duration: 10 turns

- Creature has a +2 bonus to [Armour Class](../../core-rules/armour-class.md), [Advantage](../../core-rules/advantage.md) on [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md), its [Movement Speed](../../core-rules/resources.md) increases by 9 m (30 ft),*[[See: Bugs](../../conditions/hastened-condition.md)]* and it can take one additional [Action](../../core-rules/resources.md) per turn.
- When the condition ends, the creature becomes [Lethargic](../../conditions/lethargic.md).

## Condition: Lethargic

**[Lethargic](../../conditions/lethargic.md)**

Duration: 1 turn

- Consumed by exhaustion in the aftermath of Haste.
- Can't [move](../../core-rules/resources.md) or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md).

## How to learn

Classes:

- Class level 5: [Sorcerer](../../classes/sorcerer.md), [Wizard](../../classes/wizard.md), [Circle of the Land](../../classes/subclasses/circle-of-the-land.md) (Arctic or Grassland), and [Warlock](../../classes/warlock.md) (via [Pact of the Tome](../../features/passive/pact-of-the-tome.md) once per long rest)
- Class level 6: [College of Lore](../../classes/subclasses/college-of-lore.md) (via [Magical Secrets](../../features/other/magical-secrets.md))
- Class level 9: [Oath of Vengeance](../../classes/subclasses/oath-of-vengeance.md)
- Class level 10: [Bard](../../classes/bard.md) (via [Magical Secrets](../../features/other/magical-secrets.md))

Granted by items:

- [Darkfire Shortbow](../../equipment/weapons/darkfire-shortbow.md) (Recharge: [Long rest](../../core-rules/resting.md))

Other ways to learn:

- [Wizards](../../classes/wizard.md) with a [Level 3 Spell Slot](../spells.md) can [transcribe](../../core-rules/transcribing-scrolls.md) a [Scroll of Haste](https://bg3.wiki/wiki/Scroll_of_Haste) to their spellbooks.

## Notes

- If a creature casts Haste on themselves and then casts another [Concentration](../../core-rules/concentration.md) spell, they immediately gain the [Lethargic](../../conditions/lethargic.md) condition and the new spell ends, resulting in the loss of the spell slot or scroll used.
- Casting Haste on an already [Hastened](../../conditions/hastened-condition.md) creature immediately ends their turn, as they become Lethargic, but the duration of Haste on the creature is refreshed. If the caster and the target are on the same turn in initiative, this can be used to "chain" casts of Haste on a creature while delaying the negative effects of Lethargic by casting Haste on the creature after they finish their turn, but before actually pressing "End Turn".
- [Gontr Mael](../../equipment/weapons/gontr-mael.md) grants [Celestial Haste](celestial-haste.md), a variant of this spell which only lasts 5 turns but does not trigger Lethargic when it ends. Recharge: [Long rest](../../core-rules/resting.md)
- While the description of Haste states that it doubles the target's movement speed, it only adds 9 m (30 ft) to their total.
- The granted extra Action is significantly stronger than the one given by the D&D 5e version of the spell; in the tabletop game, that Action can instead only be used to take the [Dash](../../features/actions/dash.md), [Disengage](../../features/actions/disengage.md), or Use an Object actions, or to make a single weapon attack.
  - [Honour mode](../../core-rules/difficulty.md) largely returns the granted extra Action to tabletop functionality.
- The incantation for Haste is *Provolo*, Latin for "Fly forth" or "Rush out".
