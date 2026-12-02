---
id: glyph-of-warding
title_en: Glyph of Warding
title_ko: 수호의 문양
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-3
source_url: https://bg3.wiki/wiki/Glyph_of_Warding
source_revision: 433238
source_lastmod: '2026-11-28T13:23:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Abjuration spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Dexterity saving throws
- Actions
- Sources of Acid damage
- Sources of Lightning damage
- Sources of Cold damage
- Sources of Fire damage
- Sources of Thunder damage
uids:
- Target_GlyphOfWarding
properties:
  Cost: Action + Level 3 Spell Slot
  Details:
  - 'DEX Save (On Save: Targets still take half damage; for sleep and detonation variants, nothing happens)'
  - 'Range: 9 m (30 ft)'
  - 'AoE: 4 m (13 ft) Radius'
---

# 수호의 문양 (Glyph of Warding)

**수호의 문양**은 [3레벨 방호술 주문](../spells.md)이다. 주문시전자가 적이 밟으면 다양한 마법 효과를 발동시킬 수 있는 문양을 새길 수 있게 해 준다.

## 설명

땅에 비전 문양의 원을 새깁니다. 적이 밟으면 선택한 마법 효과가 발동합니다.

문양은 한 번에 하나만 활성화할 수 있습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [3레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) (내성 성공 시: 대상은 여전히 절반의 피해를 받는다. 수면 및 폭발 변형은 아무 일도 일어나지 않는다)
  - 사거리: 9 m (30 ft)
  - 효과 범위: 4 m (13 ft) 반경

## 상위 레벨에서

각 변형의 문서를 참조.

## 기술 정보

UID

`Target_GlyphOfWarding`

주문 플래그

CannotTargetItems, [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsLinkedSpellContainer](https://bg3.wiki/wiki/IsLinkedSpellContainer_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 변형

- [수호의 문양: 산성](https://bg3.wiki/wiki/Glyph_of_Warding:_Acid)
- [수호의 문양: 냉기](https://bg3.wiki/wiki/Glyph_of_Warding:_Cold)
- [수호의 문양: 폭발](https://bg3.wiki/wiki/Glyph_of_Warding:_Detonation)
- [수호의 문양: 화염](https://bg3.wiki/wiki/Glyph_of_Warding:_Fire)
- [수호의 문양: 번개](https://bg3.wiki/wiki/Glyph_of_Warding:_Lightning)
- [수호의 문양: 수면](https://bg3.wiki/wiki/Glyph_of_Warding:_Sleep)
- [수호의 문양: 천둥](https://bg3.wiki/wiki/Glyph_of_Warding:_Thunder)

## 습득 방법

클래스:

- 클래스 레벨 5: [바드](../../classes/bard.md), [클레릭](../../classes/cleric.md), [위저드](../../classes/wizard.md)

그 밖의 습득 방법:

- [3레벨 주문 슬롯](../spells.md)이 있는 [위저드](../../classes/wizard.md)는 [수호의 문양 두루마리](https://bg3.wiki/wiki/Scroll_of_Glyph_of_Warding)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 비고

- 문양은 발동되거나, 주문을 다시 시전하거나, 시전자가 파티에서 제외되거나, [긴 휴식](../../core-rules/resting.md)을 할 때까지 지속된다.
- 적으로 간주되는 대상만 문양을 발동시킬 수 있다. 문양이 발동되면 진영에 관계없이 범위 안의 모두가 영향을 받는다.
  - 적은 크리처 아래의 빨간 원, 강조 표시했을 때의 빨간 윤곽선, 미니맵의 빨간 점으로 표시된다. 중립, 우호, 동맹 크리처(각각 노란색, 초록색, 파란색으로 강조 표시됨)는 문양 위를 안전하게 지나갈 수 있다.
  - 적대적인 크리처가 이미 있는 범위에 문양을 시전하면 즉시 발동한다.
- 수호의 문양의 주문 영창은 *Ira Et Dolor*로, 라틴어로 "분노와 고통"이라는 뜻이다.
