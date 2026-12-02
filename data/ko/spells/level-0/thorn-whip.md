---
id: thorn-whip
title_en: Thorn Whip
title_ko: 가시 채찍
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-0
source_url: https://bg3.wiki/wiki/Thorn_Whip
source_revision: 405518
source_lastmod: '2026-11-28T13:21:52Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Cantrips
- Transmutation spells
- Spells that gain benefits at higher levels
- Melee spell attacks
- Actions
- Sources of Piercing damage
- Bugs
- Actions that push or pull
uids:
- Target_ThornWhip
properties:
  Cost: Action
  'Damage: 1~6': 1d6 Piercing
  Details:
  - Melee Spell Attack Roll
  - 'Range: 9 m (30 ft)'
  - 'Pulls: 3 m (10 ft)'
---

# 가시 채찍 (Thorn Whip)

**가시 채찍**은 [소마법 (변환술)](../spells.md)이다. 대상에게 피해를 주고 시전자 쪽으로 끌어당긴다.

## 설명

크리처를 자신 쪽으로 3 m (10 ft) 끌어당깁니다.

대상의 크기가 [거대형](https://bg3.wiki/wiki/Creature_Size)이면 끌어당길 수 없습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **피해: 1~6**: 1d6 [관통](../../core-rules/damage-types/piercing.md)
- **세부 정보**
  - 근접 주문 [명중 굴림](../../core-rules/attacks.md)
  - 사거리: 9 m (30 ft)
  - 끌어당김: 3 m (10 ft)

## 상위 레벨에서

- [캐릭터 레벨](../../core-rules/character-level.md) 5에서 피해가 2d6 [관통](../../core-rules/damage-types/piercing.md)으로 증가한다.
- 캐릭터 레벨 10에서 피해가 3d6 [관통](../../core-rules/damage-types/piercing.md)으로 증가한다.

## 기술 정보

UID

`Target_ThornWhip`

주문 플래그

[AddFallDamageOnLand](https://bg3.wiki/wiki/AddFallDamageOnLand_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 습득 방법

클래스:

- 클래스 레벨 1: [드루이드](../../classes/druid.md), [자연 권역](../../classes/subclasses/nature-domain.md) (권역 주문)
- 클래스 레벨 3: [워락](../../classes/warlock.md) ([고서의 계약](../../features/passive/pact-of-the-tome.md)을 통해)

재주로 부여: [마법 입문자: 드루이드](../../features/passive/magic-initiate-druid.md), [주문 저격수](../../features/passive/spell-sniper.md)

사용하는 크리처: [하버드 윌로비 (자연의 복수)](https://bg3.wiki/wiki/Harvard_Willoughby_(Nature's_Vengeance))

그 밖의 습득 방법:

- [위저드](../../classes/wizard.md)가 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있는 두루마리는 없다.

## 비고

- 사거리가 9 m (30 ft)이지만, 이 소마법은 실제로는 근접 주문 명중 굴림을 사용한다. 따라서 시전자는 근거리에서 공격할 때 [불리점](../../core-rules/advantage.md)을 받지 않는다. 또한 근접 공격으로 발동되는 능력을 시전자 쪽(예: [죽음의 손길](https://bg3.wiki/wiki/Touch_of_Death))과 적 쪽(예: [방패 타격](https://bg3.wiki/wiki/Shield_Blow)) 모두에서 발동시킬 수 있다.
- 가시 채찍의 주문 영창은 **Fragilo**로, 라틴어로 *"부서지기 쉬운"* 또는 *"연약한"*이라는 뜻이다.

## 버그

- 이 주문에는 [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)) [주문 플래그](https://bg3.wiki/wiki/Spell_flags)가 없어서, [성역](https://bg3.wiki/wiki/Sanctuary_(condition))의 영향을 받는 크리처를 대상으로 지정할 수 있다.
