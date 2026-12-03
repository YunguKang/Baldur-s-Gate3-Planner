---
id: conjure-barrage-ranged-weapon
title_en: 'Conjure Barrage: Ranged Weapon'
title_ko: '탄막 소환: 원거리 무기'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: spells/level-3
source_url: https://bg3.wiki/wiki/Conjure_Barrage:_Ranged_Weapon
source_revision: 429340
source_lastmod: '2026-11-28T13:24:24Z'
retrieved: '2026-12-02'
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
- Zone_ConjureBarrage_Ranged
properties:
  Cost: Action + Level 3 Spell Slot
  'Damage: 2~16': Normal weapon damage + 2d8 Weapon
  Details:
  - 'DEX Save (On Save: Targets still take half damage.)'
  - 'Range: Self'
  - 'AoE: 9 m (30 ft) Cone'
---

# 탄막 소환: 원거리 무기 (Conjure Barrage: Ranged Weapon)

**탄막 소환: 원거리 무기**는 [3레벨 소환술 주문](https://bg3.wiki/wiki/Spells)이다. 레인저가 원거리 무기를 사용해 넓은 원뿔 안의 모든 이를 마법 칼날의 탄막으로 공격할 수 있게 해 준다. [탄막 소환](https://bg3.wiki/wiki/Conjure_Barrage)의 변형이다.

## 설명

무기의 정수를 모아 파괴적인 광범위 일제 사격을 가합니다.

원거리 무기를 장착해야 합니다.

## 속성

- **비용**: [행동](https://bg3.wiki/wiki/Resources#Action) + [3레벨 주문 슬롯](https://bg3.wiki/wiki/Spells#Spell_slots)
- **피해: 2~16**: 일반 무기 피해+ 2d8 [무기](https://bg3.wiki/wiki/Weapon)
- **세부 정보**
  - [민첩](https://bg3.wiki/wiki/Dexterity) [내성 굴림](https://bg3.wiki/wiki/Saving_throws) (내성 성공 시: 대상은 여전히 절반의 피해를 받는다.)
  - 사거리: 자신
  - 효과 범위: 9 m (30 ft) 원뿔

## 상위 레벨에서

상위 시전할 수 없다.*[참고: 버그]*

## 기술 정보

UID

`Zone_ConjureBarrage_Ranged`

주문 플래그

[CanAreaDamageEvade](https://bg3.wiki/wiki/CanAreaDamageEvade_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 습득 방법

이 주문은 다음 주문의 변형이다:<br>[탄막 소환](https://bg3.wiki/wiki/Conjure_Barrage)

## 버그

- 이 공격은 명중 굴림을 하지 않으므로, 툴팁에는 추가 피해가 표시되더라도 명중 굴림 유형을 확인하는 일부 추가 피해 원천의 혜택을 받지 못한다. 해당하는 것은 다음과 같다:
  - [비전 시너지](https://bg3.wiki/wiki/Arcane_Synergy)
  - [궁술 장갑](https://bg3.wiki/wiki/Gloves_of_Archery)
  - [사냥꾼의 표식](https://bg3.wiki/wiki/Hunter%27s_Mark)
  - [명사수: 전력](https://bg3.wiki/wiki/Sharpshooter:_All_In)
  - [타이탄 시위 활](https://bg3.wiki/wiki/Titanstring_Bow)
- 주문 항목이 누락되어 있어, 시전자에게 더 높은 레벨의 주문 슬롯이 있어도 탄막 소환은 상위 시전할 수 없다.
