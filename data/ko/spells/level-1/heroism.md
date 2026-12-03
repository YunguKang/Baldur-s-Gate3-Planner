---
id: heroism
title_en: Heroism
title_ko: 영웅심
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-1
source_url: https://bg3.wiki/wiki/Heroism
source_revision: 376382
source_lastmod: '2026-11-28T13:22:03Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Enchantment spells
- Spells that gain benefits at higher levels
- Actions
- Sources of Temporary HP
uids:
- Target_Heroism
properties:
  Cost: Action + Level 1 Spell Slot
  Details:
  - 'Melee: 1.5 m (5 ft)'
  - Concentration
---

# 영웅심 (Heroism)

**영웅심**은 [1레벨 환혹술 주문](../spells.md)이다. 주문시전자가 자신이나 아군에게 용기를 불어넣을 수 있게 해 주며, 영향을 받은 크리처는 공포에 빠지지 않고 임시 생명력을 얻는다.

## 설명

자신이나 대상이 [공포](../../conditions/frightened.md)에 면역이 되고 턴마다 [임시 생명력](../../core-rules/hit-points.md) 5를 얻습니다.

임시 생명력은 한 가지 출처에서만 얻을 수 있습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [1레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - 근접: 1.5 m (5 ft)
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

[상위 시전](../../core-rules/upcasting.md): 1레벨을 넘는 주문 슬롯 레벨마다 대상 하나에 추가로 영향을 준다.

## 기술 정보

UID

`Target_Heroism`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IgnorePreviouslyPickedEntities](https://bg3.wiki/wiki/IgnorePreviouslyPickedEntities_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 영웅심

**[영웅심](https://bg3.wiki/wiki/Heroism_(condition))**

지속 시간: 10턴

- [공포](../../conditions/technical/frightened-status-group.md)에 빠지지 않는다.
- 턴마다 [임시 생명력](../../core-rules/hit-points.md) 5를 받는다.

## 습득 방법

클래스:

- 클래스 레벨 1: [바드](../../classes/bard.md)
- 클래스 레벨 2: [팔라딘](../../classes/paladin.md)

재주로 부여: [마법 입문자: 바드](../../features/passive/magic-initiate-bard.md)

아이템으로 부여:

- [절대자의 전투판](https://bg3.wiki/wiki/Absolute's_Warboard) (재충전: [긴 휴식](../../core-rules/resting.md))
