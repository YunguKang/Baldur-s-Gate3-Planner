---
id: extra-attack
title_en: Extra Attack
title_ko: 추가 공격
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/passive
source_url: https://bg3.wiki/wiki/Extra_Attack
source_revision: 432537
source_lastmod: '2026-11-28T13:22:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Class features
- Passive features
uids:
- ExtraAttack
---

# 추가 공격 (Extra Attack)

> [워락](../../classes/warlock.md) 버전인 [깊어진 계약](deepened-pact.md)도 참고

**추가 공격**은 공격 [행동](../../core-rules/resources.md)을 할 때 공격을 한 번 더 할 수 있게 해 주는 지속 효과 특성이다.

## 설명

비무장 공격이나 무기 공격을 한 뒤 추가로 자유 공격을 한 번 할 수 있다.

## 기술 정보

UID

`ExtraAttack`

속성 플래그: Highlighted

스탯 펑터 컨텍스트: `OnCast`, `OnStatusApplied`, `OnStatusRemoved`

## 습득 방법

클래스:

- 클래스 레벨 5: [바바리안](../../classes/barbarian.md), [파이터](../../classes/fighter.md), [몽크](../../classes/monk.md), [팔라딘](../../classes/paladin.md), [레인저](../../classes/ranger.md)
- 클래스 레벨 6: [검의 학파](../../classes/subclasses/college-of-swords.md), [용맹 학파](../../classes/subclasses/college-of-valour.md), [검의 노래꾼](../../classes/subclasses/bladesinging.md)

## 비고

- 추가 공격이 발동하려면 첫 공격이 [행동](../../core-rules/resources.md)을 소모해야 한다.
  - 따라서 [추가 행동](../../core-rules/resources.md)([보조 손 공격](../actions/off-hand-attack-melee.md), [연타](../actions/flurry-of-blows.md), [대형 무기의 달인: 추가 공격](../actions/great-weapon-master-bonus-attack-attack.md), [비술 기사](../../classes/subclasses/eldritch-knight.md)의 [전쟁 마법](war-magic.md) 등)이나 [반응](../../core-rules/resources.md)([기회 공격](opportunity-attack.md), [반격](../actions/riposte.md) 등)은 해당하지 않는다. 다만 [상급 쿠시고 반격](greater-kushigo-counter.md)은 플레이어의 턴에 기회 공격을 통해 발동되면 추가 공격을 발동시킬 수 있다.
  - 무기, 비무장, 투척 명중 굴림을 사용하는 공격은 모두 추가 공격을 발동시킬 수 있고 추가 공격의 영향도 받는다. 그 밖에 작동하도록 명시적으로 코딩된 능력도 몇 가지 있다:[1]
    - [지휘관의 일격](../actions/commanders-strike.md)[1]
    - [두꺼비 독](../actions/bufotoxin.md)[1]
    - [연막가루 화살](../../items/consumables/smokepowder-arrow.md)[1]
    - [비전 사격: 추적의 화살](../actions/arcane-shot-seeking-arrow.md)[1]
    - [비전 사격: 관통의 화살](../actions/arcane-shot-piercing-arrow.md)[1]
  - 추가 공격이 발동되면 영향을 받는 모든 공격이 흰색으로 빛나고 비용에서 행동 포인트가 빠진다. 추가 행동이나 클래스 자원 같은 다른 자원은 그대로 남는다.
- 추가 공격을 여러 개 가져도 중첩되지 *않는다*. [레인저](../../classes/ranger.md)와 [파이터](../../classes/fighter.md)를 각각 5레벨 이상 올린 멀티클래스 캐릭터도 추가 공격은 1회뿐이다.
  - [깊어진 계약](deepened-pact.md)([칼날의 계약](pact-of-the-blade-passive-feature.md))의 추가 공격은 중첩*되지만*, [명예 모드](../../core-rules/difficulty.md)에서는 중첩되지 않는다.
  - 11레벨 파이터는 [이 능력의 향상된 버전](improved-extra-attack.md)을 얻어, 발동마다 추가 공격을 2회 할 수 있다.
- 다른 일부 [클래스](../../classes/classes.md)에는 자체적인 추가 공격 버전이 있다.
  - 칼날의 계약 워락이 5레벨에 얻는 깊어진 계약은 계약 무기로 하는 공격에만 적용된다.
  - 사슬의 계약 워락이 5레벨에 얻는 깊어진 계약은 패밀리어가 추가 공격을 할 수 있게 해 준다.
  - [드루이드](../../classes/druid.md)가 5레벨과 10레벨에 얻는 [야생의 일격](wild-strike.md)과 [향상된 야생의 일격](improved-wild-strike.md).
  - [야수 조련사](../../classes/subclasses/beast-master.md) 레인저가 11레벨에 얻는 [야수의 격노](bestial-fury.md)는 동료가 추가 공격을 할 수 있게 해 준다.
- [행동 연쇄](../actions/action-surge.md)로 얻은 행동으로 한 공격은 난이도와 관계없이 추가 공격을 발동시킬 수 있다.
- 드루이드가 인간형 모습으로 변신했다가 다시 동물 모습으로 돌아가면 [야생의 일격](wild-strike.md)의 추가 공격을 잃는다.

### 명예 모드 외

아래 내용은 [명예 모드](../../core-rules/difficulty.md) 난이도에서는 작동하지 *않도록* 특별히 변경된 것이다. [탐험가](../../core-rules/difficulty.md), [균형](https://bg3.wiki/wiki/Balanced), [전술가](../../core-rules/difficulty.md)에서는 여전히 작동한다:

- 워락의 칼날의 계약 깊어진 계약은 다른 출처와 중첩*된다*.
- [신속](../../conditions/hastened-condition.md)이나 [피의 갈망 영약](../../conditions/elixir-of-bloodlust-condition.md)처럼 추가 행동을 주는 출처에도 추가 공격이 적용될 수 *있다*. 명예 모드에서는 행동 연쇄만 작동한다.
  - 예를 들어 [전술가 난이도](../../core-rules/difficulty.md) 이하에서 신속 상태이고 피의 갈망 영약을 쓴 11레벨 파이터는 6번 공격할 수 있고, 그 라운드에 적을 처치하면 3번 더 공격할 수 있다.

## 버그

- 캐릭터가 [턴제 모드](../../core-rules/turn-based-mode.md)에서 공격을 해 전투를 시작하거나 [진행 중인 전투의 첫 라운드에 합류](../../core-rules/initiative.md)하게 되면, 그 공격은 추가 공격을 발동시키지 않는다.

## 간단 미리보기

비무장 공격이나 무기 공격 뒤에 공격을 한 번 더 할 수 있다.

## 각주

1. ↑ 1.0 1.1 1.2 1.3 1.4 1.5 이 정보는 `Game.pak`을 풀어 얻은 `Game/scripts/thoth/CommonConditions.khn`의 `ExtraAttackSpellCheck()` 정의에서 확인할 수 있다. ([Modding:Unpacking_and_converting_files](https://bg3.wiki/wiki/Modding:PAK_files) 참고).
