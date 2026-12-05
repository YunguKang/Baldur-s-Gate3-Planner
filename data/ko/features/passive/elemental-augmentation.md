---
id: elemental-augmentation
title_en: Elemental Augmentation
title_ko: 원소 증강
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/passive
source_url: https://bg3.wiki/wiki/Elemental_Augmentation
source_revision: 432496
source_lastmod: '2026-11-28T13:24:53Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Passive features
uids:
- MAG_ElementalGish_CantripBooster_Amulet_Passive
---

# 원소 증강 (Elemental Augmentation)

**원소 증강**은 시전자의 원소 소마법에 피해를 더해 주는 지속 효과 특성이다.

## 설명

내 [소마법](../../spells/lists/list-of-cantrips.md)이 [산성](../../core-rules/damage-types/acid.md), [냉기](../../core-rules/damage-types/cold.md), [화염](../../core-rules/damage-types/fire.md), [번개](../../core-rules/damage-types/lightning.md), [천둥](../../core-rules/damage-types/thunder.md) 피해를 주면, 그 피해에 [주문 시전 수정치](../../spells/spells.md)를 더한다.

## 기술 정보

UID

`MAG_ElementalGish_CantripBooster_Amulet_Passive`

부스트 컨텍스트: `OnCreate`

## 습득 방법

장비로 부여:

- [원소 증강의 목걸이](../../equipment/amulets/necklace-of-elemental-augmentation.md)

## 비고

- 원소 증강은 소마법에 표기된 *실제* [피해 유형](../../core-rules/damage.md)이나 대상에게 명중했을 때 준 피해 유형이 아니라, 시전하는 소마법에 특정 `DamageType` 플래그(`Fire`, `Lightning` 등)가 있는지를 확인하는 방식으로 작동한다. 따라서 [번개 충전](../../conditions/lightning-charges.md)에서 오는 것과 같은 '추가된' 피해는 목걸이의 효과를 발동시키지 않는다. 이런 외부 보너스에는 필요한 플래그가 없기 때문이다. 결과적으로 이 목걸이는 본래부터 올바른 피해 유형을 주는 소마법에만 작동하며, [굉음의 칼날](../../spells/level-0/booming-blade.md)처럼 `DamageType` 플래그가 잘못 빠져 있는 소마법에는 작동하지 않는다.
  - 게임에 `DamageType`이 `Thunder`인 소마법은 없다.
- 원소 증강은 대부분의 [용의 혈통](../../classes/subclasses/draconic-bloodline.md) [소서러](../../classes/sorcerer.md)의 [원소 친화: 피해](elemental-affinity-damage.md) 특성과 중첩된다 (독 피해를 늘려 주는 그린 드래곤 선조는 제외). 이 경우 착용자의 매력 수정치가 해당 소마법의 피해에 두 번 더해진다.
- 멀티클래스일 때 원소 증강은 *마지막으로* 추가한 클래스의 [주문 시전 능력치 수정치](../../spells/spells.md)를 사용하며, 이는 소마법을 부여한 클래스의 주문 시전 능력치와 다를 수 있다.
  - 캐릭터의 주문 시전 능력치 수정치가 1보다 낮더라도 추가 피해는 최소 1이다.
- [지옥화염 가르기](../../spells/level-0/hellflame-cleave.md)는 피해를 두 차례 주는데, 원소 증강의 추가 피해가 *양쪽 모두*에 적용된다.
- 다음 소마법이 원소 증강의 추가 피해를 받는다:

| 이름 | 레벨 | 레벨 | 시전 시간 | 지속 시간 | 사거리/범위 | 공격/내성 굴림 | 피해/효과 |
|---|---|---|---|---|---|---|---|
| [산성 분사](../../spells/level-0/acid-splash.md) | C |  | 행동 | - | 18 m (60 ft)<br> 2 m (7 ft) 반경 | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 1d6 [산성](../../core-rules/damage-types/acid.md) |
| [마녀의 화살 발동](../../spells/level-0/activate-witch-bolt.md) | C |  | 행동 | - | 30 m (100 ft) | - | 1d12 [번개](../../core-rules/damage-types/lightning.md) |
| [올가미 감전](../../spells/level-0/ensnaring-shock.md) | C |  | 추가 행동 | 4턴 | 18 m (60 ft) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 1d4 [번개](../../core-rules/damage-types/lightning.md) |
| [화염살](../../spells/level-0/fire-bolt.md) | C |  | 행동 | - | 18 m (60 ft) | - | 1d10 [화염](../../core-rules/damage-types/fire.md) |
| [화염살?](../../spells/level-0/firebolt.md) | C |  | 행동 | - | 18 m (60 ft) | - | 1d10 [화염](../../core-rules/damage-types/fire.md) |
| [지옥화염 가르기](../../spells/level-0/hellflame-cleave.md) | C |  | 행동 | 1턴 | 3 m (10 ft) 원뿔 | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 일반 무기 피해<br>2d6 [화염](../../core-rules/damage-types/fire.md) |
| [불꽃 생성](../../spells/level-0/produce-flame.md) | C |  | 행동 | 긴 휴식 전까지 | 자신 | - | 1d8 [화염](../../core-rules/damage-types/fire.md) |
| [불꽃 생성: 투척](../../spells/level-0/produce-flame-hurl.md) | C |  | 행동 | - | 9 m (30 ft) | - | 1d8 [화염](../../core-rules/damage-types/fire.md) |
| [서리 광선](../../spells/level-0/ray-of-frost.md) | C |  | 행동 | 1턴 | 18 m (60 ft) | - | 1d8 [냉기](../../core-rules/damage-types/cold.md) |
| [화염 광선 (소마법)](../../spells/level-0/rays-of-fire-cantrip.md) | C |  | 행동 | - | 18 m (60 ft) | - | 3d6 [화염](../../core-rules/damage-types/fire.md)<br>3d6 [화염](../../core-rules/damage-types/fire.md)<br>3d6 [화염](../../core-rules/damage-types/fire.md) |
| [전격의 손아귀](../../spells/level-0/shocking-grasp.md) | C |  | 행동 | 1턴 | 1.5 m (5 ft) | - | 1d8 [번개](../../core-rules/damage-types/lightning.md) |
