---
id: mind-flayer-domination
title_en: Mind Flayer Domination
title_ko: 마인드 플레이어 지배
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: spells/level-4
source_url: https://bg3.wiki/wiki/Mind_Flayer_Domination
source_revision: 438315
source_lastmod: '2026-11-28T13:25:26Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 4 Spells
- Enchantment spells
- Intelligence saving throws
- Actions
uids:
- Target_DominatePerson_Mindflayer
properties:
  Cost: Action
  Details:
  - INT Save
  - 'Range: 18 m (60 ft)'
  - Concentration
---

# 마인드 플레이어 지배 (Mind Flayer Domination)

**마인드 플레이어 지배**는 [4레벨 환혹술 주문](../spells.md)이다. 이 주문으로 [마인드 플레이어](../../races/mind-flayer.md)는 근처의 [인간형](../../races/humanoid.md)을 [지배](https://bg3.wiki/wiki/Dominated_(condition))할 수 있다.

## 설명

근처의 인간형을 지배한다. 아군은 영향을 받지 않는다.

지배된 크리처는 피해를 받을 때마다 지배에 대한 [내성 굴림](../../core-rules/saving-throws.md)을 다시 할 수 있다.

올챙이에 감염된 크리처는 대상으로 삼을 수 없다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **세부 정보**
  - [지능](../../core-rules/abilities/intelligence.md) [내성 굴림](../../core-rules/saving-throws.md)
  - 사거리: 18 m (60 ft)
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 효과는 없다.

## 기술 정보

UID

`Target_DominatePerson_Mindflayer`

주문 플래그

[HasHighGroundRangeExtension](../technical/hashighgroundrangeextension-spell-flag.md), [HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [IsConcentration](../technical/isconcentration-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## 상태: 지배됨

**[지배됨](../../conditions/dominated.md)**

지속 시간: 10턴

[지능](../../core-rules/abilities/intelligence.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))

- 영향받은 개체는 이 주문의 시전자를 따라다니며 함께 싸운다.
- 피해를 받을 때마다 지혜 [내성 굴림](../../core-rules/saving-throws.md)에 성공하면 시전자의 조종에서 벗어날 수 있다.

## 습득 방법

사용하는 크리처: [마인드 플레이어](https://bg3.wiki/wiki/Mind_Flayer) 및 [일리시드 비전술사](../../creatures/illithid-arcanist.md)
