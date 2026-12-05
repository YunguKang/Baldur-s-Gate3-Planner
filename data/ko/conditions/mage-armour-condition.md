---
id: mage-armour-condition
title_en: Mage Armour (condition)
title_ko: 마법사의 갑옷 (상태)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Mage_Armour_(condition)
source_revision: 447024
source_lastmod: '2026-11-28T13:54:33Z'
retrieved: '2026-12-01'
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
- MAGE_ARMOR
- MAG_SELUNITE_MAGE_ARMOR
- MAGE_ARMOR
---

# 마법사의 갑옷 (상태) (Mage Armour (condition))

**마법사의 갑옷**

- 기본 [방어력](../core-rules/armour-class.md)이 13이 된다.

## 기술 정보

UID

`MAGE_ARMOR`

`MAG_SELUNITE_MAGE_ARMOR`

달의 보루 버전

[중첩 ID](../core-rules/conditions.md): `MAGE_ARMOR`

[상태 그룹](../core-rules/status-groups.md): [SG_RemoveOnRespec](technical/sg-removeonrespec.md)

## 비고

- 일반적인 기본 [방어력](../core-rules/armour-class.md)은 10 + [민첩 수정치](../core-rules/abilities/dexterity.md)이며, 이 상태는 이를 13 + [민첩 수정치](../core-rules/abilities/dexterity.md)로 바꾼다.
  - 기본 방어력을 바꾸지 않는 다른 출처의 보너스는 그대로 받는다. 방어력 +1 [로브](../equipment/armour/clothing.md), [방어의 팔보호대](../equipment/handwear/bracers-of-defence.md), [신앙의 방패](shield-of-faith-condition.md) 등이 그 예이다.
- [경갑](../equipment/armour/armour.md), [평갑](../equipment/armour/armour.md), [중갑](../equipment/armour/armour.md)으로 표시된 [장갑](../equipment/other/handwear.md)과 [투구](../equipment/other/headwear.md)는 갑옷으로 취급되어 마법사의 갑옷이 작동하지 않게 한다.
- 마법사의 갑옷은 [방패](../equipment/other/shields-equipment.md)를 착용한 상태에서도 작동한다.
- 마법사의 갑옷, [용의 탄력](../features/passive/draconic-resilience.md), [비무장 방어 (바바리안)](../features/passive/unarmoured-defence-barbarian.md), [비무장 방어 (몽크)](../features/passive/unarmoured-defence-monk.md), [나무껍질 피부](barkskin-condition.md)는 모두 기본 방어력을 바꾸므로 서로 중첩되지 않는다.
  - 이 중 여러 개를 가지고 있으면 [방어력](../core-rules/armour-class.md)이 가장 높은 것 하나의 효과만 받는다.
- 마법사의 갑옷은 변신하기 전에 어느 슬롯에도 갑옷을 장착하지 않았다면 [야생 변신](../features/actions/wild-shape.md) 중에도 작동할 수 있다.
  - 이 효과는 기본 [방어력](../core-rules/armour-class.md)이 13 미만인 형상에만 작동한다.
- 마법사의 갑옷은 [무갑 이동](../features/passive/unarmoured-movement.md), [방벽이 되어라](../features/passive/become-the-bulwark.md), [방어술](../features/passive/defence.md) 같은 효과에서 갑옷을 입은 것으로 취급되지 않는다.

## 마법사의 갑옷의 출처

- [마법사의 갑옷 두루마리](../items/consumables/scroll-of-mage-armour.md)
- [달의 보루](../spells/level-1/lunar-bulwark.md)
- [마법사의 갑옷](../spells/level-1/mage-armour.md)

## 마법사의 갑옷 상태인 크리처

- [알란드라 그레이](../creatures/allandra-grey.md)
- [발타자르](../creatures/balthazar.md)
- [딱딱이빨](../creatures/chatterteeth.md)
- [엘린](../creatures/elin.md)
- [엘리스](../creatures/ellice.md)
- [엘민스터](../creatures/elminster.md)
- [에오스트레](../creatures/eostre.md)
- [불주먹 위저드](../creatures/flaming-fist-wizard.md)
- [플로릭](../creatures/florrick.md)
- [게크 콜](../creatures/gekh-coal.md)
- [그라이스](../creatures/grice.md)
- [그림라크](../creatures/grimlark.md)
- [하틀베리](../creatures/hartlebury.md)
- [히분](../creatures/hivune.md)
- [호리스](../creatures/horriss.md)
- [바알의 기원사](../creatures/invoker-of-bhaal.md)
- [이바루스](../creatures/ivarus.md)
- [코쿠](../creatures/kokuu.md)
- [크레사 본도터](../creatures/kressa-bonedaughter.md)
- [루크레셔스](../creatures/lucretious.md)
- [영혼의 여주인](../creatures/mistress-of-souls.md)
- [모스](../creatures/moss.md)
- [노타르 에소작](../creatures/notar-esojac.md)
- [라디자](../creatures/radija.md)
- [리젤](../creatures/rizel.md)
- [사보라](../creatures/savora.md)
- [주문역병](../creatures/spellplague.md)
- [스토르누고스](../creatures/stornugoss.md)
- [수스데라](../creatures/susdera.md)
- [바론](../creatures/varone.md)
- [지를락](../creatures/zyrlak.md)

## 중첩 ID가 같은 상태

[중첩 ID](../core-rules/conditions.md)가 `MAGE_ARMOR`인 상태는 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| 마법사의 갑옷 | • 기본 [방어력](../core-rules/armour-class.md)이 13이 된다. |
| [롤란의 마법사의 갑옷](rolans-mage-armour-condition.md) | • 크리처에게 기초적인 방어 강화를 부여해 [방어력](../core-rules/armour-class.md)을 2 올린다. |

## 간단 미리보기

기본 [방어력](../core-rules/armour-class.md)이 13이 된다
