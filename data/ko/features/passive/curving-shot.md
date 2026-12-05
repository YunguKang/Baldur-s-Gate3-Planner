---
id: curving-shot
title_en: Curving Shot
title_ko: 휘는 사격
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/passive
source_url: https://bg3.wiki/wiki/Curving_Shot
source_revision: 432219
source_lastmod: '2026-11-28T13:27:03Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Class features
- Passive features
- Reactions
- Patch 8 content
uids:
- CurvingShot
- Interrupt_CurvingShot
---

# 휘는 사격 (Curving Shot)

**휘는 사격**은 [비전 궁수](../../classes/subclasses/arcane-archer.md) 파이터의 지속 효과 특성/반응으로, 빗나간 원거리 무기 공격을 근처의 다른 적에게 돌릴 수 있게 한다.

## 설명

마법 원거리 공격이 빗나가면 [추가 행동](../../core-rules/resources.md)을 써서 그다음으로 가까운 대상을 같은 공격으로 공격합니다.

## 기술 정보

UID

`CurvingShot`

속성 플래그: Highlighted

## 반응: 휘는 사격

휘는 사격 (추가 행동)

[추가 행동](../../core-rules/resources.md)을 써서 그다음으로 가까운 대상을 같은 공격으로 공격합니다.

- 대상: 처음 대상에게서 가장 가까운 적
- 재충전: 턴마다
- 묻기
- UID `Interrupt_CurvingShot`

## 습득 방법

클래스:

- 클래스 레벨 7: [비전 궁수](../../classes/subclasses/arcane-archer.md)

## 비고

- 어느 툴팁에도 적혀 있지 않지만, 휘는 사격은 숨겨진 자원을 요구하고 소모하기 때문에 턴당 1회만 쓸 수 있다.
- 방향을 돌린 공격의 대상은 고를 수 없다. 원래 대상에게서 가장 가까운 적이 선택된다.
- 원래 대상과 새 대상 사이에 막힘 없는 경로가 없으면 투사체가 지형에 부딪혀 낭비될 수 있다.
- 이 특성은 비전 사격을 포함해 하드코딩된 일부 특수 원거리 무기 공격[1]에 작동한다. 전체 목록은 다음과 같다.
  - 일반 원거리 공격. 단 보조 손 공격은 제외
  - 모든 비전 사격
  - [다중 표적 화살](../../items/consumables/arrow-of-many-targets.md), [치유의 화살](../../items/consumables/arrow-of-salving.md), [위치 전환의 화살](../../items/consumables/arrow-of-transposition.md)을 제외한 모든 [마법 화살](../../items/consumables/arrows.md).
  - 기본 원거리 무기 행동인 [힘줄 끊기 사격](../actions/hamstring-shot.md), [관통 사격](../actions/piercing-shot.md), [기동성 사격](../actions/mobile-shot.md)
  - [검의 학파](../../classes/subclasses/college-of-swords.md)의 현란한 공격인 [방어적 검무 (원거리)](../actions/defensive-flourish-ranged.md), [기동 검무 (원거리)](../actions/mobile-flourish-ranged.md), [참격 곡예 (원거리)](../actions/slashing-flourish-ranged.md)
  - 레인저의 특수 공격인 [무리 파괴자 (원거리)](../actions/horde-breaker-ranged.md)와 [공포의 매복자 (원거리)](../actions/dread-ambusher-ranged.md)
  - 주문 [올가미 타격 (원거리)](../../spells/level-1/ensnaring-strike-ranged.md)(레벨 1, 2, 3으로 시전할 때)와 [낙인의 강타](../../spells/level-2/branding-smite.md)(레벨 2로 시전하거나 [자리엘 티플링](../../races/tiefling.md)의 종족 능력으로 시전할 때)
  - [암습 (원거리)](../actions/sneak-attack-ranged.md)
  - 특수 무기 행동인 [천상의 빛줄기](../actions/bolt-of-celestial-light.md)와 [조명 사격](../actions/illuminating-shot.md)
  - 획득할 수 없는 무기 행동인 [머리 깨기](../actions/headcrack.md)와 [꼼짝 못 하게 하기](../actions/pin-down.md)
- 목록에 없는 다른 공격 행동은 휘는 사격과 함께 작동하지 않는다. 여기에는 보조 손 공격, [실명 사격](../actions/blinding-shot.md) 같은 특수 무기 행동, 그리고 전투의 대가의 모든 전투 기법([전투 숙련자](martial-adept.md) 재주로 비전 궁수도 얻을 수 있다)이 포함된다.
- 근처의 모든 적이 [행동 불능](../../conditions/technical/incapacitated-status-group.md) 상태이고 주 대상을 맞히지 못하면 휘는 사격이 발동하지 않는다. `HasEnemyWithinRange()` 함수 판정에서 `SG_Incapacitated`가 제외되기 때문이다. 이는 버그가 아니라 의도된 판정이다.
  - 근처의 적 중 하나라도 행동 불능 상태가 아니고 주 대상을 맞히지 못하면 휘는 사격이 발동한다.

## 각주

1. ↑ 이는 `Mods/Shared/Scripts/thoth/helpers/CommonConditions.khn`의 `IsCurvingShot()` 함수에 정의되어 있다.
