---
id: chain-lightning
title_en: Chain Lightning
title_ko: 연쇄 번개
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-6
source_url: https://bg3.wiki/wiki/Chain_Lightning
source_revision: 376412
source_lastmod: '2026-11-28T13:23:57Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 6 Spells
- Evocation spells
- Spells that can be transcribed
- Dexterity saving throws
- Actions
- Sources of Lightning damage
- Bugs
uids:
- Projectile_ChainLightning
properties:
  Cost: Action + Level 6 Spell Slot
  'Damage: 10~80': 10d8 Lightning
  Details:
  - 'DEX Save (On Save: Targets still take half damage.)'
  - 'Range: 18 m (60 ft)'
  - 'Targets: 1 primary target and 3 enemies within 18 m (60 ft) of the primary target'
---

# 연쇄 번개 (Chain Lightning)

**연쇄 번개**는 [6레벨 방출술 주문](../spells.md)이다. 시전자가 번개 줄기를 만들어 대상을 강타하고 주변의 적들에게 연쇄시킬 수 있게 해 준다.

## 설명

적 하나를 번개로 강타합니다. 대상에게서 번개 줄기가 세 개 더 튀어 나가 사거리 안의 다른 적을 최대 세 명까지 감전시킵니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [6레벨 주문 슬롯](../spells.md)
- **피해: 10~80**: 10d8 [번개](../../core-rules/damage-types/lightning.md)
- **세부 정보**
  - [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) (내성 성공 시: 대상은 여전히 절반의 피해를 받는다.)
  - 사거리: 18 m (60 ft)
  - 대상: 주 대상 1명과 주 대상으로부터 18 m (60 ft) 이내의 적 3명

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 효과는 없다.

## 기술 정보

UID

`Projectile_ChainLightning`

주문 플래그

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 습득 방법

클래스:

- 클래스 레벨 11: [소서러](../../classes/sorcerer.md), [위저드](../../classes/wizard.md)

아이템으로 부여:

- [마코헤시키르](../../equipment/weapons/markoheshkir.md) (재충전: [짧은 휴식](../../core-rules/resting.md))

그 밖의 습득 방법:

- [6레벨 주문 슬롯](../spells.md)이 있는 [위저드](../../classes/wizard.md)는 [연쇄 번개 두루마리](https://bg3.wiki/wiki/Scroll_of_Chain_Lightning)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 비고

- 패치 6부터 연쇄 번개는 [변형 마법: 이중 주문](../../features/passive/metamagic-twinned-spell.md)과 함께 쓸 수 없다. 다만 이 제한은 [마코헤시키르](../../equipment/weapons/markoheshkir.md)가 부여하는 버전의 연쇄 번개에는 적용되지 않는다.
- [피의 갈망 영약](../../items/consumables/elixir-of-bloodlust.md)의 효과를 받는 캐릭터는 이 주문을 물체에 조준하여 행동 포인트를 추가로 얻을 수 있다. 물체가 "죽고" 같은 효과에 살아 있는 크리처가 맞으면, 게임은 영약의 효과대로 적을 처치한 것으로 보고 시전자에게 행동을 추가로 준다. 이는 [다중 표적 화살](https://bg3.wiki/wiki/Arrow_of_Many_Targets)로도 가능하다.
- 연쇄된 번개의 피해를 줄이는 내성 굴림의 난이도는 연쇄 번개를 처음 시전할 때 쓴 주문 시전 수정치가 아니라, 가장 최근에 얻은 주문 시전 클래스의 주문 시전 수정치를 사용한다.

## 버그

- 이 주문에는 [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)) [주문 플래그](https://bg3.wiki/wiki/Spell_flags)가 없어서, [성역](https://bg3.wiki/wiki/Sanctuary_(condition))의 영향을 받는 크리처를 대상으로 지정할 수 있다.
