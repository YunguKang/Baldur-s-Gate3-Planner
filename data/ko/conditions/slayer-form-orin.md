---
id: slayer-form-orin
title_en: Slayer Form (Orin)
title_ko: 학살자 형상 (오린)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Slayer_Form_(Orin)
source_revision: 447854
source_lastmod: '2026-11-28T13:57:16Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- No status properties (temp)
- Has status groups
- Conditions with shared stack IDs
- Conditions
uids:
- LOW_BHAALTEMPLE_ORINSLAYER
- WILDSHAPE
---

# 학살자 형상 (오린) (Slayer Form (Orin))

> 어둠의 충동이 사용하는 버전은 [학살자 형상 (상태)](https://bg3.wiki/wiki/Slayer_Form_(condition)) 문서를 참고.

**학살자 형상**

- 영향을 받은 개체가 자신의 야만적인 충동을 받아들여 [학살자](../creatures/slayer.md) 형상을 취할 수 있게 되었다.

[변이](technical/polymorphed-status-group.md)

## 기술 정보

UID

`LOW_BHAALTEMPLE_ORINSLAYER`

[중첩 ID](../core-rules/conditions.md): `WILDSHAPE`

[상태 그룹](../core-rules/status-groups.md): [SG_Polymorph](https://bg3.wiki/wiki/SG_Polymorph), [SG_DropForNonMutingDialog](technical/sg-dropfornonmutingdialog.md)

## 크리처: 학살자

| [근력](../core-rules/abilities/strength.md) **20** (+5) | [민첩](../core-rules/abilities/dexterity.md) **14** (+2) | [건강](../core-rules/abilities/constitution.md) **17** (+3) |
|---|---|---|
| 생명력 | 생명력 | 183 |
| 방어력 | 방어력 | 16 |
| 이동 속도 | 이동 속도 | 10.5 m (35 ft) |
| 크기 | 크기 | 대형 |

- **[학살을 시작하라](../features/actions/let-the-slaughter-begin.md) (행동)**: 주변 크리처에게 불길한 표식을 새겨, 그들이 죽으면 자신이 더 죽이기 어려워지게 한다.

- **[다중 공격](../features/actions/multiattack-slayer.md) (행동)**: 발톱을 휘둘러 적을 비명 지르는 조각으로 찢는다. (재충전: 턴마다.)

- **[관통하는 포효](../features/actions/piercing-growl.md) (행동)**: 뱃속에서 사나운 울부짖음이 터져 나와 주변 적에게 상처를 입히며, [출혈](bleeding.md)과 [공포](fearful.md)를 일으킬 수 있다.

- **[끈질긴 돌진](../features/actions/relentless-lunge.md) (추가 행동 + 이동 속도)**: 유연하게 도약해 적에게 부딪치며, 적을 [넘어짐](prone.md) 상태로 만들 수 있다. (재충전: 턴마다.)

- **[학살](../features/actions/slay.md) (행동)**: 악의에 찬 발톱으로 대상의 몸을 할퀸다.

- **[호화로운 피의 목욕](../features/actions/sumptuous-blood-bath.md) (행동)**: 적의 주요 동맥을 베어 연다. 적은 [출혈](bleeding.md) 상태가 되고, 뿜어져 나오는 피가 자신의 상처를 계속 치유한다.

- **[마법 저항](../features/passive/magic-resistance.md)**: [주문](../spells/spells.md)과 그 밖의 마법 효과에 대한 [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 받는다.

- **[학살자의 향상된 추가 공격](../features/passive/slayers-improved-extra-attack.md)**: 주 무기로 공격한 뒤 추가로 두 번 공격할 수 있다.

## 지속 효과: 마법 저항

[마법 저항](../features/passive/magic-resistance.md)

[주문](../spells/spells.md)과 그 밖의 마법 효과에 대한 [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 받는다.

## 지속 효과: 학살자의 향상된 추가 공격

[학살자의 향상된 추가 공격](../features/passive/slayers-improved-extra-attack.md)

주 무기로 공격한 뒤 추가로 두 번 공격할 수 있다.

## 학살자 형상 상태를 가진 크리처

- [오린](../creatures/orin.md)

## 같은 중첩 ID를 가진 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `WILDSHAPE`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [기괴체 형상](aberrant-shape-condition.md) | • 인텔렉트 디바우러 형상은 생명력 21을 가진다.<br>• [발톱](../features/actions/claws-intellect-devourer.md), [지능 포식](../features/actions/devour-intellect.md), [시냅스 방출](../features/actions/synaptic-discharge.md) 능력을 얻는다. |
| [심장형체 공포: 거미](heartform-terror-spider-condition.md) | • 이 크리처가 자신의 형상을 당신이 두려워하는 것 중 하나로 뒤틀었다. |
| [심장형체 공포: 늑대](heartform-terror-wolf-viconia.md) | • 이 샤의 추종자는 당신의 두려움을 알고 자신의 형상을 그중 하나로 뒤틀었다. |
| [심장형체 공포: 늑대](heartform-terror-wolf.md) | • 이 샤의 추종자는 당신의 두려움을 알고 자신의 형상을 그중 하나로 뒤틀었다. |
| [마법 알레르기: 표범 변이](magic-allergy-panther-polymorph-condition.md) | • 이 그레미쉬카는 표범으로 변이되었다. |
| [변이: 다이어 레이븐](polymorphed-dire-raven.md) | • 다이어 레이븐으로 변이됨 |
| [학살자 형상](slayer-form.md) | • 영향을 받은 개체가 자신의 야만적인 충동을 받아들여 [학살자](../creatures/slayer.md) 형상을 취할 수 있게 되었다. |
| 학살자 형상 | • 영향을 받은 개체가 자신의 야만적인 충동을 받아들여 [학살자](../creatures/slayer.md) 형상을 취할 수 있게 되었다. |
| [별 형상: 궁수](starry-form-archer-condition.md) | • 별 형상 상태다. 추가 행동으로 [빛나는 화살](../spells/level-1/luminous-arrow.md)을 시전할 수 있다. |
| [별 형상: 성배](starry-form-chalice-condition.md) | • 별 형상 상태다. 주문 슬롯을 소모하는 치유 주문을 시전할 때마다 [성배의 치유](../features/actions/chalice-healing.md)를 시전할 수 있다. |
| [별 형상: 드래곤](starry-form-dragon-condition.md) | • 별 형상 상태다. 주문에 대한 [집중](../core-rules/concentration.md)을 유지하기 위한 [내성 굴림](../core-rules/saving-throws.md)을 할 때, 굴림 결과가 9 이하이면 10으로 취급한다.<br>• 이 별 형상인 동안 추가 행동으로 [눈부신 숨결](../features/actions/dazzling-breath.md)을 시전할 수 있다. |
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
| [야생 변신: 거대 거미](wild-shape-giant-spider-condition.md) | • 거대 거미로 야생 변신함<br>• [거미줄에 걸림](enwebbed.md)과 [험지: 거미줄](difficult-terrain-web.md) 상태를 막음<br>• 낙하 피해가 절반으로 감소함 |
| [야생 변신: 아울베어](wild-shape-owlbear-condition.md) | • 아울베어로 야생 변신함 |
| [야생 변신: 표범](wild-shape-panther-condition.md) | • 표범으로 야생 변신함 |
| [야생 변신: 북극곰](wild-shape-polar-bear-condition.md) | • 북극곰으로 야생 변신함 |
| [야생 변신: 쥐](wild-shape-rat-condition.md) | • 쥐로 야생 변신함 |
| [야생 변신: 검치호](wild-shape-sabre-toothed-tiger-condition.md) | • 검치호로 야생 변신함 |
| [야생 변신: 물 미르미돈](wild-shape-water-myrmidon-condition.md) | • 물 미르미돈으로 야생 변신함 |

## 간단 미리보기

[학살자](../creatures/slayer.md) 형상으로 변했다.
