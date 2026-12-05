# Build Order Studio 공식 빌드 오더

[English](README.md) · [Español](README.es.md) · **한국어**

[![Check](https://github.com/cketiel/buildorderbase/actions/workflows/check.yml/badge.svg)](https://github.com/cketiel/buildorderbase/actions/workflows/check.yml)
[![License: CC BY 4.0](https://img.shields.io/badge/license-CC%20BY%204.0-blue.svg)](LICENSE)

[Build Order Studio](https://github.com/cketiel/buildorderstudio)를 위해 만든 스타크래프트: 브루드 워 및 리마스터의 공식
빌드 오더 데이터베이스입니다. 모든 빌드 오더는 종족과 종족전별로 정리된 `.bo` 텍스트 파일이며, 카운터
정보와 영어·스페인어·한국어 도움말 페이지가 함께 제공됩니다.

> [!NOTE]
> 아홉 개 종족전 모두에 걸쳐 142개의 빌드 오더가 있으며, 각각 영어와 스페인어 도움말이 있습니다.
> 시간은 `buildorderstudio --retime`이 계산한 추정치이며, 한국어 도움말은 아직 작성 중입니다.

## 구성

| | |
| --- | --- |
| [`builds/`](builds/) | 빌드 오더, `builds/<종족>/<종족전>/<id>.bo` |
| [`units.txt`](units.txt) | 유닛 상성: 어떤 유닛이 어떤 유닛에 강한지 |
| [`units-data.txt`](units-data.txt) | 유닛별 게임 데이터: 비용, 생산 시간, 크기, 공격력과 공격 유형 |
| [`STATS.md`](STATS.md) | 통계: 종족전·유형·난이도·시대별 빌드 오더 수와 언어별 도움말 진행 상황 |
| [`help/`](help/) | 도움말: 용어집, 표기법, 유닛 상성, 종족전, 빌드 오더별 페이지 ([영어](help/en/), [스페인어](help/es/), [한국어](help/ko/)) |
| [`database.txt`](database.txt) | 매니페스트: 버전, 날짜, 빌드 오더 수 |
| [`docs/FORMAT.md`](docs/FORMAT.md) | 각 파일의 형식 (영어) |

각 빌드 오더에는 난이도와 시대(클래식 또는 현대), 강하거나 약한 맵, 체크포인트(각 시점에 갖춰야 할 상태), 상대의 전략을 파악하기 위한 정찰 포인트, 변형 빌드(변형 트리), 그리고 실제로 사용된 프로 경기가 함께 기록됩니다.

## 사용 방법

**Build Order Studio에서**: **데이터베이스 → 공식 데이터베이스 다운로드**를 선택하면 최신 릴리스를 내려받아
검사합니다. **업데이트 확인**은 새 버전이 있는지 알려 줍니다. Build Order Studio는 사용자가 요청하지 않는 한
인터넷에 연결하지 않습니다.

**직접 받기**: [Releases](https://github.com/cketiel/buildorderbase/releases)에서
`buildorderbase-<버전>.zip`을 내려받아 Build Order Studio에서 그 폴더를 열거나, 저장소를 클론하세요. 모든 파일은
일반 텍스트이므로 어떤 편집기로도 읽을 수 있습니다.

Build Order Studio에서 추가한 빌드 오더는 사용자의 로컬 데이터베이스에 저장되며, 공식 데이터베이스 옆에 "비공식"으로
표시됩니다. 공식 데이터베이스를 업데이트해도 로컬 데이터는 바뀌지 않습니다.

## 버전

각 릴리스는 날짜(`2026.12.04`)로 이름을 붙이며, `database.txt`의 `version`과 같습니다. 릴리스별 변경
사항은 [CHANGELOG](CHANGELOG.md)에 있습니다.

## 기여하기

제안을 환영합니다. 이슈 양식 **Suggest a build order**를 사용하거나, Build Order Studio의 **공식 데이터베이스에
제안**을 사용하면 양식이 자동으로 채워집니다. 풀 리퀘스트는 [CONTRIBUTING.md](CONTRIBUTING.md)를
따릅니다. 모든 글은 이 프로젝트가 직접 작성하며, 모든 기여는 CC BY 4.0으로 공개됩니다.

## 라이선스

빌드 오더, 유닛 상성, 도움말은 [크리에이티브 커먼즈 저작자표시 4.0](LICENSE) 라이선스를 따릅니다.
"Build Order Base"를 출처로 밝히면 자유롭게 사용, 공유, 수정할 수 있습니다. 스크립트는
MIT 라이선스입니다.

StarCraft와 Brood War는 Blizzard Entertainment, Inc.의 상표입니다. 이 프로젝트는 Blizzard
Entertainment와 관련이 없습니다.
