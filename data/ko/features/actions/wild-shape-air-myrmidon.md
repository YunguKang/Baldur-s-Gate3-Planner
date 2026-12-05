---
id: wild-shape-air-myrmidon
title_en: 'Wild Shape: Air Myrmidon'
title_ko: '야생 변신: 공기 미르미돈'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Wild_Shape:_Air_Myrmidon
source_revision: 414441
source_lastmod: '2026-11-28T13:25:08Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Wild Shape actions
uids:
- Shout_WildShape_Myrmidon_Air
properties:
  Cost: Bonus Action + 2 Wild Shape Charges
---

# 야생 변신: 공기 미르미돈 (Wild Shape: Air Myrmidon)

**야생 변신: 공기 미르미돈**은 [달의 회합](../../classes/subclasses/circle-of-the-moon.md) 드루이드가 사용할 수 있는 [전투 야생 변신](combat-wild-shape.md) 형태이다.

## 설명

공기 미르미돈의 모습을 취한다.

공기 미르미돈 형태는 [생명력](../../core-rules/hit-points.md) 90으로 시작하며, 드루이드 레벨이 둘 오를 때마다 증가한다. [투명](invisibility-air-myrmidon.md), [전기가 흐르는 도리깨](electrified-flail.md), [격노의 소용돌이](raging-vortex.md)를 시전할 수 있다.

## 속성

- **비용**: [추가 행동](../../core-rules/resources.md) + 2 [야생 변신 충전](../other/wild-shape-charge.md)

## 상위 레벨에서

공기 미르미돈 형태의 생명력은 아래 표와 같이 드루이드 레벨에 따라 증가한다:

| 드루이드 레벨 | 생명력 |
|---|---|
| 10 | 90 |
| 12 | 108 |

## 기술 정보

UID

`Shout_WildShape_Myrmidon_Air`

주문 플래그

[HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), UnavailableInDialogs

## 상태: 야생 변신: 공기 미르미돈

**[야생 변신: 공기 미르미돈](../../conditions/wild-shape-air-myrmidon-condition.md)**

지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

- 공기 미르미돈으로 야생 변신함

### 크리처: 공기 미르미돈

| [근력](../../core-rules/abilities/strength.md) **18** (+4) | [민첩](../../core-rules/abilities/dexterity.md) **14** (+2) | [건강](../../core-rules/abilities/constitution.md) **14** (+2) |
|---|---|---|
| 생명력 | 생명력 | 117 |
| 방어력 | 방어력 | 18 |
| 크기 | 크기 | 소형 |

- **[야생 변신 해제](dismiss-wild-shape.md)**: 야생 변신을 해제하고 원래 모습으로 돌아간다.

- **[전기가 흐르는 도리깨](electrified-flail.md) (행동)**: 번개가 깃든 도리깨로 적을 후려쳐 [기절](../../conditions/stunned.md)시킨다.

- **[원소 순간이동](elemental-warp.md) (추가 행동)**: 은빛 안개에 둘러싸여, 눈에 보이는 빈 공간으로 순간이동한다.

- **[비행](fly-class-action.md) (이동 속도 (절반 비용))**: 목표 위치로 날아간다

- **[투명](invisibility-air-myrmidon.md) (행동)**: 공기의 흐름을 조종해 자신을 감지할 수 없게 만든다. (재충전: [짧은 휴식](../../core-rules/resting.md).)

- **[달빛 치유](lunar-mend.md) (추가 행동 + 1레벨 주문 슬롯)**: 야생 변신 중에 [주문 슬롯](../../spells/spells.md)을 소모해 [생명력](../../core-rules/hit-points.md)을 회복한다. 주문 슬롯 레벨당 [생명력](../../core-rules/hit-points.md) 1d8을 회복한다.

- **[격노의 소용돌이](raging-vortex.md) (행동)**: 바람을 숨 막히는 소용돌이로 휘감아 턴마다 2d8 [타격](../../core-rules/damage-types/bludgeoning.md) 피해를 주고 크리처를 [침묵](../../conditions/silenced.md)시킨다.

- **[에테르체](../passive/ethereal.md)**: 영향을 받은 개체는 실체가 없어 [밀쳐짐](shove.md)이나 [투척](throw.md)의 대상이 되지 않으며, [임기응변 근접 무기](improvised-melee-weapon.md)로 쓰일 수도 없다

## 습득 방법

클래스:

- 클래스 레벨 10: [달의 회합](../../classes/subclasses/circle-of-the-moon.md)

이 주문은 다음 주문의 변형이다:<br>[야생 변신](wild-shape.md)

## 비고

- 이 형태는 야생 변신 충전 2를 소모하며, 모든 공격에 +1d8 [번개](../../core-rules/damage-types/lightning.md)를 더하는 [소용돌이의 도리깨](../../equipment/weapons/flail-of-the-vortex.md)를 장착한 채로 나온다.
- 추가 피해를 주고 대상을 [기절](../../conditions/stunned.md)시킬 확률도 있는 [전기가 흐르는 도리깨](electrified-flail.md) 대신 일반 주 손 공격을 쓸 이유는 없다.
