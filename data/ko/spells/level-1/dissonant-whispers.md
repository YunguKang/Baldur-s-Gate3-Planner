---
id: dissonant-whispers
title_en: Dissonant Whispers
title_ko: 불협화음의 속삭임
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-1
source_url: https://bg3.wiki/wiki/Dissonant_Whispers
source_revision: 327988
source_lastmod: '2026-11-28T13:21:57Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Enchantment spells
- Spells that gain benefits at higher levels
- Wisdom saving throws
- Actions
- Sources of Psychic damage
uids:
- Target_DissonantWhispers
properties:
  Cost: Action + Level 1 Spell Slot
  'Damage: 3~18': 3d6 Psychic
  Details:
  - 'WIS Save (Spell save DC) (On Save: Targets still take half damage.)'
  - 'Range: 18 m (60 ft)'
---

# 불협화음의 속삭임 (Dissonant Whispers)

**불협화음의 속삭임**은 [1레벨 환혹술 주문](../spells.md)이다. 주문시전자가 대상을 공포로 채우고 [정신](../../core-rules/damage-types/psychic.md) 피해를 줄 수 있게 해 준다.

## 설명

크리처를 [공포](../../conditions/frightened.md)에 빠뜨립니다. 대상은 [능력 판정](../../core-rules/abilities.md)과 [명중 굴림](../../core-rules/attacks.md)에 [불리점](../../core-rules/advantage.md)을 받고 이동할 수 없습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [1레벨 주문 슬롯](../spells.md)
- **피해: 3~18**: 3d6 [정신](../../core-rules/damage-types/psychic.md)
- **세부 정보**
  - [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md)) (내성 성공 시: 대상은 그래도 절반의 피해를 받는다.)
  - 사거리: 18 m (60 ft)

## 상위 레벨에서

[상위 시전](../../core-rules/upcasting.md): 레벨마다 1d6 [정신](../../core-rules/damage-types/psychic.md) 피해를 추가로 준다.

## 기술 정보

UID

`Target_DissonantWhispers`

주문 플래그

[HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 공포

**[공포](../../conditions/frightened.md)**

지속 시간: 2턴

- 이동할 수 없다. 공포에 빠진 개체는 [능력 판정](../../core-rules/abilities.md)과 [명중 굴림](../../core-rules/attacks.md)에도 [불리점](../../core-rules/advantage.md)을 받는다.

## 습득 방법

클래스:

- 클래스 레벨 1: [바드](../../classes/bard.md), [위대한 옛것](../../classes/subclasses/the-great-old-one.md)

재주로 부여: [마법 입문자: 바드](../../features/passive/magic-initiate-bard.md)
