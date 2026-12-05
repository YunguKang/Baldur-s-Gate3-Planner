---
id: savage-attacks
title_en: Savage Attacks
title_ko: 맹렬한 공격
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/passive
source_url: https://bg3.wiki/wiki/Savage_Attacks
source_revision: 445744
source_lastmod: '2026-11-28T13:22:07Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Racial features
- Passive features
uids:
- SavageAttacks
---

# 맹렬한 공격 (Savage Attacks)

> [맹렬한 공격자](savage-attacker.md)와 혼동하지 말 것

> 참고: [잔혹한 치명타](brutal-critical.md)

**맹렬한 공격**은 [하프오크](../../races/half-orc.md)가 쓸 수 있는 지속 효과 특성이다. 근접 무기 공격으로 [치명타](../../core-rules/critical-hit.md)를 내면 무기의 피해 주사위 하나를 한 번 더 굴려 치명타의 추가 피해에 더할 수 있다.

## 설명

근접 무기 공격으로 [치명타](../../core-rules/critical-hit.md)를 적중시키면 무기 피해 주사위를 하나 더 굴려 피해를 줍니다.

## 기술 정보

UID

`SavageAttacks`

속성 플래그: Highlighted

## 습득 방법

종족:

- 캐릭터 레벨 1: [하프오크](../../races/half-orc.md)

([캐릭터 레벨](../../core-rules/character-level.md)은 멀티클래스 캐릭터의 모든 클래스 레벨을 합한 값이다.)

사용하는 크리처:

- [케르즈](../../creatures/kerz.md), [스쿠나](../../creatures/skoona.md)

## 비고

- 이 지속 효과는 주 무기 손과 보조 손 무기 공격 모두에 적용된다. 비무장 공격에는 적용되지 않는다.
- 피해 주사위가 여러 개인 무기는 추가 피해 주사위를 하나만 얻으며, 주사위 수가 두 배가 되지는 않는다. 예를 들어 [대검](../../equipment/other/greatswords.md)의 치명타는 보통 4d6 피해를 주는데, 이 지속 효과가 1d6을 더해 총 5d6이 된다. [대형 도끼](../../equipment/other/greataxes.md)의 일반 치명타 피해는 2d12이고, 이 지속 효과가 1d12를 더해 총 3d12가 된다. 따라서 이 지속 효과는 대형 도끼를 든 캐릭터에게 가장 유리하다.
- 이 특성은 추가 무기 피해 주사위 하나를 주는 것 외에, [신성한 강타](../actions/divine-smite-reaction.md)나 [암습](../actions/sneak-attack-reaction.md) 치명타에도 추가 피해 주사위를 하나 더한다(단, 암습은 반응으로 발동했을 때만 해당한다). 다만 두 경우 모두 [명예 모드](../../core-rules/difficulty.md)에서는 이 추가 피해 주사위가 적용되지 않는다.
- [야생 변신](../actions/wild-shape.md) 중에는 무기를 드는 [미르미돈](../../creatures/myrmidon.md) 형상에서만 이 지속 효과가 작동한다.
- 맹렬한 공격과 [잔혹한 치명타](brutal-critical.md)는 치명타 시 둘 다 발동할 수 있다.

## 버그

- 전투 기록에는 맹렬한 공격의 추가 피해가 "잔혹한 치명타"로 표시된다.[*확인 필요*]
- 이 지속 효과를 가진 크리처에게 [부식성 보복](caustic-reprisal.md)이나 [외골격 인내](exoskeletal-endurance.md)처럼 공격자에게 피해를 되돌려 주는 지속 효과가 있으면, 치명타에 *맞았을* 때 공격자에게 되돌려 주는 피해에 주사위가 하나 더해진다.[*확인 필요*]

## 간단 미리보기

근접 [치명타](https://bg3.wiki/wiki/Critical)를 적중시키면 피해 주사위를 하나 더 굴린다.
