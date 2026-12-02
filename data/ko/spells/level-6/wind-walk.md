---
id: wind-walk
title_en: Wind Walk
title_ko: 바람 걸음
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-6
source_url: https://bg3.wiki/wiki/Wind_Walk
source_revision: 328438
source_lastmod: '2026-11-28T13:24:24Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells that last until long rest
- Spells
- Level 6 Spells
- Transmutation spells
- Actions
uids:
- Shout_WindWalk
properties:
  Cost: Action + Level 6 Spell Slot
  Details: 'Range: 9 m (30 ft)'
---

# 바람 걸음 (Wind Walk)

**바람 걸음**은 [6레벨 변환술 주문](../spells.md)이다. 주문시전자가 아군 무리를 안개 구름으로 변신시킬 수 있게 해 준다. 이 형상은 피해 저항, 일부 내성 굴림에 대한 이점, 비행 능력을 제공한다.

## 설명

자신과 주변의 모든 파티원을 작은 안개 구름으로 변신시켜 공격을 피합니다.

비마법 피해에 [저항](../../core-rules/damage.md)을 얻고, [건강](../../core-rules/abilities/constitution.md), [민첩](../../core-rules/abilities/dexterity.md), [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md)에 [이점](../../core-rules/advantage.md)을 얻으며, 크기가 [초소형](https://bg3.wiki/wiki/Creature_Size)이 됩니다.

변신해 있는 동안에는 공격하거나, 주문을 시전하거나, 말할 수 없습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [6레벨 주문 슬롯](../spells.md)
- **세부 정보**: 사거리: 9 m (30 ft)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이득은 없다.

## 기술 정보

UID

`Shout_WindWalk`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 기체 형상

**[기체 형상](../../conditions/gaseous-form-condition.md)**

지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

- 안개 구름으로 변신한다.
- 모든 비마법 피해에 [저항](../../core-rules/damage.md).
- [건강](../../core-rules/abilities/constitution.md), [민첩](../../core-rules/abilities/dexterity.md), [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md)에 [이점](../../core-rules/advantage.md)을 얻는다.
- 크기가 [초소형](https://bg3.wiki/wiki/Creature_Size)이 된다.
- 공격하거나, 주문을 시전하거나, 말할 수 없다.
- 이 형상인 동안 대상의 근력과 민첩 수치는 10으로 고정된다.
- [출혈](../../conditions/bleeding.md)에 면역.

### 크리처: 기체 형상 (크리처)

| [근력](../../core-rules/abilities/strength.md) **10** | [민첩](../../core-rules/abilities/dexterity.md) **10** | [건강](../../core-rules/abilities/constitution.md) **10** |
|---|---|---|
| 방어력 | 방어력 | 10 |
| 크기 | 크기 | 초소형 |

- **[기체 형상 해제](https://bg3.wiki/wiki/Dismiss_Gaseous_Form)**: 기체 형상을 해제하고 원래 모습으로 돌아갑니다.

- **[비행](../../features/actions/fly-class-action.md) (이동 속도 (절반 비용))**: 목표 위치로 날아갑니다

- **[에테르체](https://bg3.wiki/wiki/Ethereal)**: 영향을 받는 개체는 실체가 없어 [밀쳐짐](../../features/actions/shove.md)이나 [투척](../../features/actions/throw.md)의 대상이 될 수 없고 [임기응변 근접 무기](../../features/actions/improvised-melee-weapon.md)로 쓰일 수 없습니다

## 습득 방법

클래스:

- 클래스 레벨 11: [드루이드](../../classes/druid.md)
