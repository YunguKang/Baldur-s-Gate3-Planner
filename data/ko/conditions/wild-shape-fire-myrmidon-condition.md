---
id: wild-shape-fire-myrmidon-condition
title_en: 'Wild Shape: Fire Myrmidon (condition)'
title_ko: '야생 변신: 화염 미르미돈 (상태)'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Wild_Shape:_Fire_Myrmidon_(condition)
source_revision: 437490
source_lastmod: '2026-11-28T13:56:38Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Conditions without UIDs
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- No status properties (temp)
- Has status groups
- Conditions with shared stack IDs
- Conditions
uids:
- WILDSHAPE
---

# 야생 변신: 화염 미르미돈 (상태) (Wild Shape: Fire Myrmidon (condition))

**야생 변신: 화염 미르미돈**

- 화염 미르미돈으로 야생 변신함

[변이](technical/polymorphed-status-group.md)

## 기술 정보

[중첩 ID](../core-rules/conditions.md): `WILDSHAPE`

[상태 그룹](../core-rules/status-groups.md): [SG_Polymorph](https://bg3.wiki/wiki/SG_Polymorph), [SG_Polymorph_BeastShape](https://bg3.wiki/wiki/SG_Polymorph_BeastShape), [SG_DropForNonMutingDialog](technical/sg-dropfornonmutingdialog.md), [SG_RemoveOnRespec](technical/sg-removeonrespec.md)

## 크리처: 화염 미르미돈

| [근력](../core-rules/abilities/strength.md) **13** (+1) | [민첩](../core-rules/abilities/dexterity.md) **18** (+4) | [건강](../core-rules/abilities/constitution.md) **15** (+2) |
|---|---|---|
| 생명력 | 생명력 | 90 – 108 |
| 방어력 | 방어력 | 18 |
| 크기 | 크기 | 소형 |

- **[불씨 후려치기](../features/actions/cinderous-swipe.md) (행동)**: 적을 후려치며 피어오르는 원뿔 모양의 불을 만든다.

- **[원소 순간이동](../features/actions/elemental-warp.md) (추가 행동)**: 은빛 안개에 휩싸여, 볼 수 있는 빈 공간으로 순간이동한다.

- **[비행](../features/actions/fly-class-action.md) (이동 속도 (절반 비용))**: 대상 위치로 비행한다

- **[야생 변신 해제](../features/actions/dismiss-wild-shape.md)**: 야생 변신을 해제하고 원래 형상으로 돌아간다.

- **[달빛 치유](../features/actions/lunar-mend.md) (추가 행동 + 1레벨 주문 슬롯)**: 야생 변신 중에 [주문 슬롯](../spells/spells.md)을 소모해 [생명력](../core-rules/hit-points.md)을 회복한다. 주문 슬롯 레벨당 [생명력](../core-rules/hit-points.md) 1d8을 회복한다.

- **[미르미돈의 분신](../features/actions/myrmidons-immolation.md) (행동)**: 눈부시게 타오르는 프라이모디얼의 불꽃에 휩싸여 [가속](hastened-condition.md) 상태가 된다.

- **[작열 일격](../features/actions/scorching-strike.md) (행동)**: 타오르는 일격을 가해 대상에게 [화상](burning.md)을 입힐 수 있다.

- **[지옥의 질책](../features/passive/hellish-rebuke-passive-feature.md)**: 다음에 자신을 공격하는 자에게 화염으로 반응해 [화염](../core-rules/damage-types/fire.md) 피해 2d10을 준다.

- **[에테르체](../features/passive/ethereal.md)**: 영향을 받은 개체는 무형이며 [밀쳐짐](../features/actions/shove.md)이나 [투척](../features/actions/throw.md)을 당하지 않고 [임기응변 근접 무기](../features/actions/improvised-melee-weapon.md)로 쓰일 수 없다

## 지속 효과: 지옥의 질책 (지속 효과 특성)

[지옥의 질책](../features/passive/hellish-rebuke-passive-feature.md)

다음에 자신을 공격하는 자에게 화염으로 반응해 [화염](../core-rules/damage-types/fire.md) 피해 2d10을 준다.

내성 굴림에 성공해도 대상은 절반의 피해를 받는다.

- 켜고 끌 수 있음

## 지속 효과: 에테르체

[에테르체](../features/passive/ethereal.md)

영향을 받은 개체는 무형이며 [밀쳐짐](../features/actions/shove.md)이나 [투척](../features/actions/throw.md)을 당하지 않고 [임기응변 근접 무기](../features/actions/improvised-melee-weapon.md)로 쓰일 수 없다

## 야생 변신: 화염 미르미돈의 출처

- [야생 변신: 화염 미르미돈](../features/actions/wild-shape-fire-myrmidon.md)

## 중첩 ID가 같은 상태

다음은 [중첩 ID](../core-rules/conditions.md) `WILDSHAPE` 을(를) 가진 상태이며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [기괴체 형상](aberrant-shape-condition.md) | • 인텔렉트 디바우러 형상의 생명력은 21이다.<br>• [발톱](../features/actions/claws-intellect-devourer.md), [지능 포식](../features/actions/devour-intellect.md), [시냅스 방출](../features/actions/synaptic-discharge.md) 능력을 얻는다. |
| [심장형체 공포: 거미](heartform-terror-spider-condition.md) | • 이 크리처는 자신의 형상을 당신이 두려워하는 것 중 하나로 뒤틀었다. |
| [심장형체 공포: 늑대](heartform-terror-wolf-viconia.md) | • 이 샤의 추종자는 당신의 두려움을 알고 있으며, 자신의 형상을 그중 하나로 뒤틀었다. |
| [심장형체 공포: 늑대](heartform-terror-wolf.md) | • 이 샤의 추종자는 당신의 두려움을 알고 있으며, 자신의 형상을 그중 하나로 뒤틀었다. |
| [마법 알레르기: 표범 변이](magic-allergy-panther-polymorph-condition.md) | • 이 그레미쉬카는 표범으로 변이되었다. |
| [변이: 다이어 레이븐](polymorphed-dire-raven.md) | • 다이어 레이븐으로 변이함 |
| [학살자 형상](slayer-form.md) | • 영향을 받은 개체가 야만적인 충동을 받아들여 [학살자](../creatures/slayer.md) 형상을 취할 수 있게 되었다. |
| [학살자 형상](slayer-form-orin.md) | • 영향을 받은 개체가 야만적인 충동을 받아들여 [학살자](../creatures/slayer.md) 형상을 취할 수 있게 되었다. |
| [별 형상: 궁수](starry-form-archer-condition.md) | • 별 형상 상태이다. 추가 행동으로 [빛나는 화살](../spells/level-1/luminous-arrow.md)을 시전할 수 있다. |
| [별 형상: 성배](starry-form-chalice-condition.md) | • 별 형상 상태이다. 주문 슬롯을 소모하는 치유 주문을 시전할 때마다 [성배의 치유](../features/actions/chalice-healing.md)를 시전할 수 있다. |
| [별 형상: 드래곤](starry-form-dragon-condition.md) | • 별 형상 상태이다. 주문에 대한 [집중](../core-rules/concentration.md)을 유지하기 위해 [내성 굴림](../core-rules/saving-throws.md)을 할 때, 굴림 결과가 9 이하이면 10으로 간주한다.<br>• 이 별 형상인 동안 추가 행동으로 [눈부신 숨결](../features/actions/dazzling-breath.md)을 시전할 수 있다. |
| [흡혈박쥐 형상](vampire-bat-form-condition.md) | • 흡혈박쥐로 변이함 |
| [야생 변신: 공기 미르미돈](wild-shape-air-myrmidon-condition.md) | • 공기 미르미돈으로 야생 변신함 |
| [야생 변신: 오소리](wild-shape-badger-condition.md) | • 오소리로 야생 변신함 |
| [야생 변신: 멧돼지](wild-shape-boar-condition.md) | • 멧돼지로 야생 변신함 |
| [야생 변신: 고양이](wild-shape-cat-condition.md) | • 고양이로 야생 변신함 |
| [야생 변신: 동굴곰](wild-shape-cave-bear-condition.md) | • 동굴곰으로 야생 변신함 |
| [야생 변신: 딥 로테](wild-shape-deep-rothe-condition.md) | • 딥 로테로 야생 변신함 |
| [야생 변신: 딜로포사우루스](wild-shape-dilophosaurus-condition.md) | • 딜로포사우루스로 야생 변신함 |
| [야생 변신: 다이어 레이븐](wild-shape-dire-raven-condition.md) | • 다이어 레이븐으로 야생 변신함 |
| [야생 변신: 다이어 울프](wild-shape-dire-wolf-condition.md) | • 다이어 울프로 야생 변신함 |
| [야생 변신: 대지 미르미돈](wild-shape-earth-myrmidon-condition.md) | • 대지 미르미돈으로 야생 변신함 |
| 야생 변신: 화염 미르미돈 | • 화염 미르미돈으로 야생 변신함 |
| [야생 변신: 거대 거미](wild-shape-giant-spider-condition.md) | • 거대 거미로 야생 변신함<br>• [거미줄에 걸림](enwebbed.md) 및 [험지: 거미줄](difficult-terrain-web.md) 상태를 막음<br>• 낙하 피해가 절반으로 감소함 |
| [야생 변신: 아울베어](wild-shape-owlbear-condition.md) | • 아울베어로 야생 변신함 |
| [야생 변신: 표범](wild-shape-panther-condition.md) | • 표범으로 야생 변신함 |
| [야생 변신: 북극곰](wild-shape-polar-bear-condition.md) | • 북극곰으로 야생 변신함 |
| [야생 변신: 쥐](wild-shape-rat-condition.md) | • 쥐로 야생 변신함 |
| [야생 변신: 검치호](wild-shape-sabre-toothed-tiger-condition.md) | • 검치호로 야생 변신함 |
| [야생 변신: 물 미르미돈](wild-shape-water-myrmidon-condition.md) | • 물 미르미돈으로 야생 변신함 |
