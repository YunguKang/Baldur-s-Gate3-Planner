---
id: banishment
title_en: Banishment
title_ko: 추방
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-4
source_url: https://bg3.wiki/wiki/Banishment
source_revision: 363558
source_lastmod: '2026-11-28T13:23:49Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 4 Spells
- Abjuration spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Charisma saving throws
- Actions
- Bugs
uids:
- Target_Banishment
properties:
  Cost: Action + Level 4 Spell Slot
  Details:
  - CHA Save
  - 'Range: 18 m (60 ft)'
  - Concentration
---

# 추방 (Banishment)

**추방**은 [4레벨 방호술 주문](../spells.md)이다. 주문시전자가 대상을 일시적으로 다른 존재 차원으로 보낼 수 있게 해 준다.

## 설명

대상을 일시적으로 다른 존재 차원으로 [추방](../../conditions/banished.md)합니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [4레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - [매력](../../core-rules/abilities/charisma.md) [내성 굴림](../../core-rules/saving-throws.md)
  - 사거리: 18 m (60 ft)
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

[상위 시전](../../core-rules/upcasting.md): 레벨마다 대상 하나에 추가로 영향을 준다.

## 기술 정보

UID

`Target_Banishment`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## 상태: 추방

**[추방](../../conditions/banished.md)**

지속 시간: 2턴

[매력](../../core-rules/abilities/charisma.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))

- 이 존재 차원에서 추방되었다.
- 대상으로 지정할 수 없다.
- 이동할 수 없고 [행동](../../core-rules/resources.md), [추가 행동](../../core-rules/resources.md), [반응](../../core-rules/resources.md)을 할 수 없다.

## 습득 방법

클래스:

- 클래스 레벨 7: [클레릭](../../classes/cleric.md), [소서러](../../classes/sorcerer.md), [워락](../../classes/warlock.md), [위저드](../../classes/wizard.md)
- 클래스 레벨 10: [바드](../../classes/bard.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)

그 밖의 습득 방법:

- [4레벨 주문 슬롯](../spells.md)이 있는 [위저드](../../classes/wizard.md)는 [추방 두루마리](https://bg3.wiki/wiki/Scroll_of_Banishment)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 비고

- 추방의 주문 영창은 **Expellum Te**(라틴어로 *"그대를 내쫓겠다"*) 또는 **Iacto Te**(라틴어로 *"그대를 던진다/내던진다"*)이다.

## 버그

- 이 주문의 상위 시전 버전은 여러 크리처를 대상으로 지정할 수 있게 되지만, 주문에 주문 플래그 `IgnorePreviouslyPickedEntities`가 없어서 같은 크리처를 여러 번 선택할 수 있고, 그 경우 선택된 횟수만큼 내성 굴림을 해야 한다.
