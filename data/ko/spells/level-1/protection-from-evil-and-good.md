---
id: protection-from-evil-and-good
title_en: Protection from Evil and Good
title_ko: 선악으로부터의 보호
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-1
source_url: https://bg3.wiki/wiki/Protection_from_Evil_and_Good
source_revision: 444607
source_lastmod: '2026-11-28T13:22:03Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Abjuration spells
- Spells that can be transcribed
- Actions
- Bugs
uids:
- Target_ProtectionFromEvilAndGood
properties:
  Cost: Action + Level 1 Spell Slot
  Details:
  - 'Melee: 1.5 m (5 ft)'
  - Concentration
---

# 선악으로부터의 보호 (Protection from Evil and Good)

**선악으로부터의 보호**는 [1레벨 방호술 주문](../spells.md)이다. 주문시전자가 기괴체, 천상의 존재, 원소, 요정, 악마, 언데드에 맞서는 마법적 보호를 두를 수 있게 해 준다.

## 설명

[기괴체](https://bg3.wiki/wiki/Aberrations), [천상의 존재](../../races/celestial.md), [원소](https://bg3.wiki/wiki/Elementals), [요정](../../creatures/fey.md), [악마](../../races/fiend.md), [언데드](../../races/undead.md)의 공격과 힘으로부터 아군을 보호합니다.

대상은 이들에게 [매혹](../../conditions/charmed.md),*[참고: 버그]* [공포](../../conditions/technical/frightened-status-group.md), [빙의됨](https://bg3.wiki/wiki/Possessed_(status_group)) 상태가 되지 않으며, 이 크리처들이 대상을 공격할 때는 [불리점](../../core-rules/advantage.md)을 받습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [1레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - 근접: 1.5 m (5 ft)
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 효과는 없다.

## 기술 정보

UID

`Target_ProtectionFromEvilAndGood`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 선악으로부터의 보호

**[선악으로부터의 보호](https://bg3.wiki/wiki/Protection_from_Evil_and_Good_(condition))**

지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

- 대상은 [기괴체](https://bg3.wiki/wiki/Aberrations), [천상의 존재](../../races/celestial.md), [원소](https://bg3.wiki/wiki/Elementals), [요정](../../creatures/fey.md), [악마](../../races/fiend.md), [언데드](../../races/undead.md)로부터 보호받는다. 이 크리처들은 대상에 대한 [명중 굴림](../../core-rules/attacks.md)에 [불리점](../../core-rules/advantage.md)을 받는다.
- [공포](../../conditions/technical/frightened-status-group.md)나 [빙의됨](https://bg3.wiki/wiki/Possessed_(status_group)) 상태가 되지 않는다.

## 습득 방법

클래스:

- 클래스 레벨 1: [클레릭](../../classes/cleric.md), [워락](../../classes/warlock.md), [위저드](../../classes/wizard.md)
- 클래스 레벨 2: [팔라딘](../../classes/paladin.md)
- 클래스 레벨 3: [헌신의 맹세](../../classes/subclasses/oath-of-devotion.md) (맹세 주문), [비전 괴도](../../classes/subclasses/arcane-trickster.md), [비술 기사](../../classes/subclasses/eldritch-knight.md)

특성으로 부여:

- [마법 입문자: 클레릭](../../features/passive/magic-initiate-cleric.md)
- [마법 입문자: 워락](../../features/passive/magic-initiate-warlock.md)
- [마법 입문자: 위저드](../../features/passive/magic-initiate-wizard.md)

아이템으로 부여:

- [모든 것을 보는 눈](../../equipment/amulets/the-ever-seeing-eye.md) (재충전: [짧은 휴식](../../core-rules/resting.md))

그 밖의 습득 방법:

- 레벨 1, 6, 10에 선호하는 적으로 [장막의 수호자](../../features/passive/keeper-of-the-veil.md)를 고른 [레인저](../../classes/ranger.md)에게 부여된다. 재충전: [긴 휴식](../../core-rules/resting.md)
- [위저드](../../classes/wizard.md)는 [선악으로부터의 보호 두루마리](https://bg3.wiki/wiki/Scroll_of_Protection_from_Evil_and_Good)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 비고

- 이 주문은 이미 걸려 있는 [공포](../../conditions/technical/frightened-status-group.md) 상태를 무효화하고, *또한* 대상이 공포 상태가 되는 것을 막는다.
- 이 주문은 [속삭이는 가면](../../equipment/headwear/whispering-mask.md)이 거는 [무리의 일부](../../features/passive/part-of-the-flock.md) 약화 효과의 부정적인 효과를 막는다.

## 버그

- [매혹](../../conditions/charmed.md) 상태에 대한 면역은 제공되지 않는다.
- 공포와 빙의됨 상태에 대한 면역은 나열된 크리처 유형뿐 아니라 모든 출처에 적용된다.
