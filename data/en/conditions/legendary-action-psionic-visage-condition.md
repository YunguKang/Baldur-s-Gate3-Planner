---
id: legendary-action-psionic-visage-condition
title_en: 'Legendary Action: Psionic Visage (condition)'
section: conditions
source_url: https://bg3.wiki/wiki/Legendary_Action:_Psionic_Visage_(condition)
source_revision: 435988
source_lastmod: '2026-11-28T13:56:05Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Honour mode
- No stack ID
- No status groups
- Has tick type
- No stack type
- No stack priority
- No status properties
- Bugs
- Conditions
uids:
- LEGENDARYACTION_UND_NERE_PSYCHICMIRROR
- Interrupt_UND_Nere_PsychicMirror
---

# Legendary Action: Psionic Visage (condition)

This page is about content exclusive to [Honour mode](../core-rules/difficulty.md).

**Legendary Action: Psionic Visage**

- Nere can immediately cast [Psionic Visage](../features/actions/psionic-visage.md) on himself when attacked.

## Technical details

UID

`LEGENDARYACTION_UND_NERE_PSYCHICMIRROR`

[Loses duration](../core-rules/conditions.md): N/A

## Reaction: Psionic Visage

Psionic Visage

Summon 3 psychic copies of yourself to protect you. As long as one of those copies remain, you are [Immune](../core-rules/resistances.md) to Bludgeoning, Piercing and Slashing damage, but [Vulnerable](../core-rules/resistances.md) to Psychic damage.

When the caster is struck, a Psionic Visage will [Detonate](../features/actions/shatter-visage.md).

- UID `Interrupt_UND_Nere_PsychicMirror`

## Notes

- When the reaction is triggered, it casts [Psionic Visage](../features/actions/psionic-visage.md).

## Bugs

- This reaction lacks code which checks that the source of the "attack" is an enemy, causing Nere to trigger this reaction when he uses [Dash](../features/actions/dash.md) on himself.

## Sources of Legendary Action: Psionic Visage

- [Legendary Action: Psionic Visage](../features/passive/legendary-action-psionic-visage.md)

## Creatures with Legendary Action: Psionic Visage

- [Nere](../creatures/nere.md)

## Brief preview

Nere can cast [Psionic Visage](../features/actions/psionic-visage.md) to protect himself when struck.
