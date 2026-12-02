---
id: ride-the-winds
title_en: Ride the Winds
title_ko: 바람 타기
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-3
source_url: https://bg3.wiki/wiki/Ride_the_Winds
source_revision: 445161
source_lastmod: '2026-11-28T13:24:18Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Transmutation spells
- Actions
- Bugs
- Unique Spells
uids:
- Shout_MAG_Windrider_GaseousForm
properties:
  Cost: Action
  Details:
  - 'Range: Self'
  - 'Recharge: Long rest'
  - Concentration
  - 'Duration: Until long rest'
---

# 바람 타기 (Ride the Winds)

> [바람 타기](../../features/actions/ride-the-wind.md)와 혼동하지 말 것

**바람 타기**는 [3레벨 변환술 주문](../spells.md)이다. [바람 타는 자의 목걸이](../../equipment/amulets/amulet-of-windrider.md)를 착용하고 있을 때 시전할 수 있으며, 착용자를 작은 안개 구름으로 변신시킨다. 시전자에게만 영향을 준다는 점을 제외하면 [기체 형상](gaseous-form.md)과 같다.

## 설명

구름으로 변신하여 모든 피해에 [저항](../../core-rules/resistances.md)을 얻고, [건강](../../core-rules/abilities/constitution.md), [민첩](../../core-rules/abilities/dexterity.md), [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md)에 [이점](../../core-rules/advantage.md)을 얻으며, 크기가 초소형이 된다.

변신해 있는 동안 대상은 공격하거나 주문을 시전하거나 말할 수 없다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **세부 정보**
  - 사거리: 자신
  - 재충전: [긴 휴식](../../core-rules/resting.md)
  - [집중](../../core-rules/concentration.md)
  - 지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이득은 없다.

## 기술 정보

UID

`Shout_MAG_Windrider_GaseousForm`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 기체 형상

**[기체 형상](../../conditions/gaseous-form-condition.md)**

지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

- 안개 구름으로 변신했다.
- 모든 비마법 피해에 [저항](../../core-rules/damage.md)을 가진다.
- [건강](../../core-rules/abilities/constitution.md), [민첩](../../core-rules/abilities/dexterity.md), [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md)에 [이점](../../core-rules/advantage.md)을 얻는다.
- 크기가 [초소형](https://bg3.wiki/wiki/Creature_Size)이 된다.
- 공격하거나 주문을 시전하거나 말할 수 없다.
- 이 형상인 동안 대상의 근력과 민첩 수치는 10으로 고정된다.
- [출혈](../../conditions/bleeding.md)에 면역이다.

### 크리처: 기체 형상 (크리처)

| [근력](../../core-rules/abilities/strength.md) **10** | [민첩](../../core-rules/abilities/dexterity.md) **10** | [건강](../../core-rules/abilities/constitution.md) **10** |
|---|---|---|
| 방어력 | 방어력 | 10 |
| 크기 | 크기 | 초소형 |

- **[기체 형상 해제](https://bg3.wiki/wiki/Dismiss_Gaseous_Form)**: 기체 형태를 해제하고 원래 모습으로 돌아간다.

- **[비행](../../features/actions/fly-class-action.md) (이동 속도 (절반 비용))**: 대상 위치로 날아간다

- **[에테르체](https://bg3.wiki/wiki/Ethereal)**: 영향을 받은 개체는 실체가 없어 [밀쳐짐](../../features/actions/shove.md)이나 [투척](../../features/actions/throw.md)의 대상이 되지 않으며, [임기응변 근접 무기](../../features/actions/improvised-melee-weapon.md)로 쓰일 수도 없다

## 습득 방법

아이템으로 부여:

- [바람 타는 자의 목걸이](../../equipment/amulets/amulet-of-windrider.md)

## 비고

- "작은 틈을 통과할 수 있다"는 설명에는 작은 틈(파이프, 동물 굴, 고양이 구멍 등)을 지나 다른 권역으로 이동하는 것이 포함되며, 감옥 창살이나 문처럼 틈이 있는 '벽'을 통과하는 것도 포함된다.
- 안개 구름 상태에서는 비행 능력도 얻는다.

## 버그

- 이 주문은 [확대 (두에르가)](../level-0/enlarge-duergar.md)를 부모로 사용하며, 그 주문의 추가 설명인 "근력을 사용하는 [능력 판정](../../core-rules/abilities.md)과 [내성 굴림](../../core-rules/saving-throws.md)에 [이점](../../core-rules/advantage.md)을 얻고, 무기 공격이 추가로 1d4의 피해를 준다."를 잘못 상속하지만, 이 중 어느 것도 기체 형상에는 실제로 적용되지 않는다.
