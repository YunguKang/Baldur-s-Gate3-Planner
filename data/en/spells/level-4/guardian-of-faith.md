---
id: guardian-of-faith
title_en: Guardian of Faith
section: spells/level-4
source_url: https://bg3.wiki/wiki/Guardian_of_Faith
source_revision: 433661
source_lastmod: '2026-11-28T13:23:58Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 4 Spells
- Conjuration spells
- Actions
- Bugs
- Summoning actions
uids:
- Target_GuardianOfFaith
properties:
  Cost: Action + Level 4 Spell Slot
  Details: 'Range: 9 m (30 ft)'
---

# Guardian of Faith

> This article is about the spell. For other uses, see [Guardian of Faith (disambiguation)](https://bg3.wiki/wiki/Guardian_of_Faith_(disambiguation)).

**Guardian of Faith** is a [level 4 conjuration spell](https://bg3.wiki/wiki/Spells). It allows spellcasters to summon a divine guardian which sacrifices its Hit Points to damage enemies.

## Description

Call forth a [divine guardian](https://bg3.wiki/wiki/Guardian_of_Faith_(creature)) that attacks nearby enemies. Every time it deals damage, the guardian loses an equal amount of [Hit Points](https://bg3.wiki/wiki/Hit_Points).

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 4 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Details**: Range: 9 m (30 ft)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_GuardianOfFaith`

Spell flags

CannotTargetCharacter, CannotTargetItems, [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Creature: Guardian of Faith (creature)

| [STR](https://bg3.wiki/wiki/Strength) **10** | [DEX](https://bg3.wiki/wiki/Dexterity) **10** | [CON](https://bg3.wiki/wiki/Constitution) **10** | [INT](https://bg3.wiki/wiki/Intelligence) **10** | [WIS](https://bg3.wiki/wiki/Wisdom) **10** | [CHA](https://bg3.wiki/wiki/Charisma) **10** |
|---|---|---|---|---|---|
| Duration | Duration | Duration | 10 turns | 10 turns | 10 turns |
| Hit Points | Hit Points | Hit Points | 60 | 60 | 60 |
| Armour Class | Armour Class | Armour Class | 20 | 20 | 20 |
| Movement Speed | Movement Speed | Movement Speed | 0 m (0 ft) | 0 m (0 ft) | 0 m (0 ft) |

- **[Strike of the Guardian](https://bg3.wiki/wiki/Strike_of_the_Guardian) (Action)**: Channel the power of your deity in your sword strike to protect the cleric that brought you into being.

- **[Divine Retaliation](https://bg3.wiki/wiki/Divine_Retaliation)**: Strike back at the enemy that attacked you or your ally.

## How to learn

Classes:

- Class level 7: [Cleric](https://bg3.wiki/wiki/Cleric), [Light Domain](https://bg3.wiki/wiki/Light_Domain) (Domain Spell), and [Life Domain](https://bg3.wiki/wiki/Life_Domain) (Domain Spell)
- Class level 10: [Bard](https://bg3.wiki/wiki/Bard) (via [Magical Secrets](https://bg3.wiki/wiki/Magical_Secrets))

## Notes

- The incantation for Guardian of Faith is **Ex Textura**, Latin for *"From the weave"*.

## Bugs

- Code exists for each Guardian to display the heraldry of the summoner's [deity](https://bg3.wiki/wiki/Deity) on its shield, but due to an incorrect context check it fails to display.
- The Guardian of Faith does not have any assigned movement resource, but is not prevented from movement. As such, movement-granting abilities (such as [Soul Branding](https://bg3.wiki/wiki/Soul_Branding)) cast on the Guardian of Faith allow it to move during its turn.

**Spoiler warning! This section reveals details about the story of *Baldur's Gate 3*.**

Due to a scripting error, [Shadowheart](https://bg3.wiki/wiki/Shadowheart) summons two Guardians of Faith when using this spell if she both killed [Aylin](https://bg3.wiki/wiki/Aylin) *and* rescued her parents.
