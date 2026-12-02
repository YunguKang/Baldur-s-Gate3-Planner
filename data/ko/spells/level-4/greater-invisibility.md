---
id: greater-invisibility
title_en: Greater Invisibility
title_ko: 상급 투명
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-4
source_url: https://bg3.wiki/wiki/Greater_Invisibility
source_revision: 387810
source_lastmod: '2026-11-28T13:23:57Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 4 Spells
- Illusion spells
- Spells that can be transcribed
- Actions
uids:
- Target_Invisibility_Greater
properties:
  Cost: Action + Level 4 Spell Slot
  Details:
  - 'Range: 1.5 m (5 ft)'
  - Concentration
---

# 상급 투명 (Greater Invisibility)

**상급 투명**은 [4레벨 환영술 주문](../spells.md)이다. 주문시전자가 아군에게 더 잘 유지되는 형태의 [투명](../level-2/invisibility-spell.md)을 부여할 수 있게 해 준다.

## 설명

크리처를 투명 상태로 만듭니다. 대상에 대한 공격은 [불리점](../../core-rules/advantage.md)을 받습니다. 대상은 [이점](../../core-rules/advantage.md)을 얻고 공격합니다.

공격, 주문 시전, 아이템과의 상호작용 시 점점 어려워지는 [은신](../../core-rules/skills/stealth.md) [판정](../../core-rules/abilities.md)에 실패하면 투명이 풀립니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [4레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - 사거리: 1.5 m (5 ft)
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 효과는 없다.

## 기술 정보

UID

`Target_Invisibility_Greater`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 상급 투명

**[상급 투명](../../conditions/greater-invisibility-condition.md)**

지속 시간: 10턴

- 개체는 [명중 굴림](../../core-rules/attacks.md)에 [이점](../../core-rules/advantage.md)을 얻는다. 이 개체에 대한 명중 굴림은 [불리점](../../core-rules/advantage.md)을 받는다.
- 아이템과 상호작용하거나 주문을 시전하거나 공격할 때, 개체는 투명을 유지하려면 [은신](../../core-rules/skills/stealth.md) [판정](../../core-rules/abilities.md)에 성공해야 한다. 판정은 성공할 때마다 더 어려워진다.

## 습득 방법

클래스:

- 클래스 레벨 7: [바드](../../classes/bard.md), [소서러](../../classes/sorcerer.md), [위저드](../../classes/wizard.md), [땅의 회합](../../classes/subclasses/circle-of-the-land.md) (언더다크), [대요정](../../classes/subclasses/the-archfey.md), [헥스블레이드](../../classes/subclasses/the-hexblade.md)

그 밖의 습득 방법:

- [4레벨 주문 슬롯](../spells.md)이 있는 [위저드](../../classes/wizard.md)는 [상급 투명 두루마리](https://bg3.wiki/wiki/Scroll_of_Greater_Invisibility)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 비고

- 이 주문의 [은신](../../core-rules/skills/stealth.md) 판정 [난이도](../../core-rules/dice-rolls.md)는 15에서 시작해 성공 횟수에 따라 올라가며, 정확한 증가 방식은 게임 난이도에 따라 결정된다.
  - [명예](../../core-rules/difficulty.md) 모드가 아니면 난이도는 *선형으로* 증가한다: 난이도=15+(이전에 성공한 은신 판정 횟수)
  - 명예 모드에서는 난이도가 *제곱으로* 증가한다: 난이도=15+(이전에 성공한 은신 판정 횟수)2
- [투명](https://bg3.wiki/wiki/Invisible_(spell_flag)) 플래그가 있는 행동은 이 은신 판정 없이 수행할 수 있다. 또한 이후 행동의 은신 판정 난이도도 올리지 않는다.
- 전투 밖에 있는 숨음 상태의 캐릭터는 전투 중인 아군에게 이 주문을 시전해도 이 전투에서의 행동을 소모하지 않는다. 주문을 시전하면 시전자의 은신이 풀리고 우선권 순서에 추가될 가능성이 높지만, 시전자는 전투에서 행동을 그대로 가지고 있다.[*확인 필요*]
