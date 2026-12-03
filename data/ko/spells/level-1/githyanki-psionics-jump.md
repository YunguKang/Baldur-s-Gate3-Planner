---
id: githyanki-psionics-jump
title_en: 'Githyanki Psionics: Jump'
title_ko: '기스양키 초능력: 도약'
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-1
source_url: https://bg3.wiki/wiki/Githyanki_Psionics:_Jump
source_revision: 418915
source_lastmod: '2026-11-28T13:29:06Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Transmutation spells
- Ritual spells
- Actions
- Bugs
uids:
- Target_Jump_Githyanki
properties:
  Cost: Action
  Details:
  - 'Melee: 1.5 m (5 ft)'
  - 'Recharge: Long rest'
  - Ritual
---

# 기스양키 초능력: 도약 (Githyanki Psionics: Jump)

> 이 문서는 기스양키 클래스 행동을 다룬다. 일반 주문은 [도약 강화](enhance-leap.md) 참조.

**기스양키 초능력: 도약**은 [1레벨 변환술 주문](../spells.md)이다. 주문시전자가 크리처의 도약 거리를 늘릴 수 있게 해 준다.

## 설명

크리처의 [도약](../../features/actions/jump.md) 거리를 세 배로 늘립니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **세부 정보**
  - 근접: 1.5 m (5 ft)
  - 재충전: [긴 휴식](../../core-rules/resting.md)
  - [의식](../spells.md)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이점은 없다.

## 기술 정보

UID

`Target_Jump_Githyanki`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 도약

**[도약](https://bg3.wiki/wiki/Jump_(condition))**

지속 시간: 10턴

- [도약](../../features/actions/jump.md) 거리가 세 배가 된다.

## 습득 방법

종족:

- 캐릭터 레벨 3: [기스양키](../../races/githyanki.md)

(*캐릭터 레벨*은 멀티클래스 캐릭터의 모든 클래스 레벨을 합한 값이다.)

그 밖의 습득 방법:

- [위저드](../../classes/wizard.md)가 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있는 두루마리는 없다.

## 버그

- 이 주문은 [긴 휴식](../../core-rules/resting.md)마다 한 번만 사용할 수 있는데도 툴팁에 의식 태그가 붙어 있다.
