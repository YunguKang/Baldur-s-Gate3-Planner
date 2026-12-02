---
id: hound-of-ill-omen
title_en: Hound of Ill Omen
section: features/actions
source_url: https://bg3.wiki/wiki/Hound_of_Ill_Omen
source_revision: 441414
source_lastmod: '2026-11-28T13:28:46Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Sorcery Points actions
- Bugs
- Summoning actions
- Patch 8 content
uids:
- Target_HoundOfIllOmen
properties:
  Cost: Bonus Action + 3 Sorcery Points
  Details:
  - 'Range: 18 m (60 ft)'
  - 'Recharge: Short rest'
---

# Hound of Ill Omen

**Hound of Ill Omen** is a [Shadow Magic](../../classes/subclasses/shadow-magic.md) sorcerer class action which allows them to summon [Nimbus](https://bg3.wiki/wiki/Nimbus), a shadow mastiff.

## Description

Summon forth a creature of darkness.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md) + 3 [Sorcery Points](../../core-rules/sorcery-point.md)
- **Details**
  - Range: 18 m (60 ft)
  - Recharge: [Short rest](../../core-rules/resting.md)

## Technical details

UID

`Target_HoundOfIllOmen`

Spell flags

[IgnorePreviouslyPickedEntities](https://bg3.wiki/wiki/IgnorePreviouslyPickedEntities_(spell_flag))

## Creature: Nimbus

| [STR](../../core-rules/abilities/strength.md) **16** (+3) | [DEX](../../core-rules/abilities/dexterity.md) **14** (+2) | [CON](../../core-rules/abilities/constitution.md) **13** (+1) | [INT](../../core-rules/abilities/intelligence.md) **5** (-3) | [WIS](../../core-rules/abilities/wisdom.md) **12** (+1) | [CHA](../../core-rules/abilities/charisma.md) **5** (-3) |
|---|---|---|---|---|---|
| Duration | Duration | Duration | Permanent | Permanent | Permanent |
| Hit Points | Hit Points | Hit Points | 33 | 33 | 33 |
| Armour Class | Armour Class | Armour Class | 18 | 18 | 18 |
| Movement Speed | Movement Speed | Movement Speed | 15 m (50 ft) | 15 m (50 ft) | 15 m (50 ft) |

- **[Ominous Bite](https://bg3.wiki/wiki/Ominous_Bite) (Action)**: Bite a target and possibly place an [Omen](https://bg3.wiki/wiki/Hound's_Omen_(Condition)) on them.

- **[Umbral Tangle](https://bg3.wiki/wiki/Umbral_Tangle) (Action)**: Trap your enemies in shadowy vines.

- **[Splinter Shadow](https://bg3.wiki/wiki/Splinter_Shadow) (Reaction)**: When you are attacked by a melee attack that does not deal [Radiant damage](https://bg3.wiki/wiki/Radiant_damage), splinter off a piece of yourself to spawn a new version from the shadows.

**Under special circumstances only:**

- **[Right Behind You](https://bg3.wiki/wiki/Right_Behind_You) (Reaction)**: Materialise next to your summoner's victim.

## How to learn

Classes:

- Class level 6: [Shadow Magic](../../classes/subclasses/shadow-magic.md)

## Notes

- Although it is not specified anywhere, Nimbus can see in magical darkness. This means he does not suffer from [Blinded](../../conditions/blinded.md) and attacks with advantage when fighting in the caster's [Darkness](../../core-rules/surfaces/darkness-cloud.md) clouds.

## Bugs

- The `CharacterStats` for this summoned creature does not correctly have the proper `DifficultyStatuses` set, and as a result the creature loses 30% HP from the [Explorer difficulty](../../core-rules/difficulty.md) modifier as if it were a hostile NPC.
