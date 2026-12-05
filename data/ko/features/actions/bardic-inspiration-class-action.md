---
id: bardic-inspiration-class-action
title_en: Bardic Inspiration (class action)
title_ko: 바드의 고양감 (클래스 행동)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Bardic_Inspiration_(class_action)
source_revision: 416309
source_lastmod: '2026-11-28T13:23:20Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Bardic Inspiration actions
- Bugs
uids:
- Target_BardicInspiration
properties:
  Cost: Bonus Action + Bardic Inspiration
  Details:
  - 'Range: 18 m (60 ft)'
  - 'Targets: 1 ally that does not already have Bardic Inspiration'
---

# 바드의 고양감 (클래스 행동) (Bardic Inspiration (class action))

> 이 문서는 바드의 기본 클래스 행동에 관한 것이다. 다른 용법은 [바드의 고양감 (동음이의)](https://bg3.wiki/wiki/Bardic_Inspiration_(disambiguation)) 문서를 참고. 실패한 기술 판정을 다시 굴릴 수 있게 해 주는 별개의 게임 메커니즘은 [고양감](../../core-rules/inspiration.md) 문서를 참고.

**바드의 고양감**은 [바드](../../classes/bard.md)의 지속 효과 특성이자 클래스 행동이다. 이 능력으로 바드는 아군을 고무해 그들의 굴림 결과에 영향을 줄 수 있다. 5레벨부터 이 특성은 **향상된 바드의 고양감**으로 대체된다.

## 설명

공연으로 아군을 고무해 자신의 한계를 넘어서게 한다. 아군은 다음 [명중 굴림](../../core-rules/attacks.md), [능력 판정](../../core-rules/abilities.md), [내성 굴림](../../core-rules/saving-throws.md)에 +1d6 보너스를 더할 수 있다.

## 속성

- **비용**: [추가 행동](../../core-rules/resources.md) + [바드의 고양감](../other/bardic-inspiration-resource.md)
- **세부 정보**
  - 사거리: 18 m (60 ft)
  - 대상: [바드의 고양감](../../conditions/bardic-inspiration-condition.md)을 아직 받지 않은 아군 1명

## 상위 레벨에서

- 바드가 5레벨이 되면 보너스가 +1d8로 증가한다.
- 바드가 10레벨이 되면 보너스가 +1d10으로 증가한다.

## 기술 정보

UID

`Target_BardicInspiration`

주문 플래그

[HasVerbalComponent](../../spells/technical/hasverbalcomponent-spell-flag.md)

## 상태: 바드의 고양감

**[바드의 고양감](../../conditions/bardic-inspiration-condition.md)**

지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

- 바드의 고양감을 사용해 다음 [명중 굴림](../../core-rules/attacks.md), [능력 판정](../../core-rules/abilities.md), [내성 굴림](../../core-rules/saving-throws.md)에 +1d6 보너스를 더할 수 있다.
- 보너스는 고양감을 준 [바드의](../../classes/bard.md) 레벨에 따라 달라진다

## 습득 방법

클래스:

- 클래스 레벨 1: [바드](../../classes/bard.md)

## 비고

- 2막 끝에서 [알피라](../../creatures/alfira.md)가 티플링 아이들을 위해 연주하는 것을 도우면 고유한 **[향상된 바드의 고양감](improved-bardic-inspiration-class-action.md)** 클래스 행동을 긴 휴식마다 한 번, 추가 행동만 소모해 사용할 수 있다. 바드의 고양감과 비슷하게 작동하지만 d12를 사용하며, 반응이 아니라 켜고 끄는 지속 효과를 통해 발동한다.

## 버그

- +1d10 보너스로 명중 굴림을 수정하는 데 사용하면 바드의 고양감 상태가 캐릭터에게서 제거되지 않는다.
- 바드의 고양감은 이미 +1d10 버전의 영향을 받고 있는 캐릭터를 대상으로 삼을 수 있는데, 둘은 중첩되지 않으므로 효과가 낭비된다.

## 관련 아이템

- [자비의 블레이저](../../equipment/armour/blazer-of-benevolence.md): 바드의 고양감으로 아군을 고무하면 임시 생명력 4를 얻는다.
- [광채의 장화](../../equipment/footwear/boots-of-brilliance.md): 악기를 연주해 바드의 고양감 슬롯 하나를 회복한다 (재충전: 긴 휴식).
- [치료의 모자](../../equipment/headwear/cap-of-curing.md): 바드의 고양감으로 아군을 고무하면 그 아군은 생명력 1d6도 회복한다.
- [경이로운 장갑](../../equipment/handwear/wondrous-gloves.md): 방어력이 1 증가한다. 또한 바드의 고양감이 있으면 사용 횟수를 1회 더 얻는다.
