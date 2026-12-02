---
id: improved-bardic-inspiration-class-action
title_en: Improved Bardic Inspiration (class action)
section: features/actions
source_url: https://bg3.wiki/wiki/Improved_Bardic_Inspiration_(class_action)
source_revision: 419698
source_lastmod: '2026-11-28T13:29:06Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Bugs
uids:
- Target_SCE_TieflingFollowup_BardicInspiration
properties:
  Cost: Bonus Action
  Details:
  - 'Range: 18 m (60 ft)'
  - 'Targets: 1 ally that does not already have Bardic Inspiration'
  - 'Recharge: Long rest'
---

# Improved Bardic Inspiration (class action)

> This article is about the class action granted by Alfira. For the passive feature gained by Bards at higher level, see [Improved Bardic Inspiration (passive feature)](https://bg3.wiki/wiki/Improved_Bardic_Inspiration_(passive_feature)). For other uses, see [Improved Bardic Inspiration (disambiguation)](https://bg3.wiki/wiki/Improved_Bardic_Inspiration_(disambiguation)).

**Improved Bardic Inspiration** is a class action that can be granted by [Alfira](https://bg3.wiki/wiki/Alfira) if she survives through [Act Two](https://bg3.wiki/wiki/Act_Two). This ability allows a Bard to inspire their allies just like [Bardic Inspiration](https://bg3.wiki/wiki/Bardic_Inspiration_(class_action)) except the die is always +1d12 and can be used once per Long Rest without requiring a resource.

## Description

Inspire an ally to go beyond their capabilities with your performance. They can add a +1d12 bonus to their next [Attack Roll](https://bg3.wiki/wiki/Attack_Roll), [Ability Check](https://bg3.wiki/wiki/Ability_Check), or [Saving Throw](https://bg3.wiki/wiki/Saving_Throw).

## Properties

- **Cost**: [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action)
- **Details**
  - Range: 18 m (60 ft)
  - Targets: 1 ally that does not already have [Bardic Inspiration](https://bg3.wiki/wiki/Bardic_Inspiration_(condition))
  - Recharge: [Long rest](https://bg3.wiki/wiki/Long_rest)

## Technical details

UID

`Target_SCE_TieflingFollowup_BardicInspiration`

Spell flags

[HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag))

## Condition: Improved Bardic Inspiration

**[Improved Bardic Inspiration](https://bg3.wiki/wiki/Improved_Bardic_Inspiration_(condition))**

Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest)

- Can use their Bardic Inspiration to add a +1d12 bonus to the next [Attack Roll](https://bg3.wiki/wiki/Attack_Roll), [Ability Check](https://bg3.wiki/wiki/Ability_Check), or [Saving Throw](https://bg3.wiki/wiki/Saving_Throw).

## How to learn

Other ways to learn:

- This class action is only gained if [Alfira](https://bg3.wiki/wiki/Alfira) survives to the end of Act Two, and the talking party member agrees to perform with her for the tiefling children inside the throne room of [Moonrise Towers](https://bg3.wiki/wiki/Moonrise_Towers).
  - Alfira must not have been told to give up being a Bard when met in the [Emerald Grove](https://bg3.wiki/wiki/Emerald_Grove) in Act One.
  - The talking party member must also be a [Bard](https://bg3.wiki/wiki/Bard).
  - All party members with the [Bard](https://bg3.wiki/wiki/Bard) class can acquire this ability by talking to Alfira one after another.
    - [Halsin](https://bg3.wiki/wiki/Halsin) is an exception this. Even if he has the Bard class, when he moves to speak with Alfira, the Narrator proclaims with the same text as if he is trying to speak with the tiefling children present there: "★*Still rattled by what happened at the Emerald Grove, they'll need time to recover before they'll be ready to talk*.★"

## Notes

- As this effect triggers via a toggled passive rather than a [Reaction](https://bg3.wiki/wiki/Resources#Reaction), the player has little control over when and how this bonus is used. For example, the bonus to Saving Throws is immediately expended the first time an affected character is targeted by *any* attack or ability (whether friendly or hostile), rather than only on a hostile attack or ability in which the Saving Throw bonus might prevent or mitigate an incoming effect.
- This class action survives respeccing with [Withers](https://bg3.wiki/wiki/Withers), even if the character moves to a class other than Bard.
- Internally, this class action is referred to in developer comments as *Shining Dawn*, a possible reference to her song in Act One which is called *Weeping Dawn*.

## Bugs

- Due to a coding error, this condition also grants the Bardic Inspiration resource and reactions of a d6 Bardic Inspiration. Using one of the reactions expends the Bardic Inspiration charge but does not remove the Improved Bardic Inspiration condition, leaving non-bard characters with an empty, nonreplenishable Bardic Inspiration charge slot until the condition is expended.
