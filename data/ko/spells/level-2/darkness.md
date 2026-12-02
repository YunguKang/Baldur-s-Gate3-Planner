---
id: darkness
title_en: Darkness
title_ko: 어둠
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-2
source_url: https://bg3.wiki/wiki/Darkness
source_revision: 417542
source_lastmod: '2026-11-28T13:23:15Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Evocation spells
- Spells that can be transcribed
- Actions
uids:
- Target_Darkness
properties:
  Cost: Action + Level 2 Spell Slot
  Details:
  - 'Range: 18 m (60 ft)'
  - 'Creates Area: Darkness'
  - Concentration
---

# 어둠 (Darkness)

> 참고: [그림자 기예: 어둠](../../features/actions/shadow-arts-darkness.md), [어둠 (구름)](../../core-rules/surfaces/darkness-cloud.md)

**어둠**은 [2레벨 방출술 주문](../spells.md)이다. 주문시전자가 사거리 안의 한 범위에 어둠의 구름을 만들어 낼 수 있게 하며, 이 구름은 시야를 가리고 안에 있는 대상에게 [실명](../../conditions/blinded.md)을 부여한다.

## 설명

마법의 어둠으로 된 구름을 만든다. 구름은 안에 있는 크리처를 [심하게 가리고](../../conditions/heavily-obscured.md) [실명](../../conditions/blinded.md)을 부여한다. 크리처는 구름 안으로 또는 구름 밖으로 원거리 공격을 할 수 없다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [2레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - 사거리: 18 m (60 ft)
  - 범위 생성: 어둠
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이점은 없다.

## 기술 정보

UID

`Target_Darkness`

주문 플래그

[HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [투명](https://bg3.wiki/wiki/Invisible_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [은신](https://bg3.wiki/wiki/Stealth_(spell_flag))

## 범위: 어둠

**[어둠](../../core-rules/surfaces/darkness-cloud.md)**지속 시간: 10턴 효과 범위: 반경 5 m (17 ft) 안에 있는 크리처를 심하게 가리고 실명시키는 마법의 어둠 장막. 크리처는 어둠 안으로 또는 어둠 밖으로 원거리 공격을 할 수 없다. 유형: [구름](../../core-rules/areas.md) 상태: 실명 **[실명](../../conditions/blinded.md)**지속 시간: 지면 효과 위에 있는 동안 • [명중 굴림](../../core-rules/attacks.md)에 [불리점](../../core-rules/advantage.md)을 받는다. 공격과 주문의 사거리가 3 m (10 ft)로 줄어든다.<br>• 실명 상태인 크리처를 상대로 한 명중 굴림은 [이점](../../core-rules/advantage.md)을 받는다.

## 습득 방법

클래스:

- 클래스 레벨 3: [소서러](../../classes/sorcerer.md), [워락](../../classes/warlock.md), [위저드](../../classes/wizard.md), [땅의 회합](../../classes/subclasses/circle-of-the-land.md) (늪), [그림자 마법](../../classes/subclasses/shadow-magic.md)
- 클래스 레벨 5: [맹세파기자](../../classes/subclasses/oathbreaker.md) (맹세 주문)
- 클래스 레벨 6: [전승 학파](../../classes/subclasses/college-of-lore.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)
- 클래스 레벨 7: [비술 기사](../../classes/subclasses/eldritch-knight.md)
- 클래스 레벨 8: [비전 괴도](../../classes/subclasses/arcane-trickster.md)
- 클래스 레벨 10: [바드](../../classes/bard.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)

종족:

- 캐릭터 레벨 5: [드로우](../../races/drow.md), [드로우 하프엘프](../../races/half-elf.md), [아스모데우스 티플링](../../races/tiefling.md)

(*캐릭터 레벨*은 멀티클래스 캐릭터의 모든 클래스 레벨을 합한 값이다.)

그 밖의 습득 방법:

- [2레벨 주문 슬롯](../spells.md)이 있는 [위저드](../../classes/wizard.md)는 [어둠 두루마리](https://bg3.wiki/wiki/Scroll_of_Darkness)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 비고

- [드로우](../../races/drow.md), [드로우 하프엘프](../../races/half-elf.md), [아스모데우스 티플링](../../races/tiefling.md)에게 부여되는 종족 버전의 이 주문은 [긴 휴식](../../core-rules/resting.md)당 한 번만 시전할 수 있다.
- 마법의 어둠 속에서 볼 수 있게 해 주는 효과가 있으면 이 주문의 범위 안으로 또는 밖으로 원거리 공격을 할 수 있다. 워락의 [섬뜩한 영창](../../features/other/eldritch-invocation.md)인 [악마의 시야](../../features/passive/devils-sight.md), [2막](../../quests/acts/act-two.md)의 [영원한 시야의 반지](../../equipment/rings/eversight-ring.md), 2막의 [샤의 저녁의 창](../../equipment/weapons/shars-spear-of-evening.md), 3막의 [강철 감시자 투구](../../equipment/headwear/steelwatcher-helmet.md), [어둠의 눈](https://bg3.wiki/wiki/Eyes_of_the_Dark_(condition)), [어둠 속에서 태어남](https://bg3.wiki/wiki/Born_into_Darkness) 등이 그렇다.
- 주문의 범위 안에서 하는 원거리 공격은 대상에게 [암시야](../../features/passive/darkvision.md)가 없거나 공격자가 암시야 범위 밖에 있으면 "그림자 속에서 공격" 태그와 함께 [이점](../../core-rules/advantage.md)을 받는다. 암시야로는 [어둠](../../core-rules/surfaces/darkness-cloud.md) 안으로 공격하거나 안을 볼 수 없는데도 이 효과가 적용된다.
- 어둠의 주문 영창은 *"Umbra"*로, 라틴어로 "그림자" 또는 "그늘"이라는 뜻이다.
