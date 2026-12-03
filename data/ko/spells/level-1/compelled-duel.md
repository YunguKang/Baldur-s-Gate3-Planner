---
id: compelled-duel
title_en: Compelled Duel
title_ko: 결투 강요
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-1
source_url: https://bg3.wiki/wiki/Compelled_Duel
source_revision: 381772
source_lastmod: '2026-11-28T13:23:26Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Enchantment spells
- Wisdom saving throws
- Bonus actions
uids:
- Target_CompelledDuel
properties:
  Cost: Bonus Action + Level 1 Spell Slot
  Details:
  - WIS Save (Spell save DC)
  - 'Range: 9 m (30 ft)'
  - Concentration
---

# 결투 강요 (Compelled Duel)

**결투 강요**는 [1레벨 환혹술 주문](../spells.md)이다. 주문시전자가 적에게 다른 대상을 무시하고 주문시전자만 공격하도록 강요할 수 있게 해 준다.

## 설명

적이 당신만 공격하도록 강요하고, 다른 대상에 대해서는 [불리점](../../core-rules/advantage.md)을 줍니다.

## 속성

- **비용**: [추가 행동](../../core-rules/resources.md) + [1레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))
  - 사거리: 9 m (30 ft)
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이점은 없다.

## 기술 정보

UID

`Target_CompelledDuel`

주문 플래그

[HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 결투 강요

**[결투 강요](https://bg3.wiki/wiki/Compelled_Duel_(condition))**

지속 시간: 3턴

- 시전자 외의 대상에 대한 [명중 굴림](../../core-rules/attacks.md)에 [불리점](../../core-rules/advantage.md)을 받는다.

## 습득 방법

클래스:

- 클래스 레벨 2: [팔라딘](../../classes/paladin.md)
- 클래스 레벨 3: [왕관의 맹세](../../classes/subclasses/oath-of-the-crown.md) (맹세 주문)

## 비고

- 적이 플레이어가 조종하는 캐릭터에게 이 주문을 시전하면, 주문이 지속되는 동안 그 캐릭터를 조종할 수 없게 된다.
