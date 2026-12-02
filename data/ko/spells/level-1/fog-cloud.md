---
id: fog-cloud
title_en: Fog Cloud
title_ko: 안개구름
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-1
source_url: https://bg3.wiki/wiki/Fog_Cloud
source_revision: 414609
source_lastmod: '2026-11-28T13:21:57Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Conjuration spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Actions
- Bugs
uids:
- Target_FogCloud
properties:
  Cost: Action + Level 1 Spell Slot
  Details:
  - 'Range: 18 m (60 ft)'
  - 'AoE: 4.5 m (15 ft) Radius'
  - 'Creates Area: Fog'
  - Concentration
---

# 안개구름 (Fog Cloud)

**안개구름**은 [1레벨 소환술 주문](../spells.md)이다. 주문시전자는 사거리 내의 범위에 [안개](https://bg3.wiki/wiki/Fog) 구체를 소환해 그 범위를 심하게 가릴 수 있다. 범위 안의 크리처는 실명 상태가 된다.

## 설명

짙은 안개구름을 만들어 안에 있는 크리처를 [심하게 가리고](../../conditions/heavily-obscured.md) [실명](../../conditions/blinded.md)시킵니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [1레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - 사거리: 18 m (60 ft)
  - 효과 범위: 4.5 m (15 ft) 반경
  - 범위 생성: 안개
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

[상위 시전](../../core-rules/upcasting.md): 이 주문을 2레벨 이상으로 시전하면, 1레벨을 넘는 주문 슬롯 레벨마다 효과 범위가 2 m (7 ft)씩 늘어난다.

## 기술 정보

UID

`Target_FogCloud`

주문 플래그

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## 범위: 안개

**[안개](https://bg3.wiki/wiki/Fog)**지속 시간: 10턴효과 범위: 4.5 m (15 ft) 반경 안에 있는 크리처를 심하게 가리고 실명시킨다. 유형: [구름](../../core-rules/areas.md) 상태: 실명 **[실명](../../conditions/blinded.md)**지속 시간: 지면 효과 위에 있는 동안 • [명중 굴림](../../core-rules/attacks.md)에 [불리점](../../core-rules/advantage.md)을 받는다. 공격과 주문의 사거리가 3 m (10 ft)로 줄어든다.<br>• 실명 상태인 크리처에 대한 명중 굴림은 [이점](../../core-rules/advantage.md)을 받는다.

## 습득 방법

클래스:

- 클래스 레벨 1: [드루이드](../../classes/druid.md), [소서러](../../classes/sorcerer.md), [위저드](../../classes/wizard.md), [폭풍 권역](../../classes/subclasses/tempest-domain.md) (권역 주문), [용의 혈통](../../classes/subclasses/draconic-bloodline.md) (브론즈/번개 혈통)
- 클래스 레벨 2: [레인저](../../classes/ranger.md)
- 클래스 레벨 3: [비전 괴도](../../classes/subclasses/arcane-trickster.md), [비술 기사](../../classes/subclasses/eldritch-knight.md)

특성으로 부여:

- [마법 입문자: 드루이드](../../features/passive/magic-initiate-druid.md)
- [마법 입문자: 소서러](../../features/passive/magic-initiate-sorcerer.md)
- [마법 입문자: 위저드](../../features/passive/magic-initiate-wizard.md)

아이템으로 부여:

- [해머그림 안개 목걸이](../../equipment/amulets/hammergrim-mist-amulet.md)

다른 습득 방법:

- [위저드](../../classes/wizard.md)는 [안개구름 두루마리](https://bg3.wiki/wiki/Scroll_of_Fog_Cloud)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 비고

- 안개구름의 주문 영창은 **Voco Nubes**이며, 라틴어로 *"나는 연기를 부른다/소환한다"*라는 뜻이다.

## 버그

- 안개구름의 반경은 1레벨을 넘는 주문 슬롯 레벨마다 일정하게 2 m (7 ft)씩 늘어나지 않는다. 실제로는 다음과 같다.
  - [1레벨 주문 슬롯](../spells.md) 사용 시 효과 범위: 4.5 m (15 ft) 반경 (효과 범위: 4.0 m (13 ft) 반경으로 잘못 표시됨)
  - [2레벨 주문 슬롯](../spells.md) 사용 시 효과 범위: 6 m (20 ft) 반경
  - [3레벨 주문 슬롯](../spells.md) 사용 시 효과 범위: 8 m (27 ft) 반경
  - [4레벨 주문 슬롯](../spells.md) 사용 시 효과 범위: 10 m (33 ft) 반경
  - [5레벨 주문 슬롯](../spells.md) 사용 시 효과 범위: 10.5 m (35 ft) 반경 (효과 범위: 12.0 m (40 ft) 반경으로 잘못 표시됨)
  - [6레벨 주문 슬롯](../spells.md) 사용 시 효과 범위: 12 m (40 ft) 반경 (효과 범위: 14.0 m (47 ft) 반경으로 잘못 표시됨)
