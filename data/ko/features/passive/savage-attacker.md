---
id: savage-attacker
title_en: Savage Attacker
title_ko: 맹렬한 공격자
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/passive
source_url: https://bg3.wiki/wiki/Savage_Attacker
source_revision: 438901
source_lastmod: '2026-11-28T13:22:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive features
uids:
- SavageAttacker
---

# 맹렬한 공격자 (Savage Attacker)

> [맹렬한 공격](savage-attacks.md)과 혼동하지 말 것

**맹렬한 공격자**는 같은 이름의 [재주](../../feats/feats.md)가 부여하는 [지속 효과 특성](../../core-rules/passive-feature.md)이다. 근접 무기 피해를 평소보다 높여 준다.

## 설명

근접 무기 공격을 할 때 피해 주사위를 두 번 굴려 높은 쪽 결과를 사용합니다.

## 기술 정보

UID

`SavageAttacker`

속성 플래그: Highlighted

## 습득 방법

부여하는 재주: [맹렬한 공격자 (재주)](../../feats/feats.md)

사용하는 크리처:

- [바오에크누크](../../creatures/baoeknuk.md), [버그베어 (크리처)](../../creatures/bugbear-creature.md), [찹](../../creatures/chop.md), [표도르](../../creatures/fyodor.md), [도금된 미노타우로스](../../creatures/gilded-minotaur.md), [그루코](../../creatures/grukkoh.md), [털북숭이 헨리](../../creatures/hairy-henry.md), [홀리 딜퍼드](../../creatures/holli-dylford.md), [레이디 에이규](../../creatures/lady-ague.md), [레이디 플럭스](../../creatures/lady-flux.md), [레이디 퀸지](../../creatures/lady-quinsy.md), [미노타우로스](../../creatures/minotaur.md), [깡마른 버그베어](../../creatures/scrawny-bugbear.md), [세번](../../creatures/severn.md), [스팀크](../../creatures/stimk.md), [테군](../../creatures/teghun.md)

## 비고

- [대형 무기 전투](great-weapon-fighting.md)와 함께 쓰면, 이 재주로 가장 높은 피해 굴림을 고르기 전에 대형 무기 전투가 먼저 적용된다. 대형 무기 전투가 첫 굴림을 하고 1이나 2가 나오면 다시 굴리며, 그 뒤 맹렬한 공격자가 각 굴림을 한 번씩 더 굴려 높은 쪽 결과를 사용한다.
- 근접 [명중 굴림](../../core-rules/attacks.md)을 할 때 이 지속 효과 특성은 [신성한 강타](../actions/divine-smite.md) 같은 피해 라이더([피해 메커니즘](https://bg3.wiki/wiki/Damage_Mechanics) 참조)에도 영향을 주는 것으로 알려져 있다. 구체적으로는 이런 피해 라이더의 피해 굴림을 두 번 굴려 높은 쪽 결과를 쓴다. 이 상호작용이 버그인지 의도된 것인지는 알려지지 않았다.
- 패치 7부터 이 재주는 [암습](../../disambiguation/sneak-attack-disambiguation.md), [칼날 과시](../actions/blade-flourish.md), [전투 기법](../other/manoeuvres.md)에도 적용된다.
- 2d6 피해를 주는 무기라도 각 피해 주사위를 독립적으로 두 번씩 굴린다.
  - 예를 들어 2d6 무기가 1과 5를 굴리고 각각 3과 4로 다시 굴렸다면 총 피해는 7이 아니라 3 + 5 = 8이 된다.
- 이 재주는 사실상 피해 굴림에 [이점](../../core-rules/advantage.md)을 얻는 것과 같다. 무기가 쓰는 주사위에 따라 평균 추가 피해는 다음과 같다(계산은 [이점 문서의 수학 항목](../../core-rules/advantage.md) 참조):
  - 무기가 1d4 피해를 줄 때: 평균 추가 피해는 0.625 (+25.0%)
  - 무기가 1d6 피해를 줄 때: 평균 추가 피해는 0.972 (+27.8%)
  - 무기가 1d8 피해를 줄 때: 평균 추가 피해는 1.313 (+29.2%)
  - 무기가 1d10 피해를 줄 때: 평균 추가 피해는 1.650 (+30.0%)
  - 무기가 1d12 피해를 줄 때: 평균 추가 피해는 1.986 (+30.6%)
  - 무기가 2d6 피해를 줄 때: 평균 추가 피해는 1.944 (+27.8%)
  - 예를 들어 [불에 담근](../actions/dip.md)(1d4 화염 피해) [경계의 미늘창](../../equipment/weapons/halberd-of-vigilance.md)(1d10 참격 피해와 1d4 역장 피해)은 맹렬한 공격자가 있으면 평균적으로 1.65 + 0.625 + 0.625 = 2.9 (+27.6%)의 피해를 더 준다.
- [투척](../../equipment/weapon-properties/thrown.md) 속성이 있는 무기를 던질 때 맹렬한 공격자는 기본 무기 피해 굴림에는 적용되지만, [투척의 반지](../../equipment/rings/ring-of-flinging.md) 같은 추가 피해 라이더에는 적용되지 않는다.
