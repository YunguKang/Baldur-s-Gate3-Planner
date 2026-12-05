---
id: celestial-haste-condition
title_en: Celestial Haste (condition)
title_ko: 천상의 가속 (상태)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Celestial_Haste_(condition)
source_revision: 434787
source_lastmod: '2026-11-28T13:54:54Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- Condition pages mentioning honour outside parameter
- Condition pages with honour properties
- No status groups
- No tick type
- No stack type
- Has stack priority
- No status properties
- Bugs
- Conditions with shared stack IDs
- Conditions
uids:
- MAG_CELESTIAL_HASTE
- HASTE
---

# 천상의 가속 (상태) (Celestial Haste (condition))

**천상의 가속**

- 영향을 받은 개체는 [방어력](../core-rules/armour-class.md)에 +2 보너스를 받고, [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 얻으며, [이동 속도](../core-rules/resources.md)가 9 m (30 ft) 증가하고,*[참고: 버그]* 턴마다 [행동](../core-rules/resources.md)을 하나 더 할 수 있다.

### 명예 모드

- 신속 상태의 크리처는 추가로 얻은 행동으로 [추가 공격](../features/passive/extra-attack.md)을 사용할 수 없다.
- 신속 상태의 크리처에게 [감속](slowed.md)을 적용하면 이 상태가 끝나며, 크리처가 감속 상태인 동안에는 다시 적용할 수 없다.*[참고 사항 참조]*

## 기술 정보

UID

`MAG_CELESTIAL_HASTE`

[중첩 ID](../core-rules/conditions.md): `HASTE`

[지속 시간 감소](../core-rules/conditions.md): 턴 시작 시

[중첩 우선순위](../core-rules/conditions.md): 10

## 비고

- 일반 [신속](hastened-condition.md) 상태와 달리, 이 상태는 끝날 때 [무기력](lethargic.md) 약화 효과를 주지 않는다.
- [테라줄](../items/consumables/terazul.md)은 비슷한 상태인 [테라줄 떨림](the-terazul-jitters.md)을 부여하며, 이는 이 상태와 중첩된다.
- 명예 모드에서만 감속 및 유사한 상태가 천상의 가속을 끝낸다. 명예 모드에 한해 이 상태들에 `HASTE` 중첩 ID와 천상의 가속보다 높은 중첩 우선순위가 지정되어 있기 때문이다.

## 버그

- 게임 내 설명에는 이동 속도를 두 배로 늘린다고 되어 있지만, 실제로는 9 m (30 ft) 증가시킨다.

## 천상의 가속의 출처

- [천상의 가속](../spells/level-3/celestial-haste.md)

## 같은 중첩 ID를 가진 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `HASTE`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [흡수한 정수: 일라세라](absorbed-essence-illasera.md) | • [사레복](../creatures/sarevok-anchev.md)은 영구적으로 [신속](hastened-condition.md) 상태가 되며, [마비](paralysed.md)되거나 [포박](restrained.md)되지 않고 어떤 방식으로도 이동 속도가 줄어들지 않는다. |
| [블랙홀](black-hole-condition.md) (명예 모드 전용) | • 블랙홀이 주변 크리처를 끌어당기고 3d10+4의 [역장](../core-rules/damage-types/force.md) 피해를 준다. 주변 범위는 [험지](difficult-terrain.md)가 되며 그 안의 크리처를 [감속](slowed.md)시킬 수 있다.*[[참고: 버그](black-hole-condition.md)]* |
| 천상의 가속 | • 영향을 받은 개체는 [방어력](../core-rules/armour-class.md)에 +2 보너스를 받고, [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 얻으며, [이동 속도](../core-rules/resources.md)가 9 m (30 ft) 증가하고,*[참고: 버그]* 턴마다 [행동](../core-rules/resources.md)을 하나 더 할 수 있다. |
| [가속 포자](haste-spores-condition.md) | • 영향을 받은 개체는 [방어력](../core-rules/armour-class.md)에 +2 보너스를 받고, [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 얻으며, [이동 속도](../core-rules/resources.md)가 9 m (30 ft) 증가하고,*[[참고: 버그](haste-spores-condition.md)]* 턴마다 [행동](../core-rules/resources.md)을 하나 더 할 수 있다. |
| [신속](hastened-condition.md) | • 크리처는 [방어력](../core-rules/armour-class.md)에 +2 보너스를 받고, [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 얻으며, [이동 속도](../core-rules/resources.md)가 9 m (30 ft) 증가하고,*[[참고: 버그](hastened-condition.md)]* 턴마다 [행동](../core-rules/resources.md)을 하나 더 할 수 있다.<br>• 상태가 끝나면 크리처는 [무기력](lethargic.md) 상태가 된다. |
| [정신 성역: 가속](mind-sanctuary-haste.md) (명예 모드 전용) | • 영향을 받은 개체는 [방어력](../core-rules/armour-class.md)에 +2 보너스를 받고, [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 얻으며, [이동 속도](../core-rules/resources.md)가 9 m (30 ft) 증가하고,*[[참고: 버그](mind-sanctuary-haste.md)]* 턴마다 [행동](../core-rules/resources.md)을 하나 더 할 수 있다.<br>• 상태가 끝나면 크리처는 [무기력](lethargic.md) 상태가 된다.*[[참고: 버그](mind-sanctuary-haste.md)]*<br>• 신속 상태의 크리처는 추가로 얻은 행동으로 [추가 공격](../features/passive/extra-attack.md)을 사용할 수 없다. |
| [정신 붕괴](mindbroken.md) (명예 모드 전용) | • 영향을 받은 개체는 정신을 산산이 부수는 네더브레인의 힘에 의해 [감속](slowed.md)된다. |
| [진흙에 흠뻑 젖음](mud-drenched.md) (명예 모드 전용) | • 걸쭉한 진흙이 [이동 속도](../core-rules/resources.md)를 절반으로 줄이고, [방어력](../core-rules/armour-class.md)과 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)을 2 감소시킨다. |
| [감속](slowed-black-hole.md) (명예 모드 전용) | • 영향을 받은 개체의 [이동 속도](../core-rules/resources.md)가 절반이 되고, [방어력](../core-rules/armour-class.md)과 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)이 2 감소한다.<br>• 개체는 [반응](../core-rules/resources.md)을 사용할 수 없고 턴마다 공격을 1회보다 많이 할 수 없으며,*[[참고: 버그](slowed-black-hole.md)]* [행동](../core-rules/resources.md)과 [추가 행동](../core-rules/resources.md) 중 하나만 할 수 있다.<br>• 시전한 주문이 1턴 지연될 수 있다.*[[참고: 버그](slowed-black-hole.md)]* |
| [감속](slowed.md) (명예 모드 전용) | • 영향을 받은 개체의 [이동 속도](../core-rules/resources.md)가 절반이 되고, [방어력](../core-rules/armour-class.md)과 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)이 2 감소한다.<br>• 개체는 [반응](../core-rules/resources.md)을 사용할 수 없고*[[참고 사항 참조](slowed.md)]* 턴마다 공격을 1회보다 많이 할 수 없으며,*[[참고: 버그](slowed.md)]* [행동](../core-rules/resources.md)과 [추가 행동](../core-rules/resources.md) 중 하나만 할 수 있다.<br>• 시전한 주문이 1턴 지연될 수 있다.*[[참고: 버그](slowed.md)]* |
| [검 거미의 가속](sword-spiders-haste.md) | • 영향을 받은 개체는 [방어력](../core-rules/armour-class.md)에 +2 보너스를 받고, [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 얻으며, [이동 속도](../core-rules/resources.md)가 두 배가 되고, 턴마다 [행동](../core-rules/resources.md)을 하나 더 할 수 있다. |
