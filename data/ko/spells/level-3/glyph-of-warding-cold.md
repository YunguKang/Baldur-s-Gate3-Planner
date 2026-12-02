---
id: glyph-of-warding-cold
title_en: 'Glyph of Warding: Cold'
title_ko: '수호의 문양: 냉기'
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-3
source_url: https://bg3.wiki/wiki/Glyph_of_Warding:_Cold
source_revision: 433246
source_lastmod: '2026-11-28T13:23:26Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Abjuration spells
- Spells that gain benefits at higher levels
- Dexterity saving throws
- Actions
- Sources of Cold damage
- Bugs
uids:
- Target_GlyphOfWarding_Cold
- Projectile_GlyphOfWarding_Cold_Trap
properties:
  Cost: Action + Level 3 Spell Slot
  'Damage: 5~40': 5d8 Cold
  Details:
  - 'DEX Save (On Save: Targets still take half damage)'
  - 'Range: 9 m (30 ft)'
  - 'AoE: 4 m (13 ft) Radius'
---

# 수호의 문양: 냉기 (Glyph of Warding: Cold)

**수호의 문양: 냉기**는 [3레벨 방호술 주문](https://bg3.wiki/wiki/Spells)이다. 이 주문은 3레벨 방호술 주문 [수호의 문양](https://bg3.wiki/wiki/Glyph_of_Warding)의 변형이다. 주문시전자가 발동되면 폭발하여 적에게 냉기 피해를 주는 문양을 새길 수 있게 해 준다.

## 설명

문양이 폭발하여 주변의 적에게 [냉기](https://bg3.wiki/wiki/Cold) 피해를 줍니다. [민첩](https://bg3.wiki/wiki/Dexterity) [내성 굴림](https://bg3.wiki/wiki/Saving_Throw)에 성공한 크리처도 절반의 피해를 받습니다.

문양은 발동되거나 [긴 휴식](https://bg3.wiki/wiki/Long_Rest)을 할 때까지 지속됩니다.

문양은 한 번에 하나만 활성화할 수 있습니다.

## 속성

- **비용**: [행동](https://bg3.wiki/wiki/Resources#Action) + [3레벨 주문 슬롯](https://bg3.wiki/wiki/Spells#Spell_slots)
- **피해: 5~40**: 5d8 [냉기](https://bg3.wiki/wiki/Cold)
- **세부 정보**
  - [민첩](https://bg3.wiki/wiki/Dexterity) [내성 굴림](https://bg3.wiki/wiki/Saving_throws) (내성 성공 시: 대상은 여전히 절반의 피해를 받는다)
  - 사거리: 9 m (30 ft)
  - 효과 범위: 4 m (13 ft) 반경

## 상위 레벨에서

[상위 시전](https://bg3.wiki/wiki/Upcasting): 이 주문을 더 높은 레벨로 시전하면 3레벨을 넘는 주문 슬롯 레벨마다 1d8 [냉기](https://bg3.wiki/wiki/Cold) 피해를 추가로 준다.

## 기술 정보

UID

`Target_GlyphOfWarding_Cold`

`Projectile_GlyphOfWarding_Cold_Trap`

발동 효과

주문 플래그

[CanAreaDamageEvade](https://bg3.wiki/wiki/CanAreaDamageEvade_(spell_flag)), CannotTargetItems, [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [IsTrap](https://bg3.wiki/wiki/IsTrap_(spell_flag))

## 습득 방법

이 주문은 다음 주문의 변형이다:<br>[수호의 문양](https://bg3.wiki/wiki/Glyph_of_Warding)

## 비고

- 이 주문에 관한 다른 비고는 [수호의 문양](https://bg3.wiki/wiki/Glyph_of_Warding)을 참조.

## 버그

- 젖은 지면 효과 위에 시전해 [얼음](https://bg3.wiki/wiki/Ice)을 만들면, 얼음 지면 효과에서 [넘어짐](https://bg3.wiki/wiki/Prone) 상태가 되지 않기 위한 난이도는 주문의 시전자가 아니라 젖은 지면 효과를 만든 개체를 기준으로 정해진다.
  - 예를 들어 드루이드가 [물 생성](https://bg3.wiki/wiki/Create_Water)을 시전하고 위저드가 수호의 문양: 냉기를 시전하면, 얼음의 넘어짐을 피하기 위한 난이도는 8+위저드의 지능 수정치+위저드의 숙련 보너스+기타 보너스가 아니라 8+드루이드의 지능 수정치+드루이드의 숙련 보너스+기타 보너스가 된다.
  - 내성 굴림은 물이 먼저 적에게 닿았을 때(예: 적의 머리 위에 물 생성을 시전)에만 [주문 내성 난이도](https://bg3.wiki/wiki/Spell_save_DC)를 기준으로 한다. 그렇지 않고 물을 바닥에 만들거나 던진 뒤 이 주문으로 얼리면, 넘어짐 내성 굴림의 난이도는 기본값인 12가 된다.
