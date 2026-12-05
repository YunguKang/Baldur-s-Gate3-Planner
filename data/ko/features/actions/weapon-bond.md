---
id: weapon-bond
title_en: Weapon Bond
title_ko: 무기 결속
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Weapon_Bond
source_revision: 424807
source_lastmod: '2026-11-28T13:25:06Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Bugs
uids:
- Shout_WeaponBond
properties:
  Cost: Action
  Details: 'Range: Self'
---

# 무기 결속 (Weapon Bond)

**무기 결속**은 [비술 기사](../../classes/subclasses/eldritch-knight.md)의 클래스 행동이다. 파이터의 주 무기 손 무기가 무장 해제되지 않게 하고, 던졌을 때 자동으로 파이터에게 돌아오게 한다.

## 설명

주 무기 손에 든 무기를 의식으로 결속한다. 이 무기는 손에서 떨어뜨려지지 않으며, [던지면](throw.md) 자동으로 돌아온다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **세부 정보**: 사거리: 자신

## 기술 정보

UID

`Shout_WeaponBond`

## 상태: 결속된 무기

**[결속된 무기](../../conditions/bound-weapon.md)**

지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

- 의식으로 사용자에게 결속되어 있다.
- 이 무기는 사용자의 손에서 떨어뜨려지지 않으며, [던지면](throw.md) 자동으로 사용자에게 돌아온다.

## 습득 방법

클래스:

- 클래스 레벨 3: [비술 기사](../../classes/subclasses/eldritch-knight.md)

## 비고

- 시전자가 주 무기 손에 든 무기에만 적용된다.
- 한 번에 하나의 무기만 결속할 수 있다. 다른 무기를 결속하려 하면 이전 무기의 결속이 풀린다.
- 근접 무기에만 작동한다.
- 이 효과는 [술집 싸움꾼](../passive/tavern-brawler.md) 재주를 활용하는 캐릭터에게 준 투척 무기와 잘 맞는다.
- 무기를 결속해도 원래 [투척](../../equipment/weapon-properties/thrown.md) 속성이 없는 무기에 그 속성이 부여되지는 *않는다*는 점에 유의한다. 투척 속성이 있는 무기만 ([결함 있는 지옥황혼 장갑](../../equipment/handwear/flawed-helldusk-gloves.md) 등으로) 추가된 원소 효과를 포함한 무기 피해를 온전히 주며, 그렇지 않은 무기는 무게에만 기반한 즉석 무기의 기본 피해만 준다.

## 버그

- 전투 밖에서 던진 결속된 무기는 주인의 손으로 [돌아오지 않는다](../../equipment/weapon-properties/thrown.md).
- [결속된 무기](../../conditions/bound-weapon.md) 상태에는 [계약 무기 결속](bind-pact-weapon.md)과 [주술 무기 결속](bind-hexed-weapon.md)에는 있는 `Attributed(InventoryBound)` 코드가 없다. 이는 (보아하니) 결속된 무기를 [투척](../../equipment/weapon-properties/thrown.md)할 수 있게 하려는 것이었지만, 그 부작용으로 [비술 기사](../../classes/subclasses/eldritch-knight.md)가 결속된 무기를 다른 캐릭터에게 주어도 같은 효과로 쓸 수 있다. 따라서 [긴 휴식](../../core-rules/resting.md)을 하지 않는 한 이 상태는 다음 경우에도 유지된다:
  - 시전자가 활동 중인 파티에서 빠진 경우
  - 시전자가 [위더스](../../creatures/withers.md)에게서 다른 클래스로 재설정한 경우
  - 시전자가 해고되어 [푸가 차원](https://forgottenrealms.fandom.com/wiki/Fugue_Plane)으로 돌아간 경우

- 예를 들어 용병을 고용해 3레벨에 [비술 기사](../../classes/subclasses/eldritch-knight.md) 하위 클래스를 고르고, 다른 캐릭터가 쓸 무기에 결속을 건 뒤 돌려주고 나서, 그 용병을 전혀 다른 클래스로 재설정하거나 활동 중인 파티에서 빼거나 아예 해고할 수 있다.
