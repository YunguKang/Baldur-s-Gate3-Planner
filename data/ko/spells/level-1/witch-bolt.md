---
id: witch-bolt
title_en: Witch Bolt
title_ko: 마녀의 화살
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-1
source_url: https://bg3.wiki/wiki/Witch_Bolt
source_revision: 413364
source_lastmod: '2026-11-28T13:23:15Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Spells
- Level 1 Spells
- Evocation spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Actions
- Sources of Lightning damage
- Recastable spells
uids:
- Projectile_WitchBolt
properties:
  Cost: Action + Level 1 Spell Slot
  'Damage: 1~12': 1d12 Lightning
  Details:
  - Attack Roll
  - 'Range: 18 m (60 ft)'
  - Concentration
---

# 마녀의 화살 (Witch Bolt)

**마녀의 화살**은 [1레벨 방출술 주문](../spells.md)이다. 주문시전자가 전기를 띤 푸른 에너지 광선으로 적을 맞혀, 처음 명중할 때와 이후 턴에도 [번개](../../core-rules/damage-types/lightning.md) 피해를 줄 수 있게 해 준다.

## 설명

번개 줄기로 자신과 대상을 연결합니다. 이를 발동하면 매 턴 1d12의 [번개](../../core-rules/damage-types/lightning.md) 피해를 추가로 줍니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [1레벨 주문 슬롯](../spells.md)
- **피해: 1~12**: 1d12 [번개](../../core-rules/damage-types/lightning.md)
- **세부 정보**
  - [명중 굴림](../../core-rules/attacks.md)
  - 사거리: 18 m (60 ft)
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

최초 피해는 레벨마다 1d12 [번개](../../core-rules/damage-types/lightning.md)씩 증가한다. 이후 턴의 피해는 항상 1d12 [번개](../../core-rules/damage-types/lightning.md)이다.

## 기술 정보

UID

`Projectile_WitchBolt`

주문 플래그

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## 부여:

- [마녀의 화살 발동](https://bg3.wiki/wiki/Activate_Witch_Bolt)

## 상태: 마녀의 화살

**[마녀의 화살](https://bg3.wiki/wiki/Witch_Bolt_(condition))**

지속 시간: 10턴

- 주문시전자는 매 턴 [행동](../../core-rules/resources.md)을 사용해 자신과 이 크리처를 잇는 전류를 발동하여 자동으로 1d12의 [번개](../../core-rules/damage-types/lightning.md) 피해를 줄 수 있다.

## 습득 방법

클래스:

- 클래스 레벨 1: [소서러](../../classes/sorcerer.md), [워락](../../classes/warlock.md), [위저드](../../classes/wizard.md), [용의 혈통](../../classes/subclasses/draconic-bloodline.md) (블루/번개 혈통)
- 클래스 레벨 3: [비전 괴도](../../classes/subclasses/arcane-trickster.md), [비술 기사](../../classes/subclasses/eldritch-knight.md)

특성으로 부여:

- [마법 입문자: 소서러](../../features/passive/magic-initiate-sorcerer.md)
- [마법 입문자: 워락](../../features/passive/magic-initiate-warlock.md)
- [마법 입문자: 위저드](../../features/passive/magic-initiate-wizard.md)

그 밖의 습득 방법:

- [위저드](../../classes/wizard.md)는 [마녀의 화살 두루마리](https://bg3.wiki/wiki/Scroll_of_Witch_Bolt)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 비고

- 시전자가 자기 턴에 [마녀의 화살 발동](https://bg3.wiki/wiki/Activate_Witch_Bolt)을 사용하지 않으면 주문은 다음 라운드가 시작될 때 끝난다.
- 마녀의 화살은 [변형 마법: 이중 주문](../../features/passive/metamagic-twinned-spell.md)과 함께 사용할 수 없다.
- 마녀의 화살의 주문 영창은 **Perurē**로, 라틴어 명령형 *"태워라/그을려라!"*이다.
