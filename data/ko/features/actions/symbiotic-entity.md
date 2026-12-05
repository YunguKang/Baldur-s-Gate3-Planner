---
id: symbiotic-entity
title_en: Symbiotic Entity
title_ko: 공생체
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Symbiotic_Entity
source_revision: 423807
source_lastmod: '2026-11-28T13:23:57Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Wild Shape actions
- Bugs
- Sources of Temporary HP
uids:
- Shout_SymbioticEntity
properties:
  Cost: Action + Wild Shape Charge
  Details:
  - 'Range: Self'
  - 'Duration: Until long rest'
---

# 공생체 (Symbiotic Entity)

**공생체**는 [포자의 회합](../../classes/subclasses/circle-of-the-spores.md) 드루이드의 클래스 행동이다. 이 드루이드는 야수로 변신하는 대신 [야생 변신 충전](../other/wild-shape-charge.md)을 소모해 [공생체](../../conditions/symbiotic-entity-condition.md) 형상이 될 수 있다. 이 형상에서는 임시 생명력을 얻고, 무기 공격이나 비무장 공격, [포자의 후광](halo-of-spores.md)으로 추가 [사령](../../core-rules/damage-types/necrotic.md) 피해를 준다. 임시 생명력이 바닥나면 형상을 잃는다.

## 설명

[드루이드](../../classes/druid.md) 레벨마다 [임시 생명력](../../core-rules/hit-points.md) 4를 얻고, 이 임시 생명력이 남아 있는 동안 무기 공격이나 비무장 공격으로 추가로 1d6 [사령](../../core-rules/damage-types/necrotic.md) 피해를 줍니다. [포자의 후광](halo-of-spores.md)을 두 배의 피해로 시전합니다.

[야생 변신](wild-shape.md)을 사용하면 공생체가 일찍 끝납니다.<br>임시 생명력은 한 가지 출처에서만 얻을 수 있습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [야생 변신 충전](../other/wild-shape-charge.md)
- **세부 정보**
  - 사거리: 자신
  - 지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

## 상위 레벨에서

10레벨에는 이 형상인 동안 [포자 확산](spreading-spores.md)을 시전할 수 있다.

## 기술 정보

UID

`Shout_SymbioticEntity`

## 상태: 공생체

**[공생체](../../conditions/symbiotic-entity-condition.md)**

지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

- 영향받은 개체는 [드루이드](../../classes/druid.md) 레벨마다 임시 생명력 4를 얻었고, 근접 무기 공격이나 비무장 공격으로 추가로 1d6 [사령](../../core-rules/damage-types/necrotic.md) 피해를 주며, [포자의 후광](halo-of-spores.md)으로 두 배의 피해를 줍니다. *[[참고: 버그](../../conditions/symbiotic-entity-condition.md)]*
- 개체가 [야생 변신](wild-shape.md)을 사용하면 일찍 끝납니다.

## 습득 방법

클래스:

- 클래스 레벨 2: [포자의 회합](../../classes/subclasses/circle-of-the-spores.md)

## 비고

- 공생체는 [야생의 일격](../passive/wild-strike.md)에서 야생 변신한 것으로 치지 않으므로, 이 형상에서는 추가 공격을 주지 않는다.
- 공생체가 활성화된 동안 다른 임시 생명력 출처([생명 도관 장화](../../equipment/footwear/vital-conduit-boots.md) 등)는 줄어든 공생체 생명력을 다시 채워 주지만 상한을 넘길 수는 없다.
- [변신술사의 은총 반지](../../equipment/rings/shapeshifters-boon-ring.md)는 공생체로는 발동하지 않으므로 능력 판정 보너스를 주지 않는다.

## 버그

- 툴팁의 경고와 달리 임시 생명력을 부여하는 상태는 "TEMPORARY_HP" `StackId`를 쓰지 않으므로, 다른 임시 생명력 출처와 함께 캐릭터에게 활성화될 수 있다. 이 경우 캐릭터는 가장 높은 출처의 임시 생명력을 받고, 그보다 낮은 출처는 가장 높은 출처에서 잃은 임시 생명력을 다시 채우는 데 쓰인다.
- 툴팁에는 이 능력이 근접 무기 공격에만 영향을 준다고 적혀 있지만 원거리 무기 공격에도 영향을 준다.

## 관련 아이템

- [포자지기의 갑옷](../../equipment/armour/armour-of-the-sporekeeper.md) - 공생체 형상인 동안에만 쓸 수 있는 추가 행동을 부여한다.
