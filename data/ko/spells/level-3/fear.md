---
id: fear
title_en: Fear
title_ko: 공포
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-3
source_url: https://bg3.wiki/wiki/Fear
source_revision: 361252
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
uids:
- Zone_Fear
properties:
  Cost: Action + Level 3 Spell Slot
  Details:
  - WIS Save
  - 'Range: Self'
  - 'AoE: 9 m (30 ft) Cone'
  - Concentration
---

# 공포 (Fear)

**공포**는 [3레벨 환영술 주문](../spells.md)이다. 주문시전자가 환영을 투사해 대상을 겁에 질리게 하고 적을 도망치게 만들 수 있게 해 준다.

## 설명

적대적인 대상이 들고 있던 것을 모두 떨어뜨리고 [겁에 질림](../../conditions/fearful.md) 상태가 됩니다. 대상은 [능력 판정](../../core-rules/abilities.md)과 [명중 굴림](../../core-rules/attacks.md)에 [불리점](../../core-rules/advantage.md)을 받습니다.

대상이 당신을 볼 수 없는 곳에서 턴을 마치면, [내성 굴림](../../core-rules/saving-throws.md)을 다시 하여 공포를 떨쳐 낼 수 있습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [3레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md)
  - 사거리: 자신
  - 효과 범위: 9 m (30 ft) 원뿔
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이점은 없다.

## 기술 정보

UID

`Zone_Fear`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 겁에 질림

**[겁에 질림](../../conditions/fearful.md)**

지속 시간: 2턴

[지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))

- [능력 판정](../../core-rules/abilities.md)과 [명중 굴림](../../core-rules/attacks.md)에 [불리점](../../core-rules/advantage.md)을 받는다.
- 공포의 근원에게서 도망쳐야 하며, 그 밖의 행동은 할 수 없다.
- 대상은 공포의 근원이 보이지 않는 곳에서 턴을 마치면 [내성 굴림](../../core-rules/saving-throws.md)을 하여 이 효과를 떨쳐 낼 수 있다.

## 상태: 무기 떨어뜨림!

**[무기 떨어뜨림!](https://bg3.wiki/wiki/Weapon_Dropped!)**

지속 시간: 1턴

[지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))

- 적 때문에 무기를 바닥에 떨어뜨렸다.

## 습득 방법

클래스:

- 클래스 레벨 5: [바드](../../classes/bard.md), [소서러](../../classes/sorcerer.md), [워락](../../classes/warlock.md), [위저드](../../classes/wizard.md), [속임수 권역](../../classes/subclasses/trickery-domain.md) (권역 주문)
- 클래스 레벨 9: [어둠 추적자](../../classes/subclasses/gloom-stalker.md)

아이템으로 부여:

- [검은 손의 하수인 장갑](https://bg3.wiki/wiki/Servitor_of_the_Black_Hand_Gloves) (재충전: [긴 휴식](../../core-rules/resting.md))

그 밖의 습득 방법:

- [3레벨 주문 슬롯](../spells.md)이 있는 [위저드](../../classes/wizard.md)는 [공포 두루마리](https://bg3.wiki/wiki/Scroll_of_Fear)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 비고

- 이 주문은 효과 범위 안에 있는 아군을 대상으로 삼지 않는다.
- 이 주문은 게임에서 겁에 질림(또는 그 변형)을 적용하는 유일한 능력이지만, [대항 매혹](../../features/actions/countercharm.md)이나 [불신자의 방패](https://bg3.wiki/wiki/Shield_of_the_Undevout)처럼 [공포](../../conditions/frightened.md) 상태에 대한 내성 굴림에 이점이나 불리점을 주는 효과의 영향을 받는다.
  - 겁에 질림을 적용하는 최초의 내성 굴림은 이러한 효과의 영향을 받지만, 겁에 질림을 제거하기 위해 턴마다 하는 내성 굴림은 영향을 받지 않는다.
