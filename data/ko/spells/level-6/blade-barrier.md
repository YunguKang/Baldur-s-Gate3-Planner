---
id: blade-barrier
title_en: Blade Barrier
title_ko: 칼날 방벽
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-6
source_url: https://bg3.wiki/wiki/Blade_Barrier
source_revision: 328421
source_lastmod: '2026-11-28T13:23:58Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 6 Spells
- Evocation spells
- Dexterity saving throws
- Actions
- Sources of Slashing damage
- Bugs
uids:
- Wall_BladeBarrier
properties:
  Cost: Action + Level 6 Spell Slot
  'Damage: 6~60': 6d10 Slashing
  Details:
  - DEX Save
  - 'Range: 18 m (60 ft)'
  - 'Creates Area: Blade Barrier'
  - Concentration
---

# 칼날 방벽 (Blade Barrier)

**칼날 방벽**은 [6레벨 방출술 주문](../spells.md)이다. 주문시전자가 베어 내는 칼날의 벽을 소환할 수 있게 해 준다.

## 설명

면도날처럼 날카로운 칼날의 벽을 소환해 그 일대를 [험지](../../conditions/difficult-terrain.md)로 만들고, 어리석게 가까이 다가오는 자에게 피해를 줍니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [6레벨 주문 슬롯](../spells.md)
- **피해: 6~60**: 6d10 [참격](../../core-rules/damage-types/slashing.md)
- **세부 정보**
  - [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md)
  - 사거리: 18 m (60 ft)
  - 범위 생성: 칼날 방벽
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이점은 없다.

## 기술 정보

UID

`Wall_BladeBarrier`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 범위: 칼날 방벽

**[칼날 방벽](https://bg3.wiki/wiki/Blade_Barrier_(area))** 지속 시간: 60턴 효과 범위: 36 m (120 ft) 직선 유형: [소환됨](../../core-rules/areas.md) 상태: 칼날 방벽 **[칼날 방벽](https://bg3.wiki/wiki/Blade_Barrier_(condition))** [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md)) • 방벽에 다가가는 크리처는 피가 밴 도마 위의 고깃덩이처럼 베이고 썰리고 잘리고 저며진다.<br>• 영향을 받는 대상은 턴마다 6d10 [참격](../../core-rules/damage-types/slashing.md) 피해를 받는다.

## 습득 방법

클래스:

- 클래스 레벨 11: [클레릭](../../classes/cleric.md)

## 버그

- 이 주문의 내성 난이도가 제대로 작동하지 않는다:
  - 시전 시와 벽에 들어갈 때 받는 피해에 대한 최초 주문 내성 난이도는 15로 고정되어 있다.
  - 벽 안에서 턴을 시작할 때의 난이도는 3으로 고정되어 있다.
  - 벽 근처에서 턴을 시작할 때의 난이도는 10으로 고정되어 있다.
