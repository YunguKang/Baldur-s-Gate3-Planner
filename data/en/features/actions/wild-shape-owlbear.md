---
id: wild-shape-owlbear
title_en: 'Wild Shape: Owlbear'
section: features/actions
source_url: https://bg3.wiki/wiki/Wild_Shape:_Owlbear
source_revision: 430888
source_lastmod: '2026-11-28T13:25:02Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Wild Shape actions
- Bugs
uids:
- Shout_WildShape_Owlbear
properties:
  Cost: Action + Wild Shape Charge
---

# Wild Shape: Owlbear

**Wild Shape: Owlbear** is a [Wild Shape](https://bg3.wiki/wiki/Wild_Shape) form available to [Druids](https://bg3.wiki/wiki/Druid).

## Description

Take the shape of an **Owlbear** that can [Rupture](https://bg3.wiki/wiki/Rupture) the ground and become [Enraged](https://bg3.wiki/wiki/Enrage).

Your owlbear shape has a starting health of 65 [hit points](https://bg3.wiki/wiki/Hit_points) that increases every two druid levels.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Wild Shape Charge](https://bg3.wiki/wiki/Wild_Shape_Charge)

## At higher levels

The hit points and damage of the owlbear form increase with druid levels, as shown in the table below:

| Druid level | Hit points | [Claws](https://bg3.wiki/wiki/Claws_(Owlbear)) | [Crushing Flight](https://bg3.wiki/wiki/Crushing_Flight_(Owlbear_Wild_Shape)) | [Rupture](https://bg3.wiki/wiki/Rupture) |
|---|---|---|---|---|
| 6 | 65 | +1d4 | +1d4 | +1d4 |
| 8 | 78 | +1d6 | +1d6 | +1d6 |
| 10 | 94 | +1d6 | +1d6 | +1d6 |
| 12 | 112 | +1d8 | +1d8 | +1d8 |

## Technical details

UID

`Shout_WildShape_Owlbear`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), UnavailableInDialogs

## Condition: Wild Shape: Owlbear

**[Wild Shape: Owlbear](https://bg3.wiki/wiki/Wild_Shape:_Owlbear_(condition))**

Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest)

- Wild shaped into an Owlbear

### Creature: Owlbear (wild shape)

| [STR](https://bg3.wiki/wiki/Strength) **20** (+5) | [DEX](https://bg3.wiki/wiki/Dexterity) **12** (+1) | [CON](https://bg3.wiki/wiki/Constitution) **17** (+3) |
|---|---|---|
| Hit Points | Hit Points | 65 |
| Armour Class | Armour Class | 15 |
| Movement Speed | Movement Speed | 12 m (40 ft) |
| Size | Size | Large |

- **[Claws](https://bg3.wiki/wiki/Claws_(Owlbear)) (Action)**: Lash out with deadly claws and push the target back 1.5 m (5 ft).

- **[Crushing Flight](https://bg3.wiki/wiki/Crushing_Flight_(Owlbear_Wild_Shape)) (Bonus Action + Movement Speed)**: Leap at a target to bite it and knock it [Prone](https://bg3.wiki/wiki/Prone_(Condition)).

- **[Dismiss Wild Shape](https://bg3.wiki/wiki/Dismiss_Wild_Shape)**: Dismiss your Wild Shape and change back to your original form.

- **[Enrage](https://bg3.wiki/wiki/Enrage) (Bonus Action + Rage Charge)**: Give in to the owlbear's base instincts to increase your [Strength](https://bg3.wiki/wiki/Strength) and [Constitution](https://bg3.wiki/wiki/Constitution) by 2, gain 12 [temporary hit points](https://bg3.wiki/wiki/Temporary_Hit_Points), and possibly make nearby creatures [Fearful](https://bg3.wiki/wiki/Fearful).

- **[Lunar Mend](https://bg3.wiki/wiki/Lunar_Mend) (Bonus Action + Level 1 Spell Slot)**: Expend [spell slots](https://bg3.wiki/wiki/Spells#Spell_slots) to regain [Hit Points](https://bg3.wiki/wiki/Hit_Points) while wild shaped. You regain 1d8 [Hit Points](https://bg3.wiki/wiki/Hit_points) per spell slot level.

- **[Rupture](https://bg3.wiki/wiki/Rupture) (Action)**: Rupture the earth, causing debris to tear through nearby objects and creatures.

## How to learn

Classes:

- Class level 6: [Druid](https://bg3.wiki/wiki/Druid)

This spell is a variation of:<br>[Wild Shape](https://bg3.wiki/wiki/Wild_Shape)

## Notes

- The owlbear gains 3 [Rage Charges](https://bg3.wiki/wiki/Rage_Charge) for [Enrage](https://bg3.wiki/wiki/Enrage).*[See: Bugs]*
- The owlbear uses [Crushing Flight](https://bg3.wiki/wiki/Crushing_Flight_(Owlbear_Wild_Shape)) to jump by default, including in passive pathing (i.e., when following the main character). This can cause unexpected damage to nearby NPCs, turning them hostile. Thus, it is advised to turn back into Druid form in towns to prevent accidentally provoking the entire populace.
- Crushing Flight can be used deal large amounts of damage by crushing targets from great heights whilst [Enlarged](https://bg3.wiki/wiki/Enlarged), see [Owlbear from the top ropes tactic](https://bg3.wiki/wiki/Grym#Owlbear_from_the_top_ropes_tactic) for an in-depth explanation.

## Bugs

- The owlbear loses all [Rage Charges](https://bg3.wiki/wiki/Rage_Charge) if the player character transforms back to normal for a cutscene or conversation.
