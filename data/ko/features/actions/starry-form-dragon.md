---
id: starry-form-dragon
title_en: 'Starry Form: Dragon'
title_ko: '별 형상: 드래곤'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Starry_Form:_Dragon
source_revision: 448333
source_lastmod: '2026-11-28T13:28:47Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Wild Shape actions
- Bugs
- Patch 8 content
uids:
- Shout_Wildshape_Star_Dragon
properties:
  Cost: Bonus Action + Wild Shape Charge
  Details:
  - 'Range: Self'
  - 'Duration: Until long rest'
---

# 별 형상: 드래곤 (Starry Form: Dragon)

**별 형상: 드래곤**은 [별의 회합](../../classes/subclasses/circle-of-the-stars.md) 드루이드가 쓸 수 있는 추가 행동이다. [별 형상](../passive/starry-form.md)에 들어가 광휘 브레스 공격과 [집중](../../core-rules/concentration.md) 내성 굴림에 대한 큰 보너스를 얻는다. 상위 레벨에서는 이 형상의 드루이드가 공중에 떠서 비행하는 능력도 얻는다.

## 설명

지혜로운 드래곤의 별자리가 몸에 나타납니다. 주문에 대한 [집중](../../core-rules/concentration.md)을 유지하기 위해 [내성 굴림](../../core-rules/saving-throws.md)을 할 때 굴림 결과가 9 이하이면 10으로 간주합니다.

이 별 형상인 동안 [추가 행동](../../core-rules/resources.md)으로 [눈부신 숨결](dazzling-breath.md)을 시전할 수 있습니다.

## 속성

- **비용**: [추가 행동](../../core-rules/resources.md) + [야생 변신 충전](../other/wild-shape-charge.md)
- **세부 정보**
  - 사거리: 자신
  - 지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

## 상위 레벨에서

- 레벨 2에서 눈부신 숨결은 2d6 + [주문 시전 수정치](../../spells/spells.md) [광휘](../../core-rules/damage-types/radiant.md) 피해를 준다.
- 레벨 5에서 눈부신 숨결은 3d6 + [주문 시전 수정치](../../spells/spells.md) [광휘](../../core-rules/damage-types/radiant.md) 피해를 준다.
- 레벨 10에서 [반짝이는 별자리](../passive/twinkling-constellations.md)가 이 형상을 강화해 공중에 뜨고 [비행](fly-starry-form.md)하는 능력을 준다. 눈부신 숨결은 4d6 + [주문 시전 수정치](../../spells/spells.md) [광휘](../../core-rules/damage-types/radiant.md) 피해를 준다.

## 기술 정보

UID

`Shout_Wildshape_Star_Dragon`

주문 플래그

[HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), UnavailableInDialogs, Wildshape

## 부여:

- [눈부신 숨결](dazzling-breath.md)
- [비행 (별 형상)](fly-starry-form.md)

## 상태: 별 형상: 드래곤

**[별 형상: 드래곤](../../conditions/starry-form-dragon-condition.md)**

지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

- 별 형상 상태이다. 주문에 대한 [집중](../../core-rules/concentration.md)을 유지하기 위해 [내성 굴림](../../core-rules/saving-throws.md)을 할 때 굴림 결과가 9 이하이면 10으로 간주한다.
- 이 별 형상인 동안 추가 행동으로 [눈부신 숨결](dazzling-breath.md)을 시전할 수 있다.

## 습득 방법

클래스:

- 클래스 레벨 2: [별의 회합](../../classes/subclasses/circle-of-the-stars.md)

이 주문은 다음 주문의 변형이다:<br>[별 형상](../passive/starry-form.md)

## 비고

- 이 행동은 일반 야생 변신 형상들과 함께 [야생 변신](wild-shape.md) 컨테이너 행동 안에 표시된다.
- 레벨 10 강화는 드래곤 형상인 드루이드를 '공중에 뜨게' 한다. 이로써 모든 [지면 효과](../../core-rules/surfaces/surfaces.md)와 [낙하 피해](https://bg3.wiki/wiki/Fall_damage)에 면역이 된다. 다만 캐릭터는 여전히 일반 걷기 애니메이션을 쓰며 겉보기에는 떠 있는 것처럼 보이지 않는다. 이 효과는 [무리지기](../../classes/subclasses/swarmkeeper.md)의 [꿈틀대는 조류](writhing-tide.md)가 주는 지면 효과 면역과 같다.
- 전투 전에 나오는 스크립트 컷신과 대화는 야생 변신을 자동으로 해제한다는 점에 유의해야 한다(예: [에메랄드 숲 습격](../../quests/raid-the-emerald-grove.md) 전투 전의 대화). 플레이어 캐릭터가 이를 모르고 있으면 전투가 시작된 뒤 싸움에 큰 지장이 생길 수 있다.[*확인 필요*]

## 버그

- 이 행동을 쓰면 캐릭터는 '별 형상: 드래곤'이라는 같은 이름의 [상태](../../core-rules/conditions.md)와 [지속 효과](https://bg3.wiki/wiki/Passive)를 모두 받는데, 둘의 설명이 서로 다르다. 별 형상: 드래곤은 [집중 내성 굴림](../../core-rules/concentration.md)에만 영향을 주며, 지속 효과의 설명과 달리 [능력 판정](../../core-rules/abilities.md)이나 다른 [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md)에는 영향을 주지 않는다:

> *지능 또는 지혜 판정이나 건강 내성 굴림을 할 때 9 이하의 굴림을 10으로 바꿀 수 있습니다.*
