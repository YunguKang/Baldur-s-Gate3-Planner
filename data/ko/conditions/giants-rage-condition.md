---
id: giants-rage-condition
title_en: Giant's Rage (condition)
title_ko: 거인의 격노 (상태)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Giant's_Rage_(condition)
source_revision: 435552
source_lastmod: '2026-11-28T13:56:58Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- Has status groups
- Has tick type
- No stack type
- Has stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
- Patch 8 content
uids:
- RAGE_GIANT
- SIZE
---

# 거인의 격노 (상태) (Giant's Rage (condition))

**거인의 격노**

- [격노 중](rage-condition.md)이며 [크기](../core-rules/creature-size.md)가 커진다. 근접 무기와 즉석 무기로 2의 추가 피해(바바리안 9레벨에 3으로 증가)를 주고,*[참고 사항 참조]* 물체를 던질 때는 4의 추가 피해(바바리안 9레벨에 6으로 증가)를 준다.

- 또한 [물리](../core-rules/damage.md) 피해에 [저항](../core-rules/resistances.md)을 가지며, 근력 [판정](../core-rules/abilities.md)과 [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 받는다.

- [주문](../spells/spells.md)을 시전하거나 주문에 집중할 수 없다.

바바리안이 자신의 지난 턴 이후 적을 공격하거나 피해를 받지 않았다면 격노가 일찍 끝난다.

## 기술 정보

UID

`RAGE_GIANT`

[중첩 ID](../core-rules/conditions.md): `SIZE`

[상태 그룹](../core-rules/status-groups.md): [SG_Rage](technical/sg-rage.md), [SG_RemoveOnRespec](technical/sg-removeonrespec.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 종료 시

[중첩 우선순위](../core-rules/conditions.md): 99

[추가 속성](../core-rules/conditions.md): [UnavailableInActiveRoll](technical/status-properties-unavailableinactiveroll.md)

## 부여:

- **[격노 종료](../features/actions/end-rage.md) (추가 행동)**: 추가 행동을 사용해 격노를 끝낸다.

## 비고

- 2-3의 피해 보너스는 일반 [격노](rage-condition.md)와 마찬가지로 비무장 공격에도 적용된다.
- 이 상태는 크리처의 크기를 한 단계 키우고, [확대](enlarged.md)처럼 중첩 ID가 같은 다른 상태를 제거한다. 그러나 [거상의 영약](elixir-of-the-colossus-condition.md)과는 중첩되어 크리처의 크기를 두 단계 키울 수 있다.
  - 특히, 중첩 ID가 `SIZE`인 상태 중 [명예 모드](../core-rules/difficulty.md)에서 거상의 영약과 중첩되는 것은 이 상태뿐이다.

## 거인의 격노의 출처

- [거인의 격노](../features/actions/giants-rage.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `SIZE`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [확대](enlarged-duergar.md) | • [크기](https://bg3.wiki/wiki/Creature_Size)가 커진다.<br>• 무기 공격이 **1d4**의 피해를 더 준다. [근력](../core-rules/abilities/strength.md) [판정](../core-rules/abilities.md)과 [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 받는다. |
| [확대](enlarged.md) | • [크기](../core-rules/creature-size.md)가 커진다.<br>• 무기 공격이 **1d4**의 피해를 더 준다. [근력](../core-rules/abilities/strength.md) [판정](../core-rules/abilities.md)과 [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 받는다. |
| [확대](enlarged-size-instability.md) | • [크기](../core-rules/creature-size.md)가 커진다.<br>• 무기 공격이 **1d4**의 피해를 더 준다. [근력](../core-rules/abilities/strength.md) [판정](../core-rules/abilities.md)과 [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 받는다. |
| [광분 포자](frenzied-spores.md) | • 글럿의 생명력과 [근력](../core-rules/abilities/strength.md)이 증가했다.*[[참고 사항 참조](frenzied-spores.md)]* 더 많은 포자 주문을 사용할 수 있다. |
| [거인 형상](giant-form-condition.md) | • 영향을 받은 개체의 [크기](../core-rules/creature-size.md)가 커진다. 무기 공격이 1d6의 추가 피해를 준다. [임시 생명력](../core-rules/hit-points.md) 27을 얻고, 근력 [판정](../core-rules/abilities.md)과 [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 받는다. |
| 거인의 격노 | • [격노 중](rage-condition.md)이며 [크기](../core-rules/creature-size.md)가 커진다. 근접 무기와 즉석 무기로 2의 추가 피해(바바리안 9레벨에 3으로 증가)를 주고,*[참고 사항 참조]* 물체를 던질 때는 4의 추가 피해(바바리안 9레벨에 6으로 증가)를 준다. • 또한 [물리](../core-rules/damage.md) 피해에 [저항](../core-rules/resistances.md)을 가지며, 근력 [판정](../core-rules/abilities.md)과 [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 받는다. • [주문](../spells/spells.md)을 시전하거나 주문에 집중할 수 없다. |
| [축소](reduced.md) | • [크기](../core-rules/creature-size.md)가 줄어든다.<br>• 무기 공격이 **1d4**의 피해를 덜 주고, 영향을 받은 개체는 [근력](../core-rules/abilities/strength.md) [판정](../core-rules/abilities.md)과 [내성 굴림](../core-rules/saving-throws.md)에 [불리점](../core-rules/advantage.md)을 받는다.<br>• [운반 한도](../core-rules/carrying-capacity.md)도 25% 감소한다. |
| [축소](reduced-size-instability.md) | • [크기](../core-rules/creature-size.md)가 줄어든다.<br>• 무기 공격이 **1d4**의 피해를 덜 준다. [근력](../core-rules/abilities/strength.md) [판정](../core-rules/abilities.md)과 [내성 굴림](../core-rules/saving-throws.md)에 [불리점](../core-rules/advantage.md)을 받는다.<br>• [운반 한도](../core-rules/carrying-capacity.md)가 25% 감소한다 |
| [축소](reduced-duergar.md) | • [크기](../core-rules/creature-size.md)가 줄어든다.<br>• [방어력](../core-rules/armour-class.md)이 5 증가한다<br>• [근력](../core-rules/abilities/strength.md) [판정](../core-rules/abilities.md)과 근력 [내성 굴림](../core-rules/saving-throws.md)에 [불리점](../core-rules/advantage.md)을 받는다.<br>• 무기 공격이 **1d4**의 피해를 덜 준다. |
