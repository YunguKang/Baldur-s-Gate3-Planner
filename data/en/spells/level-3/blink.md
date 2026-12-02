---
id: blink
title_en: Blink
section: spells/level-3
source_url: https://bg3.wiki/wiki/Blink
source_revision: 328279
source_lastmod: '2026-11-28T13:24:19Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Transmutation spells
- Spells that can be transcribed
- Actions
- Bugs
uids:
- Shout_Blink
properties:
  Cost: Action + Level 3 Spell Slot
  Details: 'Range: Self'
---

# Blink

**Blink** is a [level 3 transmutation spell](https://bg3.wiki/wiki/Spells). It allows the spellcaster to travel to the Ethereal Plane, unassailable and unseen until they return.

## Description

At the end of your turn, roll a d20. On 11 or higher, you vanish into the Ethereal Plane. While there, you can't be harmed or seen in this world.

When you do vanish, your presence here is a representation of the location you'll come back to. You can choose to teleport it up to 6 m (20 ft).

Available only in combat.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 3 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Details**: Range: Self

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Shout_Blink`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Blink

**[Blink](https://bg3.wiki/wiki/Blink_(condition))**

Duration: 10 turns

- At the end of each turn, there is a chance the affected entity gets [Blinked to the Ethereal Plane](https://bg3.wiki/wiki/Blinked_to_the_Ethereal_Plane), where it can't be harmed, seen or affected.

- While in the [Ethereal Plane](https://forgottenrealms.fandom.com/wiki/Ethereal_Plane), the entity can't move or interact with anything in the world. It can only choose to teleport up to 6 m (20 ft). When combat ends, so does this effect.

## Condition: Blinked to the Ethereal Plane

**[Blinked to the Ethereal Plane](https://bg3.wiki/wiki/Blinked_to_the_Ethereal_Plane)**

Duration: Until end of combat

- Affected entity is in the [Ethereal Plane](https://forgottenrealms.fandom.com/wiki/Ethereal_Plane), where it can't be harmed, seen, or affected.
- While in the Ethereal Plane, the entity can't move or interact with anything in the world. It can choose to teleport up to 6 m (20 ft).
- At the end of each turn, there is a chance it reappears in the Material Plane. When combat ends, so does this effect.

## How to learn

Classes:

- Class level 5: [Sorcerer](https://bg3.wiki/wiki/Sorcerer), [Wizard](https://bg3.wiki/wiki/Wizard), [The Archfey](https://bg3.wiki/wiki/The_Archfey), and [The Hexblade](https://bg3.wiki/wiki/The_Hexblade)

Granted by items:

- [Ring of Blink](https://bg3.wiki/wiki/Ring_of_Blink) (Recharge: [Long rest](https://bg3.wiki/wiki/Long_rest))

Other ways to learn:

- [Wizards](https://bg3.wiki/wiki/Wizard) with a [Level 3 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots) can [transcribe](https://bg3.wiki/wiki/Transcribing_scrolls) a [Scroll of Blink](https://bg3.wiki/wiki/Scroll_of_Blink) to their spellbooks.

## Bugs

- Despite purposely ignoring the functor which breaks [Concentration](https://bg3.wiki/wiki/Concentration), a StatusGroup error still breaks Concentration when vanishing.
- When vanishing into the Ethereal Plane, equipped items are temporarily disabled. This causes item technical statuses that include `OnRemoveFunctors` (such as those used by [Markoheshkir](https://bg3.wiki/wiki/Markoheshkir)) to trigger, removing any effects provided by those items.
