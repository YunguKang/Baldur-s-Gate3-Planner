---
id: ray-of-sickness
title_en: Ray of Sickness
title_ko: 질병 광선
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-1
source_url: https://bg3.wiki/wiki/Ray_of_Sickness
source_revision: 328012
source_lastmod: '2026-11-28T13:23:15Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Spells
- Level 1 Spells
- Necromancy spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Constitution saving throws
- Actions
- Sources of Poison damage
uids:
- Projectile_RayOfSickness
properties:
  Cost: Action + Level 1 Spell Slot
  'Damage: 2~16': 2d8 Poison
  Details:
  - Attack Roll
  - CON Save
  - 'Range: 18 m (60 ft)'
---

# 질병 광선 (Ray of Sickness)

**질병 광선**은 [1레벨 사령술 주문](../spells.md)이다. 주문시전자가 구역질을 일으키는 에너지 광선으로 적을 맞혀 [독](../../core-rules/damage-types/poison.md) 피해를 주고, 중독시킬 수도 있게 해 준다.

## 설명

대상을 [중독](../../conditions/poisoned.md)시킬 수 있습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [1레벨 주문 슬롯](../spells.md)
- **피해: 2~16**: 2d8 [독](../../core-rules/damage-types/poison.md)
- **세부 정보**
  - [명중 굴림](../../core-rules/attacks.md)
  - [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md)
  - 사거리: 18 m (60 ft)

## 상위 레벨에서

[상위 시전](../../core-rules/upcasting.md): 이 주문을 더 높은 레벨로 시전하면 1레벨을 넘는 주문 슬롯 레벨마다 [독](../../core-rules/damage-types/poison.md) 피해를 1d8 추가로 준다.

## 기술 정보

UID

`Projectile_RayOfSickness`

주문 플래그

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## 상태: 중독

**[중독](../../conditions/poisoned.md)**

지속 시간: 2턴

[건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))

- [명중 굴림](../../core-rules/attacks.md)과 [능력 판정](../../core-rules/abilities.md)에 [불리점](../../core-rules/advantage.md)을 받는다.

## 습득 방법

클래스:

- 클래스 레벨 1: [소서러](../../classes/sorcerer.md), [위저드](../../classes/wizard.md), [용의 혈통](../../classes/subclasses/draconic-bloodline.md) (그린/독), [죽음 권역](../../classes/subclasses/death-domain.md) (권역 주문)
- 클래스 레벨 3: [비전 괴도](../../classes/subclasses/arcane-trickster.md), [비술 기사](../../classes/subclasses/eldritch-knight.md)

특성으로 부여:

- [마법 입문자: 소서러](../../features/passive/magic-initiate-sorcerer.md)
- [마법 입문자: 위저드](../../features/passive/magic-initiate-wizard.md)

아이템으로 부여:

- [마코헤시키르](../../equipment/weapons/markoheshkir.md) (재충전: [짧은 휴식](../../core-rules/resting.md))
- [노파의 지팡이](../../equipment/weapons/staff-of-crones.md) (재충전: [짧은 휴식](../../core-rules/resting.md))

그 밖의 습득 방법:

- 7레벨 이상에서 [섬뜩한 영창](../../features/other/eldritch-invocation.md) [고대 비밀의 서](../../features/passive/book-of-ancient-secrets.md)를 선택한 [워락](../../classes/warlock.md)에게 부여된다. 이렇게 얻은 경우 이 주문은 [긴 휴식](../../core-rules/resting.md)마다 한 번 시전할 수 있고 [주문 슬롯](../spells.md)을 소모하지 않는다.
- [위저드](../../classes/wizard.md)는 [질병 광선 두루마리](https://bg3.wiki/wiki/Scroll_of_Ray_of_Sickness)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.
