---
id: great-weapon-master-bonus-attack
title_en: 'Great Weapon Master: Bonus Attack'
title_ko: '대형 무기의 달인: 추가 공격'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/passive
source_url: https://bg3.wiki/wiki/Great_Weapon_Master:_Bonus_Attack
source_revision: 438971
source_lastmod: '2026-11-28T13:23:04Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Passive features
uids:
- GreatWeaponMaster_BonusAttack
---

# 대형 무기의 달인: 추가 공격 (Great Weapon Master: Bonus Attack)

> 참고: [대형 무기의 달인: 전력](great-weapon-master-all-in.md)

**대형 무기의 달인: 추가 공격**은 [대형 무기의 달인](../../feats/feats.md) 재주가 부여하는 [지속 효과 특성](../../core-rules/passive-feature.md)이다. 캐릭터가 근접 무기로 [치명타](../../core-rules/critical-hit.md)를 적중시키거나 다른 크리처를 죽인 턴에 [추가 행동](../../core-rules/resources.md)으로 근접 공격을 한 번 더 할 수 있게 한다.

## 설명

[근접 무기 공격](../../core-rules/attacks.md)으로 [치명타](../../core-rules/critical-hit.md)를 적중시키거나 대상을 죽이면, 그 턴에 [추가 행동](../../core-rules/resources.md)으로 근접 무기 공격을 한 번 더 할 수 있다.

## 기술 정보

UID

`GreatWeaponMaster_BonusAttack`

속성 플래그: Highlighted

스탯 펑터 컨텍스트: `OnAttack`

## 상태: 대형 무기의 달인: 추가 공격

**[대형 무기의 달인: 추가 공격](../../conditions/great-weapon-master-bonus-attack-condition.md)**

지속 시간: 1턴

- [추가 행동](../../core-rules/resources.md)으로 근접 공격을 할 수 있다.

## 습득 방법

부여하는 재주: [대형 무기의 달인](../../feats/feats.md)

사용하는 크리처:

- [바레사](../../creatures/baretha.md), [죽은 윗번 하인](../../creatures/dead-whitburn-servant.md), [에버](../../creatures/ebber.md), [프라이](../../creatures/fry.md), [구지](../../creatures/goodge.md), [무덤지기 카르센](../../creatures/gravedigger-karcen.md), [교르디](../../creatures/gyordi.md), [레이디 에이규](../../creatures/lady-ague.md), [레이디 퀸지](../../creatures/lady-quinsy.md), [마커스 팔고르](../../creatures/marcus-falgor.md), [매슈](../../creatures/matthew.md), [프레인](../../creatures/preyn.md), [감시자 수호병](../../creatures/watcher-guardian.md)

## 비고

- 이 지속 효과는 어떤 근접 무기로도 발동할 수 있으며 [양손](../../equipment/weapon-properties/two-handed.md) 또는 [다용도](../../equipment/weapon-properties/versatile.md) 무기가 필요하지 않다. [대형 무기의 달인: 추가 공격](../actions/great-weapon-master-bonus-attack-attack.md)도 어떤 근접 무기로든 할 수 있다.
- 이 지속 효과가 발동하는 데 [대형 무기의 달인: 전력](great-weapon-master-all-in.md)을 켜 둘 필요는 없다.
- [비살상 피해](../../conditions/non-lethal-damage.md)로 크리처를 쓰러뜨려도 이 지속 효과가 발동한다.
- 이 지속 효과는 한 턴에 여러 번 발동할 수 있지만, 대형 무기의 달인: 추가 공격으로는 발동할 수 없다.
- [죽음 방비](../../conditions/death-ward-condition.md)로 보호받는 크리처의 생명력을 죽이지 않고 0으로 만들어도 [대형 무기의 달인: 추가 공격](../../conditions/great-weapon-master-bonus-attack-condition.md)이 부여된다.

## 버그

- 캐릭터가 전투를 시작하는 공격이나 [진행 중인 전투의 첫 라운드에 합류](../../core-rules/initiative.md)하게 되는 공격을 하고 그 공격이 [대형 무기의 달인: 추가 공격](../../conditions/great-weapon-master-bonus-attack-condition.md) 상태를 발동시키면, 그 상태는 캐릭터의 턴이 시작되자마자 제거된다. 사실상 이런 공격은 대형 무기의 달인: 추가 공격을 부여하지 않는 셈이다.
- [드루이드](../../classes/druid.md)가 [야생 변신](../actions/wild-shape.md) 형상을 잃은 직후, 그 드루이드의 다음 턴이 오기 전에 바로 다음 공격으로 그 드루이드를 죽이면 이 특성이 발동하지 않는다.

## 간단 미리보기

근접 무기 공격으로 [치명타](../../core-rules/critical-hit.md)를 적중시키거나 대상을 죽이면 [추가 행동](../../core-rules/resources.md)으로 근접 무기 공격을 한 번 더 할 수 있다.
