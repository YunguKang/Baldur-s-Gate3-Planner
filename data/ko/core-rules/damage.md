---
id: damage
title_en: Damage
title_ko: 피해
translation: {status: draft, translator: fable, glossary: 0.2-draft}
section: core-rules
source_url: https://bg3.wiki/wiki/Damage
source_revision: 417489
source_lastmod: '2026-11-23T05:26:14Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Gameplay mechanics
---

# 피해 (Damage)

> 게임의 피해 계산 전반은 [피해 메커니즘](damage-mechanics.md)을 참고한다.

**피해**는 위협이 얼마나 치명적인지를 나타내는 수치다. [크리처](creatures.md)가 *피해를 받으면* 현재 [생명력](https://bg3.wiki/wiki/Hit_point) 총량이 명시된 양만큼 줄어든다.

피해는 [공격](attacks.md)과 그 밖의 해로운 [행동](actions.md), 그리고 여러 [상태](conditions.md)로 *준다*.

## 피해 굴림

> 이 문단은 [주사위 굴림 § 피해 굴림](dice-rolls.md)에서 발췌한 것이다.[편집]

[무기](https://bg3.wiki/wiki/Weapon), [주문](https://bg3.wiki/wiki/Spell), 클래스 [행동](resources.md), [상태](conditions.md)가 주는 기본 피해는 보통 피해 굴림으로 정해진다. 피해 굴림에는 항상 연관된 [피해 유형](damage.md)이 있으며 주사위 표기로 나타낸다(예: 1d4 [관통](https://bg3.wiki/wiki/Piercing) 또는 2d6 [화염](../unsorted/fire.md)).

### 피해 수정치

피해 굴림에 더하는 수정치는 주사위를 여러 개 굴리더라도 출처당 *한 번*만 더한다.

능력치 수정치가 피해 굴림에 더해지는지는 공격에 따라 다르다:

- 무기 공격을 할 때 공격하는 크리처는 보통 명중 굴림과 피해 굴림 모두에 같은 능력치 수정치를 더한다.
- 주문과 주문 공격의 피해 굴림에는 보통 능력치 수정치가 더해지지 않으며, [고통의 파동](https://bg3.wiki/wiki/Agonising_Blast) 같은 특성이 따로 허용하는 경우만 예외다. 주문 설명에는 나와 있지 않지만, [그림자 검](https://bg3.wiki/wiki/Shadow_Blade)은 [화염 검](https://bg3.wiki/wiki/Flame_Blade)과 달리 무기 공격을 할 때 시전자의 근력 수정치와 민첩 수정치 중 높은 쪽을 피해에 더한다.

숙련 보너스는 피해 굴림에 더해지지 않는다. 단, [그림자에 젖은 일격](https://bg3.wiki/wiki/Shadowsoaked_Blow)처럼 사용하는 공격에 그렇게 명시되어 있거나, [헥스블레이드의 저주](https://bg3.wiki/wiki/Hexblade's_Curse) 같은 특성이 허용하는 경우는 예외다.

#### 예시

[단검](https://bg3.wiki/wiki/Daggers)으로 공격에 성공하면 기본 1d4 [관통](https://bg3.wiki/wiki/Piercing) 피해를 준다. 이는 사면체 주사위 하나를 굴려 피해를 정한다는 뜻이며, 합계 1에서 4의 관통 피해가 된다. 대부분의 무기는 피해 주사위를 하나 쓰지만 두 개를 쓰는 무기도 있다. [대검](https://bg3.wiki/wiki/Greatswords)으로 공격에 성공하면 2d6 [참격](https://bg3.wiki/wiki/Slashing) 피해를 주며, 육면체 주사위 두 개를 굴려 합계 2에서 12의 참격 피해가 된다. 피해를 주는 주문은 대개 더 많은 주사위를 굴린다. 예를 들어 [화염구](../spells/level-3/fireball.md)에 휘말린 크리처는 8d6 [화염](../unsorted/fire.md) 피해를 받지만, [내성 굴림](https://bg3.wiki/wiki/Saving_throw)에 성공하면 절반으로 줄일 수 있다.

### 공격

일반적으로 공격으로 대상에게 피해를 주려면 공격자가 먼저 명중 굴림에 성공해야 한다. 명중 굴림은 대상의 [방어도](armour-class.md)를 상대로 굴린다. 굴림이 대상의 방어력 이상이면 공격은 *명중*이며, 공격자는 이어서 피해를 굴린다. 결과가 대상의 방어력보다 낮으면 공격은 *빗나감*이며 피해를 굴리지 않는다. 다만 빗나가도 피해를 주는 경우(예: [끈기](https://bg3.wiki/wiki/Tenacity))나, 공격과 관련된 다른 출처에서 피해가 적용되는 경우(예: [화염 화살](https://bg3.wiki/wiki/Arrow_of_Fire) 같은 범위 효과)도 있다.

#### 명중 굴림 수정치

> 이 문단은 [주사위 굴림 § 명중 굴림 수정치](dice-rolls.md)에서 발췌한 것이다.[편집]

명중 굴림은 항상 연관된 능력치를 사용한다:

- 비무장 공격, 근접 무기 공격, 투척 무기 공격은 대체로 공격하는 크리처의 [근력](abilities/strength.md) 수정치를 더한다.
- 원거리 무기로 하는 공격은 크리처의 [민첩](abilities/dexterity.md) 수정치를 더한다.
- [교묘함](../unsorted/finesse.md) 속성이 있는 무기의 공격, 또는 [무술: 날렵한 공격](https://bg3.wiki/wiki/Martial_Arts:_Dextrous_Attacks)을 가진 크리처의 [몽크](../classes/monk.md) 무기 공격과 비무장 공격은 공격자의 근력 수정치와 민첩 수정치 중 높은 쪽을 더한다.
- 주문 공격은 시전자의 [주문 시전 능력치 수정치](../spells/spells.md)를 더하며, 이는 대체로 [클래스](../classes/classes.md)에 따라 정해진다.

주문 공격, 비무장 공격, 공격자가 숙련된 무기로 하는 공격은 [숙련](proficiency.md) 보너스도 더한다. 특정 공격은 추가 수정치도 더한다:

- 공격자가 [마법 부여](https://bg3.wiki/wiki/Enchantment) 무기를 사용하면 +1에서 +3까지의 마법 부여 수치가 더해진다.
- [고지대 규칙](high-ground-rules.md)에 따라, 최소 2.5 m (8 ft) 위에서 공격하면 명중 굴림에 +2 보너스가 적용되고, 최소 2.5 m (8 ft) 아래에서 공격하면 -2 페널티가 적용된다.

명중 굴림은 다음으로도 수정된다:

- [클래스](../classes/classes.md) [특성](features.md) - 예: [궁술](https://bg3.wiki/wiki/Archery)
- [도포제](../items/consumables/coatings.md) - 예: [희석된 예리함의 기름](https://bg3.wiki/wiki/Diluted_Oil_of_Sharpness)
- [상태](conditions.md) - 예: [번개 충전](https://bg3.wiki/wiki/Lightning_Charges)
- [재주](../feats/feats.md) - 예: [명사수](https://bg3.wiki/wiki/Sharpshooter)
- [아이템](../items/items.md) - 예: [민첩의 장갑](https://bg3.wiki/wiki/Gloves_of_Dexterity)
- [주문](../spells/spells.md) - 예: [축복](https://bg3.wiki/wiki/Bless)

전체 목록은 [명중 굴림에 영향을 주는 특성 및 아이템 목록](https://bg3.wiki/wiki/List_of_features_and_items_that_affect_attack_rolls)을 참고한다.

#### 치명타

> 이 문단은 [주사위 굴림 § 치명타](dice-rolls.md)에서 발췌한 것이다.[편집]

> 주 문서: [치명타](critical-hit.md)

크리처가 명중 굴림에서 내추럴 20을 굴리면 그 공격은 치명타다. 치명타는 대상의 방어력과 관계없이 자동으로 명중하며, 공격자는 피해를 정할 때 평소의 두 배만큼 주사위를 굴린다. 여기에는 [강타](https://bg3.wiki/wiki/Smite)나 [전투 기법](https://bg3.wiki/wiki/Manoeuvres)에서 오는 추가 주사위도 포함된다. 다만 일부 아이템(예: [아다만틴 방패](https://bg3.wiki/wiki/Adamantine_Shield))은 치명타에 면역을 부여하여 치명타를 일반 명중 굴림으로 취급한다.

수정치와 고정 보너스(즉 주사위가 관여하지 않는 모든 보너스)는 두 배가 되지 않으며, 크리처의 해당 능력치 수정치도 마찬가지다.

일부 재주, 클래스 특성, 아이템은 [치명타 기준값을 1 낮춰](critical-hit.md), 명중 굴림에서 19나 20을 굴리면 치명타가 나게 한다. 이 효과는 출처가 여럿이면 중첩되어 치명타 기준값이 19 아래로 내려갈 수 있다.

[아다만틴](https://bg3.wiki/wiki/Adamantine) 무기가 물체를 타격하면 그 명중은 항상 치명타다.

## 피해 유형

모든 피해에는 *피해 유형*이 있으며, 모두 13가지다:

타격, 관통, 참격 피해는 묶어서 **물리 피해**라고 부르기도 한다. 산성, 냉기, 화염, 번개, 독, 천둥 피해는 묶어서 **원소 피해**라고 부르기도 한다. 다만 물리가 아닌 다른 피해 유형도 이따금 "원소 피해"로 취급되며(보통 포함되는 유형 일부가 제외되기도 한다), [수정 피부](https://bg3.wiki/wiki/Crystal_Skin), [원소 반격](https://bg3.wiki/wiki/Elemental_Retort), [저항의 껍질](https://bg3.wiki/wiki/Shell_of_Resistance_(condition)), [오작동하는 저항의 껍질](https://bg3.wiki/wiki/Malfunctioning_Shell_of_Resistance_(condition)) 같은 특성에서 그 예를 볼 수 있다.

이 위키는 피해 유형이 사용 중인 무기의 *주* 피해 유형에 따라 정해질 때 **무기 피해**라는 용어를 쓰기도 한다. 근접이든 원거리든 거의 모든 무기는 물리 피해 유형 중 하나를 주지만, [네어 미서](https://bg3.wiki/wiki/Ne'er_Misser) 같은 예외도 있다. 예를 들어 적에게 [사냥꾼의 표식](https://bg3.wiki/wiki/Hunter's_Mark)을 시전한 뒤 대부분의 장검으로 공격하면 추가 참격 피해를 주고, 대부분의 핸드 크로스보우로 공격하면 추가 관통 피해를 준다. 그러나 네어 미서는 주 피해 유형이 역장이므로 네어 미서로 공격하면 추가 역장 피해를 준다. 또 다른 예는 [화염 검](https://bg3.wiki/wiki/Flame_Blade_(weapon))이나 [그림자 검](https://bg3.wiki/wiki/Shadow_Blade_(weapon))으로 [암습](https://bg3.wiki/wiki/Sneak_Attack_(Melee))을 쓰는 경우로, 이때 암습은 각각 화염 피해나 정신 피해를 준다.

피해의 출처에 크기가 다른 주사위나 서로 다른 피해 유형이 섞여 있으면, 사이에 더하기 기호를 두고 따로 적는다(예: 1d8 [관통](https://bg3.wiki/wiki/Piercing) + 1d4 [화염](../unsorted/fire.md)). 각 피해 유형은 따로 적용된다. 자세한 내용은 [피해 메커니즘](damage-mechanics.md)을 참고한다.

### 저항, 취약, 면역

> 주 문서: [저항](resistances.md)

크리처의 [저항](resistances.md)은 그 크리처가 어떤 피해 유형에 면역, 저항, 취약을 가지는지 정한다:

- 해당 피해 유형에 저항이 있는 크리처가 받는 피해는 *절반*이 된다.
- 해당 피해 유형에 취약이 있는 크리처가 받는 피해는 *두 배*가 된다.
- 해당 피해 유형에 면역이 있는 크리처가 받는 피해는 *0으로 줄어든다*.

같은 유형에 대한 저항과 취약은 서로 상쇄되지만, 면역에는 영향을 주지 않는다.

## 피해 굴림의 수학

> 이 문단은 [주사위 굴림 § 피해 굴림의 수학](dice-rolls.md)에서 발췌한 것이다.[편집]

주사위 굴림의 수학 때문에, 예컨대 1d8과 2d4의 차이는 2d4 굴림의 최솟값이 2로 더 높다는 것만이 아니다. d8에서는 각 결과가 같은 확률로 나온다. 5가 나올 확률과 8이 나올 확률이 같다. 반면 2d4 굴림은 통계적으로 합계 8보다 합계 5가 나올 가능성이 더 높다. 이는 가능한 모든 결과를 나타낸 표로 보면 더 잘 설명된다:

| + | + | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| 1번째 굴림 | 1 | 2 | 3 | 4 | 5 |
| 1번째 굴림 | 2 | 3 | 4 | 5 | 6 |
| 1번째 굴림 | 3 | 4 | 5 | 6 | 7 |
| 1번째 굴림 | 4 | 5 | 6 | 7 | 8 |

합계의 가능한 경우 중 5가 얼마나 자주 나타나는지(16가지 중 4가지)와 8이 얼마나 자주 나타나는지(16가지 중 1가지)를 비교해 보자. 이는 2d4 굴림이 5의 피해가 될 확률은 25%이지만 8의 피해가 될 확률은 6.25%뿐이라는 뜻이다. 한편 1d8 굴림은 8가지 경우 중 1가지(12.5%)가 8이므로 최대 피해값인 8이 나올 확률이 실제로 더 높다. 그러나 2d4의 평균 굴림은 5 피해이고 1d8의 평균 굴림은 4.5에 그친다. 따라서 2d4는 대체로 피해량이 더 일정하고 장기적으로 더 높은 굴림 결과를 낸다.

## 같이 보기

- 분류:피해의 출처
