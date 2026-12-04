---
id: slowed
title_en: Slowed
title_ko: 감속
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Slowed
source_revision: 445373
source_lastmod: '2026-11-28T13:54:21Z'
retrieved: '2026-12-01'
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
- SLOW
- SLOW
- HASTE
---

# 감속 (Slowed)

**감속**

- 영향을 받은 개체의 [이동 속도](../core-rules/resources.md)가 절반이 되고, [방어력](../core-rules/armour-class.md)과 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)이 2 감소한다.
- 이 개체는 [반응](../core-rules/resources.md)을 사용할 수 없고*[참고 사항 참조]* 턴마다 1회를 초과해 공격할 수 없으며,*[참고: 버그]* [행동](../core-rules/resources.md)과 [추가 행동](../core-rules/resources.md) 중 하나만 할 수 있다.
- 시전한 주문이 1턴 지연될 수 있다.*[참고: 버그]*

### 명예 모드

- 감속 상태인 크리처는 [신속](hastened-condition.md) 상태가 될 수 없으며, 크리처를 감속시키면 가속이 끝난다.

## 기술 정보

UID

`SLOW`

[중첩 ID](../core-rules/conditions.md): `SLOW`

[지속 시간 감소](../core-rules/conditions.md): 턴 종료 시

### 명예 모드

[중첩 ID](../core-rules/conditions.md): `HASTE`

[중첩 우선순위](../core-rules/conditions.md): 12

## 지속 효과: 감속: 행동

[감속: 행동](../features/passive/slow-actions.md)

행동과 추가 행동을 둘 다 할 수는 없다. 행동을 하면 추가 행동을 잃으며, 그 반대도 마찬가지다.

또한 턴마다 1회를 초과해 공격할 수 없다.

## 지속 효과: 감속: 시전

[감속: 시전](../features/passive/slow-casting.md)

[행동](../core-rules/resources.md) 1개를 소모하는 주문을 시전하면 d20을 굴린다. 11 이상이 나오면 준비 단계에 머물며 턴을 건너뛴다. 다음 턴에 행동 포인트를 소모해 시전을 마쳐야 한다. 행동 포인트가 없으면 주문은 취소된다.

## 비고

- [반응](../core-rules/resources.md) 자원만 막는다. 다른 [반응](../core-rules/reactions.md)의 사용은 막지 않는다.

## 버그

- [감속: 시전](../features/passive/slow-casting.md)은 작동하지 않으며, 감속 상태인 크리처가 시전한 주문은 지연되지 않는다.
- [감속: 행동](../features/passive/slow-actions.md)은 크리처가 자기 턴의 공격과 공격 사이에 어떤 식으로든 감속 상태가 되지 않는 한, 여러 번 공격하는 것을 막지 못한다.

## 감속의 출처

- [감속 두루마리](../items/consumables/scroll-of-slow.md)
- [먹잇감 감속기](../features/passive/prey-decelerator.md)
- [피투성이 뼈톱](../features/actions/bloody-bonesaw.md)
- [잔혹한 예속](../features/actions/brutal-servitude.md)
- [냉기 범람](../features/actions/chilling-overflow.md)
- [나방 떼: 강력한 실명의 무리](../features/actions/flurry-of-moths-mighty-blinding-swarm.md)
- [감속](../spells/level-3/slow.md)
- [야생 마법: 감속](../features/actions/wild-magic-slow.md)
- [인대 절개](../features/actions/incise-ligaments.md)

## 같은 중첩 ID를 가진 상태

탐험가/균형/전술가명예

[중첩 ID](../core-rules/conditions.md)가 `SLOW`인 상태는 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [블랙홀](black-hole-condition.md) | • 블랙홀이 주변 크리처를 끌어당기고 3d10+4 [역장](../core-rules/damage-types/force.md) 피해를 준다. 주변 범위는 [험지](difficult-terrain.md)가 되며 그 안의 크리처를 감속시킬 수 있다.*[[참고: 버그](black-hole-condition.md)]* |
| [정신 붕괴](mindbroken.md) | • 영향을 받은 개체는 정신을 산산이 부수는 네더브레인의 힘에 감속된다. |
| [진흙에 흠뻑 젖음](mud-drenched.md) | • 걸쭉한 진흙 때문에 [이동 속도](../core-rules/resources.md)가 절반이 되고, [방어력](../core-rules/armour-class.md)과 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)이 2 감소한다. |
| [감속](slowed-black-hole.md) | • 영향을 받은 개체의 [이동 속도](../core-rules/resources.md)가 절반이 되고, [방어력](../core-rules/armour-class.md)과 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)이 2 감소한다.<br>• 이 개체는 [반응](../core-rules/resources.md)을 사용할 수 없고 턴마다 1회를 초과해 공격할 수 없으며,*[[참고: 버그](slowed-black-hole.md)]* [행동](../core-rules/resources.md)과 [추가 행동](../core-rules/resources.md) 중 하나만 할 수 있다.<br>• 시전한 주문이 1턴 지연될 수 있다.*[[참고: 버그](slowed-black-hole.md)]* |
| 감속 | • 영향을 받은 개체의 [이동 속도](../core-rules/resources.md)가 절반이 되고, [방어력](../core-rules/armour-class.md)과 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)이 2 감소한다.<br>• 이 개체는 [반응](../core-rules/resources.md)을 사용할 수 없고*[참고 사항 참조]* 턴마다 1회를 초과해 공격할 수 없으며,*[참고: 버그]* [행동](../core-rules/resources.md)과 [추가 행동](../core-rules/resources.md) 중 하나만 할 수 있다.<br>• 시전한 주문이 1턴 지연될 수 있다.*[참고: 버그]* |

[중첩 ID](../core-rules/conditions.md)가 `HASTE`인 상태는 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [흡수한 정수: 일라세라](absorbed-essence-illasera.md) | • [사레복](../creatures/sarevok-anchev.md)은 영구적으로 [신속](hastened-condition.md) 상태이며, [마비](paralysed.md)나 [포박](restrained.md) 상태가 되지 않고 어떤 방식으로도 이동 속도가 감소하지 않는다. |
| [블랙홀](black-hole-condition.md) (명예 모드 전용) | • 블랙홀이 주변 크리처를 끌어당기고 3d10+4 [역장](../core-rules/damage-types/force.md) 피해를 준다. 주변 범위는 [험지](difficult-terrain.md)가 되며 그 안의 크리처를 감속시킬 수 있다.*[[참고: 버그](black-hole-condition.md)]* |
| [천상의 가속](celestial-haste-condition.md) | • 영향을 받은 개체는 [방어력](../core-rules/armour-class.md)에 +2 보너스를 받고 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 얻으며, [이동 속도](../core-rules/resources.md)가 9 m (30 ft) 증가하고,*[[참고: 버그](celestial-haste-condition.md)]* 턴마다 [행동](../core-rules/resources.md)을 하나 더 할 수 있다. |
| [가속 포자](haste-spores-condition.md) | • 영향을 받은 개체는 [방어력](../core-rules/armour-class.md)에 +2 보너스를 받고 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 얻으며, [이동 속도](../core-rules/resources.md)가 9 m (30 ft) 증가하고,*[[참고: 버그](haste-spores-condition.md)]* 턴마다 [행동](../core-rules/resources.md)을 하나 더 할 수 있다. |
| [신속](hastened-condition.md) | • 크리처는 [방어력](../core-rules/armour-class.md)에 +2 보너스를 받고 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 얻으며, [이동 속도](../core-rules/resources.md)가 9 m (30 ft) 증가하고,*[[참고: 버그](hastened-condition.md)]* 턴마다 [행동](../core-rules/resources.md)을 하나 더 할 수 있다.<br>• 상태가 끝나면 크리처는 [무기력](lethargic.md) 상태가 된다. |
| [정신 성역: 가속](mind-sanctuary-haste.md) (명예 모드 전용) | • 영향을 받은 개체는 [방어력](../core-rules/armour-class.md)에 +2 보너스를 받고 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 얻으며, [이동 속도](../core-rules/resources.md)가 9 m (30 ft) 증가하고,*[[참고: 버그](mind-sanctuary-haste.md)]* 턴마다 [행동](../core-rules/resources.md)을 하나 더 할 수 있다.<br>• 상태가 끝나면 크리처는 [무기력](lethargic.md) 상태가 된다.*[[참고: 버그](mind-sanctuary-haste.md)]*<br>• 신속 상태인 크리처는 추가로 얻은 행동으로 [추가 공격](../features/passive/extra-attack.md)을 사용할 수 없다. |
| [정신 붕괴](mindbroken.md) (명예 모드 전용) | • 영향을 받은 개체는 정신을 산산이 부수는 네더브레인의 힘에 감속된다. |
| [진흙에 흠뻑 젖음](mud-drenched.md) (명예 모드 전용) | • 걸쭉한 진흙 때문에 [이동 속도](../core-rules/resources.md)가 절반이 되고, [방어력](../core-rules/armour-class.md)과 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)이 2 감소한다. |
| [감속](slowed-black-hole.md) (명예 모드 전용) | • 영향을 받은 개체의 [이동 속도](../core-rules/resources.md)가 절반이 되고, [방어력](../core-rules/armour-class.md)과 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)이 2 감소한다.<br>• 이 개체는 [반응](../core-rules/resources.md)을 사용할 수 없고 턴마다 1회를 초과해 공격할 수 없으며,*[[참고: 버그](slowed-black-hole.md)]* [행동](../core-rules/resources.md)과 [추가 행동](../core-rules/resources.md) 중 하나만 할 수 있다.<br>• 시전한 주문이 1턴 지연될 수 있다.*[[참고: 버그](slowed-black-hole.md)]* |
| 감속 (명예 모드 전용) | • 영향을 받은 개체의 [이동 속도](../core-rules/resources.md)가 절반이 되고, [방어력](../core-rules/armour-class.md)과 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)이 2 감소한다.<br>• 이 개체는 [반응](../core-rules/resources.md)을 사용할 수 없고*[참고 사항 참조]* 턴마다 1회를 초과해 공격할 수 없으며,*[참고: 버그]* [행동](../core-rules/resources.md)과 [추가 행동](../core-rules/resources.md) 중 하나만 할 수 있다.<br>• 시전한 주문이 1턴 지연될 수 있다.*[참고: 버그]* |
| [검 거미의 가속](sword-spiders-haste.md) | • 영향을 받은 개체는 [방어력](../core-rules/armour-class.md)에 +2 보너스를 받고 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 얻으며, [이동 속도](../core-rules/resources.md)가 두 배가 되고, 턴마다 [행동](../core-rules/resources.md)을 하나 더 할 수 있다. |
