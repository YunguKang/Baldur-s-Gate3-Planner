---
id: cloud-of-daggers
title_en: Cloud of Daggers
title_ko: 단검 구름
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-2
source_url: https://bg3.wiki/wiki/Cloud_of_Daggers
source_revision: 391280
source_lastmod: '2026-11-28T13:23:15Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Conjuration spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Actions
- Sources of Slashing damage
uids:
- Target_CloudOfDaggers
properties:
  Cost: Action + Level 2 Spell Slot
  'Damage: 4~16': 4d4 Slashing
  Details:
  - 'Range: 18 m (60 ft)'
  - 'Creates Area: Cloud of Daggers'
  - Concentration
---

# 단검 구름 (Cloud of Daggers)

**단검 구름**은 [2레벨 소환술 주문](../spells.md)이다. 주문시전자가 한 범위에 단검 세례를 소환해, 그 범위에 들어오거나 그 안에서 턴을 시작하는 크리처에게 참격 피해를 줄 수 있게 해 준다.

## 설명

회전하는 단검 구름을 소환해 안에 있는 모두를 공격합니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [2레벨 주문 슬롯](../spells.md)
- **피해: 4~16**: 4d4 [참격](../../core-rules/damage-types/slashing.md)
- **세부 정보**
  - 사거리: 18 m (60 ft)
  - 범위 생성: 단검 구름
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

[상위 시전](../../core-rules/upcasting.md): 이 주문을 더 높은 레벨로 시전하면 2레벨을 넘는 주문 슬롯 레벨마다 2d4 [참격](../../core-rules/damage-types/slashing.md) 피해를 추가로 준다.

## 기술 정보

UID

`Target_CloudOfDaggers`

주문 플래그

CannotTargetItems, [HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 범위: 단검 구름

**[단검 구름](https://bg3.wiki/wiki/Cloud_of_Daggers_(area))**지속 시간: 10턴효과 범위: 2 m (7 ft) 반경 회전하는 단검이 허공을 채운다. 소용돌이 안에 있으면 턴마다 4d4 [참격](../../core-rules/damage-types/slashing.md) 피해를 받는다. 유형: [소환됨](../../core-rules/areas.md) 상태: 단검 구름 (오라) **[단검 구름](https://bg3.wiki/wiki/Cloud_of_Daggers_(aura))** • 회전하는 단검이 허공을 채운다.<br>• 소용돌이 안에 있으면 턴마다 4d4 [참격](../../core-rules/damage-types/slashing.md) 피해를 받는다.

## 습득 방법

클래스:

- 클래스 레벨 3: [바드](../../classes/bard.md), [소서러](../../classes/sorcerer.md), [워락](../../classes/warlock.md), [위저드](../../classes/wizard.md)
- 클래스 레벨 8: [비전 괴도](../../classes/subclasses/arcane-trickster.md), [비술 기사](../../classes/subclasses/eldritch-knight.md)

그 밖의 습득 방법:

- [2레벨 주문 슬롯](../spells.md)이 있는 [위저드](../../classes/wizard.md)는 [단검 구름 두루마리](https://bg3.wiki/wiki/Scroll_of_Cloud_of_Daggers)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 비고

- 이 피해에는 [내성 굴림](../../core-rules/saving-throws.md)이 적용되지 않는다.
- 소환물인 단검 구름이 피해의 원천이고 시전자가 아니므로, 이 피해로는 [예언: 날카로운 칼날](https://bg3.wiki/wiki/Prophecy:_Cutting_Edge)을 달성할 수 없다.
- 이 주문은 적에게 시전하는 즉시 피해를 주고, 적의 턴이 시작될 때에도 피해를 준다.
- 적을 구름 속으로 반복해서 밀치거나 던지면 한 턴에 피해를 여러 번 줄 수 있다. 적이 구름 안에 착지할 필요는 없다.
