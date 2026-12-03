---
id: expeditious-retreat
title_en: Expeditious Retreat
title_ko: 신속한 후퇴
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-1
source_url: https://bg3.wiki/wiki/Expeditious_Retreat
source_revision: 407220
source_lastmod: '2026-11-28T13:21:57Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Transmutation spells
- Spells that can be transcribed
- Bonus actions
- Bugs
uids:
- Shout_ExpeditiousRetreat
properties:
  Cost: Bonus Action + Level 1 Spell Slot
  Details:
  - 'Range: Self'
  - Concentration
---

# 신속한 후퇴 (Expeditious Retreat)

**신속한 후퇴**는 [1레벨 변환술 주문](../spells.md)이다. 주문시전자가 더 빠르게 이동할 수 있게 해 준다.

## 설명

즉시 [질주](https://bg3.wiki/wiki/Dash_(condition))를 얻고, 이 주문이 끝날 때까지 자신의 턴마다 추가 행동으로 질주를 얻습니다.

## 속성

- **비용**: [추가 행동](../../core-rules/resources.md) + [1레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - 사거리: 자신
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이점은 없다.

## 기술 정보

UID

`Shout_ExpeditiousRetreat`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 부여:

- [질주 (추가 행동)](https://bg3.wiki/wiki/Dash_(bonus_action))

## 상태: 신속한 후퇴

**[신속한 후퇴](https://bg3.wiki/wiki/Expeditious_Retreat_(condition))**

지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

- [질주](../../features/actions/dash.md)를 [추가 행동](../../core-rules/resources.md)으로 사용할 수 있다.

## 습득 방법

클래스:

- 클래스 레벨 1: [소서러](../../classes/sorcerer.md), [워락](../../classes/warlock.md), [위저드](../../classes/wizard.md)
- 클래스 레벨 3: [비전 괴도](../../classes/subclasses/arcane-trickster.md), [비술 기사](../../classes/subclasses/eldritch-knight.md)

특성으로 부여:

- [마법 입문자: 소서러](../../features/passive/magic-initiate-sorcerer.md)
- [마법 입문자: 워락](../../features/passive/magic-initiate-warlock.md)
- [마법 입문자: 위저드](../../features/passive/magic-initiate-wizard.md)

그 밖의 습득 방법:

- [위저드](../../classes/wizard.md)는 [신속한 후퇴 두루마리](https://bg3.wiki/wiki/Scroll_of_Expeditious_Retreat)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 버그

- 신속한 후퇴에는 다른 질주 능력에 있는 2단계 질주 중첩 기능이 없다.
- [질주](https://bg3.wiki/wiki/Dash_(condition))를 즉시 적용하는데도, 신속한 후퇴를 시전해도 [전열 돌파자의 장화](../../equipment/footwear/linebreaker-boots.md), [날랜 가벼운 발](../../equipment/footwear/the-speedy-lightfeet.md), [날랜 손가락](https://bg3.wiki/wiki/Fleetfingers), [도약의 장화](../../equipment/footwear/springstep-boots.md), [비전 강화의 장화](../../equipment/footwear/boots-of-arcane-bolstering.md)의 지속 효과는 발동하지 않는다. 이 지속 효과들은 특정 `SpellCategory`를 가진 행동으로만 발동한다.
  - 이후에 부여되는 [질주 (추가 행동)](https://bg3.wiki/wiki/Dash_(bonus_action))은 이 지속 효과들을 정상적으로 발동시킨다.
