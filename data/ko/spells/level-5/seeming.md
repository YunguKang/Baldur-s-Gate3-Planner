---
id: seeming
title_en: Seeming
title_ko: 외견 변화
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-5
source_url: https://bg3.wiki/wiki/Seeming
source_revision: 415267
source_lastmod: '2026-11-28T13:23:53Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells that last until long rest
- Spells
- Level 5 Spells
- Illusion spells
- Spells that can be transcribed
- Actions
- Bugs
uids:
- Target_Seeming
properties:
  Cost: Action + Level 5 Spell Slot
  Details:
  - 'Range: 18 m (60 ft)'
  - 'Targets: 4 party members'
---

# 외견 변화 (Seeming)

**외견 변화**는 [5레벨 환영술 주문](../spells.md)이다. 주문시전자가 아군을 변장시킬 수 있게 해 준다.

## 설명

모험 파티의 구성원을 최대 4명까지 변장시킵니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [5레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - 사거리: 18 m (60 ft)
  - 대상: 파티원 4명

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 효과는 없다.

## 기술 정보

UID

`Target_Seeming`

주문 플래그

CannotTargetItems, [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 부여:

- [외견 변화 조정](https://bg3.wiki/wiki/Adjust_Seeming)
- [변장 해제](https://bg3.wiki/wiki/Dispel_Disguise)

## 상태: 외견 변화

**[외견 변화](https://bg3.wiki/wiki/Seeming_(condition))**

지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

- 외모가 완전히 바뀐다.

## 습득 방법

클래스:

- 클래스 레벨 9: [바드](../../classes/bard.md), [소서러](../../classes/sorcerer.md), [위저드](../../classes/wizard.md), [대요정](../../classes/subclasses/the-archfey.md), [속임수 권역](../../classes/subclasses/trickery-domain.md) (권역 주문)

그 밖의 습득 방법:

- [5레벨 주문 슬롯](../spells.md)이 있는 [위저드](../../classes/wizard.md)는 [외견 변화 두루마리](https://bg3.wiki/wiki/Scroll_of_Seeming)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 비고

- 처음의 변장은 무작위로 정해진다.
- 그 뒤 영향을 받은 파티원은 각자 [행동](../../core-rules/resources.md)으로 새 변장을 한 번 고를 수 있다.
- 변장은 [변장 해제](https://bg3.wiki/wiki/Dispel_Disguise)를 행동으로 사용해 해제할 때까지 지속된다.
- [외견 변화 조정](https://bg3.wiki/wiki/Adjust_Seeming)을 사용해 변장을 바꿀 수 있다.
- 변장 상태에서는 [상인](../../core-rules/traders.md)과의 [태도](../../core-rules/attitude.md) 수치가 별도로 사용되며 영구적으로 유지된다.
- 이 주문은 같은 크리처를 여러 번 선택할 수 있지만 추가 효과는 없다.

## 버그

- 코딩 오류로 인해, 남성형 기스양키나 남성형 드워프가 무작위로 선택되면 주문이 실패한다.
- 코딩 오류로 인해, 원래는 [실명](../../conditions/technical/blinded-status-group.md) 상태에서 막혀야 하는 일부 반응을 캐릭터가 변장한 동안에는 여전히 쓸 수 있다:

- [방벽의 질책](https://bg3.wiki/wiki/Rebuke_of_the_Mighty)
- [매혹](../../features/passive/charm.md)
- [투사체 쳐내기: 되받아치기](../../features/passive/deflect-missiles.md)
- [균류 감염](https://bg3.wiki/wiki/Fungal_Infestation_(reaction))
- [거인 살해자](../../features/passive/giant-killer.md)
- [상급 쿠시고 반격](../../features/passive/greater-kushigo-counter.md)
- [지옥의 질책](../level-1/hellish-rebuke.md)
- [쿠시고 반격](../../features/passive/kushigo-counter.md)
- [안개 탈출](../../features/passive/misty-escape.md)
- [장병기의 대가: 기회 공격](../../features/passive/polearm-master-opportunity-attack.md)
- [반격](../../features/passive/riposte-passive-feature.md)
- [파수꾼](../../features/passive/sentinel-vengeance.md)
- [방패 타격](https://bg3.wiki/wiki/Shield_Bash)
- [폭풍의 격노](../../features/passive/storms-fury-passive-feature.md)
- [정밀 타격 반격](../../features/passive/true-strike-riposte.md)
- [전쟁 시전자: 기회 주문](../../features/passive/war-caster-opportunity-spell.md)
- [폭풍의 분노: 번개](../../features/passive/wrath-of-the-storm.md)
- [폭풍의 분노: 천둥](../../features/passive/wrath-of-the-storm.md)
