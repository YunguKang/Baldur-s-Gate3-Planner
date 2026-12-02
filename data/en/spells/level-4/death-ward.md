---
id: death-ward
title_en: Death Ward
section: spells/level-4
source_url: https://bg3.wiki/wiki/Death_Ward
source_revision: 405886
source_lastmod: '2026-11-28T13:23:49Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells that last until long rest
- Spells
- Level 4 Spells
- Abjuration spells
- Actions
- Bugs
uids:
- Target_DeathWard
properties:
  Cost: Action + Level 4 Spell Slot
  Details: 'Melee: 1.5 m (5 ft)'
---

# Death Ward

**Death Ward** is a [level 4 abjuration spell](https://bg3.wiki/wiki/Spells). It allows spellcasters to prevent a target from dying.

## Description

Protect a creature from death. The next time damage would reduce it to 0 [Hit Points](https://bg3.wiki/wiki/Hit_Points), it remains conscious with 1 Hit Point left.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 4 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Details**: Melee: 1.5 m (5 ft)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_DeathWard`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Death Ward

**[Death Ward](https://bg3.wiki/wiki/Death_Ward_(condition))**

Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest)

- The next time damage would reduce the affected entity to 0 [Hit Points](https://bg3.wiki/wiki/Hit_Points), it remains conscious with 1 Hit Point left.

## How to learn

Classes:

- Class level 7: [Cleric](https://bg3.wiki/wiki/Cleric), [Life Domain](https://bg3.wiki/wiki/Life_Domain) (Domain Spell), and [Death Domain](https://bg3.wiki/wiki/Death_Domain) (Domain Spell)
- Class level 10: [Bard](https://bg3.wiki/wiki/Bard) (via [Magical Secrets](https://bg3.wiki/wiki/Magical_Secrets))

## Notes

- Dismissing the caster from the party does not remove the condition.
- When the creature affected is hit with spells like [Magic Missile](https://bg3.wiki/wiki/Magic_Missile) and receives multiple attacks as part of one spell, assuming the 1st attack was sufficient to [down](https://bg3.wiki/wiki/Downed) the creature with Death Ward active, the 2nd attack appears to apply before Death Ward activates. This means that after 2 attacks the creature loses Death Ward but remains with 1HP:
  - If the initial attack has 3 applications the creature is downed on the 2nd attack and again for an actual kill on the 3rd attack.
  - In the case of party members with Death Ward applied, they need to receive 6 attack applications to actually die: 2 to break down the ward, 1 to get downed and 3 more to fail 3 Death Saves. This effect seems to apply to all multi-application attacks, like [Scorching Ray](https://bg3.wiki/wiki/Scorching_Ray) and [Eldritch Blast](https://bg3.wiki/wiki/Eldritch_Blast).
- If cast by a [Cleric](https://bg3.wiki/wiki/Cleric), this spell must remain [Prepared](https://bg3.wiki/wiki/Spells#Prepared_Spells); removing Death Ward from the caster's prepared spell list removes the condition from all party members whom the caster applied Death Ward to.
- If a creature is downed on their own turn, all of their actions are restored after being revived by Death Ward.
- Death Ward does not protect against being shoved, thrown, or otherwise forcibly displaced into chasms.
- Death Ward does not protect party members from [Bhaal's Edict](https://bg3.wiki/wiki/Bhaal%27s_Edict).
- The incantation for Death Ward is **Quod Dico Face**, Latin for *"Do as I say"*.

## Bugs

- Death Ward uses [Survival Instinct](https://bg3.wiki/wiki/Survival_Instinct_(condition)) as a `Parent` condition, and as such inherits the Action point restoration it possesses. This can be exploited by a character casting Death Ward on themselves, allowing them to continuously regenerate Action points so long as they are able to both down themselves and recast Death Ward multiple times per turn.
