---
id: blight
title_en: Blight
title_ko: 황폐
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-4
source_url: https://bg3.wiki/wiki/Blight
source_revision: 416549
source_lastmod: '2026-11-28T13:23:49Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 4 Spells
- Necromancy spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Constitution saving throws
- Actions
- Sources of Necrotic damage
- Bugs
uids:
- Target_Blight
properties:
  Cost: Action + Level 4 Spell Slot
  'Damage: 8~64': 8d8 Necrotic (64 Necrotic against plants)
  Details:
  - 'CON Save (Spell save DC) (On Save: Target still takes half damage.)'
  - 'Range: 9 m (30 ft)'
---

# 황폐 (Blight)

> 식물형 크리처 종족에 대해서는 [황폐 (종족)](../../creatures/blight-race.md)을 참조.

**황폐**는 [4레벨 사령술 주문](../spells.md)이다. 주문시전자가 사령술의 기운으로 대상 크리처의 수분과 생기를 빨아들일 수 있게 해 준다. 식물에게 특히 효과적이다.

## 설명

대상에게 8d8 [사령](../../core-rules/damage-types/necrotic.md) 피해를 줍니다. 식물은 이 주문에 최대 피해를 받으며, 이 주문에 대한 [내성 굴림](../../core-rules/saving-throws.md)에 [불리점](../../core-rules/advantage.md)을 받습니다.

언데드와 구조물에게는 효과가 없습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [4레벨 주문 슬롯](../spells.md)
- **피해: 8~64**: 8d8 [사령](../../core-rules/damage-types/necrotic.md) (식물에게는 64 [사령](../../core-rules/damage-types/necrotic.md))
- **세부 정보**
  - [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md)) (내성 성공 시: 대상은 여전히 절반의 피해를 받는다.)
  - 사거리: 9 m (30 ft)

## 상위 레벨에서

[상위 시전](../../core-rules/upcasting.md): 이 주문을 더 높은 레벨로 시전하면 4레벨을 넘는 주문 슬롯 레벨마다 1d8 [사령](../../core-rules/damage-types/necrotic.md) 피해를 추가로 준다.

## 기술 정보

UID

`Target_Blight`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 습득 방법

클래스:

- 클래스 레벨 7: [드루이드](../../classes/druid.md), [소서러](../../classes/sorcerer.md), [워락](../../classes/warlock.md), [위저드](../../classes/wizard.md), [포자의 회합](../../classes/subclasses/circle-of-the-spores.md) (회합 주문), [죽음 권역](../../classes/subclasses/death-domain.md) (권역 주문)
- 클래스 레벨 10: [바드](../../classes/bard.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)

아이템으로 부여:

- [비통](../../equipment/weapons/woe.md) (재충전: [긴 휴식](../../core-rules/resting.md))

그 밖의 습득 방법:

- [4레벨 주문 슬롯](../spells.md)이 있는 [위저드](../../classes/wizard.md)는 [황폐 두루마리](https://bg3.wiki/wiki/Scroll_of_Blight)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 비고

- 게임에는 [식물](../../races/plant.md)이 매우 적다. 이 주문을 얻을 무렵이면 파티는 [2막](../../quests/acts/act-two.md)에 있을 가능성이 높은데, 2막의 식물은 모두 사령 피해에 [저항](../../core-rules/resistances.md)이 있어 가능한 최대 피해가 줄어든다. 다만 레벨 6에서 [죽음 권역](../../classes/subclasses/death-domain.md) 클레릭의 [피할 수 없는 파괴](../../features/passive/inescapable-destruction.md)가 있으면 이 주문이 저항을 무시한다.
  - 2막 식물의 사령 저항을 감안하더라도, 수치상 황폐는 이 식물들에게 피해를 주는 가장 효과적인 수단 중 하나다.
- [델버덴](../../creatures/delverdenn.md), [라임리치](https://bg3.wiki/wiki/Limeleech), [비코니아 드비어](../../creatures/viconia-devir.md)는 [구조물](../../creatures/construct.md)과 [언데드](../../races/undead.md)를 대상으로 지정할 수 있는 이 주문의 고유한 5레벨 변형을 사용할 수 있다.
- 황폐의 주문 영창은 **Perē**로, *"사라져라/파괴되어라!"*라는 뜻의 라틴어 명령형이다.

## 버그

- 이 주문에는 [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)) [주문 플래그](https://bg3.wiki/wiki/Spell_flags)가 없어서, [성역](https://bg3.wiki/wiki/Sanctuary_(condition))의 영향을 받는 크리처를 대상으로 지정할 수 있다.
- 주문 슬롯 레벨 4로 식물이 아닌 적에게 시전했을 때 그 적이 내성 굴림에 실패하면, 황폐는 비마법 피해를 주는 오류가 있다.
