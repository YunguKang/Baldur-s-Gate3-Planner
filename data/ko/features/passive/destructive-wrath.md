---
id: destructive-wrath
title_en: Destructive Wrath
title_ko: 파괴의 분노
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/passive
source_url: https://bg3.wiki/wiki/Destructive_Wrath
source_revision: 432264
source_lastmod: '2026-11-28T13:22:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Bugs
- Class features
- Passive features
uids:
- DestructiveWrath
- Interrupt_DestructiveWrath
---

# 파괴의 분노 (Destructive Wrath)

**파괴의 분노**는 [폭풍 권역](../../classes/subclasses/tempest-domain.md) 클레릭이 쓸 수 있는 지속 효과 특성/반응이다. 이 능력으로 폭풍 권역 클레릭은 [신성 변환 충전](../other/channel-divinity-charge.md)을 소모해 천둥과 번개 피해 굴림을 최대치로 만들 수 있다.

## 설명

[천둥](../../core-rules/damage-types/thunder.md) 또는 [번개](../../core-rules/damage-types/lightning.md) 피해를 굴릴 때 [신성 변환](../../classes/cleric.md)을 써서 대신 최대 피해를 줄 수 있습니다.

## 기술 정보

UID

`DestructiveWrath`

스탯 펑터 컨텍스트: `OnCastResolved`

## 반응: 파괴의 분노

파괴의 분노 (신성 변환 충전)

천둥 또는 번개 피해를 굴릴 때 [신성 변환 충전](../other/channel-divinity-charge.md)을 써서 대신 최대 피해를 줄 수 있습니다.

- 묻기
- UID `Interrupt_DestructiveWrath`

## 습득 방법

클래스:

- 클래스 레벨 2: [폭풍 권역](../../classes/subclasses/tempest-domain.md)

## 비고

- 반응 확인 창은 발동 조건이 되는 행동의 명중 굴림을 하기 *전에* 표시된다. 따라서 결국 빗나가는 공격에 낭비될 수 있다.
- 번개나 천둥 피해를 주는 모든 주문이나 행동이 이 반응을 발동시키는 것은 아니다. 아래는 플레이어가 쓸 수 있는 행동 중 파괴의 분노와 함께 작동하는 것의 목록이다. 이들은 `DamageType` 필드가 `Lightning` 또는 `Thunder`로 설정된 행동이다. 이 필드는 실제로 이 피해 유형을 주는 모든 행동에 일관되게 설정되어 있지 않으며, 피해를 전혀 주지 않는 일부 행동에도 설정되어 있다:
  - [번개의 화살](../../items/consumables/arrow-of-lightning.md)
  - [번개 소환](../../spells/level-3/call-lightning.md) / [번개 소환 발동](../../spells/level-3/activate-call-lightning.md)
  - [연쇄 번개](../../spells/level-6/chain-lightning.md)
  - [색채 보주](../../spells/level-1/chromatic-orb.md) / [원소 균형의 구체](../actions/sphere-of-elemental-balance.md) (천둥 또는 번개 변형만 해당)
  - [신성한 일격: 천둥 (원거리)](../actions/divine-strike-thunder-ranged.md). 단 [신성한 일격: 천둥 (근접)](../actions/divine-strike-thunder-melee.md)은 제외
  - [폭풍의 심장](heart-of-the-storm.md)
  - [번개 화살](../../spells/level-3/lightning-arrow.md)
  - [번개 줄기](../../spells/level-3/lightning-bolt.md)
  - [번개 숨결](../actions/lightning-breath.md)
  - [분쇄](../../spells/level-2/shatter.md) / [정상의 징](../actions/gong-of-the-summit.md)
  - [전격의 손아귀](../../spells/level-0/shocking-grasp.md) / [폭풍의 손길](../actions/touch-of-the-storm.md)
  - [천둥의 강타](../../spells/level-1/thunderous-smite.md)
  - [천둥파](../../spells/level-1/thunderwave.md) / [네 천둥의 주먹](../actions/fist-of-four-thunders.md)
  - [마녀의 화살](../../spells/level-1/witch-bolt.md) / [마녀의 화살 발동](../../spells/level-0/activate-witch-bolt.md)
  - [폭풍의 분노](wrath-of-the-storm.md)
  - [산들바람 섬광](../actions/zephyr-flash.md). 단 [산들바람 파쇄](../actions/zephyr-break.md)는 제외
- 그 밖의 행동은 번개나 천둥 피해를 주더라도 파괴의 분노를 발동시킬 수 *없다*. 대표적인 예는 다음과 같다:
  - [파괴의 파도](../../spells/level-5/destructive-wave.md)
  - [굉음의 칼날](../../spells/level-0/booming-blade.md)
  - 번개나 천둥 피해 라이더가 붙은 일반 무기 공격

## 버그

- 파괴의 분노는 [수호의 문양](../../spells/level-3/glyph-of-warding.md)의 번개 또는 천둥 변형을 시전할 때 발동하지만, 문양 폭발의 피해에는 영향을 주지 않는다.
- 이 반응은 피해를 주지 않는 일부 주문을 시전할 때도 발동한다. 다음 주문에 쓰면 파괴의 분노가 낭비된다:
  - [파멸의 화살](../../spells/level-4/bolts-of-doom.md)
  - [뼈를 뒤흔드는 천둥](../../spells/level-4/bone-shaking-thunder.md)
  - [원소 소환: 공기 정령](../../spells/level-5/conjure-elemental-air-elemental.md)
  - [원소 소환: 공기 미르미돈](../../spells/level-6/conjure-elemental-air-myrmidon.md)
  - [원소 소환: 대지 정령](../../spells/level-5/conjure-elemental-earth-elemental.md)
  - [원소 소환: 대지 미르미돈](../../spells/level-6/conjure-elemental-earth-myrmidon.md)
  - [하급 원소 소환: 진흙 메핏](../../spells/level-4/conjure-minor-elemental-mud-mephits.md)
  - [이계의 조력자: 진니](../../spells/level-6/planar-ally-djinni.md)
