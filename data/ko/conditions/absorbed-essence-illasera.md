---
id: absorbed-essence-illasera
title_en: 'Absorbed Essence: Illasera'
title_ko: '흡수한 정수: 일라세라'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Absorbed_Essence:_Illasera
source_revision: 441990
source_lastmod: '2026-11-28T13:55:11Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- Condition pages mentioning honour outside parameter
- Conditions without sources
- Condition pages with honour properties
- Has status groups
- No tick type
- No stack type
- Has stack priority
- No status properties
- Conditions with shared stack IDs
- Conditions
uids:
- LOW_SAREVOK_ESSENCE_ILLASERA
- HASTE
---

# 흡수한 정수: 일라세라 (Absorbed Essence: Illasera)

**흡수한 정수: 일라세라**

- [사레복](../creatures/sarevok-anchev.md)은 영구적으로 [신속](hastened-condition.md) 상태이며, [마비](paralysed.md)되거나 [포박](restrained.md)되지 않고, 어떤 방식으로도 이동 속도가 줄어들지 않는다.

### 명예 모드

- 사레복은 두 번째 행동으로 [추가 공격](../features/passive/extra-attack.md)을 사용할 수 없다.
- 사레복에게 [감속](slowed.md)을 적용하면 이 상태가 제거되며, 사레복이 감속 상태인 동안에는 다시 적용되지 않는다.*[참고 사항 참조]*

## 기술 정보

UID

`LOW_SAREVOK_ESSENCE_ILLASERA`

[중첩 ID](../core-rules/conditions.md): `HASTE`

[상태 그룹](../core-rules/status-groups.md): [SG_RemoveOnRespec](technical/sg-removeonrespec.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 시작 시

[중첩 우선순위](../core-rules/conditions.md): 10

## 비고

- 이 상태는 사레복에게 모든 [마비](technical/paralyzed-status-group.md), [포박](technical/restrained-status-group.md), [험지](technical/difficult-terrain-status-group.md) 상태에 대한 면역을 부여한다. 또한 사레복의 [이동 속도가 줄어드는 것](../lists/list-of-sources-of-movement-speed.md)을 막는다.
- 명예 모드에서만 감속 및 비슷한 상태가 이 상태를 끝낸다. 명예 모드에 한해 이 상태들에 `HASTE` 중첩 ID와 이 상태보다 높은 중첩 우선순위가 지정되어 있기 때문이다.
  - 사레복이 더 이상 감속 상태가 아니면 자신의 턴 종료 시 이 상태를 다시 얻는다.

## 중첩 ID가 같은 상태

다음은 [중첩 ID](../core-rules/conditions.md) `HASTE`를 공유하는 상태로, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| 흡수한 정수: 일라세라 | • [사레복](../creatures/sarevok-anchev.md)은 영구적으로 [신속](hastened-condition.md) 상태이며, [마비](paralysed.md)되거나 [포박](restrained.md)되지 않고, 어떤 방식으로도 이동 속도가 줄어들지 않는다. |
| [블랙홀](black-hole-condition.md) (명예 모드 전용) | • 블랙홀이 주변 크리처를 끌어당기고 3d10+4 [역장](../core-rules/damage-types/force.md) 피해를 준다. 주변 범위는 [험지](difficult-terrain.md)이며 그 안의 크리처를 [감속](slowed.md)시킬 수 있다.*[[참고: 버그](black-hole-condition.md)]* |
| [천상의 가속](celestial-haste-condition.md) | • 영향을 받은 개체는 [방어력](../core-rules/armour-class.md)에 +2 보너스, [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 얻고, [이동 속도](../core-rules/resources.md)가 9 m (30 ft) 증가하며,*[[참고: 버그](celestial-haste-condition.md)]* 턴마다 [행동](../core-rules/resources.md)을 한 번 더 할 수 있다. |
| [가속 포자](haste-spores-condition.md) | • 영향을 받은 개체는 [방어력](../core-rules/armour-class.md)에 +2 보너스, [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 얻고, [이동 속도](../core-rules/resources.md)가 9 m (30 ft) 증가하며,*[[참고: 버그](haste-spores-condition.md)]* 턴마다 [행동](../core-rules/resources.md)을 한 번 더 할 수 있다. |
| [신속](hastened-condition.md) | • 크리처는 [방어력](../core-rules/armour-class.md)에 +2 보너스, [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 얻고, [이동 속도](../core-rules/resources.md)가 9 m (30 ft) 증가하며,*[[참고: 버그](hastened-condition.md)]* 턴마다 [행동](../core-rules/resources.md)을 한 번 더 할 수 있다.<br>• 상태가 끝나면 크리처는 [무기력](lethargic.md) 상태가 된다. |
| [정신 성역: 가속](mind-sanctuary-haste.md) (명예 모드 전용) | • 영향을 받은 개체는 [방어력](../core-rules/armour-class.md)에 +2 보너스, [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 얻고, [이동 속도](../core-rules/resources.md)가 9 m (30 ft) 증가하며,*[[참고: 버그](mind-sanctuary-haste.md)]* 턴마다 [행동](../core-rules/resources.md)을 한 번 더 할 수 있다.<br>• 상태가 끝나면 크리처는 [무기력](lethargic.md) 상태가 된다.*[[참고: 버그](mind-sanctuary-haste.md)]*<br>• 신속 상태인 크리처는 추가로 얻은 행동으로 [추가 공격](../features/passive/extra-attack.md)을 사용할 수 없다. |
| [정신 붕괴](mindbroken.md) (명예 모드 전용) | • 영향을 받은 개체는 정신을 산산이 부수는 네더브레인의 힘에 [감속](slowed.md)되었다. |
| [진흙에 흠뻑 젖음](mud-drenched.md) (명예 모드 전용) | • 두꺼운 진흙 때문에 [이동 속도](../core-rules/resources.md)가 절반이 되고, [방어력](../core-rules/armour-class.md)과 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)이 2 감소한다. |
| [감속](slowed-black-hole.md) (명예 모드 전용) | • 영향을 받은 개체의 [이동 속도](../core-rules/resources.md)가 절반이 되고, [방어력](../core-rules/armour-class.md)과 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)이 2 감소한다.<br>• 개체는 [반응](../core-rules/resources.md)을 할 수 없고 턴마다 공격을 1회까지만 할 수 있으며,*[[참고: 버그](slowed-black-hole.md)]* [행동](../core-rules/resources.md)과 [추가 행동](../core-rules/resources.md) 중 하나만 할 수 있다.<br>• 시전한 주문이 1턴 지연될 수 있다.*[[참고: 버그](slowed-black-hole.md)]* |
| [감속](slowed.md) (명예 모드 전용) | • 영향을 받은 개체의 [이동 속도](../core-rules/resources.md)가 절반이 되고, [방어력](../core-rules/armour-class.md)과 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)이 2 감소한다.<br>• 개체는 [반응](../core-rules/resources.md)을*[[참고 사항 참조](slowed.md)]* 할 수 없고 턴마다 공격을 1회까지만 할 수 있으며,*[[참고: 버그](slowed.md)]* [행동](../core-rules/resources.md)과 [추가 행동](../core-rules/resources.md) 중 하나만 할 수 있다.<br>• 시전한 주문이 1턴 지연될 수 있다.*[[참고: 버그](slowed.md)]* |
| [검 거미의 가속](sword-spiders-haste.md) | • 영향을 받은 개체는 [방어력](../core-rules/armour-class.md)에 +2 보너스, [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 얻고, [이동 속도](../core-rules/resources.md)가 두 배가 되며, 턴마다 [행동](../core-rules/resources.md)을 한 번 더 할 수 있다. |
