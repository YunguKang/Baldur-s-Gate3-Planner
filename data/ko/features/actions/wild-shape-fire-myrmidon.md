---
id: wild-shape-fire-myrmidon
title_en: 'Wild Shape: Fire Myrmidon'
title_ko: '야생 변신: 화염 미르미돈'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Wild_Shape:_Fire_Myrmidon
source_revision: 414567
source_lastmod: '2026-11-28T13:25:08Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Wild Shape actions
- Bugs
uids:
- Shout_WildShape_Myrmidon_Fire
properties:
  Cost: Bonus Action + 2 Wild Shape Charges
---

# 야생 변신: 화염 미르미돈 (Wild Shape: Fire Myrmidon)

**야생 변신: 화염 미르미돈**은 [달의 회합](../../classes/subclasses/circle-of-the-moon.md) 드루이드가 쓸 수 있는 [전투 야생 변신](combat-wild-shape.md) 형상이다.

## 설명

화염 미르미돈의 모습을 취합니다.

화염 미르미돈 형상은 시작 생명력이 90 [생명력](../../core-rules/hit-points.md)이며 드루이드 레벨 2마다 늘어납니다. [작열 일격](scorching-strike.md), [미르미돈의 분신](myrmidons-immolation.md), [불씨 후려치기](cinderous-swipe.md)을 시전할 수 있습니다.

## 속성

- **비용**: [추가 행동](../../core-rules/resources.md) + 2 [야생 변신 충전](../other/wild-shape-charge.md)

## 상위 레벨에서

화염 미르미돈 형상의 생명력은 아래 표와 같이 드루이드 레벨에 따라 늘어난다:

| 드루이드 레벨 | 생명력 |
|---|---|
| 10 | 90 |
| 12 | 108 |

## 기술 정보

UID

`Shout_WildShape_Myrmidon_Fire`

주문 플래그

[HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), UnavailableInDialogs

## 상태: 야생 변신: 화염 미르미돈

**[야생 변신: 화염 미르미돈](../../conditions/wild-shape-fire-myrmidon-condition.md)**

지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

- 화염 미르미돈으로 야생 변신한 상태

### 크리처: 화염 미르미돈

| [근력](../../core-rules/abilities/strength.md) **13** (+1) | [민첩](../../core-rules/abilities/dexterity.md) **18** (+4) | [건강](../../core-rules/abilities/constitution.md) **15** (+2) |
|---|---|---|
| 생명력 | 생명력 | 123 |
| 방어력 | 방어력 | 18 |
| 크기 | 크기 | 소형 |

- **[불씨 후려치기](cinderous-swipe.md) (행동)**: 적을 후려치며 피어오르는 원뿔 모양의 불길을 만들어 냅니다.

- **[원소 순간이동](elemental-warp.md) (추가 행동)**: 은빛 안개에 둘러싸여, 보이는 빈 공간으로 순간이동합니다.

- **[비행](fly-class-action.md) (이동 속도 (절반 비용))**: 대상 위치로 비행합니다

- **[야생 변신 해제](dismiss-wild-shape.md)**: 야생 변신을 해제하고 원래 모습으로 돌아갑니다.

- **[달빛 치유](lunar-mend.md) (추가 행동 + 1레벨 주문 슬롯)**: 야생 변신한 동안 [주문 슬롯](../../spells/spells.md)을 소모해 [생명력](../../core-rules/hit-points.md)을 회복합니다. 주문 슬롯 레벨당 1d8 [생명력](../../core-rules/hit-points.md)을 회복합니다.

- **[미르미돈의 분신](myrmidons-immolation.md) (행동)**: 눈부시게 타오르는 태고의 불꽃으로 몸에 불을 붙여 [가속](https://bg3.wiki/wiki/Hastened_(Condition)) 상태가 됩니다.

- **[작열 일격](scorching-strike.md) (행동)**: 타오르는 일격을 날려 대상을 [연소](../../conditions/burning.md)시킬 수 있습니다.

- **[지옥의 질책](../passive/hellish-rebuke-passive-feature.md)**: 다음에 자신을 공격하는 자에게 2d10 [화염](../../core-rules/damage-types/fire.md) 피해를 주는 불꽃으로 반응합니다.

- **[에테르체](../passive/ethereal.md)**: 영향받은 개체는 실체가 없어 [밀쳐짐](shove.md)이나 [투척](throw.md)의 대상이 될 수 없고 [임기응변 근접 무기](improvised-melee-weapon.md)로 쓰일 수도 없습니다

## 습득 방법

클래스:

- 클래스 레벨 10: [달의 회합](../../classes/subclasses/circle-of-the-moon.md)

이 주문은 다음 주문의 변형이다:<br>[야생 변신](wild-shape.md)

## 비고

- 이 형상은 야생 변신 충전을 2 소모하며, 모든 공격에 + 1d6 [화염](../../core-rules/damage-types/fire.md)을 더하는 [불씨의 시미터](../../equipment/weapons/scimitar-of-cinder.md)를 장착한 채로 나타난다.
- 추가 피해를 주고 대상을 [연소](../../conditions/burning.md)시킬 확률이 있는 [작열 일격](scorching-strike.md) 대신 일반 주 손 공격을 쓸 이유는 없다.

## 버그

- `Fire_Myrmidon_Wildshape` 캐릭터 스탯은 민첩을 이 형상의 주문 시전 능력치로 지정하지만, 엔진 버그 때문에 캐릭터 스탯이 클래스 설명을 덮어쓰지 못하고 `SpellCastingAbilityInheritanceType`이 무시된다. 대신 게임은 마지막으로 추가한 주문 시전 클래스의 [주문 시전 수정치](../../core-rules/abilities.md)를 쓴다. 멀티클래스 드루이드의 경우 이 형상의 주문은 가장 최근에 얻은 주문 시전 클래스의 능력치에 따라 달라지며, 그 능력치가 반드시 민첩이나 지혜인 것은 아니다.
