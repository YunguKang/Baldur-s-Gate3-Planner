---
id: vengeful-father
title_en: Vengeful Father
section: features/actions
source_url: https://bg3.wiki/wiki/Vengeful_Father
source_revision: 428118
source_lastmod: '2026-11-28T13:27:46Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Honour mode
- Class actions
- Bugs
- Legendary actions
uids:
- Shout_FOR_Owlbear_Daddy_Rage
---

# Vengeful Father

This page is about content exclusive to [Honour mode](../../core-rules/difficulty.md).

**Vengeful Father** is a legendary action available to the [Owlbear Mate](../../creatures/owlbear-mate.md) summoned by [Call Consort](call-consort.md) in Honour mode. It triggers when the Owlbear Mate falls below 60% [hit points](../../core-rules/hit-points.md) or one of his family members dies.*[See: Bugs]*

## Description

Increase [Strength](../../core-rules/abilities/strength.md) by 2 and gain [Resistance](../../core-rules/resistances.md) to all physical damage.

## Technical details

UID

`Shout_FOR_Owlbear_Daddy_Rage`

Spell flags

[IgnoreSilence](../../spells/technical/ignoresilence-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md)

## Condition: Owlbear's Rage (Tactician)

**[Owlbear's Rage](../../conditions/owlbears-rage-tactician.md)**

Duration: Until [long rest](../../core-rules/resting.md)

- The owlbear is enraged! [Strength](../../core-rules/abilities/strength.md) increased by 2 and has [Resistance](../../core-rules/resistances.md) to all physical damage.

## Condition: Bless

**[Bless](../../conditions/bless-condition.md)**

Duration: 5 turns

- Gains a **+1d4** bonus to [Attack Rolls](../../core-rules/attacks.md) and [Saving Throws](../../core-rules/saving-throws.md).

## How to learn

Used by creatures: [Owlbear Mate](../../creatures/owlbear-mate.md)

## Notes

- Owlbear's Rage can be removed with [Calm Emotions](../../spells/level-2/calm-emotions.md).
- Unlike the similar action [A Mother's Desperation](a-mothers-desperation.md), which can only be used on the owlbear mother's turn, Vengeful Father can trigger as soon as the condition is met due to being implemented similarly to a legendary action.

## Bugs

- Rather than triggering when one of the Owlbear's family members dies, Vengeful Father is triggered whenever any entity dies, including party members and even inanimate objects like a [Potion of Healing](../../items/consumables/potion-of-healing.md).
