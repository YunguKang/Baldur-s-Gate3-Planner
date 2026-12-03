---
id: conjure-barrage
title_en: Conjure Barrage
title_ko: 탄막 소환
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-3
source_url: https://bg3.wiki/wiki/Conjure_Barrage
source_revision: 429338
source_lastmod: '2026-11-28T13:24:24Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Conjuration spells
- Spells that gain benefits at higher levels
- Dexterity saving throws
- Actions
- Bugs
uids:
- Zone_ConjureBarrage
properties:
  Cost: Action + Level 3 Spell Slot
  'Damage: 2~16': Normal weapon damage + 2d8 Weapon
  Details:
  - 'DEX Save (On Save: Targets still take half damage.)'
  - 'Range: Self'
  - 'AoE: 9 m (30 ft) Cone'
---

# 탄막 소환 (Conjure Barrage)

**탄막 소환**은 [3레벨 소환술 주문](../spells.md)이다. 레인저가 자신의 무기 하나를 사용해 넓은 원뿔 안의 모두를 마법 칼날의 탄막으로 타격할 수 있게 해 준다.

## 설명

무기의 정수를 끌어내 넓은 범위에 파괴적인 일제 사격을 퍼붓습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [3레벨 주문 슬롯](../spells.md)
- **피해: 2~16**: 일반 무기 피해+ 2d8 [무기](../../equipment/weapons/weapons.md)
- **세부 정보**
  - [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) (내성 성공 시: 대상은 그래도 절반의 피해를 받는다.)
  - 사거리: 자신
  - 효과 범위: 9 m (30 ft) 원뿔

## 상위 레벨에서

상위 시전할 수 없다.*[참고: 버그]*

## 기술 정보

UID

`Zone_ConjureBarrage`

주문 플래그

[CanAreaDamageEvade](https://bg3.wiki/wiki/CanAreaDamageEvade_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsLinkedSpellContainer](https://bg3.wiki/wiki/IsLinkedSpellContainer_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 변형

- [탄막 소환: 근접 무기](https://bg3.wiki/wiki/Conjure_Barrage:_Melee_Weapon)
- [탄막 소환: 원거리 무기](https://bg3.wiki/wiki/Conjure_Barrage:_Ranged_Weapon)

## 습득 방법

클래스:

- 클래스 레벨 9: [레인저](../../classes/ranger.md)

## 버그

- 주문 항목이 누락되어 있어, 시전자에게 더 높은 레벨의 주문 슬롯이 있어도 탄막 소환은 상위 시전할 수 없다.
