---
id: executioner
title_en: Executioner
title_ko: 처형자
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/passive
source_url: https://bg3.wiki/wiki/Executioner
source_revision: 432524
source_lastmod: '2026-11-28T13:25:20Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Critical_CriticalExecution_Passive
properties:
  _: 'Recharge: Long rest'
---

# 처형자 (Executioner)

**처형자**는 착용자가 적을 처치한 뒤 다음 대상에게 치명타를 가하게 해 주는 지속 효과 특성이다.

## 설명

크리처를 죽이면 다음 [명중 굴림](../../core-rules/attacks.md)이 [치명타](../../core-rules/critical-hit.md)가 됩니다. 한 번 소모하면 이 효과는 [긴 휴식](../../core-rules/resting.md) 후에 다시 채워집니다.

## 속성

- **세부 정보**

- 재충전: [긴 휴식](../../core-rules/resting.md)

## 기술 정보

UID

`MAG_Critical_CriticalExecution_Passive`

속성 플래그: OncePerLongRest

## 상태: 처형자

**[처형자](../../conditions/executioner-condition.md)**

- 피의 갈망에 사로잡혔습니다. 다음 [명중 굴림](../../core-rules/attacks.md)이 [치명타](../../core-rules/critical-hit.md)가 됩니다.

## 습득 방법

장비로 부여:

- [살인자의 연인](../../equipment/rings/killers-sweetheart.md)

## 비고

- 크리처를 죽인 뒤 처형자 치명타는 [반응 탭](https://bg3.wiki/wiki/Reactions_tab)에서 '묻기'로 설정하거나 아예 꺼 둘 수 있어, 나중을 위해 아껴 둘 수 있다. 사용해도 [반응 자원](../../core-rules/resources.md)을 소모하지 않는다.
- 처형자의 자동 치명타는 [회오리 공격](../actions/whirlwind-attack.md)이나 [칼날 돌풍](../actions/razor-gale.md) 같은 효과 범위 공격 한 번에 맞은 모든 대상에게 적용될 수 있다.

## 버그

- 툴팁의 설명과 달리 처형자는 *[무기](../../equipment/weapons/weapons.md)* 명중 굴림에만 적용된다.
- [밀치기 공격 (근접)](../actions/pushing-attack-melee.md)이나 [찢기](../actions/lacerate.md)처럼 [내성 굴림](../../core-rules/saving-throws.md)을 요구하는 무기 전용 능력을 쓰면, **처형자**는 '내추럴 20' 효과를 캐릭터의 공격뿐 아니라 *적의* 내성 굴림에도 적용하려 한다. 이 때문에 [처형자](../../conditions/executioner-condition.md) 상태를 적을 돕는 데 낭비할 위험이 생긴다.
- 처형자 반응을 '자동'으로 설정한 경우: 게임은 캐릭터의 명중 굴림을 20(치명타)으로 만들지만 대상의 *내성 굴림*도 20으로 만든다. 그래서 적이 부가 효과에 저항할 확률이 높아진다(예: 피해는 받지만 밀려나지 않는다).
  - 처형자 반응을 '묻기'로 설정한 경우: 게임은 별개의 확인 창 두 개를 띄운다.
    - *첫 번째 확인 창*: 캐릭터의 명중 굴림을 20으로 바꿀지 묻는다. (권장: *예*)
    - *두 번째 확인 창:* 적의 *내성 굴림*을 20으로 바꿀지 묻는다. (권장: *아니요*)
      - 두 번째 확인 창을 수락하면 [처형자](../../conditions/executioner-condition.md) 상태가 소모되고 적은 내성 굴림에 큰 보너스를 받는다.
  - 참고: *내성 굴림*은 기술적으로 20에서 '대성공'하지 않지만, 굴림값이 높으면 적이 효과에 저항하는 경우가 많다.
- **충전 낭비**: 스크립트 오류 때문에 [처형자](../../conditions/executioner-condition.md)는 공격하는 캐릭터가 이미 정상적으로 내추럴 20을 굴렸는지 확인하지 않는다. 캐릭터가 스스로 치명타를 적중시켰더라도, 반응 확인 창을 *수락*하거나 반응이 '자동'으로 설정되어 있으면 반응이 발동해 소모될 수 있다.
