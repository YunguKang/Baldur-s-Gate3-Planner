---
id: haste
title_en: Haste
title_ko: 가속
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-3
source_url: https://bg3.wiki/wiki/Haste
source_revision: 377239
source_lastmod: '2026-11-28T13:23:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Transmutation spells
- Spells that can be transcribed
- Actions
uids:
- Target_Haste
properties:
  Cost: Action + Level 3 Spell Slot
  Details:
  - 'Range: 9 m (30 ft)'
  - Concentration
---

# 가속 (Haste)

**가속**은 [3레벨 변환술 주문](../spells.md)이다. 주문시전자가 아군을 [신속](../../conditions/hastened-condition.md) 상태로 만들 수 있다.

## 설명

자신 또는 아군 하나를 대상으로 삼아 [신속](../../conditions/hastened-condition.md) 상태로 만든다. 해당 크리처는 [방어력](../../core-rules/armour-class.md)에 +2 보너스, [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md)에 [이점](../../core-rules/advantage.md)을 얻고, [이동 속도](../../core-rules/resources.md)가 두 배가 되며, 턴마다 [행동](../../core-rules/resources.md)을 하나 더 할 수 있다.

이 상태가 끝나면 해당 크리처는 [무기력](../../conditions/lethargic.md) 상태가 된다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [3레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - 사거리: 9 m (30 ft)
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이점은 없다.

## 기술 정보

UID

`Target_Haste`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 신속

**[신속](../../conditions/hastened-condition.md)**

지속 시간: 10턴

- 크리처는 [방어력](../../core-rules/armour-class.md)에 +2 보너스, [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md)에 [이점](../../core-rules/advantage.md)을 얻고, [이동 속도](../../core-rules/resources.md)가 9 m (30 ft) 증가하며,*[[참고: 버그](../../conditions/hastened-condition.md)]* 턴마다 [행동](../../core-rules/resources.md)을 하나 더 할 수 있다.
- 이 상태가 끝나면 크리처는 [무기력](../../conditions/lethargic.md) 상태가 된다.

## 상태: 무기력

**[무기력](../../conditions/lethargic.md)**

지속 시간: 1턴

- 가속의 여파로 탈진에 사로잡혔다.
- [이동](../../core-rules/resources.md)할 수 없고 [행동](../../core-rules/resources.md), [추가 행동](../../core-rules/resources.md), [반응](../../core-rules/resources.md)을 할 수 없다.

## 습득 방법

클래스:

- 클래스 레벨 5: [소서러](../../classes/sorcerer.md), [위저드](../../classes/wizard.md), [땅의 회합](../../classes/subclasses/circle-of-the-land.md) (극지 또는 초원), [워락](../../classes/warlock.md) ([고서의 계약](../../features/passive/pact-of-the-tome.md)을 통해 긴 휴식마다 한 번)
- 클래스 레벨 6: [전승 학파](../../classes/subclasses/college-of-lore.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)
- 클래스 레벨 9: [복수의 맹세](../../classes/subclasses/oath-of-vengeance.md)
- 클래스 레벨 10: [바드](../../classes/bard.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)

아이템으로 부여:

- [암흑불 단궁](../../equipment/weapons/darkfire-shortbow.md) (재충전: [긴 휴식](../../core-rules/resting.md))

그 밖의 습득 방법:

- [3레벨 주문 슬롯](../spells.md)이 있는 [위저드](../../classes/wizard.md)는 [가속 두루마리](https://bg3.wiki/wiki/Scroll_of_Haste)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 비고

- 크리처가 자신에게 가속을 시전한 뒤 다른 [집중](../../core-rules/concentration.md) 주문을 시전하면, 즉시 [무기력](../../conditions/lethargic.md) 상태가 되고 새 주문도 끝나서 사용한 주문 슬롯이나 두루마리를 잃게 된다.
- 이미 [신속](../../conditions/hastened-condition.md) 상태인 크리처에게 가속을 시전하면 그 크리처가 무기력 상태가 되면서 턴이 즉시 끝나지만, 그 크리처에게 걸린 가속의 지속 시간은 갱신된다. 시전자와 대상이 우선권 순서에서 같은 턴에 있다면, 대상이 자기 턴의 행동을 마친 뒤 실제로 "턴 종료"를 누르기 전에 가속을 시전하는 식으로 가속 시전을 "연쇄"시켜 무기력의 불리한 효과를 미룰 수 있다.
- [곤트르 마엘](../../equipment/weapons/gontr-mael.md)은 이 주문의 변형인 [천상의 가속](celestial-haste.md)을 부여한다. 지속 시간은 5턴뿐이지만 끝날 때 무기력을 유발하지 않는다. 재충전: [긴 휴식](../../core-rules/resting.md)
- 가속의 설명에는 대상의 이동 속도를 두 배로 만든다고 적혀 있지만, 실제로는 총 이동 속도에 9 m (30 ft)를 더할 뿐이다.
- 부여되는 추가 행동은 D&D 5판의 같은 주문이 주는 것보다 훨씬 강력하다. 테이블탑 게임에서는 그 행동을 [질주](../../features/actions/dash.md), [퇴각](../../features/actions/disengage.md), 물체 사용 행동을 하거나 무기 공격을 한 번 하는 데에만 쓸 수 있다.
  - [명예 모드](../../core-rules/difficulty.md)에서는 부여되는 추가 행동이 테이블탑의 기능에 가깝게 돌아간다.
- 가속의 영창은 *Provolo*로, 라틴어로 "앞으로 날아가라" 또는 "뛰쳐나가라"라는 뜻이다.
