---
id: bladesong
title_en: Bladesong
title_ko: 검의 노래
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Bladesong
source_revision: 446267
source_lastmod: '2026-11-28T13:28:46Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bugs
- Patch 8 content
uids:
- Shout_Bladesong
properties:
  Cost: Bladesong Power
---

# 검의 노래 (Bladesong)

> 하위 클래스는 [검의 노래꾼](../../classes/subclasses/bladesinging.md) 문서를 참고.

**검의 노래**는 [검의 노래꾼](../../classes/subclasses/bladesinging.md) 위저드를 대표하는 특성이다.

## 설명

검의 노래를 발동한다. [방어력](../../core-rules/armour-class.md)에 +2 보너스를 얻고 [이동 속도](../../core-rules/resources.md)가 3 m (10 ft) 증가한다. 또한 [곡예](../../core-rules/skills/acrobatics.md)에 [이점](../../core-rules/advantage.md)을 얻고 [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md)에 +2를 얻는다.

또한 [검의 노래 절정](bladesong-climax.md)이 해금되고 전투 중에 검의 노래 충전을 쌓을 수 있게 된다.

검의 노래꾼 상태인 동안에는 평갑, 중갑, 방패를 착용할 수 없다

[단검](../../equipment/other/daggers.md), [장검](../../equipment/other/longswords.md), [레이피어](../../equipment/other/rapiers.md), [시미터](../../equipment/other/scimitars.md), [소검](../../equipment/other/shortswords.md), [낫](../../equipment/other/sickles.md) 중 하나를 들고 있어야 한다.

## 속성

- **비용**: [검의 노래의 힘](../other/bladesong-power.md)

## 상위 레벨에서

- 위저드 5레벨에 방어력과 [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) 보너스가 +3으로 증가한다.
- 위저드 9레벨에 방어력과 [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) 보너스가 +4로 증가한다.

## 기술 정보

UID

`Shout_Bladesong`

## 부여:

- [검의 노래 절정](bladesong-climax.md)

## 상태: 검의 노래꾼

**[검의 노래꾼](../../conditions/bladesinging-condition.md)**

지속 시간: 10턴

- 검의 노래를 발동 중이다. [방어력](../../core-rules/armour-class.md)에 +2/+3/+4 보너스를 얻고 [이동 속도](../../core-rules/resources.md)가 3 m (10 ft) 증가한다. 또한 [곡예](../../core-rules/skills/acrobatics.md)에 [이점](../../core-rules/advantage.md)을 얻고 건강 [내성 굴림](../../core-rules/saving-throws.md)에 +2/+3/+4 보너스를 얻는다.
- 방어력과 내성 굴림 보너스는 검의 노래꾼 2, 5, 9레벨에 각각 +2, +3, +4이다.

## 상태: 검의 노래 피해 충전

**[검의 노래 피해 충전](../../conditions/bladesong-damage-charge.md)**

- [검의 노래 절정](bladesong-climax.md)을 사용할 때 적에게 주는 피해를 1d6 [역장](../../core-rules/damage-types/force.md)만큼 늘려 주는 충전이다.
- 무기 공격이 아닌 1레벨 이상의 주문을 시전하면 이 충전을 쌓을 수 있다.

## 상태: 검의 노래 치유 충전

**[검의 노래 치유 충전](../../conditions/bladesong-healing-charge.md)**

- [검의 노래 절정](bladesong-climax.md)을 사용할 때 자신과 아군을 치유하는 양을 [생명력](../../core-rules/hit-points.md) 1d6만큼 늘려 주는 충전이다.
- 무기로 공격하면 이 충전을 쌓을 수 있다.

## 상태: 검의 노래 방해됨 (갑옷)

**[검의 노래 방해됨](../../conditions/bladesong-impeded-armour.md)**

- 갑옷 때문에 검의 노래꾼 상태가 방해받고 있다. 갑옷을 벗을 때까지 [검의 노래](../../conditions/bladesinging-condition.md)는 아무 효과도 주지 않으며 검의 노래 충전도 생성할 수 없다.

## 상태: 검의 노래 방해됨 (방패)

**[검의 노래 방해됨](../../conditions/bladesong-impeded-shield.md)**

- 방패 때문에 검의 노래꾼 상태가 방해받고 있다. 방패를 벗을 때까지 [검의 노래](../../conditions/bladesinging-condition.md)는 아무 효과도 주지 않으며 검의 노래 충전도 생성할 수 없다.

## 상태: 검의 노래 방해됨 (무기)

**[검의 노래 방해됨](../../conditions/bladesong-impeded-weapon.md)**

- 무기 때문에 검의 노래꾼 상태가 방해받고 있다. 무기를 벗을 때까지 [검의 노래](../../conditions/bladesinging-condition.md)는 아무 효과도 주지 않으며 검의 노래 충전도 생성할 수 없다.

## 습득 방법

클래스:

- 클래스 레벨 2: [검의 노래꾼](../../classes/subclasses/bladesinging.md)

## 비고

- 검의 노래는 전투 밖에서도 발동할 수 있지만, 검의 노래 충전은 전투 중에만 생성할 수 있다.
- [달빛 광선 이동](../../spells/level-2/move-moonbeam.md)처럼 재시전할 수 있는 일부 주문은 [검의 노래 피해 충전](../../conditions/bladesong-damage-charge.md) 생성에 포함되지 않는다. 다만 제외 목록이 빠짐없이 갖춰진 것은 아니어서, [번개 소환 발동](../../spells/level-3/activate-call-lightning.md) 같은 다른 무료 재시전은 충전을 *생성한다*.[1]

## 버그

- 단검, 장검 등을 들고 있어야 한다는 조건은 주 무기 손에만 적용된다. 위저드에게 "검의 노래 방해됨"이 표시되더라도, 보조 손에 맞지 않는 무기를 들고 있는 상태에서 검의 노래를 여전히 사용할 수 있다.
  - 검의 노래꾼 위저드는 보조 손의 무기가 맞지 않으면 절정 충전을 쌓을 수 없고 절정도 사용할 수 없다.

## 각주

1. ↑ `Scripts/thoth/helpers/CommonConditions.khn`의 `IsRecastSpell()` 정의에서 확인.
