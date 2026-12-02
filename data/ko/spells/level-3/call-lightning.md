---
id: call-lightning
title_en: Call Lightning
title_ko: 번개 소환
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-3
source_url: https://bg3.wiki/wiki/Call_Lightning
source_revision: 391881
source_lastmod: '2026-11-28T13:23:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Conjuration spells
- Spells that gain benefits at higher levels
- Dexterity saving throws
- Actions
- Sources of Lightning damage
- Recastable spells
uids:
- Target_CallLightning
properties:
  Cost: Action + Level 3 Spell Slot
  'Damage: 3~30': 3d10 Lightning
  Details:
  - 'DEX Save (On Save: Targets still take half damage.)'
  - 'Range: 18 m (60 ft)'
  - 'AoE: 2 m (7 ft) Radius'
  - Concentration
---

# 번개 소환 (Call Lightning)

**번개 소환**은 [3레벨 소환술 주문](../spells.md)이다. 주문시전자가 번개를 내리쳐 효과 범위 안의 모든 대상을 맞힐 수 있게 한다. 주문시전자는 이후 턴에도 번개를 거듭 내리칠 수 있다.

## 설명

번개가 효과 범위 안의 모든 대상을 내리쳐 3d10 [번개](../../core-rules/damage-types/lightning.md) 피해를 준다. 이후 10턴 동안 주문 슬롯을 소모하지 않고 번개를 다시 내리칠 수 있다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [3레벨 주문 슬롯](../spells.md)
- **피해: 3~30**: 3d10 [번개](../../core-rules/damage-types/lightning.md)
- **세부 정보**
  - [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) (내성 성공 시: 대상은 그래도 피해의 절반을 받는다.)
  - 사거리: 18 m (60 ft)
  - 효과 범위: 반경 2 m (7 ft)
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

[상위 시전](../../core-rules/upcasting.md): 4레벨 이상의 주문 슬롯으로 시전하면, 처음 시전과 부여된 모든 무료 시전에서 3레벨을 넘는 주문 슬롯 레벨마다 1d10 [번개](../../core-rules/damage-types/lightning.md) 피해를 추가로 준다.

## 기술 정보

UID

`Target_CallLightning`

주문 플래그

[CanAreaDamageEvade](https://bg3.wiki/wiki/CanAreaDamageEvade_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 부여:

- [번개 소환 발동](https://bg3.wiki/wiki/Activate_Call_Lightning)

## 상태: 번개 소환

**[번개 소환](https://bg3.wiki/wiki/Call_Lightning_(condition))**

지속 시간: 10턴

- [주문 슬롯](../spells.md)을 소모하지 않고 [번개 소환](https://bg3.wiki/wiki/Activate_Call_Lightning)을 쓸 수 있다.

## 습득 방법

클래스:

- 클래스 레벨 5: [드루이드](../../classes/druid.md), [폭풍 권역](../../classes/subclasses/tempest-domain.md), [땅의 회합](../../classes/subclasses/circle-of-the-land.md) (해안 또는 숲), [워락](../../classes/warlock.md) ([고서의 계약](../../features/passive/pact-of-the-tome.md)을 통해 긴 휴식당 한 번)
- 클래스 레벨 6: [폭풍 술법](../../classes/subclasses/storm-sorcery.md), [전승 학파](../../classes/subclasses/college-of-lore.md) (마법의 비밀)
- 클래스 레벨 10: [바드](../../classes/bard.md) (마법의 비밀)

사용하는 크리처: [할신](../../creatures/halsin.md), [하버드 윌로비 (자연의 복수)](https://bg3.wiki/wiki/Harvard_Willoughby_(Nature's_Vengeance))

## 비고

- 번개 소환은 재시전할 수 있는 주문이며, [집중](../../core-rules/concentration.md)이 깨지지 않는 한 주문 슬롯을 더 쓰지 않고 사용할 수 있다.
- 무료 재시전은 모두 처음 시전한 레벨을 따른다. 예를 들어 처음에 6레벨로 상위 시전해 6d10 피해를 주었다면, 이후의 재시전도 모두 6d10 피해를 준다.
- 무료 재시전은 처음 시전한 곳과 다른 위치에 쓸 수 있다.
- [번개 소환 발동](https://bg3.wiki/wiki/Activate_Call_Lightning)은 처음 시전한 뒤 시전자에게 주어지는 "부여된 주문"이며, 주문을 재시전하는 데 쓴다. 이런 부여된 주문은 시전자의 습득한 주문(즉 게임 내 주문책 아이콘)과 직접 연결되어 있지 않다. 따라서 멀티클래스 상태에서 부여된 주문(여기서는 [번개 소환 발동](https://bg3.wiki/wiki/Activate_Call_Lightning))을 시전하면, 번개 소환을 처음 시전할 때 쓴 주문 시전 수정치가 아니라 가장 최근에 얻은 클래스의 주문 시전 수정치를 사용한다. 이 경우 주문 내성 난이도가 예상보다 낮아질 수 있다.
- 번개 소환의 주문 영창은 **Perurē**로, *"태워라/그을려라!"*라는 뜻의 라틴어 명령이다.
