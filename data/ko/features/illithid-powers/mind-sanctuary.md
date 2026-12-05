---
id: mind-sanctuary
title_en: Mind Sanctuary
title_ko: 정신 성역
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/illithid-powers
source_url: https://bg3.wiki/wiki/Mind_Sanctuary
source_revision: 404715
source_lastmod: '2026-11-28T13:25:20Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Bugs
- Illithid Powers
uids:
- Target_TAD_MindSanctuary
- Target_MF_MindSanctuary
properties:
  Cost: Action
  Details:
  - 'Range: 9 m (30 ft)'
  - 'AoE: 3 m (10 ft) Radius'
  - 'Creates Area: Mind Sanctuary'
  - 'Recharge: Long rest'
---

# 정신 성역 (Mind Sanctuary)

**정신 성역**은 행동이자 [일리시드 능력](illithid-powers.md)이다. 이 능력은 마법의 결절점을 만들어, 그 안에 있는 이들이 행동과 추가 행동을 서로 바꿔 쓸 수 있게 한다.

## 설명

마법의 결절점을 빚어, 그 안에 있는 이들이 행동과 [추가 행동](../../core-rules/resources.md)을 서로 바꿔 쓸 수 있게 한다.

**(명예 모드 전용)** 정신 성역은 추가 행동과 행동을 서로 바꿔 쓸 수 있게 하는 대신 [정신 성역: 가속](../../conditions/mind-sanctuary-haste.md)만 부여한다. 정신 성역은 그 안의 크리처에게 영향을 주는 다른 출처의 [감속](../../conditions/slowed.md) 또는 [신속](../../conditions/hastened-condition.md) 상태를 제거하고 방지한다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **세부 정보**
  - 사거리: 9 m (30 ft)
  - 효과 범위: 3 m (10 ft) 반경
  - 범위 생성: 정신 성역
  - 재충전: [긴 휴식](../../core-rules/resting.md)

## 기술 정보

UIDs

`Target_TAD_MindSanctuary`

휴식당 1회의 재사용 대기시간이 있는 반 일리시드 버전

`Target_MF_MindSanctuary`

재사용 대기시간이 없는 완전한 일리시드 버전

주문 플래그

DisableBlood, [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## 범위: 정신 성역

**[정신 성역](../../spells/areas/mind-sanctuary-area.md)**지속 시간: 3턴효과 범위: 3 m (10 ft) 반경 정신 성역 안에 있는 누구나 행동과 추가 행동을 서로 바꿔 쓸 수 있다. 유형: [소환됨](../../core-rules/areas.md) 상태: 정신 성역 내부 **[정신 성역 내부](../../conditions/within-the-mind-sanctuary.md)** • 영향을 받은 개체는 정신 성역 안에 머무는 한 행동과 추가 행동을 서로 바꿔 쓸 수 있다.<br>• 행동과 추가 행동을 모두 사용하면 이 상태가 끝나고, 영향을 받은 개체는 [정신 성역: 고갈됨](../../conditions/mind-sanctuary-depleted.md) 상태를 얻는다.

## 습득 방법

사용하는 크리처: [완전한 일리시드](https://bg3.wiki/wiki/Full-Illithid), [반 일리시드](../../races/partial-illithid.md)

다른 습득 방법:

- [반 일리시드](https://bg3.wiki/wiki/Partial-Illithid)가 된 뒤, 다음 중 하나를 얻고 나서 [마인드 플레이어 기생충 표본](../../items/consumables/mind-flayer-parasite-specimen.md)으로 [일리시드 능력](illithid-powers.md) 기술 트리에서 해금한다.
  - [사이오닉 역류](psionic-backlash.md)
  - [자유 시전](freecast.md)

## 비고

- [완전한 일리시드](https://bg3.wiki/wiki/Full-Illithid) 버전은 재사용 대기시간이 없어 제한 없이 사용할 수 있다.
- 이미 가속 상태인 크리처가 명예 모드 버전에 들어가면 즉시 [무기력](../../conditions/lethargic.md) 상태가 된다. 정신 성역이 기존의 가속을 덮어써서 끝내기 때문이다.

## 버그

- 명예 모드가 아닌 난이도에서 정신 성역의 효과를 받는 동안 [기회 공격](../passive/opportunity-attack.md), [방패 타격](../actions/shield-blow.md), [전쟁 시전자: 기회 주문](../passive/war-caster-opportunity-spell.md)을 사용하면, 자신의 턴 중에 사용한 경우 현재 턴에서, 자신의 턴이 아닌 경우 다음 턴에서 행동 하나가 사라진다.
- 애니메이션이 아직 진행 중일 때 행동으로 캐릭터의 턴을 끝내면 다음 턴에서 행동 하나가 사라질 수 있다. 그럼에도 타이밍을 정확히 맞추면 캐릭터가 클래스 자원을 소모하지 않게 된다.
