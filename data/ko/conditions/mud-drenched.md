---
id: mud-drenched
title_en: Mud-Drenched
title_ko: 진흙에 흠뻑 젖음
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Mud-Drenched
source_revision: 444059
source_lastmod: '2026-11-28T13:54:49Z'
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
- Conditions
uids:
- KICKUP_BOAR
- SLOW
- HASTE
---

# 진흙에 흠뻑 젖음 (Mud-Drenched)

> [진흙투성이 (상태)](https://bg3.wiki/wiki/Muddy_(condition))와 혼동하지 말 것

**진흙에 흠뻑 젖음**

- 걸쭉한 진흙 때문에 [이동 속도](../core-rules/resources.md)가 절반이 되고, [방어력](../core-rules/armour-class.md)과 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)이 2 감소한다.

### 명예 모드

- 진흙에 흠뻑 젖음 상태인 크리처는 [신속](hastened-condition.md) 상태가 될 수 없으며, 크리처를 진흙에 흠뻑 젖음 상태로 만들면 가속이 끝난다.

## 기술 정보

UID

`KICKUP_BOAR`

[중첩 ID](../core-rules/conditions.md): `SLOW`

[지속 시간 감소](../core-rules/conditions.md): 턴 종료 시

### 명예 모드

[중첩 ID](../core-rules/conditions.md): `HASTE`

[중첩 우선순위](../core-rules/conditions.md): 12

## 비고

- 매 턴 종료 시 [난이도](../core-rules/dice-rolls.md) 14 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)을 하며, 이 난이도는 상태를 적용할 때의 최초 내성 굴림과 달리 시전자의 주문 내성 난이도의 영향을 받지 않는다.
- 나열된 효과 외에도, 이 상태는 크리처가 [반응](../core-rules/resources.md)을 사용하지 못하게 한다.
- 이 상태는 예상과 달리 [젖음](wet.md)이나 그와 비슷한 상태로 제거되지 않는다.

## 진흙에 흠뻑 젖음의 출처

- [진흙 차올리기](../features/actions/kick-up-muck.md)

## 중첩 ID가 같은 상태

탐험가/균형/전술가명예

다음은 [중첩 ID](../core-rules/conditions.md)가 `SLOW`인 상태로, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [블랙홀](black-hole-condition.md) | • 블랙홀이 주변 크리처를 끌어당기고 3d10+4 [역장](../core-rules/damage-types/force.md) 피해를 준다. 주변 범위는 [험지](difficult-terrain.md)가 되며 그 안의 크리처를 [감속](slowed.md)시킬 수 있다.*[[참고: 버그](black-hole-condition.md)]* |
| [정신 붕괴](mindbroken.md) | • 영향을 받은 개체가 정신을 산산조각 내는 네더브레인의 힘에 [감속](slowed.md)된다. |
| 진흙에 흠뻑 젖음 | • 걸쭉한 진흙 때문에 [이동 속도](../core-rules/resources.md)가 절반이 되고, [방어력](../core-rules/armour-class.md)과 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)이 2 감소한다. |
| [감속](slowed-black-hole.md) | • 영향을 받은 개체의 [이동 속도](../core-rules/resources.md)가 절반이 되고, [방어력](../core-rules/armour-class.md)과 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)이 2 감소한다.<br>• 이 개체는 [반응](../core-rules/resources.md)을 할 수 없고 턴마다 공격을 1회보다 많이 할 수 없으며,*[[참고: 버그](slowed-black-hole.md)]* [행동](../core-rules/resources.md)과 [추가 행동](../core-rules/resources.md) 중 하나만 할 수 있다.<br>• 시전한 주문이 1 턴 지연될 수 있다.*[[참고: 버그](slowed-black-hole.md)]* |
| [감속](slowed.md) | • 영향을 받은 개체의 [이동 속도](../core-rules/resources.md)가 절반이 되고, [방어력](../core-rules/armour-class.md)과 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)이 2 감소한다.<br>• 이 개체는 [반응](../core-rules/resources.md)을 할 수 없고*[[참고 사항 참조](slowed.md)]* 턴마다 공격을 1회보다 많이 할 수 없으며,*[[참고: 버그](slowed.md)]* [행동](../core-rules/resources.md)과 [추가 행동](../core-rules/resources.md) 중 하나만 할 수 있다.<br>• 시전한 주문이 1 턴 지연될 수 있다.*[[참고: 버그](slowed.md)]* |

다음은 [중첩 ID](../core-rules/conditions.md)가 `HASTE`인 상태로, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [흡수한 정수: 일라세라](absorbed-essence-illasera.md) | • [사레복](../creatures/sarevok-anchev.md)은 영구적으로 [신속](hastened-condition.md) 상태이며, [마비](paralysed.md)나 [포박](restrained.md)에 걸리지 않고 어떤 방식으로도 이동 속도가 감소하지 않는다. |
| [블랙홀](black-hole-condition.md) (명예 모드 전용) | • 블랙홀이 주변 크리처를 끌어당기고 3d10+4 [역장](../core-rules/damage-types/force.md) 피해를 준다. 주변 범위는 [험지](difficult-terrain.md)가 되며 그 안의 크리처를 [감속](slowed.md)시킬 수 있다.*[[참고: 버그](black-hole-condition.md)]* |
| [천상의 가속](celestial-haste-condition.md) | • 영향을 받은 개체는 [방어력](../core-rules/armour-class.md)에 +2 보너스, [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 얻고, [이동 속도](../core-rules/resources.md)가 9 m (30 ft) 증가하며,*[[참고: 버그](celestial-haste-condition.md)]* 턴마다 [행동](../core-rules/resources.md)을 하나 더 할 수 있다. |
| [가속 포자](haste-spores-condition.md) | • 영향을 받은 개체는 [방어력](../core-rules/armour-class.md)에 +2 보너스, [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 얻고, [이동 속도](../core-rules/resources.md)가 9 m (30 ft) 증가하며,*[[참고: 버그](haste-spores-condition.md)]* 턴마다 [행동](../core-rules/resources.md)을 하나 더 할 수 있다. |
| [신속](hastened-condition.md) | • 크리처는 [방어력](../core-rules/armour-class.md)에 +2 보너스, [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 얻고, [이동 속도](../core-rules/resources.md)가 9 m (30 ft) 증가하며,*[[참고: 버그](hastened-condition.md)]* 턴마다 [행동](../core-rules/resources.md)을 하나 더 할 수 있다.<br>• 상태가 끝나면 크리처는 [무기력](lethargic.md) 상태가 된다. |
| [정신 성역: 가속](mind-sanctuary-haste.md) (명예 모드 전용) | • 영향을 받은 개체는 [방어력](../core-rules/armour-class.md)에 +2 보너스, [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 얻고, [이동 속도](../core-rules/resources.md)가 9 m (30 ft) 증가하며,*[[참고: 버그](mind-sanctuary-haste.md)]* 턴마다 [행동](../core-rules/resources.md)을 하나 더 할 수 있다.<br>• 상태가 끝나면 크리처는 [무기력](lethargic.md) 상태가 된다.*[[참고: 버그](mind-sanctuary-haste.md)]*<br>• 신속 상태인 크리처는 추가로 얻은 행동으로 [추가 공격](../features/passive/extra-attack.md)을 사용할 수 없다. |
| [정신 붕괴](mindbroken.md) (명예 모드 전용) | • 영향을 받은 개체가 정신을 산산조각 내는 네더브레인의 힘에 [감속](slowed.md)된다. |
| 진흙에 흠뻑 젖음 (명예 모드 전용) | • 걸쭉한 진흙 때문에 [이동 속도](../core-rules/resources.md)가 절반이 되고, [방어력](../core-rules/armour-class.md)과 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)이 2 감소한다. |
| [감속](slowed-black-hole.md) (명예 모드 전용) | • 영향을 받은 개체의 [이동 속도](../core-rules/resources.md)가 절반이 되고, [방어력](../core-rules/armour-class.md)과 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)이 2 감소한다.<br>• 이 개체는 [반응](../core-rules/resources.md)을 할 수 없고 턴마다 공격을 1회보다 많이 할 수 없으며,*[[참고: 버그](slowed-black-hole.md)]* [행동](../core-rules/resources.md)과 [추가 행동](../core-rules/resources.md) 중 하나만 할 수 있다.<br>• 시전한 주문이 1 턴 지연될 수 있다.*[[참고: 버그](slowed-black-hole.md)]* |
| [감속](slowed.md) (명예 모드 전용) | • 영향을 받은 개체의 [이동 속도](../core-rules/resources.md)가 절반이 되고, [방어력](../core-rules/armour-class.md)과 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)이 2 감소한다.<br>• 이 개체는 [반응](../core-rules/resources.md)을 할 수 없고*[[참고 사항 참조](slowed.md)]* 턴마다 공격을 1회보다 많이 할 수 없으며,*[[참고: 버그](slowed.md)]* [행동](../core-rules/resources.md)과 [추가 행동](../core-rules/resources.md) 중 하나만 할 수 있다.<br>• 시전한 주문이 1 턴 지연될 수 있다.*[[참고: 버그](slowed.md)]* |
| [검 거미의 가속](sword-spiders-haste.md) | • 영향을 받은 개체는 [방어력](../core-rules/armour-class.md)에 +2 보너스, [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 얻고, [이동 속도](../core-rules/resources.md)가 두 배가 되며, 턴마다 [행동](../core-rules/resources.md)을 하나 더 할 수 있다. |
