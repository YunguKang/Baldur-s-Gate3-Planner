---
id: shield-of-thralls
title_en: Shield of Thralls
title_ko: 노예의 방패
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/illithid-powers
source_url: https://bg3.wiki/wiki/Shield_of_Thralls
source_revision: 423148
source_lastmod: '2026-11-28T13:25:08Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Bugs
- Illithid Powers
uids:
- Target_TAD_ShieldOfThralls
- Projectile_TAD_ShieldOfThralls_Explosion
properties:
  Cost: Action
  Details:
  - 'Range: 9 m (30 ft)'
  - 'Recharge: Short rest'
  - 'Duration: Until long rest'
---

# 노예의 방패 (Shield of Thralls)

> 이 문서는 기본 일리시드 능력에 관한 것이다. 완전한 일리시드가 되었을 때의 강화된 능력은 [증강된 노예의 방패](augmented-shield-of-thralls.md) 문서를 참고.

**노예의 방패**는 행동이자 [일리시드 능력](https://bg3.wiki/wiki/Illithid_Power)이다. 사용하면 캐릭터에게 [임시 생명력](../../core-rules/hit-points.md) 10을 준다. 임시 생명력을 잃으면 근처의 모든 적이 1턴 동안 [기절](../../conditions/stunned.md)할 수 있다.

## 설명

자신이나 아군 주위에 불안정한 방패를 만들어 대상에게 [임시 생명력](../../core-rules/hit-points.md) 10을 준다.

받는 피해로 이 임시 생명력을 잃으면 방패가 터지며 근처의 적을 [기절](../../conditions/stunned.md)시킬 수 있다.

[임시 생명력](../../core-rules/hit-points.md)은 한 출처에서만 가질 수 있다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **세부 정보**
  - 사거리: 9 m (30 ft)
  - 재충전: [짧은 휴식](../../core-rules/resting.md)
  - 지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

효과 범위: 3 m (10 ft) (폭발 반경)

## 기술 정보

UIDs

`Target_TAD_ShieldOfThralls`

방패 행동

`Projectile_TAD_ShieldOfThralls_Explosion`

방패가 깨질 때 발동하는 폭발

주문 플래그

DisableBlood

## 상태: 불안정한 방패

**[불안정한 방패](../../conditions/volatile-shield.md)**

지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

- 영향을 받은 개체는 일리시드에게서 임시 생명력을 받았다. 받는 피해로 이를 잃으면 방패가 터지며 근처의 적을 [기절](../../conditions/stunned.md)시킬 수 있다.
- 방패는 임시 생명력이 모두 사라진 뒤에만 터진다. 이때 이 상태도 제거된다.
- 방패가 터지면 9 m (30 ft) 내의 적은 [난이도](../../core-rules/dice-rolls.md) 15 [지능](../../core-rules/abilities/intelligence.md) [내성 굴림](../../core-rules/saving-throws.md)에 성공하지 못하면 1턴 동안 [기절](../../conditions/stunned.md)한다.

## 상태: 기절

**[기절](../../conditions/stunned.md)**

지속 시간: 1턴

[지능](../../core-rules/abilities/intelligence.md) [내성 굴림](../../core-rules/saving-throws.md) ([난이도](../../core-rules/dice-rolls.md) 15)

- 영향을 받은 크리처는 이동하거나 [행동](../../core-rules/resources.md), [추가 행동](../../core-rules/resources.md), [반응](../../core-rules/resources.md)을 할 수 없다.
- 영향을 받은 크리처는 [근력](../../core-rules/abilities/strength.md) 및 [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md)에 자동으로 실패한다.
- [이동의 자유](../../spells/level-4/freedom-of-movement.md), [상급 회복](../../spells/level-5/greater-restoration.md), [속박 해제 일격](../actions/unshackling-strike.md)으로 제거된다.
- 영향을 받은 크리처에 대한 명중 굴림은 [이점](../../core-rules/advantage.md)을 가진다.
- 적용될 때 대상의 [집중](../../core-rules/concentration.md)을 깨뜨린다

## 습득 방법

기타 습득 방법:

- 다음을 얻은 뒤 [마인드 플레이어 기생충 표본](../../items/consumables/mind-flayer-parasite-specimen.md)으로 [일리시드 능력](illithid-powers.md) 기술 트리에서 해금한다:
  - [생명력 수혈](transfuse-health.md)

## 버그

- 노예의 방패를 다시 시전하는 데 필요한 짧은 휴식은 [1막](../../quests/acts/act-one.md)과 [2막](../../quests/acts/act-two.md) 사이를 오가는 것으로 우회할 수 있다. 이렇게 하면 파티원 한 명만 이 능력을 쓸 수 있어도 여러 파티원이 노예의 방패가 걸린 채로 하루를 시작할 수 있다.
  - [3막](../../quests/acts/act-three.md)에서도 로딩 구간이 있는 지역 사이를 오가면 같은 방법을 쓸 수 있다. 예를 들어 [리빙턴](../../locations/rivington.md)에서 [하부 도시](../../locations/lower-city.md)의 한 지역으로 이동하거나 그 반대로 이동하면 된다.
