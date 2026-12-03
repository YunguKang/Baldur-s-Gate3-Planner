---
id: mind-spike
title_en: Mind Spike
title_ko: 정신 가시
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-1
source_url: https://bg3.wiki/wiki/Mind_Spike
source_revision: 430858
source_lastmod: '2026-11-28T13:27:58Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Enchantment spells
- Wisdom saving throws
- Actions
- Sources of Psychic damage
- Bugs
uids:
- Target_MindSpike_MindMaster
properties:
  Cost: Action + Level 1 Spell Slot
  'Damage: 2~16': 2d8 Psychic
  Details:
  - 'WIS Save (Spell save DC) (On Save: Target still takes full damage. [ See: Bugs ])'
  - 'Range: 18 m (60 ft)'
---

# 정신 가시 (Mind Spike)

**정신 가시**는 [1레벨 환혹술 주문](../spells.md)이다. 파티원은 습득할 수 없다.

## 설명

적의 정신에 파고들어 지혜 [내성 굴림](../../core-rules/saving-throws.md)에 [불리점](../../core-rules/advantage.md)을 부여합니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [1레벨 주문 슬롯](../spells.md)
- **피해: 2~16**: 2d8 [정신](../../core-rules/damage-types/psychic.md)
- **세부 정보**
  - [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md)) (내성 성공 시: 대상은 그래도 피해를 전부 받는다.*[참고: 버그]*)
  - 사거리: 18 m (60 ft)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 효과는 없다.

## 기술 정보

UID

`Target_MindSpike_MindMaster`

주문 플래그

[HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsEnemySpell](https://bg3.wiki/wiki/IsEnemySpell_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag))

## 상태: 정신 타격

**[정신 타격](https://bg3.wiki/wiki/Mindstruck)**

지속 시간: 3턴

- 지혜 [내성 굴림](../../core-rules/saving-throws.md)에 [불리점](../../core-rules/advantage.md)을 받는다.

## 습득 방법

사용하는 크리처: [정신 지배자 폰마라](https://bg3.wiki/wiki/Mind_Master_Fonmara), [정신 지배자 더놀](https://bg3.wiki/wiki/Mind_Master_Dunnol)

## 버그

- 대상은 내성 굴림에 성공하면 1d8 [정신](../../core-rules/damage-types/psychic.md) 피해를 받는다.
