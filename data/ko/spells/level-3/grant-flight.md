---
id: grant-flight
title_en: Grant Flight
title_ko: 비행 부여
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-3
source_url: https://bg3.wiki/wiki/Grant_Flight
source_revision: 419086
source_lastmod: '2026-11-28T13:24:18Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Transmutation spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Actions
- Bugs
uids:
- Target_Fly
properties:
  Cost: Action + Level 3 Spell Slot
  Details:
  - 'Melee: 1.5 m (5 ft)'
  - Concentration
---

# 비행 부여 (Grant Flight)

> 참고: [비행 (동음이의)](https://bg3.wiki/wiki/Fly_(disambiguation))

**비행 부여**는 [3레벨 변환술 주문](../spells.md)이다. 주문시전자가 접촉한 크리처에게 비행 능력을 부여할 수 있게 해 준다.

## 설명

자신이나 아군에게 [비행](https://bg3.wiki/wiki/Flight) 능력을 부여합니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [3레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - 근접: 1.5 m (5 ft)
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

[상위 시전](../../core-rules/upcasting.md): 3레벨을 초과하는 주문 슬롯 레벨마다 대상 하나에게 추가로 영향을 준다.

## 기술 정보

UID

`Target_Fly`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 비행

**[비행](https://bg3.wiki/wiki/Flight)**

지속 시간: 10턴

- [이동 속도](../../core-rules/resources.md)를 사용해 매 턴 최대 18 m (60 ft)까지 목표 위치로 날아간다.

## 습득 방법

클래스:

- 클래스 레벨 5: [소서러](../../classes/sorcerer.md), [워락](../../classes/warlock.md), [위저드](../../classes/wizard.md), [땅의 회합](../../classes/subclasses/circle-of-the-land.md) (산)
- 클래스 레벨 6: [전승 학파](../../classes/subclasses/college-of-lore.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)
- 클래스 레벨 10: [바드](../../classes/bard.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)

그 밖의 습득 방법:

- [3레벨 주문 슬롯](../spells.md)이 있는 [위저드](../../classes/wizard.md)는 [비행 두루마리](https://bg3.wiki/wiki/Scroll_of_Fly)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 비고

- 이 주문은 본래 나는 능력이 있는 크리처의 [비행](../../disambiguation/fly.md) 행동과 구분하기 위해 테이블탑 판의 이름인 **비행(Fly)**에서 이름이 바뀌었다.
- 영향을 받은 크리처는 진정한 비행 능력을 얻는 것이 아니며, 이동이 끝날 때마다 착지해야 한다.
- 비행 부여의 주문 영창은 **Tibi Do Penna**로, 라틴어로 *"그대에게 깃털을 주노라"*라는 뜻이다.

## 버그

- 이 주문을 상위 시전하면 여러 크리처를 대상으로 지정할 수 있게 되지만, 주문에 주문 플래그 `IgnorePreviouslyPickedEntities`가 없어서 같은 크리처를 여러 번 선택할 수 있고, 그래도 추가 효과는 없다.
