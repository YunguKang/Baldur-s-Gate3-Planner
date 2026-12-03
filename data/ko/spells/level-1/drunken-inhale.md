---
id: drunken-inhale
title_en: Drunken Inhale
title_ko: 취중 들이마시기
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: spells/level-1
source_url: https://bg3.wiki/wiki/Drunken_Inhale
source_revision: 448339
source_lastmod: '2026-11-28T13:24:24Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Evocation spells
- Constitution saving throws
- Actions
- Sources of Poison damage
- Bugs
- Actions that push or pull
uids:
- Zone_Inhale_Djinni
properties:
  Cost: Action
  'Damage: 4~32': 4d8 Poison
  Details:
  - 'CON Save (Spell save DC) (On Save: Target still takes one quarter damage, but are not pulled closer or made Drunk.)'
  - 'Range: Self'
  - 'AoE: 5 m (17 ft) Cone'
  - 'Pulls: 8 m (27 ft)'
---

# 취중 들이마시기 (Drunken Inhale)

**취중 들이마시기**는 [1레벨 방출술 주문](https://bg3.wiki/wiki/Spells)이다. 주문시전자가 앞쪽 범위의 크리처에게 피해를 주고 취하게 할 수 있다. 파티원은 습득할 수 없다.

## 설명

취하게 하는 바람으로 적을 끌어당겨 [취함](https://bg3.wiki/wiki/Drunk) 상태로 만듭니다.

## 속성

- **비용**: [행동](https://bg3.wiki/wiki/Resources#Action)
- **피해: 4~32**: 4d8 [독](https://bg3.wiki/wiki/Poison)
- **세부 정보**
  - [건강](https://bg3.wiki/wiki/Constitution) [내성 굴림](https://bg3.wiki/wiki/Saving_throws) ([주문 내성 난이도](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC)) (내성 성공 시: 대상은 여전히 사분의 일의 피해를 받지만, 끌려오거나 취함 상태가 되지는 않는다.)
  - 사거리: 자신
  - 효과 범위: 5 m (17 ft) 원뿔
  - 끌어당김: 8 m (27 ft)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이점은 없다.

## 기술 정보

UID

`Zone_Inhale_Djinni`

주문 플래그

[AddFallDamageOnLand](https://bg3.wiki/wiki/AddFallDamageOnLand_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 취함

**[취함](https://bg3.wiki/wiki/Drunk)**

지속 시간: 1턴

- [민첩](https://bg3.wiki/wiki/Dexterity)과 [매력](https://bg3.wiki/wiki/Charisma) [판정](https://bg3.wiki/wiki/Ability_Check)에 [불리점](https://bg3.wiki/wiki/Disadvantage)을 받는다.

## 습득 방법

사용하는 크리처: [이계의 조력자: 진니](https://bg3.wiki/wiki/Planar_Ally:_Djinni)

## 버그

- 코딩 오류 때문에 대상이 내성 굴림에 실패해도 진니 쪽으로 끌려오지 않는다.
- 툴팁에는 내성 굴림에 성공해도 대상이 절반의 피해를 받는다고 적혀 있지만, 실제로는 일반 피해의 사분의 일인 (2d8)/2의 [독](https://bg3.wiki/wiki/Poison) 피해를 받는다.
