---
id: polearm-master-bonus-attack
title_en: 'Polearm Master: Bonus Attack'
title_ko: '장병기의 대가: 추가 공격'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/passive
source_url: https://bg3.wiki/wiki/Polearm_Master:_Bonus_Attack
source_revision: 433634
source_lastmod: '2026-11-28T13:23:08Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Passive features
uids:
- PolearmMaster_BonusAttack
properties:
  _: 'Recharge: Per turn'
---

# 장병기의 대가: 추가 공격 (Polearm Master: Bonus Attack)

**장병기의 대가: 추가 공격**은 [장병기의 대가](../../feats/feats.md) 재주로 부여되는 [지속 효과 특성](../../core-rules/passive-feature.md)이다. 장병기로 근접 공격을 한 뒤 [추가 행동](../../core-rules/resources.md)으로 더 약한 공격을 한 번 더 할 수 있게 한다.

## 설명

[글레이브](../../equipment/other/glaives.md), [미늘창](../../equipment/other/halberds.md), [파이크](../../equipment/other/pikes.md),*[참고: 버그]* [육척봉](../../equipment/other/quarterstaves.md), [창](../../equipment/other/spears.md)으로 공격할 때, [추가 행동](../../core-rules/resources.md)을 써서 무기의 자루 끝으로 공격할 수 있습니다.

이 공격의 피해는

1d4 (1~4) + [근력 또는 민첩 수정치](../../core-rules/damage.md) [타격](../../core-rules/damage-types/bludgeoning.md)

## 속성

- **세부 정보**

- 재충전: 턴마다

## 기술 정보

UID

`PolearmMaster_BonusAttack`

속성 플래그: OncePerTurn

스탯 펑터 컨텍스트: `OnAttack`

## 부여:

- [장병기 강타](../actions/polearm-clout.md)

## 습득 방법

재주로 부여: [장병기의 대가](../../feats/feats.md)

## 비고

- 이 공격의 피해 수정치는 무기에 [교묘함](../../equipment/weapon-properties/finesse.md) 속성이 없어도 [근력](../../core-rules/abilities/strength.md)과 [민첩](../../core-rules/abilities/dexterity.md) 중 높은 쪽을 쓰며, [칼날의 계약](../actions/pact-of-the-blade.md)/ [주술 무기 결속](../actions/bind-hexed-weapon.md)의 경우에는 매력을 쓴다. [실레일리](../../spells/level-0/shillelagh.md)의 경우에는 주문 시전 수정치로 바뀌지 않는다.
- 공격이 [장병기 강타](../actions/polearm-clout.md)를 발동시키는지는 다음 조건에 따른다:
  - 턴당 한 번만 발동한다. 따라서 멀티클래스로 [추가 공격](extra-attack.md)을 얻은 [시프](../../classes/subclasses/thief.md)는 추가 행동이 두 개여도 *장병기의 대가: 추가 공격*의 혜택을 두 번 받을 수 없다. 이 동작은 두 번 쓸 수 있는 [무술: 추가 비무장 타격](martial-arts-bonus-unarmed-strike.md)과 다르다(예: 행동으로 공격하고, 추가 행동 공격을 하고, 추가 공격으로 얻은 공격을 한 다음, 두 번째 추가 행동 공격을 하는 식).
  - *대상*이 턴제 모드에 있을 때만 발동한다. 따라서 전투를 개시하는 첫 공격에는 발동하지 않는다.
  - 근접 무기 공격에만 발동한다. 장병기로 하는 던지기 공격은 장병기 강타를 발동시키지 않는다.
- 이 지속 효과는 캐릭터 시트에 표시되지 않는다.

## 버그

- 설명에는 장병기의 대가가 [파이크](../../equipment/other/pikes.md)에도 적용된다는 내용이 빠져 있다. 장병기의 대가는 SPEAR 또는 STAVE(육척봉) 태그가 붙은 모든 무기와 [추가 긴 간격](../../equipment/weapon-properties/extra-reach.md)이 있는 무기(글레이브, 미늘창, **파이크**)에 작동하도록 코딩되어 있다
