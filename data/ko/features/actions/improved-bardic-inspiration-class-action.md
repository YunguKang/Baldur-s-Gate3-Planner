---
id: improved-bardic-inspiration-class-action
title_en: Improved Bardic Inspiration (class action)
title_ko: 향상된 바드의 고양감 (클래스 행동)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Improved_Bardic_Inspiration_(class_action)
source_revision: 419698
source_lastmod: '2026-11-28T13:29:06Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Bugs
uids:
- Target_SCE_TieflingFollowup_BardicInspiration
properties:
  Cost: Bonus Action
  Details:
  - 'Range: 18 m (60 ft)'
  - 'Targets: 1 ally that does not already have Bardic Inspiration'
  - 'Recharge: Long rest'
---

# 향상된 바드의 고양감 (클래스 행동) (Improved Bardic Inspiration (class action))

> 이 문서는 알피라가 부여하는 클래스 행동을 다룬다. 바드가 상위 레벨에서 얻는 지속 효과 특성은 [향상된 바드의 고양감 (지속 효과 특성)](../passive/improved-bardic-inspiration-passive-feature.md) 문서를 참고. 다른 뜻은 [향상된 바드의 고양감 (동음이의)](https://bg3.wiki/wiki/Improved_Bardic_Inspiration_(disambiguation)) 문서를 참고.

**향상된 바드의 고양감**은 [알피라](../../creatures/alfira.md)가 [2막](../../quests/acts/act-two.md)이 끝날 때까지 살아남으면 부여해 줄 수 있는 클래스 행동이다. 이 능력으로 바드는 [바드의 고양감](bardic-inspiration-class-action.md)과 똑같이 아군에게 고양감을 불어넣을 수 있는데, 주사위가 항상 +1d12이고 자원 없이 긴 휴식마다 한 번 사용할 수 있다는 점이 다르다.

## 설명

공연으로 아군이 자신의 한계를 넘어서도록 고양감을 불어넣는다. 대상은 다음 [명중 굴림](../../core-rules/attacks.md), [능력 판정](../../core-rules/abilities.md), [내성 굴림](../../core-rules/saving-throws.md) 중 하나에 +1d12 보너스를 더할 수 있다.

## 속성

- **비용**: [추가 행동](../../core-rules/resources.md)
- **세부 정보**
  - 사거리: 18 m (60 ft)
  - 대상: [바드의 고양감](../../conditions/bardic-inspiration-condition.md)이 아직 없는 아군 1명
  - 재충전: [긴 휴식](../../core-rules/resting.md)

## 기술 정보

UID

`Target_SCE_TieflingFollowup_BardicInspiration`

주문 플래그

[HasVerbalComponent](../../spells/technical/hasverbalcomponent-spell-flag.md)

## 상태: 향상된 바드의 고양감

**[향상된 바드의 고양감](../../conditions/improved-bardic-inspiration-condition.md)**

지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

- 바드의 고양감을 사용해 다음 [명중 굴림](../../core-rules/attacks.md), [능력 판정](../../core-rules/abilities.md), [내성 굴림](../../core-rules/saving-throws.md) 중 하나에 +1d12 보너스를 더할 수 있다.

## 습득 방법

다른 습득 방법:

- 이 클래스 행동은 [알피라](../../creatures/alfira.md)가 2막 끝까지 살아남고, 대화하는 파티원이 [문라이즈 탑](../../locations/moonrise-towers.md) 알현실에서 티플링 아이들을 위해 알피라와 함께 공연하기로 할 때에만 얻는다.
  - 1막에 [에메랄드 숲](../../locations/emerald-grove.md)에서 알피라를 만났을 때 바드를 그만두라고 말하지 않았어야 한다.
  - 대화하는 파티원도 [바드](../../classes/bard.md)여야 한다.
  - [바드](../../classes/bard.md) 클래스가 있는 파티원은 모두 차례로 알피라에게 말을 걸어 이 능력을 얻을 수 있다.
    - [할신](../../creatures/halsin.md)은 예외다. 바드 클래스가 있더라도 할신이 알피라에게 말을 걸러 가면, 그 자리에 있는 티플링 아이들에게 말을 걸려 할 때와 같은 문구를 내레이터가 읊는다: "★*에메랄드 숲에서 있었던 일로 아직 동요하고 있어, 대화할 준비가 되려면 회복할 시간이 필요할 것이다*.★"

## 비고

- 이 효과는 [반응](../../core-rules/resources.md)이 아니라 토글식 지속 효과로 발동하기 때문에, 플레이어는 이 보너스가 언제 어떻게 쓰일지를 거의 통제할 수 없다. 예를 들어 내성 굴림 보너스는 영향을 받는 캐릭터가 (우호적이든 적대적이든) *어떤* 공격이나 능력의 대상이 되는 첫 순간에 즉시 소모되며, 내성 굴림 보너스로 들어오는 효과를 막거나 줄일 수 있는 적대적 공격이나 능력에만 쓰이는 것이 아니다.
- 이 클래스 행동은 [위더스](../../creatures/withers.md)에게 능력치 재분배를 받아도 유지되며, 캐릭터가 바드가 아닌 클래스로 바꿔도 마찬가지다.
- 내부적으로 이 클래스 행동은 개발자 주석에서 *Shining Dawn*(빛나는 새벽)이라고 불리는데, 1막에서 알피라가 부르는 노래 *Weeping Dawn*(흐느끼는 새벽)을 가리킨 것일 수 있다.

## 버그

- 코딩 오류로 인해 이 상태는 d6 바드의 고양감의 자원과 반응도 함께 부여한다. 그 반응 중 하나를 사용하면 바드의 고양감 충전은 소모되지만 향상된 바드의 고양감 상태는 사라지지 않아, 바드가 아닌 캐릭터는 이 상태가 소모될 때까지 다시 채울 수 없는 빈 바드의 고양감 충전 칸을 갖게 된다.
