---
id: mindbroken
title_en: Mindbroken
title_ko: 정신 붕괴
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Mindbroken
source_revision: 444021
source_lastmod: '2026-11-28T13:55:31Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- Condition pages with honour properties
- Conditions with shared stack IDs
- No status groups
- Has tick type
- No stack type
- Has stack priority
- No status properties
- Bugs
- Conditions
uids:
- END_NETHERBRAIN_SLOW
- SLOW
- HASTE
---

# 정신 붕괴 (Mindbroken)

**정신 붕괴**

- 영향을 받은 개체가 정신을 산산이 부수는 네더브레인의 힘에 [감속](slowed.md)되었다.

### 명예 모드

- 정신 붕괴 상태의 크리처는 [신속](hastened-condition.md) 상태가 될 수 없으며, 크리처를 정신 붕괴시키면 가속이 끝난다.

## 기술 정보

UID

`END_NETHERBRAIN_SLOW`

[중첩 ID](../core-rules/conditions.md): `SLOW`

[지속 시간 감소](../core-rules/conditions.md): 턴 종료 시

### 명예 모드

[중첩 ID](../core-rules/conditions.md): `HASTE`

[중첩 우선순위](../core-rules/conditions.md): 12

## 지속 효과: 감속: 행동

[감속: 행동](../features/passive/slow-actions.md)

행동과 추가 행동을 둘 다 할 수 없다. 행동을 하면 추가 행동을 잃고, 그 반대도 마찬가지다.

또한 턴마다 공격을 1회보다 많이 할 수 없다.

## 지속 효과: 감속: 시전

[감속: 시전](../features/passive/slow-casting.md)

[행동](../core-rules/resources.md) 1을 소모하는 주문을 시전하면 d20을 굴린다. 11 이상이 나오면 준비 페이즈에 머물며 턴을 건너뛴다. 다음 턴에 행동 포인트를 소모해 시전을 마쳐야 한다. 행동 포인트가 없으면 주문은 취소된다.

## 버그

- [감속: 시전](../features/passive/slow-casting.md)은 작동하지 않으며, 감속된 크리처가 시전하는 주문은 지연되지 않는다.
- [감속: 행동](../features/passive/slow-actions.md)은 크리처가 자신의 턴에 공격과 공격 사이에 어떤 식으로든 감속되지 않는 한, 여러 번 공격하는 것을 막지 못한다.

## 정신 붕괴의 출처

- [응보의 뇌진동](../features/actions/retributive-brainquake.md)

## 같은 중첩 ID를 가진 상태

탐험가/균형/전술가명예

다음 상태는 [중첩 ID](../core-rules/conditions.md) `SLOW`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [블랙홀](black-hole-condition.md) | • 블랙홀이 주변 크리처를 끌어당기고 3d10+4 [역장](../core-rules/damage-types/force.md) 피해를 준다. 주변 범위는 [험지](difficult-terrain.md)가 되며, 그 안의 크리처를 [감속](slowed.md)시킬 수 있다.*[[참고: 버그](black-hole-condition.md)]* |
| 정신 붕괴 | • 영향을 받은 개체가 정신을 산산이 부수는 네더브레인의 힘에 [감속](slowed.md)되었다. |
| [진흙에 흠뻑 젖음](mud-drenched.md) | • 짙은 진흙 때문에 [이동 속도](../core-rules/resources.md)가 절반이 되고, [방어력](../core-rules/armour-class.md)과 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)이 2 감소한다. |
| [감속](slowed-black-hole.md) | • 영향을 받은 개체의 [이동 속도](../core-rules/resources.md)가 절반이 되고, [방어력](../core-rules/armour-class.md)과 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)이 2 감소한다.<br>• 이 개체는 [반응](../core-rules/resources.md)을 할 수 없고 턴마다 공격을 1회보다 많이 할 수 없으며,*[[참고: 버그](slowed-black-hole.md)]* [행동](../core-rules/resources.md)과 [추가 행동](../core-rules/resources.md) 중 하나만 할 수 있다.<br>• 시전하는 주문이 1턴 지연될 수 있다.*[[참고: 버그](slowed-black-hole.md)]* |
| [감속](slowed.md) | • 영향을 받은 개체의 [이동 속도](../core-rules/resources.md)가 절반이 되고, [방어력](../core-rules/armour-class.md)과 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)이 2 감소한다.<br>• 이 개체는 [반응](../core-rules/resources.md)을 할 수 없고*[[참고 사항 참조](slowed.md)]* 턴마다 공격을 1회보다 많이 할 수 없으며,*[[참고: 버그](slowed.md)]* [행동](../core-rules/resources.md)과 [추가 행동](../core-rules/resources.md) 중 하나만 할 수 있다.<br>• 시전하는 주문이 1턴 지연될 수 있다.*[[참고: 버그](slowed.md)]* |

다음 상태는 [중첩 ID](../core-rules/conditions.md) `HASTE`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [흡수한 정수: 일라세라](absorbed-essence-illasera.md) | • [사레복](../creatures/sarevok-anchev.md)은 영구적으로 [신속](hastened-condition.md) 상태이며, [마비](paralysed.md)나 [포박](restrained.md) 상태가 되지 않고 어떤 방식으로도 이동 속도가 감소하지 않는다. |
| [블랙홀](black-hole-condition.md) (명예 모드 전용) | • 블랙홀이 주변 크리처를 끌어당기고 3d10+4 [역장](../core-rules/damage-types/force.md) 피해를 준다. 주변 범위는 [험지](difficult-terrain.md)가 되며, 그 안의 크리처를 [감속](slowed.md)시킬 수 있다.*[[참고: 버그](black-hole-condition.md)]* |
| [천상의 가속](celestial-haste-condition.md) | • 영향을 받은 개체는 [방어력](../core-rules/armour-class.md)에 +2 보너스를 받고, [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 받으며, [이동 속도](../core-rules/resources.md)가 9 m (30 ft) 증가하고,*[[참고: 버그](celestial-haste-condition.md)]* 턴마다 [행동](../core-rules/resources.md)을 하나 더 할 수 있다. |
| [가속 포자](haste-spores-condition.md) | • 영향을 받은 개체는 [방어력](../core-rules/armour-class.md)에 +2 보너스를 받고, [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 받으며, [이동 속도](../core-rules/resources.md)가 9 m (30 ft) 증가하고,*[[참고: 버그](haste-spores-condition.md)]* 턴마다 [행동](../core-rules/resources.md)을 하나 더 할 수 있다. |
| [신속](hastened-condition.md) | • 크리처는 [방어력](../core-rules/armour-class.md)에 +2 보너스를 받고, [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 받으며, [이동 속도](../core-rules/resources.md)가 9 m (30 ft) 증가하고,*[[참고: 버그](hastened-condition.md)]* 턴마다 [행동](../core-rules/resources.md)을 하나 더 할 수 있다.<br>• 이 상태가 끝나면 크리처는 [무기력](lethargic.md) 상태가 된다. |
| [정신 성역: 가속](mind-sanctuary-haste.md) (명예 모드 전용) | • 영향을 받은 개체는 [방어력](../core-rules/armour-class.md)에 +2 보너스를 받고, [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 받으며, [이동 속도](../core-rules/resources.md)가 9 m (30 ft) 증가하고,*[[참고: 버그](mind-sanctuary-haste.md)]* 턴마다 [행동](../core-rules/resources.md)을 하나 더 할 수 있다.<br>• 이 상태가 끝나면 크리처는 [무기력](lethargic.md) 상태가 된다.*[[참고: 버그](mind-sanctuary-haste.md)]*<br>• 신속 상태의 크리처는 추가로 얻은 행동으로 [추가 공격](../features/passive/extra-attack.md)을 사용할 수 없다. |
| 정신 붕괴 (명예 모드 전용) | • 영향을 받은 개체가 정신을 산산이 부수는 네더브레인의 힘에 [감속](slowed.md)되었다. |
| [진흙에 흠뻑 젖음](mud-drenched.md) (명예 모드 전용) | • 짙은 진흙 때문에 [이동 속도](../core-rules/resources.md)가 절반이 되고, [방어력](../core-rules/armour-class.md)과 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)이 2 감소한다. |
| [감속](slowed-black-hole.md) (명예 모드 전용) | • 영향을 받은 개체의 [이동 속도](../core-rules/resources.md)가 절반이 되고, [방어력](../core-rules/armour-class.md)과 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)이 2 감소한다.<br>• 이 개체는 [반응](../core-rules/resources.md)을 할 수 없고 턴마다 공격을 1회보다 많이 할 수 없으며,*[[참고: 버그](slowed-black-hole.md)]* [행동](../core-rules/resources.md)과 [추가 행동](../core-rules/resources.md) 중 하나만 할 수 있다.<br>• 시전하는 주문이 1턴 지연될 수 있다.*[[참고: 버그](slowed-black-hole.md)]* |
| [감속](slowed.md) (명예 모드 전용) | • 영향을 받은 개체의 [이동 속도](../core-rules/resources.md)가 절반이 되고, [방어력](../core-rules/armour-class.md)과 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)이 2 감소한다.<br>• 이 개체는 [반응](../core-rules/resources.md)을 할 수 없고*[[참고 사항 참조](slowed.md)]* 턴마다 공격을 1회보다 많이 할 수 없으며,*[[참고: 버그](slowed.md)]* [행동](../core-rules/resources.md)과 [추가 행동](../core-rules/resources.md) 중 하나만 할 수 있다.<br>• 시전하는 주문이 1턴 지연될 수 있다.*[[참고: 버그](slowed.md)]* |
| [검 거미의 가속](sword-spiders-haste.md) | • 영향을 받은 개체는 [방어력](../core-rules/armour-class.md)에 +2 보너스를 받고, [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 받으며, [이동 속도](../core-rules/resources.md)가 두 배가 되고, 턴마다 [행동](../core-rules/resources.md)을 하나 더 할 수 있다. |
