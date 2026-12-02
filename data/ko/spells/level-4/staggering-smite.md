---
id: staggering-smite
title_en: Staggering Smite
title_ko: 비틀거림의 강타
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-4
source_url: https://bg3.wiki/wiki/Staggering_Smite
source_revision: 372174
source_lastmod: '2026-11-28T13:27:19Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Spells
- Level 4 Spells
- Evocation spells
- Wisdom saving throws
- Actions
- Bonus actions
- Sources of Psychic damage
uids:
- Target_StaggeringSmite
properties:
  Cost: Action
  Cost on hit: Bonus Action + Level 4 Spell Slot
  'Damage: 4~24': Normal weapon damage + 4d6 Psychic
  Details:
  - Attack Roll
  - 'WIS Save (Spell save DC) (On Save: Target takes full damage but isn''t staggered)'
  - 'Range: Normal weapon range'
  - Concentration
---

# 비틀거림의 강타 (Staggering Smite)

**비틀거림의 강타**는 [4레벨 방출술 주문](../spells.md)이다. 주문시전자가 타격할 때 무기에 [정신](../../core-rules/damage-types/psychic.md) 피해를 더하며, 명중 시 대상을 비틀거리게 할 수 있다.

## 설명

대상을 [비틀거리게](https://bg3.wiki/wiki/Staggering_Smite_(condition)) 할 수 있습니다. 대상은 반응을 할 수 없고 공격이 빗나갈 가능성이 높아집니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **명중 시 비용**: [추가 행동](../../core-rules/resources.md) + [4레벨 주문 슬롯](../spells.md)
- **피해: 4~24**: 일반 무기 피해+ 4d6 [정신](../../core-rules/damage-types/psychic.md)
- **세부 정보**
  - [명중 굴림](../../core-rules/attacks.md)
  - [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md)) (내성 성공 시: 대상은 피해를 전부 받지만 비틀거리지 않는다)
  - 사거리: 일반 무기 사거리
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이점은 없다.

## 기술 정보

UID

`Target_StaggeringSmite`

주문 플래그

[HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 비틀거림의 강타

**[비틀거림의 강타](https://bg3.wiki/wiki/Staggering_Smite_(condition))**

지속 시간: 1턴

[지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))

- [명중 굴림](../../core-rules/attacks.md)과 [능력 판정](../../core-rules/abilities.md)에 [불리점](../../core-rules/advantage.md)을 받고, [반응](../../core-rules/resources.md)을 할 수 없다.

## 습득 방법

클래스:

- 클래스 레벨 7: [헥스블레이드](../../classes/subclasses/the-hexblade.md)

사용하는 크리처: [숨어 있는 것](https://bg3.wiki/wiki/That_Which_Lurks), [지키는 것](https://bg3.wiki/wiki/That_Which_Guards), [지켜보는 것](https://bg3.wiki/wiki/That_Which_Watches), [추적자 스비그니](https://bg3.wiki/wiki/Stalker_Svignee)

## 비고

- 이 주문은 D&D 5e에서는 [팔라딘 주문](https://bg3.wiki/wiki/Paladin_spells)이지만 [헥스블레이드](../../classes/subclasses/the-hexblade.md) [워락](../../classes/warlock.md)만 배울 수 있다. D&D 5e에서 [팔라딘](../../classes/paladin.md)은 13레벨이 되어야 4레벨 주문을 쓸 수 있기 때문이다.
- 추가 기능 정보는 [강타](../other/smite.md)를 참조.
