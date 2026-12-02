---
id: phantasmal-force
title_en: Phantasmal Force
title_ko: 환영의 힘
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-2
source_url: https://bg3.wiki/wiki/Phantasmal_Force
source_revision: 404047
source_lastmod: '2026-11-28T13:23:20Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Illusion spells
- Intelligence saving throws
- Actions
uids:
- Target_PhantasmalForce
properties:
  Cost: Action + Level 2 Spell Slot
  Details:
  - INT Save
  - 'Range: 18 m (60 ft)'
  - Concentration
---

# 환영의 힘 (Phantasmal Force)

**환영의 힘**은 [2레벨 환영술 주문](../spells.md)이다. 주문시전자는 대상 크리처의 정신을 그 크리처를 마지막으로 공격한 것의 환영으로 가득 채워 턴마다 1d6 [정신](../../core-rules/damage-types/psychic.md) 피해를 주며, 이 피해는 대상이 마지막으로 받은 피해 유형으로 바뀐다.

## 설명

턴마다 크리처에게 피해를 줍니다. 대상은 자기 턴이 시작될 때 [정신](../../core-rules/damage-types/psychic.md) 피해를 받습니다. 이후 대상이 피해를 받을 때마다 환영의 힘의 피해 유형이 그 피해 유형으로 바뀝니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [2레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - [지능](../../core-rules/abilities/intelligence.md) [내성 굴림](../../core-rules/saving-throws.md)
  - 사거리: 18 m (60 ft)
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 효과는 없다.

## 기술 정보

UID

`Target_PhantasmalForce`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 환영의 힘

**[환영의 힘](https://bg3.wiki/wiki/Phantasmal_Force_(condition))**

지속 시간: 10턴

[지능](../../core-rules/abilities/intelligence.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))

자신을 마지막으로 공격한 것의 잔상에 시달린다.

- 턴마다 1d6 [정신](../../core-rules/damage-types/psychic.md) 피해를 받는다.
- 대상이 다른 원천에서 피해를 받으면, 환영의 힘은 그 피해 유형으로 바뀐다.
- 각 턴이 끝날 때 대상은 [지능](../../core-rules/abilities/intelligence.md) [내성 굴림](../../core-rules/saving-throws.md)을 한다. 성공하면 상태가 끝난다.

## 습득 방법

클래스:

- 클래스 레벨 3: [바드](../../classes/bard.md), [소서러](../../classes/sorcerer.md), [위저드](../../classes/wizard.md), [위대한 옛것](../../classes/subclasses/the-great-old-one.md), [대요정](../../classes/subclasses/the-archfey.md)
- 클래스 레벨 7: [비전 괴도](../../classes/subclasses/arcane-trickster.md)
- 클래스 레벨 8: [비술 기사](../../classes/subclasses/eldritch-knight.md)

다른 습득 방법:

- [위저드](../../classes/wizard.md)가 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있는 두루마리는 없다. [환영의 힘 두루마리](https://bg3.wiki/wiki/Scroll_of_Phantasmal_Force)는 서드파티 도구 없이는 얻을 수 없다.

## 비고

- 환영의 힘의 개별 피해 상태들은 모두 같은 `StackID`를 공유하므로, 한 캐릭터에게 한 번에 하나만 활성화될 수 있다. 지속 효과가 작성된 방식 때문에 상태들 사이에 다음과 같은 우선순위가 생긴다 (앞쪽 상태가 뒤쪽 상태보다 우선한다).
  - 참격 > 관통 > 타격 > 산성 > 천둥 > 사령 > 화염 > 번개 > 냉기 > 정신 > 독 > 광휘 > 역장
    - 예를 들어, 환영의 힘에 걸린 대상에게 관통 피해와 냉기 피해를 모두 주는 [얼음 칼](../level-1/ice-knife.md)을 시전하면, 그 적에게는 환영의 힘: 관통이 남는다.
