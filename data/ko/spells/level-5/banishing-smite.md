---
id: banishing-smite
title_en: Banishing Smite
title_ko: 추방의 강타
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-5
source_url: https://bg3.wiki/wiki/Banishing_Smite
source_revision: 404547
source_lastmod: '2026-11-28T13:25:08Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Spells
- Level 5 Spells
- Abjuration spells
- Actions
- Bonus actions
- Sources of Force damage
- Bugs
uids:
- Projectile_Smite_Banishing_Container
properties:
  Cost: Action
  Cost on hit: Bonus Action + Level 5 Spell Slot
  'Damage: 5~50': Normal weapon damage + 5d10 Force
  Details:
  - Attack Roll
  - 'Range: Normal weapon range'
  - Concentration
---

# 추방의 강타 (Banishing Smite)

**추방의 강타**는 [5레벨 방호술 주문](../spells.md)이다. 주문시전자가 무기에 힘을 불어넣어 역장 피해를 주고 대상을 [추방](../../conditions/banished.md)할 수도 있게 해 준다.

## 설명

대상을 다른 존재 차원으로 [추방](../../conditions/banished.md)할 수도 있습니다.

[생명력](../../core-rules/hit-points.md)이 50 이상인 대상은 추방할 수 없습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **명중 시 비용**: [추가 행동](../../core-rules/resources.md) + [5레벨 주문 슬롯](../spells.md)
- **피해: 5~50**: 일반 무기 피해+ 5d10 [역장](../../core-rules/damage-types/force.md)
- **세부 정보**
  - [명중 굴림](../../core-rules/attacks.md)
  - 사거리: 일반 무기 사거리
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이득은 없다.

## 기술 정보

UID

`Projectile_Smite_Banishing_Container`

## 변형

- [추방의 강타 (근접)](https://bg3.wiki/wiki/Banishing_Smite_(Melee))
- [추방의 강타 (원거리)](https://bg3.wiki/wiki/Banishing_Smite_(Ranged))

## 상태: 추방

**[추방](../../conditions/banished.md)**

지속 시간: 2턴

- 이 존재 차원에서 추방된다.
- 대상으로 지정될 수 없다.
- 이동하거나 [행동](../../core-rules/resources.md), [추가 행동](../../core-rules/resources.md), [반응](../../core-rules/resources.md)을 할 수 없다

## 습득 방법

클래스:

- 클래스 레벨 9: [헥스블레이드](../../classes/subclasses/the-hexblade.md)
- 클래스 레벨 10: [바드](../../classes/bard.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)

## 비고

- 이 주문의 어떤 부분에도 [내성 굴림](../../core-rules/saving-throws.md)이 없다.
- 추방의 강타로 피해를 받은 뒤 대상의 [생명력](../../core-rules/hit-points.md)이 1–49 남으면, 대상은 2턴 동안 [추방](../../conditions/banished.md)된다.
- 이 주문은 D&D 5e에서는 [팔라딘 주문](https://bg3.wiki/wiki/Paladin_spells)이지만 [헥스블레이드](../../classes/subclasses/the-hexblade.md) [워락](../../classes/warlock.md)이나 [바드](../../classes/bard.md)([마법의 비밀](../../features/other/magical-secrets.md)을 통해)만 배울 수 있다. D&D 5e에서 [팔라딘](../../classes/paladin.md)은 17레벨이 되어야 5레벨 주문을 쓸 수 있기 때문이다.
- 강타에 관한 추가 정보는 [강타](../other/smite.md) 문서를 참고.

## 버그

- 그렇게 해서 얻는 이득은 없지만, 추방의 강타 (원거리)를 6레벨로 상위 시전하면 5레벨 주문 슬롯이 잘못 소모된다.
