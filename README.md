# WM-811K 웨이퍼 맵 클래스 분포 분석

반도체 장비 기술 과제 「반도체 검사·계측 장비와 데이터 기반 웨이퍼 불량 패턴 분석」의 데이터 분석 코드입니다.

## 데이터
- WM-811K (Kaggle: qingyi/wm811k-wafer-map)
- 원 출처: M.-J. Wu et al., IEEE Trans. Semiconductor Manufacturing, 2015

## 분석 내용
- 전체 웨이퍼 맵 811,457장 중 라벨이 있는 172,950장 추출
- 불량 패턴 9종의 클래스별 개수와 비율 집계
- 클래스 불균형 확인: 정상(None) 85.24%, Near-full 0.09%

## 결과
| 클래스 | 개수 | 비율(%) |
|---|---|---|
| None | 147,431 | 85.24 |
| Edge-Ring | 9,680 | 5.60 |
| Edge-Loc | 5,189 | 3.00 |
| Center | 4,294 | 2.48 |
| Loc | 3,593 | 2.08 |
| Scratch | 1,193 | 0.69 |
| Random | 866 | 0.50 |
| Donut | 555 | 0.32 |
| Near-full | 149 | 0.09 |

![class distribution](fig1_class_distribution.png)
![pattern examples](fig2_pattern_examples.png)

## 실행 환경
Kaggle Notebook, Python 3 (pandas, NumPy, Matplotlib)
