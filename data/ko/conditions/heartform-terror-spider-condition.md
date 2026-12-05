---
id: heartform-terror-spider-condition
title_en: 'Heartform Terror: Spider (condition)'
title_ko: '심장형체 공포: 거미 (상태)'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Heartform_Terror:_Spider_(condition)
source_revision: 435680
source_lastmod: '2026-11-28T13:55:50Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Conditions without UIDs
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No status properties (temp)
- Has status groups
- Has stack priority
- Conditions with shared stack IDs
- Conditions
uids:
- WILDSHAPE
---

# 심장형체 공포: 거미 (상태) (Heartform Terror: Spider (condition))

**심장형체 공포: 거미**

- 이 크리처는 자신의 모습을 당신의 공포 중 하나로 뒤틀었다.

[변이](technical/polymorphed-status-group.md)

## 기술 정보

[중첩 ID](../core-rules/conditions.md): `WILDSHAPE`

[상태 그룹](../core-rules/status-groups.md): [SG_Polymorph](https://bg3.wiki/wiki/SG_Polymorph), [SG_Polymorph_BeastShape](https://bg3.wiki/wiki/SG_Polymorph_BeastShape), [SG_Polymorph_BeastShape_NPC](technical/sg-polymorph-beastshape-npc.md), [SG_DropForNonMutingDialog](technical/sg-dropfornonmutingdialog.md)

[중첩 우선순위](../core-rules/conditions.md): 2

## 크리처: 샤의 추종자 거미

| [근력](../core-rules/abilities/strength.md) **12** (+1) | [민첩](../core-rules/abilities/dexterity.md) **18** (+4) | [건강](../core-rules/abilities/constitution.md) **13** (+1) |
|---|---|---|
| 생명력 | 생명력 | 24 |
| 방어력 | 방어력 | 15 |

- **[거미류 도약](../features/actions/arachnid-jump.md) (추가 행동)**: 위아래로, 또는 건너편으로 도약한다. [근력](../core-rules/abilities/strength.md)에 따라 도약할 수 있는 거리가 달라진다. (재충전: 턴마다.)

- **[물기](../features/actions/bite-sharran-spider.md) (행동)**: 대상을 문다.

- **[추가 공격](../features/passive/extra-attack.md)**: 비무장 공격이나 무기 공격을 한 뒤 추가로 자유 공격을 한 번 할 수 있다.

## 지속 효과: 추가 공격

[추가 공격](../features/passive/extra-attack.md)

비무장 공격이나 무기 공격을 한 뒤 추가로 자유 공격을 한 번 할 수 있다.

## 비고

- 영향을 받은 개체의 겉모습을 그림자 같은 보라색 거미로 바꾼다.

## 심장형체 공포: 거미의 출처

- [지도화된 공포: 거미](../spells/level-6/mapped-terror-spiders.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `WILDSHAPE`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [기괴체 형상](aberrant-shape-condition.md) | • 인텔렉트 디바우러 형상의 생명력은 21이다.<br>• [발톱](../features/actions/claws-intellect-devourer.md), [지능 포식](../features/actions/devour-intellect.md), [시냅스 방출](../features/actions/synaptic-discharge.md) 능력을 얻는다. |
| 심장형체 공포: 거미 | • 이 크리처는 자신의 모습을 당신의 공포 중 하나로 뒤틀었다. |
| [심장형체 공포: 늑대](heartform-terror-wolf-viconia.md) | • 이 샤의 추종자는 당신의 공포를 알고 자신의 모습을 그중 하나로 뒤틀었다. |
| [심장형체 공포: 늑대](heartform-terror-wolf.md) | • 이 샤의 추종자는 당신의 공포를 알고 자신의 모습을 그중 하나로 뒤틀었다. |
| [마법 알레르기: 표범 변이](magic-allergy-panther-polymorph-condition.md) | • 이 그레미쉬카는 표범으로 변이되었다. |
| [변이: 다이어 레이븐](polymorphed-dire-raven.md) | • 다이어 레이븐으로 변이됨 |
| [학살자 형상](slayer-form.md) | • 영향받은 개체는 자신의 야만적인 충동을 받아들여 [학살자](../creatures/slayer.md) 형상을 취할 수 있게 되었다. |
| [학살자 형상](slayer-form-orin.md) | • 영향받은 개체는 자신의 야만적인 충동을 받아들여 [학살자](../creatures/slayer.md) 형상을 취할 수 있게 되었다. |
| [별 형상: 궁수](starry-form-archer-condition.md) | • 별 형상 상태다. 추가 행동으로 [빛나는 화살](../spells/level-1/luminous-arrow.md)을 시전할 수 있다. |
| [별 형상: 성배](starry-form-chalice-condition.md) | • 별 형상 상태다. 주문 슬롯을 소모하는 치유 주문을 시전할 때마다 [성배의 치유](../features/actions/chalice-healing.md)를 시전할 수 있다. |
| [별 형상: 드래곤](starry-form-dragon-condition.md) | • 별 형상 상태다. 주문의 [집중](../core-rules/concentration.md)을 유지하기 위한 [내성 굴림](../core-rules/saving-throws.md)을 할 때 굴림 결과가 9 이하이면 10으로 간주한다.<br>• 이 별 형상 상태에서는 추가 행동으로 [눈부신 숨결](../features/actions/dazzling-breath.md)을 시전할 수 있다. |
| [흡혈박쥐 형상](vampire-bat-form-condition.md) | • 흡혈박쥐로 변이됨 |
| [야생 변신: 공기 미르미돈](wild-shape-air-myrmidon-condition.md) | • 공기 미르미돈으로 야생 변신함 |
| [야생 변신: 오소리](wild-shape-badger-condition.md) | • 오소리로 야생 변신함 |
| [야생 변신: 멧돼지](wild-shape-boar-condition.md) | • 멧돼지로 야생 변신함 |
| [야생 변신: 고양이](wild-shape-cat-condition.md) | • 고양이로 야생 변신함 |
| [야생 변신: 동굴곰](wild-shape-cave-bear-condition.md) | • 동굴곰으로 야생 변신함 |
| [야생 변신: 딥 로데](wild-shape-deep-rothe-condition.md) | • 딥 로데로 야생 변신함 |
| [야생 변신: 딜로포사우루스](wild-shape-dilophosaurus-condition.md) | • 딜로포사우루스로 야생 변신함 |
| [야생 변신: 다이어 레이븐](wild-shape-dire-raven-condition.md) | • 다이어 레이븐으로 야생 변신함 |
| [야생 변신: 다이어 울프](wild-shape-dire-wolf-condition.md) | • 다이어 울프로 야생 변신함 |
| [야생 변신: 대지 미르미돈](wild-shape-earth-myrmidon-condition.md) | • 대지 미르미돈으로 야생 변신함 |
| [야생 변신: 화염 미르미돈](wild-shape-fire-myrmidon-condition.md) | • 화염 미르미돈으로 야생 변신함 |
| [야생 변신: 거대 거미](wild-shape-giant-spider-condition.md) | • 거대 거미로 야생 변신함<br>• [거미줄에 걸림](enwebbed.md)과 [험지: 거미줄](difficult-terrain-web.md) 상태를 막는다<br>• 낙하 피해가 절반으로 감소한다 |
| [야생 변신: 아울베어](wild-shape-owlbear-condition.md) | • 아울베어로 야생 변신함 |
| [야생 변신: 표범](wild-shape-panther-condition.md) | • 표범으로 야생 변신함 |
| [야생 변신: 북극곰](wild-shape-polar-bear-condition.md) | • 북극곰으로 야생 변신함 |
| [야생 변신: 쥐](wild-shape-rat-condition.md) | • 쥐로 야생 변신함 |
| [야생 변신: 검치호](wild-shape-sabre-toothed-tiger-condition.md) | • 검치호로 야생 변신함 |
| [야생 변신: 물 미르미돈](wild-shape-water-myrmidon-condition.md) | • 물 미르미돈으로 야생 변신함 |
