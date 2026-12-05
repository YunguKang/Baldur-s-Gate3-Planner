---
id: brace-melee
title_en: Brace (Melee)
title_ko: 대비 (근접)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Brace_(Melee)
source_revision: 441529
source_lastmod: '2026-11-28T13:23:43Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Movement-expending actions
- Bugs
uids:
- Shout_Steady
properties:
  Cost: 6 m (20 ft) Movement Speed
  Details:
  - 'Recharge: Short rest'
  - 'Duration: 1 turn'
---

# 대비 (근접) (Brace (Melee))

> 참고: [대비 (원거리)](brace-ranged.md)

**대비 (근접)**는 [글레이브](../../equipment/other/glaives.md)나 [파이크](../../equipment/other/pikes.md)에 [숙련](../../core-rules/proficiency.md)되어 있고 이를 주 무기 손에 든 캐릭터가 쓸 수 있는 [무기 행동](https://bg3.wiki/wiki/Weapon_action)이다.

## 설명

[이동](../../core-rules/resources.md) 6 m (20 ft)를 소모합니다. 남은 턴 동안 근접 피해를 두 번 굴려 높은 결과를 사용합니다.

## 속성

- **비용**: 6 m (20 ft) [이동 속도](../../core-rules/resources.md)
- **세부 정보**
  - 재충전: [짧은 휴식](../../core-rules/resting.md)
  - 지속 시간: 1턴

## 기술 정보

UID

`Shout_Steady`

주문 플래그

IsDefaultWeaponAction

## 상태: 대비 태세

**[대비 태세](../../conditions/braced.md)**

지속 시간: 1턴

- 피해 굴림을 두 번 굴려 높은 결과를 사용한다.

## 습득 방법

다음 무기 종류를 [숙련](../../core-rules/proficiency.md)된 상태로 들면 부여된다:

- [글레이브](../../equipment/other/glaives.md)
- [파이크](../../equipment/other/pikes.md)

## 비고

- 대비의 효과는 [맹렬한 공격자](../passive/savage-attacker.md) 재주와 같으며 서로 중첩된다. 둘 다 있으면 피해 주사위마다 3번 굴려 가장 높은 값을 쓴다.
- [야생 변신](wild-shape.md) 전에 사용해도 효과가 유지되지만, 무기를 쓰는 미르미돈의 공격만 이 보너스를 받는다.
- [맹렬한 공격자](../passive/savage-attacker.md) 및 [대형 무기 전투](../passive/great-weapon-fighting.md)와 함께 쓰면, 대비는 첫 굴림을 하고 결과가 1이나 2이면 다시 굴린 뒤, 2번 더 굴려 가장 높은 결과를 쓴다. 이렇게 쓰면 맹렬한 공격자와 대형 무기 전투의 효과가 여전히 함께 작동하지만 효율은 점점 줄어든다(표 참고).
- 대비를 쓰면 [숨기](../../conditions/hiding.md)와 [투명](../../conditions/invisible.md)이 풀린다.

## 버그

- 주사위를 다시 굴리는 다른 특성과 함께 쓰면 전투 기록에 다시 굴린 횟수가 틀리게 표시될 수 있다.

## 계산

### 대비의 평균 추가 피해

| 피해 주사위 | 평균 추가 피해 | 평균 피해 굴림 |
|---|---|---|
| 1d4 | 0.63 | 3.13 |
| 1d6 | 0.97 | 4.47 |
| 1d8 | 1.31 | 5.81 |
| 1d10 | 1.65 | 7.15 |
| 1d12 | 1.99 | 8.49 |
| 2d6 | 1.94 | 8.94 |

### 대비와 맹렬한 공격자의 평균 추가 피해

| 피해 주사위 | 평균 추가 피해 | 평균 피해 굴림 | 맹렬한 공격자(또는 대비)가 더하는 평균 추가 피해 |
|---|---|---|---|
| 1d4 | 0.94 | 3.44 | 0.32 |
| 1d6 | 1.46 | 4.96 | 0.49 |
| 1d8 | 1.97 | 6.47 | 0.66 |
| 1d10 | 2.47 | 7.97 | 0.82 |
| 1d12 | 2.98 | 9.48 | 0.99 |
| 2d6 | 2.92 | 9.92 | 0.98 |

### 대비, 맹렬한 공격자, 대형 무기 전투의 평균 추가 피해

| 피해 주사위 | 평균 추가 피해 | 평균 피해 굴림 | 대형 무기 전투가 더하는 평균 추가 피해 | 맹렬한 공격자가 더하는 평균 추가 피해 |
|---|---|---|---|---|
| 1d4 | 1.08 | 3.58 | 0.14 | 0.21 |
| 1d6 | 1.62 | 5.12 | 0.16 | 0.35 |
| 1d8 | 2.13 | 6.63 | 0.16 | 0.51 |
| 1d10 | 2.64 | 8.14 | 0.17 | 0.67 |
| 1d12 | 3.14 | 9.64 | 0.16 | 0.83 |
| 2d6 | 3.24 | 10.24 | 0.32 | 0.70 |
