---
id: dispel-evil-and-good
title_en: Dispel Evil And Good
title_ko: 선악 퇴치
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-5
source_url: https://bg3.wiki/wiki/Dispel_Evil_And_Good
source_revision: 383323
source_lastmod: '2026-11-28T13:24:19Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 5 Spells
- Abjuration spells
- Actions
- Bugs
- Recastable spells
uids:
- Shout_DispelEvilAndGood
properties:
  Cost: Action + Level 5 Spell Slot
  Details:
  - 'Range: Self'
  - Concentration
---

# 선악 퇴치 (Dispel Evil And Good)

**선악 퇴치**는 [5레벨 방호술 주문](../spells.md)이다. 주문시전자가 악하거나 선한 크리처로부터 자신을 보호하고, 아군에게 걸린 환혹을 해제할 수 있게 해 준다.

## 설명

[기괴체](../../lists/list-of-creature-types.md)*[참고: 버그]*, [천상의 존재](../../lists/list-of-creature-types.md), [원소](../../lists/list-of-creature-types.md), [요정](../../lists/list-of-creature-types.md), [악마](../../lists/list-of-creature-types.md), [언데드](../../lists/list-of-creature-types.md)는 당신에 대한 [명중 굴림](../../core-rules/attacks.md)에 [불리점](../../core-rules/advantage.md)을 받습니다.

아군을 [매혹](../../conditions/charmed.md)하거나, [공포](../../conditions/frightened.md)에 빠뜨리거나, [빙의](https://bg3.wiki/wiki/Malefic_Possession)하는 환혹을 해제할 수도 있습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [5레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - 사거리: 자신
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이점은 없다.

## 기술 정보

UID

`Shout_DispelEvilAndGood`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 부여:

- [선악 퇴치: 환혹 해제](dispel-evil-and-good-break-enchantment.md)

## 상태: 선악 퇴치

**[선악 퇴치](https://bg3.wiki/wiki/Dispel_Evil_and_Good_(condition))**

지속 시간: 10턴

- 기괴체, 천상의 존재, 원소, 요정, 악마, 언데드는 이 크리처에 대한 [명중 굴림](../../core-rules/attacks.md)에 [불리점](../../core-rules/advantage.md)을 받는다.
- 또한 아군을 [매혹](../../conditions/charmed.md)하거나, [공포](../../conditions/frightened.md)에 빠뜨리거나, [빙의](https://bg3.wiki/wiki/Malefic_Possession)하는 이계의 환혹을 해제할 수 있다.

## 습득 방법

클래스:

- 클래스 레벨 9: [클레릭](../../classes/cleric.md)

## 버그

- 설명과 달리 이 주문은 기괴체에 대해서는 아무 기능도 하지 않는다.
