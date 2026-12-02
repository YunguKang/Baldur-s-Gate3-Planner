---
id: hypnotic-pattern
title_en: Hypnotic Pattern
title_ko: 최면 문양
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-3
source_url: https://bg3.wiki/wiki/Hypnotic_Pattern
source_revision: 419639
source_lastmod: '2026-11-28T13:23:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Illusion spells
- Spells that can be transcribed
- Wisdom saving throws
- Actions
- Spells that can be cast while silenced
uids:
- Target_HypnoticPattern
properties:
  Cost: Action + Level 3 Spell Slot
  Details:
  - WIS Save
  - 'Range: 18 m (60 ft)'
  - 'AoE: 9 m (30 ft) Radius'
  - Concentration
---

# 최면 문양 (Hypnotic Pattern)

**최면 문양**은 [3레벨 환영술 주문](../spells.md)이다. 주문시전자가 범위 안의 모든 크리처에게 최면을 걸 수 있게 해 준다.

## 설명

문양을 볼 수 있는 크리처에게 [최면](https://bg3.wiki/wiki/Hypnotised)을 겁니다. 대상은 당신을 공격할 수 없습니다. 이동하거나 행동할 수도 없습니다.

이 주문은 [침묵](../../conditions/silenced.md) 상태에서도 시전할 수 있습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [3레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md)
  - 사거리: 18 m (60 ft)
  - 효과 범위: 9 m (30 ft) 반경
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이득은 없다.

## 기술 정보

UID

`Target_HypnoticPattern`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 최면

**[최면](https://bg3.wiki/wiki/Hypnotised)**

지속 시간: 2턴

[지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))

- [이동](../../core-rules/resources.md)하거나 [행동](../../core-rules/resources.md), [추가 행동](../../core-rules/resources.md), [반응](../../core-rules/resources.md)을 할 수 없다.
- 피해를 받거나, [밀쳐짐](../../features/actions/shove.md)을 당하거나, [돕기](../../features/actions/help.md)를 받으면 해제된다.

## 습득 방법

클래스:

- 클래스 레벨 5: [바드](../../classes/bard.md), [소서러](../../classes/sorcerer.md), [워락](../../classes/warlock.md), [위저드](../../classes/wizard.md), [땅의 회합](../../classes/subclasses/circle-of-the-land.md) (사막)

그 밖의 습득 방법:

- [3레벨 주문 슬롯](../spells.md)이 있는 [위저드](../../classes/wizard.md)는 [최면 문양 두루마리](https://bg3.wiki/wiki/Scroll_of_Hypnotic_Pattern)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 비고

- [언데드](../../races/undead.md) 크리처([좀비](https://bg3.wiki/wiki/Zombie_(Animate_Dead)) 제외)와 [구조물](../../creatures/construct.md), [도플갱어](https://bg3.wiki/wiki/Doppelganger_(creature))는 최면 문양에 면역이다.[*verify*]
- 플레이어 캐릭터가 쓴 이 주문에 동료가 맞으면, 풀려날 때 [호감도](../../core-rules/approval.md)가 -10 된다.
- 시전자와 그 아군도 사거리 안에 있으면 이 주문에 맞는다. 이를 피하려면 시전자가 [변형 마법: 신중한 주문](../../features/passive/metamagic-careful-spell.md)을 사용하면 된다.
