---
id: gust-of-wind
title_en: Gust of Wind
title_ko: 돌풍
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-2
source_url: https://bg3.wiki/wiki/Gust_of_Wind
source_revision: 419231
source_lastmod: '2026-11-28T13:23:49Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Evocation spells
- Spells that can be transcribed
- Strength saving throws
- Actions
- Actions that push or pull
uids:
- Zone_GustOfWind
properties:
  Cost: Action + Level 2 Spell Slot
  Details:
  - 'STR Save (Spell save DC) (On Save: Targets aren''t pushed back or put off balance.)'
  - 'Range: Self'
  - 'AoE: 12 m (40 ft) Line'
  - 'Pushes: 5 m (17 ft)'
---

# 돌풍 (Gust of Wind)

> 이에 해당하는 [사원소의 길](../../classes/subclasses/way-of-the-four-elements.md) 몽크 주문은 [질풍 정령의 돌진](../../features/actions/rush-of-the-gale-spirits.md)을 참고.

**돌풍**은 [2레벨 방출술 주문](../spells.md)이다. 주문시전자가 돌풍을 일으켜 위험한 가스를 걷어내거나 크리처를 뒤로 날려 보낼 수 있게 해 주며, 위험한 낙하를 일으킬 수도 있다.

## 설명

모든 구름을 걷어내는 강한 바람을 소환합니다. 바람에 휩쓸린 크리처는 [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md)에 실패하면 5 m (17 ft) 뒤로 밀려나고 [균형 상실](../../conditions/off-balance.md) 상태가 됩니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [2레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md)) (내성 성공 시: 대상은 뒤로 밀려나지 않고 균형을 잃지도 않는다.)
  - 사거리: 자신
  - 효과 범위: 12 m (40 ft) 직선
  - 밀어냄: 5 m (17 ft)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이득은 없다.

## 기술 정보

UID

`Zone_GustOfWind`

주문 플래그

[AddFallDamageOnLand](https://bg3.wiki/wiki/AddFallDamageOnLand_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 균형 상실

**[균형 상실](../../conditions/off-balance.md)**

지속 시간: 1턴

[근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))

- 영향을 받는 개체는 [근력](../../core-rules/abilities/strength.md) 및 [민첩](../../core-rules/abilities/dexterity.md) [능력 판정](../../core-rules/abilities.md)에 [불리점](../../core-rules/advantage.md)을 받고, 이 개체에 대한 [명중 굴림](../../core-rules/attacks.md)은 [이점](../../core-rules/advantage.md)을 얻는다.
- 피해를 받거나 [도움](../../features/actions/help.md)을 받으면 사라진다.

## 습득 방법

클래스:

- 클래스 레벨 3: [드루이드](../../classes/druid.md), [소서러](../../classes/sorcerer.md), [위저드](../../classes/wizard.md), [폭풍 권역](../../classes/subclasses/tempest-domain.md) (권역 주문)
- 클래스 레벨 6: [폭풍 술법](../../classes/subclasses/storm-sorcery.md) (폭풍 주문)
- 클래스 레벨 7: [비술 기사](../../classes/subclasses/eldritch-knight.md)
- 클래스 레벨 8: [비전 괴도](../../classes/subclasses/arcane-trickster.md)

아이템으로 부여:

- [바람 타는 자의 목걸이](../../equipment/amulets/amulet-of-windrider.md) (재충전: [짧은 휴식](../../core-rules/resting.md))
- [병에 담긴 숨결](https://bg3.wiki/wiki/Bottled_Breath)

그 밖의 습득 방법:

- [2레벨 주문 슬롯](../spells.md)이 있는 [위저드](../../classes/wizard.md)는 [돌풍 두루마리](https://bg3.wiki/wiki/Scroll_of_Gust_of_Wind)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.
