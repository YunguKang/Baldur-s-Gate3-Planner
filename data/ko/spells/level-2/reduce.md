---
id: reduce
title_en: Reduce
title_ko: 축소
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-2
source_url: https://bg3.wiki/wiki/Reduce
source_revision: 445132
source_lastmod: '2026-11-28T13:23:16Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Transmutation spells
- Constitution saving throws
- Actions
uids:
- Target_Reduce
properties:
  Cost: Action + Level 2 Spell Slot
  Details:
  - CON Save
  - 'Range: 9 m (30 ft)'
  - Concentration
---

# 축소 (Reduce)

> 참고: [축소 (두에르가)](https://bg3.wiki/wiki/Reduce_(duergar))

**축소**는 [2레벨 변환술 주문](https://bg3.wiki/wiki/Spells)이다. 주문시전자가 크리처의 몸 크기를 줄일 수 있게 한다. 영향을 받는 크리처는 무기 피해가 줄어들고 [근력](https://bg3.wiki/wiki/Strength) [판정](https://bg3.wiki/wiki/Ability_Check)과 [내성 굴림](https://bg3.wiki/wiki/Saving_Throw)에 [불리점](https://bg3.wiki/wiki/Disadvantage)을 받는다.

## 설명

크리처를 더 작게 만든다.

대상의 무기는 피해를 **1d4** 덜 준다 (최소 1 피해). 대상은 [근력](https://bg3.wiki/wiki/Strength) [판정](https://bg3.wiki/wiki/Ability_Check)과 [내성 굴림](https://bg3.wiki/wiki/Saving_Throw)에 [불리점](https://bg3.wiki/wiki/Disadvantage)을 받는다.

## 속성

- **비용**: [행동](https://bg3.wiki/wiki/Resources#Action) + [2레벨 주문 슬롯](https://bg3.wiki/wiki/Spells#Spell_slots)
- **세부 정보**
  - [건강](https://bg3.wiki/wiki/Constitution) [내성 굴림](https://bg3.wiki/wiki/Saving_throws)
  - 사거리: 9 m (30 ft)
  - [집중](https://bg3.wiki/wiki/Concentration)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이점은 없다.

## 기술 정보

UID

`Target_Reduce`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsLinkedSpellContainer](https://bg3.wiki/wiki/IsLinkedSpellContainer_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 축소

**[축소](https://bg3.wiki/wiki/Reduced)**

지속 시간: 10턴

[건강](https://bg3.wiki/wiki/Constitution) [내성 굴림](https://bg3.wiki/wiki/Saving_throws) ([주문 내성 난이도](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- [크기](https://bg3.wiki/wiki/Size)가 줄어든다.
- 무기 공격은 피해를 **1d4** 덜 주고, 영향을 받는 개체는 [근력](https://bg3.wiki/wiki/Strength) [판정](https://bg3.wiki/wiki/Ability_Check)과 [내성 굴림](https://bg3.wiki/wiki/Saving_Throw)에 [불리점](https://bg3.wiki/wiki/Disadvantage)을 받는다.
- [운반 한도](https://bg3.wiki/wiki/Carrying_capacity)도 25% 줄어든다.

## 습득 방법

이 주문은 다음 주문의 변형이다:<br>[확대/축소](https://bg3.wiki/wiki/Enlarge/Reduce)

## 비고

- [건강](https://bg3.wiki/wiki/Constitution) [내성 굴림](https://bg3.wiki/wiki/Saving_Throw)은 파티원이 아닌 대상에게 주문을 시전할 때만 적용된다.
- 축소는 대상 크리처의 [크기](https://bg3.wiki/wiki/Creature_Size)를 한 단계 작은 등급으로 줄인다. 예를 들어 [중형](https://bg3.wiki/wiki/Medium) 크리처는 [소형](https://bg3.wiki/wiki/Small)이 된다. 크리처 모델의 크기도 33% 줄어든다.
- 축소는 대상 크리처의 무게도 원래 무게 / 2.35로 줄인다. 새 무게가 새 크기 등급의 최대 무게(예: [소형](https://bg3.wiki/wiki/Small)으로 줄었다면 40 kg)를 넘으면, 무게는 그 등급의 최댓값으로 정해진다. 자세한 내용은 [크리처 크기](https://bg3.wiki/wiki/Creature_Size) 문서를 참고한다.
- 축소 상태인 크리처는 [밀치기](https://bg3.wiki/wiki/Shove) 무게 한도가 크게 낮아진다. 자세한 내용은 [최대 밀치기 무게](https://bg3.wiki/wiki/Shove#Max_weight)를 참고한다.
- 반면 축소는 축소 상태인 크리처가 [던지거나](https://bg3.wiki/wiki/Throw) [임기응변 근접 무기](https://bg3.wiki/wiki/Improvised_Melee_Weapon)로 휘두를 수 있는 물체의 무게에는 영향을 주지 않는다. 다만 축소 상태인 크리처 자체는 던지거나 즉석 무기로 쓰기가 더 쉬워진다.
- 이 주문의 크기 변화는 [변장](https://bg3.wiki/wiki/Disguise_Self)의 크기 변화와 중첩되므로, 초소형 크리처가 될 수 있다 (소형 종족 + 축소). 초소형 크리처는 배관처럼 아주 좁은 통로를 지나거나 울타리 창살 사이로 도약할 수 있는데, 이는 소형 종족도 할 수 없는 일이다.
- 축소의 주문 영창은 *Minimus* ("더 작은")와 *Diminue* ("줄여라")다.
