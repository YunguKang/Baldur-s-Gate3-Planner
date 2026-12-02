---
id: elemental-weapon
title_en: Elemental Weapon
title_ko: 원소 무기
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-3
source_url: https://bg3.wiki/wiki/Elemental_Weapon
source_revision: 393269
source_lastmod: '2026-11-28T13:24:24Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Transmutation spells
- Spells that gain benefits at higher levels
- Actions
- Sources of Acid damage
- Sources of Lightning damage
- Sources of Cold damage
- Sources of Fire damage
- Sources of Thunder damage
uids:
- Target_ElementalWeapon
properties:
  Cost: Action + Level 3 Spell Slot
  Details:
  - 'Range: 18 m (60 ft)'
  - Concentration
---

# 원소 무기 (Elemental Weapon)

**원소 무기**는 [3레벨 변환술 주문](../spells.md)이다. 무기에 선택한 에너지 유형을 불어넣어 피해와 명중률을 높인다.

## 설명

무기에 원소의 힘을 불어넣습니다. 무기는 [명중 굴림](../../core-rules/attacks.md)에 +1 보너스를 받고, 선택한 유형의 피해를 **1d4** 추가로 줍니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [3레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - 사거리: 18 m (60 ft)
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

- [상위 시전](../../core-rules/upcasting.md): 이 주문을 5레벨 또는 6레벨 [주문 슬롯](../spells.md)으로 시전하면 [명중 굴림](../../core-rules/attacks.md) 보너스가 1 늘고, 선택한 유형의 추가 피해가 **1d4** 늘어난다.

## 기술 정보

UID

`Target_ElementalWeapon`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsLinkedSpellContainer](https://bg3.wiki/wiki/IsLinkedSpellContainer_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 변형

- [원소 무기: 산성](https://bg3.wiki/wiki/Elemental_Weapon:_Acid)
- [원소 무기: 냉기](https://bg3.wiki/wiki/Elemental_Weapon:_Cold)
- [원소 무기: 화염](https://bg3.wiki/wiki/Elemental_Weapon:_Fire)
- [원소 무기: 번개](https://bg3.wiki/wiki/Elemental_Weapon:_Lightning)
- [원소 무기: 천둥](https://bg3.wiki/wiki/Elemental_Weapon:_Thunder)

## 습득 방법

클래스:

- 클래스 레벨 5: [헥스블레이드](../../classes/subclasses/the-hexblade.md)
- 클래스 레벨 9: [팔라딘](../../classes/paladin.md)

## 비고

- [드레이크스로트 글레이브](../../equipment/weapons/drakethroat-glaive.md)는 [용의 원소 무기](draconic-elemental-weapon.md)로, [시대의 도리깨](../../equipment/weapons/flail-of-ages.md)는 [원소의 시대](elemental-age.md)로 이 주문을 부여하기도 하며, 둘 다 재충전: [긴 휴식](../../core-rules/resting.md)이다.
- [소서러](../../classes/sorcerer.md)는 [변형 마법: 이중 주문](../../features/passive/metamagic-twinned-spell.md)으로 무기 두 개를 대상으로 삼을 수 있다.
- 이 주문은 무기, 그리고 주 무기 손에 무기를 든 적이 아닌 크리처를 대상으로 삼을 수 있다.
- 이 주문은 [마법 무기](../level-2/magic-weapon.md) 및 [원소의 도끼](../../features/actions/elemental-cleaver.md)와 중첩되지만, [용의 원소 무기](draconic-elemental-weapon.md)나 [원소의 시대](elemental-age.md)와는 중첩되지 않는다.
- 무기를 [던지면](../../features/actions/throw.md) 그 무기에 [투척](../../equipment/weapon-properties/thrown.md) 속성이 있더라도 원소 피해는 적용되지 않는다.
