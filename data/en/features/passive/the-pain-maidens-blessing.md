---
id: the-pain-maidens-blessing
title_en: The Pain Maiden's Blessing
section: features/passive
source_url: https://bg3.wiki/wiki/The_Pain_Maiden's_Blessing
source_revision: 433338
source_lastmod: '2026-11-28T13:23:45Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- GOB_PainPriest_Dagger_Passive
---

# The Pain Maiden's Blessing

**The Pain Maiden's Blessing** is a passive feature that blesses the wielder after a successful attack.

## Description

After a successful attack with this dagger, the wielder receives a +1d4 bonus to [Attack Rolls](../../core-rules/attacks.md) and [Saving Throws](../../core-rules/saving-throws.md) until the end of their next turn.*[See: Bugs]*

## Technical details

UID

`GOB_PainPriest_Dagger_Passive`

Stats functor context: `OnDamage`

## Condition: The Pain Maiden's Blessing

**[The Pain Maiden's Blessing](https://bg3.wiki/wiki/The_Pain_Maiden's_Blessing_(condition))**

Duration: 1 turn

- Gains a +1d4 bonus to [Attack Rolls](../../core-rules/attacks.md) and [Saving Throws](../../core-rules/saving-throws.md).

## How to learn

Granted by the weapons:

- [Ritual Dagger](../../equipment/weapons/ritual-dagger.md)

## Bugs

- When dual-wielding the Ritual Dagger with a [flail](../../equipment/other/flails.md) or [morningstar](../../equipment/other/morningstars.md) using the [Dual Wielder](dual-wielder.md) feat, [Tenacity](tenacity.md) can be triggered by missing an attack with the dagger, dealing [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage and triggering The Pain Maiden's Blessing.
- The description of The Pain Maiden's Blessing erroneously claims that the effect lasts until the *end* of the next turn, but it is instead removed at the *start* of it.
