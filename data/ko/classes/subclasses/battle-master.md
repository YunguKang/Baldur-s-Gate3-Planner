---
id: battle-master
title_en: Battle Master
title_ko: 전투의 대가
translation: {status: draft, translator: fable, glossary: 0.3-draft}
section: classes/subclasses
source_url: https://bg3.wiki/wiki/Battle_Master
source_revision: 416338
source_lastmod: '2026-11-16T16:16:08Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Subclasses
---

# 전투의 대가 (Battle Master)

**전투의 대가**는 [파이터](../fighter.md)의 [파이터](../fighter.md)다. 한정된 자원을 소모하는 능동 기술을 사용해 상대를 방해하고 무력화하며, 때로는 아군을 지원하는 데 중점을 둔다.

> “ 전술적 우위의 귀감인 당신은 다양한 전투 기법을 구사해 모든 싸움을 지배합니다. „

## 하위 클래스 특성

*이 하위 클래스는 아래에 정리한 고유 특성에 더해 기본 클래스인 [파이터](../fighter.md)의 모든 특성을 얻는다.*

### 3레벨

- **[전투 우위 주사위](../../features/other/superiority-die.md): 4**
  - 전투 우위 주사위는 d8이다. 전투의 대가 전투 기법의 동력이 되며 사용하면 소모된다.
  - 소모한 전투 우위 주사위는 [짧은](../../core-rules/resting.md) 휴식 또는 [긴 휴식](../../core-rules/resting.md) 후에 회복된다.

- **전투 기법**: 배울 전투 기법 3개를 선택한다

### 7레벨

- **[전투 우위 주사위](../../features/other/superiority-die.md): 5**: 전투 우위 주사위 +1개를 얻는다

- 전투 기법 2개를 추가로 선택한다.

### 10레벨

- **[향상된 전투 우위](../../features/passive/improved-combat-superiority.md)**: [전투 우위 주사위](../../features/other/superiority-die.md)의 크기가 d10으로 증가한다

- 전투 기법 2개를 추가로 선택한다.

## 전투 기법

전투 기법 내성 난이도 = 8 + 숙련 수정치 + 근력 또는 민첩 수정치 중 높은 쪽.

[반격](https://bg3.wiki/wiki/Riposte)과 [휩쓸기 공격](https://bg3.wiki/wiki/Sweeping_Attack)을 제외하면, 명중 굴림이 필요한 전투 기법은 공격이 적중했을 때만 [전투 우위 주사위](../../features/other/superiority-die.md)를 소모한다.

| 전투 기법 | 설명 | 부여 | 내성 굴림 |
|---|---|---|---|
| [지휘관의 일격](../../features/actions/commanders-strike.md) | 공격 행동의 공격 1회와 추가 행동을 소모해 아군에게 적을 공격하도록 지시한다. 그 아군은 [반응](../../core-rules/resources.md)을 사용해 자신의 턴에 무기 공격을 한다. | [지휘관의 일격](../../features/actions/commanders-strike.md) |  |
| [무장 해제 공격](../../features/passive/disarming-attack.md) | 전투 우위 주사위를 소모해 추가로 1d8 피해를 주는 공격을 하고, 대상이 들고 있는 무기를 떨어뜨리게 할 수 있다. | [무장 해제 공격 (근접)](https://bg3.wiki/wiki/Disarming_Attack_(Melee))<br> [무장 해제 공격 (원거리)](https://bg3.wiki/wiki/Disarming_Attack_(Ranged)) | [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) |
| [주의 끌기 일격](../../features/passive/distracting-strike.md) | 대상에게 [주의 끌기](https://bg3.wiki/wiki/Distracted)를 걸어, 아군이 그 대상에게 하는 다음 [명중 굴림](../../core-rules/attacks.md)에 [이점](../../core-rules/advantage.md)을 준다. | [주의 끌기 일격 (근접)](https://bg3.wiki/wiki/Distracting_Strike_(Melee))<br> [주의 끌기 일격 (원거리)](https://bg3.wiki/wiki/Distracting_Strike_(Ranged)) |  |
| [회피의 발놀림](../../features/actions/evasive-footwork.md) | 한 라운드 동안 자신을 향한 근접 공격에 [불리점](../../core-rules/advantage.md)을 부여해 공격을 회피할 수 있다. | [회피의 발놀림](../../features/actions/evasive-footwork.md) |  |
| [속임수 공격](https://bg3.wiki/wiki/Feinting_Attack) | 한 턴에 행동과 추가 행동을 모두 사용해 [이점](../../core-rules/advantage.md)을 얻고 대상을 공격하며 추가로 1d8 피해를 준다. | [속임수 공격](https://bg3.wiki/wiki/Feinting_Attack) |  |
| [도발 공격](../../features/passive/goading-attack.md) | 추가로 1d8 피해를 주고 대상이 자신을 공격하도록 도발을 시도한다. 대상은 다른 크리처를 공격할 때 [불리점](../../core-rules/advantage.md)을 받는다. | [도발 공격 (근접)](https://bg3.wiki/wiki/Goading_Attack_(Melee))<br> [도발 공격 (원거리)](https://bg3.wiki/wiki/Goading_Attack_(Ranged)) | [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) |
| [기동 공격](../../features/passive/manoeuvring-attack.md) | 전투 우위 주사위를 소모해 추가로 1d8 피해를 주는 공격을 한다. 적중하면 이동 속도의 절반을 얻을 우호적인 크리처를 선택한다. 그 크리처는 기회 공격을 유발하지 않는다. | [기동 공격 (근접)](../../features/actions/manoeuvring-attack-melee.md)<br> [기동 공격 (원거리)](https://bg3.wiki/wiki/Manoeuvring_Attack_(Ranged)) |  |
| [위협적 공격](../../features/passive/menacing-attack.md) | 전투 우위 주사위를 소모해 추가로 1d8 피해를 주는 공격을 하고, 대상을 [공포](../../conditions/frightened.md) 상태로 만들 수 있다. | [위협적 공격 (근접)](https://bg3.wiki/wiki/Menacing_Attack_(Melee))<br> [위협적 공격 (원거리)](https://bg3.wiki/wiki/Menacing_Attack_(Ranged)) | [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) |
| [정밀 공격](https://bg3.wiki/wiki/Precision_Attack) | 전투 우위 주사위를 소모해 그 결과를 [명중 굴림](../../core-rules/attacks.md)에 더한다. | [정밀 공격](https://bg3.wiki/wiki/Precision_Attack) |  |
| [밀치기 공격](../../features/passive/pushing-attack.md) | 전투 우위 주사위를 소모해 추가로 1d8 피해를 주는 공격을 하고, 대상을 4.5 m (15 ft) 밀어낼 수 있다. | [밀치기 공격 (근접)](https://bg3.wiki/wiki/Pushing_Attack_(Melee))<br> [밀치기 공격 (원거리)](https://bg3.wiki/wiki/Pushing_Attack_(Ranged)) | [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) |
| [결집](https://bg3.wiki/wiki/Rally) | 전투 우위 주사위를 소모해 아군에게 임시 생명력 8을 부여하고 결의를 북돋운다. | [결집](https://bg3.wiki/wiki/Rally) |  |
| [반격](https://bg3.wiki/wiki/Riposte) | 적대적인 크리처의 근접 공격이 빗나가면, 전투 우위 주사위를 소모해 추가로 1d8 피해를 주는 강력한 공격으로 반격한다. | [반격](https://bg3.wiki/wiki/Riposte) |  |
| [휩쓸기 공격](https://bg3.wiki/wiki/Sweeping_Attack) | 무기를 빠르게 휩쓸듯 휘둘러 여러 적을 한꺼번에 공격한다. 피해는 전투 우위 주사위를 굴려 정한다. | [휩쓸기 공격](https://bg3.wiki/wiki/Sweeping_Attack) |  |
| [넘어뜨리기 공격](../../features/passive/trip-attack.md) | 전투 우위 주사위를 소모해 추가로 1d8 피해를 주는 공격을 하고, 대상을 [넘어짐](../../conditions/prone.md) 상태로 만들 수 있다. <br>대상은 대형 이하여야 한다. | [넘어뜨리기 공격 (근접)](https://bg3.wiki/wiki/Trip_Attack_(Melee))<br> [넘어뜨리기 공격 (원거리)](https://bg3.wiki/wiki/Trip_Attack_(Ranged)) | [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) |
