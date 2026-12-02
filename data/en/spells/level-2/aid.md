---
id: aid
title_en: Aid
section: spells/level-2
source_url: https://bg3.wiki/wiki/Aid
source_revision: 405266
source_lastmod: '2026-11-28T13:23:15Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells that last until long rest
- Spells
- Level 2 Spells
- Abjuration spells
- Spells that gain benefits at higher levels
- Actions
uids:
- Shout_Aid
properties:
  Cost: Action + Level 2 Spell Slot
  Details:
  - 'Range: Self'
  - 'AoE: 9 m (30 ft) Radius'
---

# Aid

**Aid** is a [level 2 abjuration spell](../spells.md). It allows spellcasters to heal and embolden their allies and themselves with resolve. Affected creatures have their maximum [Hit Points](../../core-rules/hit-points.md) increased for the duration of the spell.

## Description

Bolster your allies with toughness and resolve to heal and increase their [Hit Points](../../core-rules/hit-points.md) maximum.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 2 Spell Slot](../spells.md)
- **Details**
  - Range: Self
  - AoE: 9 m (30 ft) Radius

## At higher levels

[Upcasting](../../core-rules/upcasting.md): Casting this spell at a higher level increases the target's maximum health by an additional 5 [Hit Points](../../core-rules/hit-points.md) for each spell slot level above 2nd.

## Technical details

UID

`Shout_Aid`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Aid

**[Aid](../../conditions/aid-condition.md)**

Duration: Until [long rest](../../core-rules/resting.md)

- Hit point maximum increased by 5 [Hit Points](../../core-rules/hit-points.md).
- Hit point maximum increases by a further 5 [Hit Points](../../core-rules/hit-points.md) for every [Spell Slot Level](../spells.md) above 2 used.

## How to learn

Classes:

- Class level 3: [Cleric](../../classes/cleric.md) and [Life Domain](../../classes/subclasses/life-domain.md) (Domain Spell)
- Class level 5: [Paladin](../../classes/paladin.md)

Other ways to learn:

- [Wizards](../../classes/wizard.md) *cannot* [transcribe](../../core-rules/transcribing-scrolls.md) a [Scroll of Aid](https://bg3.wiki/wiki/Scroll_of_Aid) to their spellbooks.

## Notes

- Downed allies return back to the fight and heal an additional 1 hit point.
- The [Aid](../../conditions/aid-condition.md) condition remains even if the caster is removed from the party.
  - In addition, because Aid lasts until a [Long Rest](../../core-rules/resting.md), a companion or [Hireling](../../core-rules/hirelings.md) at camp can apply an upcasted version of this spell on those who are intended to be in the active party before it heads out. Grouping the party near the camp caster – using [Disguise Self](../level-1/disguise-self.md) to keep companions from wandering back to their tents – ensures all active party members receive the maximum hit point bonus without expending one of their high-level spell slots.
- The increase to maximum hit points from this spell is distinct from [temporary hit points](../../core-rules/hit-points.md). Specifically, these hit points can be replenished with normal healing while temporary hit points cannot. Aid *can* stack with any single source of temporary hit points while sources of temporary hit points *cannot* stack with each other.
  - Furthermore, this spell's bonus to maximum hit points stacks with those from other distinct and separate sources, such as [Heroes' Feast](../level-6/heroes-feast.md).
- Alternate versions granted by items:
  - [Khalid's Gift: Aid](../level-3/khalids-gift-aid.md) from [Khalid's Gift](../../equipment/amulets/khalids-gift.md) and equivalent to Aid at 3rd level (Recharge: [Long rest](../../core-rules/resting.md))
  - [Shield of Devotion: Aid](https://bg3.wiki/wiki/Shield_of_Devotion:_Aid) from [Shield of Devotion](https://bg3.wiki/wiki/Shield_of_Devotion) and equivalent to Aid at 3rd level (Recharge: [Long rest](../../core-rules/resting.md))
  - [Absolute's Talisman: Aid](absolutes-talisman-aid.md) from [Absolute's Talisman](../../equipment/amulets/absolutes-talisman.md) and equivalent to Aid at 2nd level (Recharge: [Long rest](../../core-rules/resting.md))
- When granted from an item, it only affects the wearer.
- This is the only healing spell available to player characters that affects [Undead](../../lists/list-of-creature-types.md) and [Constructs](../../lists/list-of-creature-types.md).
- If cast by a [Paladin](../../classes/paladin.md) or [Cleric](../../classes/cleric.md) (non-Life Domain), this spell must remain [Prepared](../spells.md); removing Aid from the caster's Prepared Spells removes the buff from all party members whom the caster applied Aid to, reverting their Maximum HP to its normal amount. If applied by using a [scroll](https://bg3.wiki/wiki/Scroll_of_Aid), the caster need not keep this spell Prepared to maintain the buff.
- Multiple casts of Aid do not stack; the most recently cast instance takes precedence.
- Despite the tool tip saying the spell heals the caster and their allies, the spell does not benefit from or trigger any items or class features that boost or interact with healing, such as [Disciple of Life](../../features/passive/disciple-of-life.md) or [Ring of Salving](../../equipment/rings/ring-of-salving.md), unless the target is at 0 HP.
- The incantations for Aid are **Vita Excolatur** (*"Life is elevated"*) and **Dum Vita Est Spes Est** (*"Where there is life, there is hope"*).
