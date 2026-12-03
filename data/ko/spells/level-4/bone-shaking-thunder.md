---
id: bone-shaking-thunder
title_en: Bone-shaking Thunder
title_ko: 뼈를 뒤흔드는 천둥
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: spells/level-4
source_url: https://bg3.wiki/wiki/Bone-shaking_Thunder
source_revision: 386079
source_lastmod: '2026-11-28T13:23:58Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells that last until long rest
- Spells
- Level 4 Spells
- Evocation spells
- Actions
- Bugs
- Unique Spells
uids:
- Shout_MAG_TheChromatic_ThunderAttunement
properties:
  Cost: Action
  Details:
  - 'Range: Self'
  - 'Recharge: Short rest'
---

# 뼈를 뒤흔드는 천둥 (Bone-shaking Thunder)

**뼈를 뒤흔드는 천둥**은 [4레벨 방출술 주문](https://bg3.wiki/wiki/Spells)이다. [케레스카의 호의](https://bg3.wiki/wiki/Kereska%27s_Favour)의 변형으로, 시전자가 자신에게 천둥의 힘을 불어넣어 그와 관련된 저항과 주문을 사용할 수 있게 해 준다. [마코헤시키르](https://bg3.wiki/wiki/Markoheshkir)가 부여한다.

## 설명

케레스카의 천둥을 받아들여 [천둥](https://bg3.wiki/wiki/Thunder) 피해에 [저항](https://bg3.wiki/wiki/Resistance)을 얻습니다. 천둥 주문이 [숙련 보너스](https://bg3.wiki/wiki/Proficiency_bonus)만큼 [천둥](https://bg3.wiki/wiki/Thunder) 피해를 추가로 줍니다.

주문 피해를 줄 때 대상에게 2턴*[참고 사항 참조]* 동안 [반향](https://bg3.wiki/wiki/Reverberation)을 겁니다. 케레스카의 천둥에 조율된 동안 [짧은 휴식](https://bg3.wiki/wiki/Short_rest)마다 [분쇄](https://bg3.wiki/wiki/Shatter)와 [파괴의 파도](https://bg3.wiki/wiki/Destructive_Wave)를 각각 한 번씩 시전할 수 있습니다.

- **[분쇄](https://bg3.wiki/wiki/Shatter) (행동)**: 5레벨 주문으로 시전된다 (재충전: [짧은 휴식](https://bg3.wiki/wiki/Short_rest).)

- **[파괴의 파도](https://bg3.wiki/wiki/Destructive_Wave) (행동)**: 5레벨 주문으로 시전된다 (재충전: [짧은 휴식](https://bg3.wiki/wiki/Short_rest).)

## 속성

- **비용**: [행동](https://bg3.wiki/wiki/Resources#Action)
- **세부 정보**
  - 사거리: 자신
  - 재충전: [짧은 휴식](https://bg3.wiki/wiki/Short_rest)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 효과는 없다.

## 기술 정보

UID

`Shout_MAG_TheChromatic_ThunderAttunement`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 케레스카의 천둥으로 울림

**[케레스카의 천둥으로 울림](https://bg3.wiki/wiki/Rumbling_with_Kereska%27s_Thunder)**

지속 시간: [긴 휴식](https://bg3.wiki/wiki/Long_rest) 전까지

- 영향을 받는 개체는 [천둥](https://bg3.wiki/wiki/Thunder) 피해에 [저항](https://bg3.wiki/wiki/Resistance)을 가진다.
- 개체의 천둥 주문이 [숙련 보너스](https://bg3.wiki/wiki/Proficiency_bonus)만큼 피해를 추가로 준다.
- 주문 피해를 줄 때 대상에게 2턴 동안 [반향](https://bg3.wiki/wiki/Reverberation)을 건다.
- 케레스카의 천둥에 조율된 동안 짧은 휴식마다 한 번 [분쇄](https://bg3.wiki/wiki/Shatter)와 [파괴의 파도](https://bg3.wiki/wiki/Destructive_Wave)를 5레벨로 시전할 수 있다.

## 습득 방법

아이템으로 부여:

- [마코헤시키르](https://bg3.wiki/wiki/Markoheshkir)

이 주문은 다음 주문의 변형이다:<br>[케레스카의 호의](https://bg3.wiki/wiki/Kereska%27s_Favour)

## 비고

- 게임 내 툴팁에는 이 효과가 반향을 1턴 동안 건다고 적혀 있지만, 실제로는 2턴 동안 건다.
- 반향 적용은 공격당 한 번만 일어난다. [분쇄](https://bg3.wiki/wiki/Shatter)처럼 여러 대상을 맞히는 주문도 대상 하나에게만 상태를 적용한다.

## 버그

- 이 상태가 부여하는 파괴의 파도는 개별 변형 주문([파괴의 파도: 사령](https://bg3.wiki/wiki/Destructive_Wave:_Necrotic)/ [파괴의 파도: 광휘](https://bg3.wiki/wiki/Destructive_Wave:_Radiant))의 비용을 여전히 [5레벨 주문 슬롯](https://bg3.wiki/wiki/Spells#Spell_slots)으로 표시한다. 시전자가 실제로 주문 슬롯을 소모하지는 않지만, 이 변형들은 주문 슬롯을 소모할 때 발동하는 효과를 여전히 발동시킨다.
