---
id: enhance-ability
title_en: Enhance Ability
title_ko: 능력 강화
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-2
source_url: https://bg3.wiki/wiki/Enhance_Ability
source_revision: 385962
source_lastmod: '2026-11-28T13:23:15Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Transmutation spells
- Spells that gain benefits at higher levels
- Actions
- Bugs
uids:
- Target_EnhanceAbility
properties:
  Cost: Action + Level 2 Spell Slot
  Details:
  - 'Melee: 1.5 m (5 ft)'
  - Concentration
---

# 능력 강화 (Enhance Ability)

**능력 강화**는 [2레벨 변환술 주문](../spells.md)이다. 주문시전자가 크리처의 신체적 또는 정신적 능력의 한 측면을 강화할 수 있게 해 준다.

## 설명

아군에게 마법의 강화를 부여합니다. 대상은 선택한 [능력](../../core-rules/abilities.md)의 [능력 판정](../../core-rules/abilities.md)에 [이점](../../core-rules/advantage.md)을 얻습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [2레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - 근접: 1.5 m (5 ft)
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

[상위 시전](../../core-rules/upcasting.md): 이 주문을 3레벨 이상으로 시전하면 2레벨을 넘는 주문 슬롯 레벨마다 크리처 하나를 추가로 대상으로 삼을 수 있다.

## 기술 정보

UID

`Target_EnhanceAbility`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IgnorePreviouslyPickedEntities](https://bg3.wiki/wiki/IgnorePreviouslyPickedEntities_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsLinkedSpellContainer](https://bg3.wiki/wiki/IsLinkedSpellContainer_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 변형

- [곰의 인내력](https://bg3.wiki/wiki/Bear's_Endurance)
- [황소의 힘](bulls-strength.md)
- [고양이의 우아함](cats-grace.md)
- [독수리의 위엄](https://bg3.wiki/wiki/Eagle's_Splendour)
- [여우의 교활함](https://bg3.wiki/wiki/Fox's_Cunning)
- [올빼미의 지혜](https://bg3.wiki/wiki/Owl's_Wisdom)

## 습득 방법

클래스:

- 클래스 레벨 3: [바드](../../classes/bard.md), [클레릭](../../classes/cleric.md), [드루이드](../../classes/druid.md), [소서러](../../classes/sorcerer.md)

## 비고

- 능력 강화의 주문 영창은 **Mactē Virtutē**로, 라틴어 명령형 *"덕으로 영예롭게 하라!"*이다.
- 설명에 적힌 대로 이 주문은 선택한 [능력](../../core-rules/abilities.md)의 [능력 판정](../../core-rules/abilities.md)에 [이점](../../core-rules/advantage.md)을 부여하며, [내성 굴림](../../core-rules/saving-throws.md)에는 부여하지 않는다.

## 버그

- 대화에서 능력 판정의 보너스로 선택하면 이 주문은 사용 가능한 가장 높은 레벨로 시전될 수 있다.[*verify*] 상위 시전은 아무 효과가 없다.
- 다른 집중 주문과 달리, 주문을 준비해야 하는 주문시전자는 이 주문을 준비된 주문 목록에서 뺀 뒤에도 집중을 유지할 수 있다.[*verify*]
