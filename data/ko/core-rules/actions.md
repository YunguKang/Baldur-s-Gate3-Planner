---
id: actions
title_en: Actions
title_ko: 행동
translation: {status: draft, translator: fable, glossary: 0.2-draft}
section: core-rules
source_url: https://bg3.wiki/wiki/Actions
source_revision: 415805
source_lastmod: '2026-11-10T20:29:38Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Resources
- Gameplay mechanics
---

# 행동 (Actions)

> "행동"은 이 문서로 넘어온다. 자원에 대해서는 [자원#행동](resources.md) 참고.

- [자원](resources.md)
- 핵심 행동
- • [행동](resources.md)<br>• [추가 행동](resources.md)<br>• [이동 속도](https://bg3.wiki/wiki/Movement_Speed)<br>• [반응](https://bg3.wiki/wiki/Reaction)
- 주문 슬롯 자원
- • [그림자 주문 슬롯](https://bg3.wiki/wiki/Shadow_Spell_Slot)<br>• [주문 슬롯](https://bg3.wiki/wiki/Spell_Slot)<br>• [워락 주문 슬롯](https://bg3.wiki/wiki/Warlock_Spell_Slot)
- 클래스 전용
- • [비전 화살](https://bg3.wiki/wiki/Arcane_Arrow)<br>• [비전 회복 충전](https://bg3.wiki/wiki/Arcane_Recovery_Charge)<br>• [바드의 고양감](https://bg3.wiki/wiki/Bardic_Inspiration_(resource))<br>• [검의 노래의 힘](https://bg3.wiki/wiki/Bladesong_Power)<br>• [신성 변환 충전](https://bg3.wiki/wiki/Channel_Divinity_Charge)<br>• [맹세 변환 충전](https://bg3.wiki/wiki/Channel_Oath_Charge)<br>• [우주의 징조](https://bg3.wiki/wiki/Cosmic_Omen_(resource))<br>• [균류 감염 충전](https://bg3.wiki/wiki/Fungal_Infestation_Charge)<br>• [기 점수](https://bg3.wiki/wiki/Ki_Point)<br>• [치유의 손길 충전](https://bg3.wiki/wiki/Lay_on_Hands_Charge)<br>• [자연 회복 충전](https://bg3.wiki/wiki/Natural_Recovery_Charge)<br>• [격노 충전](https://bg3.wiki/wiki/Rage_Charge)<br>• [마술 점수](https://bg3.wiki/wiki/Sorcery_Point)<br>• [별 지도](https://bg3.wiki/wiki/Star_Map)<br>• [전투 우위 주사위](https://bg3.wiki/wiki/Superiority_Die)<br>• [혼돈의 조류 충전](https://bg3.wiki/wiki/Tides_of_Chaos_Charge)<br>• [전쟁 사제 충전](https://bg3.wiki/wiki/War_Priest_Charge)<br>• [야생 변신 충전](https://bg3.wiki/wiki/Wild_Shape_Charge)<br>• [꿈틀대는 전류](https://bg3.wiki/wiki/Writhing_Current)
- 기타
- • [눈자루 행동](https://bg3.wiki/wiki/Eyestalk_Action)<br>• [고양감 점수](inspiration.md)<br>• [행운 점수](https://bg3.wiki/wiki/Luck_Point)
- • v<br>• [t](https://bg3.wiki/wiki/Template_talk:Resources)<br>• e

**행동**은 *발더스 게이트 3*에서 [크리처](creatures.md)가 자신의 턴에 취하는 행위다. 행동은 일반적으로 [피해](damage.md)를 주거나 해로운 [상태](conditions.md)를 가하기 위해 취하지만, 아군을 [치유](healing.md)하거나 돕기 위해 취할 수도 있다.

**반응**이라는 특수한 형태의 행동은 특정 발동 조건에 대한 대응으로 사용할 수 있으며, *다른* 크리처의 턴에도 사용할 수 있다.

행동을 취하려면 보통 행동하는 크리처가 세 가지 [자원](resources.md) 중 하나를 소모해야 한다.

- 행동
- 추가 행동
- 반응

## 개요

행동은 출처에 따라 분류된다.

- ***일반 행동***: 일반 행동은 모든 크리처가 사용할 수 있는 행동이다.
- ***클래스 행동***: 클래스 행동은 [클래스](../classes/classes.md)나 [장비](../equipment/equipment.md)에서 얻는 것과 같은 [특성](features.md)을 통해 사용할 수 있는 행동이다. [NPC](non-player-characters.md)가 취하는 많은 행동도 클래스 행동으로 간주된다.
- ***종족 행동***: 종족 행동은 종족 특성을 통해 사용할 수 있는 행동이며, 오직 [종족](https://bg3.wiki/wiki/Race)에서만 얻는다.
- ***상황 행동***: 상황 행동은 다른 능력, 특성, 상태의 결과로 해금된다. 이를 만든 조건이 끝날 때까지 캐릭터의 단축바 옆에 남아 있다. 한 예로 [기동 공격 (근접)](https://bg3.wiki/wiki/Manoeuvring_Attack_(Melee))의 결과로 생기는 [강제 기동](https://bg3.wiki/wiki/Forced_Manoeuvre)이 있다.
- ***무기 행동***: [무기 행동](../features/actions/weapon-actions.md)은 [무기](../equipment/weapons/weapons.md)를 장착하면 사용할 수 있는 행동이다.
- ***주문***: [주문](../spells/spells.md)은 시전자가 시전하며, 다른 크리처도 [두루마리](../items/consumables/scrolls.md)를 사용해 시전할 수 있다.

## 자원

크리처는 [턴제 모드](turn-based-mode.md)에서 두 가지 [자원](resources.md), 즉 행동 또는 추가 행동 중 하나를 소모해 행동을 취한다.

또한 일부 행동은 두 자원을 *모두* 소모해야 한다.

추가 자원인 반응은 다른 크리처의 턴에 조건부 [반응](reactions.md)을 취하는 데 쓴다.

모든 크리처는 세 자원을 각각 1 충전씩 지니며 이는 매 턴 시작 시 재충전되지만, [다양한 출처](https://bg3.wiki/wiki/Sources_of_additional_actions)에서 추가 충전을 얻을 수 있다.

### 예외

- ***자유 공격***

- [추가 공격](https://bg3.wiki/wiki/Extra_Attack) 특성이 있는 클래스는 자신의 턴에 공격 행동을 취한 뒤, 행동 자원을 소모하지 않고 자유 공격 행동을 한 번 더 취할 수 있다.
- 11레벨 [파이터](../classes/fighter.md)는 [향상된 추가 공격](https://bg3.wiki/wiki/Improved_Extra_Attack) 특성이 있어, 자신의 턴에 공격 행동을 취한 뒤 행동 자원을 소모하지 않고 자유 공격 행동을 두 번 더 취할 수 있다.

## 일반 행동 목록

### 행동

- [질주](https://bg3.wiki/wiki/Dash)
- [퇴각](https://bg3.wiki/wiki/Disengage)
- [돕기](../features/actions/help.md)
- [임기응변 근접 무기](https://bg3.wiki/wiki/Improvised_Melee_Weapon)
- [주 손 공격](https://bg3.wiki/wiki/Main_Hand_Attack)
- [공연](https://bg3.wiki/wiki/Perform)
- [원거리 공격](../features/actions/ranged-attack.md)
- [던지기](../features/actions/throw.md)
- [비무장 타격](../features/actions/unarmed-strike.md)

### 추가 행동

- [담그기](../features/actions/dip.md)
- [도약](../features/actions/jump.md)
- [보조 손 공격 (근접)](https://bg3.wiki/wiki/Off-Hand_Attack_(Melee))
- [보조 손 공격 (원거리)](https://bg3.wiki/wiki/Off-Hand_Attack_(Ranged))
- [밀치기](../features/actions/shove.md)

## 반응

> 주요 문서: [반응](reactions.md)

반응은 발동 조건에 대응해 취하는 행동이며, 다른 크리처의 턴에 발동되더라도 취할 수 있다.

## 함께 보기

- 분류:추가 행동 - 모든 추가 행동의 분류.
