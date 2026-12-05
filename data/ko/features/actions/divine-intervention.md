---
id: divine-intervention
title_en: Divine Intervention
title_ko: 신의 개입
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Divine_Intervention
source_revision: 382846
source_lastmod: '2026-11-28T13:23:53Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
uids:
- Shout_DivineIntervention
properties:
  Details: 'Range: Self'
---

# 신의 개입 (Divine Intervention)

**신의 개입**은 [클레릭](../../classes/cleric.md)이 한 번만 쓸 수 있는 자유 행동으로, 여러 대규모 행동 중 하나를 수행한다.

## 설명

가장 절박한 순간에 신을 부릅니다. 신이 한 번 개입하고 나면 다시는 이런 방식으로 개입하지 않습니다.

시전자는 모험 중 이 특성을 한 번만 쓸 수 있다.

## 속성

- **세부 정보**: 사거리: 자신

## 선택지

신의 개입을 사용할 때 네 가지 선택지 중 하나를 고른다.

### 그대의 종을 무장시키소서

*주 문서: [신의 개입: 그대의 종을 무장시키소서](divine-intervention-arm-thy-servant.md)*

*신을 불러, 신성한 유대의 불길로 벼려 낸 전설 무기를 받습니다.*

이 능력은 클레릭의 소지품에 [전설 철퇴](../../equipment/weapons/devotees-mace.md)를 만들고 즉시 장착시킨다.

클레릭을 재설정해도 신봉자의 철퇴는 사라지지 않는다. 클레릭 캐릭터가 여럿이거나, [위더스](../../creatures/withers.md)를 통해 원래 클레릭이 아닌 캐릭터를 재설정하면 신봉자의 철퇴를 여러 개 얻을 수 있다.

### 황금빛 관대함

*주 문서: [신의 개입: 황금빛 관대함](divine-intervention-golden-generosity.md)*

*신을 불러 풍성한 물약과 [야영 물자](../../items/consumables/camp-supplies.md)를 받습니다.*

이 능력은 클레릭 옆 땅에 *하사된 보상* 상자를 생성한다. 상자에는 [야영 물자](../../items/consumables/camp-supplies.md), [상급](../../items/consumables/potion-of-superior-healing.md) 또는 [궁극의 치유 물약](../../items/consumables/potion-of-supreme-healing.md), 영약 여섯~일곱 개가 들어 있다. 클레릭을 재설정하면 하사된 보상 상자는 사라지지만, 안에 있던 아이템은 같은 자리의 땅에 떨어진다.

### 풍성한 부활

*주 문서: [신의 개입: 풍성한 부활](divine-intervention-opulent-revival.md)*

*쓰러진 동료를 생명력 절반으로 부활시키고, 주변의 모든 아군을 긴 휴식을 취한 것처럼 회복시킵니다.*

이 능력은 반경 60 ft (18 m) 안의 아군에게 적용된다.

### 이단 분쇄

*주 문서: [신의 개입: 이단 분쇄](divine-intervention-sunder-the-heretical.md)*

*신을 불러 주변의 모든 적에게 광휘의 대재앙을 내립니다.*

이 능력은 반경 50 ft (15 m) 안의 모든 적에게 8d10의 [광휘](../../core-rules/damage-types/radiant.md) 피해를 준다. 대상은 지혜 내성 굴림에 성공하면 피해를 절반만 받는다.

## 기술 정보

UID

`Shout_DivineIntervention`

주문 플래그

[IsLinkedSpellContainer](../../spells/technical/islinkedspellcontainer-spell-flag.md)

## 변형

- [신의 개입: 그대의 종을 무장시키소서](divine-intervention-arm-thy-servant.md)
- [신의 개입: 황금빛 관대함](divine-intervention-golden-generosity.md)
- [신의 개입: 풍성한 부활](divine-intervention-opulent-revival.md)
- [신의 개입: 이단 분쇄](divine-intervention-sunder-the-heretical.md)

## 습득 방법

클래스:

- 클래스 레벨 10: [클레릭](../../classes/cleric.md)

사용하는 크리처: [호프](../../creatures/hope.md)

## 비고

- 한 캐릭터는 [재설정](../../creatures/withers.md)을 하더라도 신의 개입을 두 번 이상 쓸 수 없다. 다만 캐릭터*마다* 한 번씩 쓸 수 있으므로, 재설정을 이용하면 쓸 수 있는 캐릭터 수만큼 신의 개입을 얻을 수 있다. [그대의 종을 무장시키소서](divine-intervention-arm-thy-servant.md)와 [황금빛 관대함](divine-intervention-golden-generosity.md)은 전투 밖에서도 쓸 수 있고, 만들어진 아이템은 계속 남는다 (물론 황금빛 관대함으로 만든 아이템은 소모품이다).
- 하사된 보상에 생성되는 아이템은 세이브마다 고정되어 있다. 한 세이브에서 하사된 보상을 처음 시전하면 항상 같은 아이템이 나오고, 두 번째에는 다른 구성이 나오는 식이다. 따라서 세이브 로드를 반복해 상자에서 더 좋은 결과를 얻을 수는 없다.
- [그대의 종을 무장시키소서](divine-intervention-arm-thy-servant.md)로 만드는 [신봉자의 철퇴](../../equipment/weapons/devotees-mace.md)의 기본 가치는 금화 640이다. 캐릭터를 클레릭으로 재설정해 신봉자의 철퇴를 만든 뒤 되돌리는 데 (또는 용병을 고용해 클레릭으로 재설정하는 데) 금화 200이 든다. 위더스를 소매치기해도 불이익이 없다는 점도 염두에 둘 만하다. 금화를 더 얻는 데는 더 효율적이고 덜 번거로운 방법이 있다고 볼 수 있지만, 10레벨 이상에서 (어쩌다) 자금이 부족하다면 신봉자의 철퇴를 팔아 수입원으로 삼을 수 있다.
