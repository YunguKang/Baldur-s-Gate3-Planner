---
id: legendary-action-mind-claw-of-tunarath
title_en: 'Legendary Action: Mind-Claw of Tu''narath'
section: features/passive
source_url: https://bg3.wiki/wiki/Legendary_Action:_Mind-Claw_of_Tu'narath
source_revision: 432753
source_lastmod: '2026-11-28T13:26:10Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Honour mode
- Passive features
uids:
- LegendaryAction_Interrupt_CRE_GithyankiInquisitor_VlaakithsMindSword
- Interrupt_CRE_GithyankiInquisitor_MindSteal_Link
---

# Legendary Action: Mind-Claw of Tu'narath

This page is about content exclusive to [Honour mode](../../core-rules/difficulty.md).

**Legendary Action: Mind-Claw of Tu'narath** is a [passive feature](../../core-rules/passive-feature.md) affecting [Ch'r'ai W'wargaz](https://bg3.wiki/wiki/Ch'r'ai_W'wargaz) on [Honour mode](../../core-rules/difficulty.md). It allows him to use a [Legendary action](../honour-mode/legendary-actions.md) to summons a deadly psionic blade in response to the inquisitor or an ally being attacked.

## Description

Twice per round, Inquisitor W'wargaz can spend a Legendary Action to summon a [Mind-Claw of Tu'narath](../../creatures/mind-claw-of-tunarath.md) after he or his allies are struck.

When the claw strikes, W'wargaz may [Mindsteal Link](../actions/mindsteal-link.md) with a target not already affected by this condition.

Legendary Actions restore at the start of each round.

## Technical details

UID

`LegendaryAction_Interrupt_CRE_GithyankiInquisitor_VlaakithsMindSword`

Stats functor context: `OnCombatStarted`, `OnRound`

## Reaction: Mindsteal Link

Mindsteal Link

Cast [Mindsteal Link](../actions/mindsteal-link.md) on a target of the Mind-Claw of Tu'narath.

- UID `Interrupt_CRE_GithyankiInquisitor_MindSteal_Link`

## How to learn

Used by creatures:

- [W'wargaz](../../creatures/wwargaz.md)

## Notes

- Allows use of [Mind-Claw of Tu'narath](../actions/mind-claw-of-tunarath-class-action.md) twice per turn as a free [reaction](../../core-rules/actions.md).
- Attacking a [Mind-Claw of Tu'narath](../../creatures/mind-claw-of-tunarath.md) does not trigger this free reaction.
