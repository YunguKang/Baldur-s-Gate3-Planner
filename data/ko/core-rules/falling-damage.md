---
id: falling-damage
title_en: Falling damage
title_ko: 낙하 피해
translation: {status: draft, translator: fable, glossary: 0.2-draft}
section: core-rules
source_url: https://bg3.wiki/wiki/Falling_damage
source_revision: 439264
source_lastmod: '2026-11-22T05:42:47Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Gameplay mechanics
- Sources of Bludgeoning damage
---

# 낙하 피해 (Falling damage)

**낙하 피해**는 크리처가 충분한 거리를 떨어졌을 때 [생명력](hit-points.md)에 [타격](https://bg3.wiki/wiki/Bludgeoning) 피해의 형태로 입는 [피해](damage.md)이다. 낙하 피해는 주로 높은 곳에서 [도약](../features/actions/jump.md)하거나, 높은 곳에서 [밀쳐짐](../features/actions/shove.md) 또는 [투척](../features/actions/throw.md)을 당하거나, 밀어내는 효과가 있는 주문과 능력으로 떠밀릴 때 발생한다[note 1]. 낙하 피해는 낙하 높이에 비례하며, 충분히 높은 곳에서 떨어지면 크리처가 넘어짐 상태가 될 수도 있다.

## 낙하 피해 계산

*발더스 게이트 3*는 크리처가 10ft 떨어질 때마다 1d6의 피해를 받는 D&D 5e 표준 낙하 피해 규칙을 쓰지 않는다.[1] 대신 피해가 일정하고 낙하 높이가 늘수록 더 세분화되어 증가하는 자체 공식을 쓴다. 게임에서 쓰는 계산에는 반올림이 많이 들어가는 것으로 보이므로, 실제로 받는 피해가 직접 계산한 값과 항상 정확히 일치하지는 않을 수 있다.

낙하로 받는 피해량은 낙하 높이에 따라 선형으로 증가하며, 크리처의 최대 생명력([임시 생명력](https://bg3.wiki/wiki/Temporary_Hit_Points) 포함)의 일정 비율만큼 피해를 준다.

- 4 m (13 ft) 미만의 낙하는 피해를 주지 않는다.
- 4 m (13 ft)를 넘는 낙하는 크리처 최대 생명력의 2%에서 시작해 추가로 0.2m 떨어질 때마다 1%씩 더 늘어나는 피해를 준다. 많은 실험에 따르면 정확한 공식은 다음과 같아 보인다.

낙하 피해=(최대 HP+임시 HP)×(높이−4)17+1 (높이≥4m일 때)

- 피해 저항 수정 요소가 없다면 21 m (70 ft)에 조금 못 미치는 낙하는 HP가 가득 찬 상태에서도 치명적이다. 협곡이나 플레이 가능한 게임 영역 밖으로 떨어지면 항상 사망한다.
- [변위](https://bg3.wiki/wiki/Displace)를 사용하는 크리처는 자신의 행동 때문에 낙하 피해를 받는 모든 크리처에게 추가로 1d8 [정신](https://bg3.wiki/wiki/Psychic) 피해를 준다.
- 도약이 아니라 한 크리처가 다른 크리처를 던지거나 밀쳐서 낙하가 일어난 경우, [번개 충전](https://bg3.wiki/wiki/Lightning_Charges)이나 [냉담한 빛의 반지](https://bg3.wiki/wiki/Callous_Glow_Ring)처럼 피해에 영향을 주는 특정 아이템이나 상태도 낙하 피해에 더해진다.[2] 이 피해 보너스는 낙하 피해를 받는 크리처 쪽이 해당 아이템이나 상태를 가지고 있어도 적용된다.

피해를 받을 만큼 높은 곳에서 도약할 때는 지정한 위치로 뛰어내리면 크리처가 받을 피해가 툴팁에 표시된다. 피해가 크리처를 죽이기에 충분하면 대신 "사망"이라는 문구가 표시된다. 이 툴팁은 낙하 피해 저항으로 줄어든 피해는 정확히 보여 주지만, 타격 피해에 저항이 있는 크리처에게는 여전히 전체 피해량을 잘못 표시한다. 변위나 다른 효과로 인한 추가 피해는 이 툴팁에 포함되지 않으며, [중갑의 달인](https://bg3.wiki/wiki/Heavy_Armour_Master) 같은 특성의 고정 피해 감소도 포함되지 않는다. 이 툴팁은 낙하 높이가 충분하지 않더라도 크리처가 낙하로 넘어질 수 있다고 항상 표시한다.

### 넘어짐

낙하한 크리처는 착지할 때 [넘어짐](../conditions/prone.md) 상태가 될 수도 있다. 낙하 피해가 최대 HP의 25%를 넘으면 크리처는 항상 넘어진다[3]. 낙하 피해 저항이 없는 캐릭터는 약 8m / 27ft, 낙하 피해 저항이 있는 크리처는 12.3m / 40ft의 낙하가 여기에 해당한다. 타격 피해에는 저항이 있지만 낙하 피해 자체에는 저항이 없는 크리처는 최대 HP의 12.5%만 피해로 받더라도 8m / 27ft 낙하에서 넘어진다. 마찬가지로 고정 피해 감소도 이 기준에 영향을 주지 않는다.

### 예시

낙하 피해 저항이 없는 크리처가 5.4m / 17.7ft 높이에서 떨어지면, 최대 생명력의 2%에 더해 피해가 시작된 뒤 높이 0.2m / 0.6ft마다 1%씩의 피해를 받을 것으로 예상된다. 이 경우 5.4m / 17.7ft 낙하로 2% + 7%, 즉 크리처 최대 생명력의 약 9%가 된다. 낙하 높이가 8m / 27ft 미만이므로 크리처는 넘어지지 않는다. 낙하가 밀치기나 던지기로 일어났고 둘 중 한 크리처가 [냉담한 빛의 반지](https://bg3.wiki/wiki/Callous_Glow_Ring)를 착용하고 있다면, 떨어지는 크리처는 추가로 2의 광휘 피해도 입는다.

## 낙하 피해 저항과 면역

낙하 피해에 대한 [저항](https://bg3.wiki/wiki/Resistance)과 [면역](https://bg3.wiki/wiki/Immunity)을 얻는 방법은 많다. 주문과 소모품으로 얻는 일시적인 것도 있고, 특정 클래스 특성이나 지속 효과 특성으로 얻는 영구적인 것도 있다.

타격 피해 저항을 주는 것은 모두 크리처에게 낙하 피해 저항을 주며, [마법 판금](https://bg3.wiki/wiki/Magical_Plate) 같은 지속 효과 특성도 피해를 줄인다. 이와 별도로 낙하 피해에만 저항이나 면역을 주는 것도 있다. 크리처가 타격 피해 저항과 낙하 피해 저항을 모두 가지면 두 효과가 중첩되어 받는 낙하 피해가 75% 감소한다. 낙하 피해 저항은 크리처의 캐릭터 시트 저항 항목에 표시되지 않으며, 주요 특성 목록에서만 확인할 수 있다.

### 저항을 주는 것

- [이층 작업: 낙하](https://bg3.wiki/wiki/Second-Story_Work:_Falling): 로그가 레벨 3에서 [시프](https://bg3.wiki/wiki/Thief) 하위 클래스를 선택하면 얻는 클래스 특성.[4]
- [느린 낙하](https://bg3.wiki/wiki/Slow_Fall): 몽크가 레벨 4에서 얻는 반응.
- [야수의 형상: 침팬지](https://bg3.wiki/wiki/Aspect_of_the_Beast:_Chimpanzee): [야생의 심장](../classes/subclasses/wildheart.md) 하위 클래스를 선택한 바바리안이 레벨 6 또는 10에서 고를 수 있는 클래스 특성.
- [고양이의 우아함](https://bg3.wiki/wiki/Cat's_Grace): [능력 강화](https://bg3.wiki/wiki/Enhance_Ability)의 변형으로, 바드, 클레릭, 드루이드, 소서러가 레벨 3에서 쓸 수 있으며 [우아한 옷](https://bg3.wiki/wiki/The_Graceful_Cloth)으로도 얻을 수 있다.
- [고양이의 낙법](https://bg3.wiki/wiki/Feline_Fall): [고양이](https://bg3.wiki/wiki/Cat) 고유의 지속 효과 특성.
- [야생 변신: 고양이](https://bg3.wiki/wiki/Wild_Shape:_Cat_(condition)): 고양이 야생 변신

### 면역을 주는 것

- [깃털 낙하](https://bg3.wiki/wiki/Feather_Fall_(condition)): [깃털 낙하](https://bg3.wiki/wiki/Feather_Fall), [깃털 낙하 물약](https://bg3.wiki/wiki/Potion_of_Feather_Fall), [깃털 낙하 주문서](https://bg3.wiki/wiki/Scroll_of_Feather_Fall), [까마귀 징표](https://bg3.wiki/wiki/Corvid_Token)가 부여하는 상태.
- [거미줄](https://bg3.wiki/wiki/Web): 이 주문이 만든 [거미줄](https://bg3.wiki/wiki/Web_(surface)) 표면에 착지하면 높이에 관계없이 모든 낙하 피해가 무효화된다.
- [바람의 장막](https://bg3.wiki/wiki/Veil_of_the_Wind): [니룰나](https://bg3.wiki/wiki/Nyrulna)가 부여하는 지속 효과 특성.
- [아스트랄 중력](https://bg3.wiki/wiki/Astral_Gravity): [아스트랄계](https://bg3.wiki/wiki/Astral_Plane)와 [섀도펠](https://bg3.wiki/wiki/Shadowfell)에서 부여되는 상태.
- [초자연적](https://bg3.wiki/wiki/Unearthly): [폴터가이스트](https://bg3.wiki/wiki/Poltergeist) 고유의 지속 효과 특성.
- [야생 변신: 다이어 레이븐](https://bg3.wiki/wiki/Wild_Shape:_Dire_Raven_(condition)): 다이어 레이븐 야생 변신.
- [야생 변신: 거대 거미](https://bg3.wiki/wiki/Wild_Shape:_Giant_Spider_(condition)): 거대 거미 야생 변신.

## 압사 피해

떨어지는 개체에 맞은 개체(물체 또는 크리처)는, 떨어지는 개체의 무게가 0.5 kg (1 lb) 이상이고 4 m (13 ft) 이상의 높이에서 떨어졌다면[5] 다음 공식에 따라 압사 피해를 받는다. 여기서 무게는 그램 단위,[6] 낙하 높이는 미터 단위이며, round()는 가장 가까운 정수로 반올림한다.

압사 피해=round((무게⋅0.000005+1)⋅낙하 높이−1)

## 도전 과제

- **밀어 떨어뜨리기**: 낙하 피해로 크리처를 처치한다.

## 비고 및 참조

1. ↑ 낙하 피해를 일으킬 수 있는 능력에는 [AddFallDamageOnLand](https://bg3.wiki/wiki/AddFallDamageOnLand_(spell_flag)) 주문 플래그가 있다.

1. ↑ [https://www.dndbeyond.com/sources/basic-rules/adventuring#Falling](https://www.dndbeyond.com/sources/basic-rules/adventuring#Falling)
2. ↑ 이 추가 피해는 DamageBonus()를 쓰면서 발동 조건으로 비무장, 무기, 주문 공격을 요구하지 않는 지속 효과나 상태에서만 더해진다.[*검증 필요*]
3. ↑ 이 값은 `Public/Shared/Stats/Generated/Data/Data.txt`에 정의된 `FallDamagePronePercent`로 결정된다
4. ↑ 이층 작업은 낙하 피해를 50%가 아니라 75% 줄이는 오류가 있는 것으로 보인다. 다만 넘어지지 않고 떨어질 수 있는 거리가 일반 저항보다 늘어나지는 않는다.
5. ↑ 이는 `Public/Shared/Stats/Generated/Data/Data.txt`에 정의된 `FallImpactMinWeight`와 `FallDamageMinimumDistance`로 결정된다.
6. ↑ 이 매개변수는 `Public/Shared/Stats/Generated/Data/Data.txt`에 정의된 `FallImpactConstant`로 결정된다.
