---
id: bears-endurance
title_en: Bear's Endurance
title_ko: '곰의 인내력'
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-2
source_url: https://bg3.wiki/wiki/Bear's_Endurance
source_revision: 393711
source_lastmod: '2026-11-28T13:23:16Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Transmutation spells
- Spells that gain benefits at higher levels
- Actions
- Bugs
uids:
- Target_EnhanceAbility_BearsEndurance
properties:
  Cost: Action + Level 2 Spell Slot
  Details:
  - 'Melee: 1.5 m (5 ft)'
  - Concentration
---

# 곰의 인내력 (Bear's Endurance)

**곰의 인내력**은 [2레벨 변환술 주문](https://bg3.wiki/wiki/Spells)이다. 주문시전자가 크리처에게 곰의 강인함을 부여할 수 있게 해 준다. 영향을 받은 크리처는 [임시 생명력](https://bg3.wiki/wiki/Hit_Points#Temporary_Hit_Points)을 얻고 [건강](https://bg3.wiki/wiki/Constitution) [판정](https://bg3.wiki/wiki/Ability_Check)에 [이점](https://bg3.wiki/wiki/Advantage)을 얻는다.

## 설명

크리처가 [건강](https://bg3.wiki/wiki/Constitution) [판정](https://bg3.wiki/wiki/Ability_Check)에 [이점](https://bg3.wiki/wiki/Advantage)을 얻고 [임시 생명력](https://bg3.wiki/wiki/Hit_Points#Temporary_Hit_Points) 7을 얻습니다.

임시 생명력은 한 가지 출처에서만 얻을 수 있습니다.

## 속성

- **비용**: [행동](https://bg3.wiki/wiki/Resources#Action) + [2레벨 주문 슬롯](https://bg3.wiki/wiki/Spells#Spell_slots)
- **세부 정보**
  - 근접: 1.5 m (5 ft)
  - [집중](https://bg3.wiki/wiki/Concentration)

## 상위 레벨에서

[상위 시전](https://bg3.wiki/wiki/Upcasting): 이 주문을 3레벨 이상으로 시전하면, 2레벨을 넘는 주문 슬롯 레벨마다 크리처 하나를 추가로 대상으로 지정할 수 있다.

## 기술 정보

UID

`Target_EnhanceAbility_BearsEndurance`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IgnorePreviouslyPickedEntities](https://bg3.wiki/wiki/IgnorePreviouslyPickedEntities_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsLinkedSpellContainer](https://bg3.wiki/wiki/IsLinkedSpellContainer_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 곰의 인내력

**[곰의 인내력](https://bg3.wiki/wiki/Bear%27s_Endurance_(condition))**

지속 시간: [긴 휴식](https://bg3.wiki/wiki/Long_rest)까지

- [건강](https://bg3.wiki/wiki/Constitution) [판정](https://bg3.wiki/wiki/Ability_Check)에 [이점](https://bg3.wiki/wiki/Advantage)을 얻는다.
- [임시 생명력](https://bg3.wiki/wiki/Hit_Points#Temporary_Hit_Points) 7을 얻는다.

## 습득 방법

이 주문은 다음 주문의 변형이다:<br>[능력 강화](https://bg3.wiki/wiki/Enhance_Ability)

## 버그

- 이 임시 생명력에는 `StackPriority`가 없어서, 새 출처의 수치가 더 낮더라도 다른 임시 생명력 출처에 덮어씌워진다.
