"""
WM-811K wafer map analysis (반도체 장비 기술 과제 - PPT 15, 16장용)

가장 빠른 방법: Kaggle 노트북에서 바로 실행 (2GB 데이터 다운로드 불필요)
  1. kaggle.com 로그인 → "WM-811K wafer map" 데이터셋 페이지 → [New Notebook]
  2. 이 코드를 셀에 전부 붙여넣고 실행 (Shift+Enter)
  3. 오른쪽 Output(/kaggle/working)에서 그림 2장 다운로드

출력 파일
  fig1_class_distribution.png : 클래스별 웨이퍼 수 (16장)
  fig2_pattern_examples.png   : 불량 패턴 9종 예시 (15장)
  class_counts.csv            : 클래스별 개수/비율 표
"""

import glob, os, sys
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# ------------------------------------------------------------
# 1. 데이터 파일 찾기 (Kaggle / Colab / 내 PC 모두 자동)
# ------------------------------------------------------------
DATA_PATH = '/kaggle/input/datasets/qingyi/wm811k-wafer-map/LSWMD.pkl'
if not os.path.exists(DATA_PATH):
    DATA_PATH = None
    for root in ['/kaggle/input', '/content', '.']:
        for dirpath, dirnames, filenames in os.walk(root, followlinks=True):
            if 'LSWMD.pkl' in filenames:
                DATA_PATH = os.path.join(dirpath, 'LSWMD.pkl'); break
        if DATA_PATH: break
if DATA_PATH is None:
    sys.exit('LSWMD.pkl을 찾지 못했어요. 데이터셋을 노트북에 추가했는지 확인하세요.')
print('데이터 파일:', DATA_PATH)

# 옛날 pandas로 저장된 파일이라 최신 pandas에서 에러가 나면 우회
try:
    df = pd.read_pickle(DATA_PATH)
except (ModuleNotFoundError, AttributeError):
    import pandas.core.indexes as idx
    sys.modules['pandas.indexes'] = idx
    df = pd.read_pickle(DATA_PATH)

print('전체 웨이퍼 수:', len(df))            # 811,457 예상
print('로트 수:', df['lotName'].nunique())

# ------------------------------------------------------------
# 2. 라벨 정리: failureType이 [['Center']] 형태, 라벨 없으면 빈 배열
# ------------------------------------------------------------
def get_label(x):
    arr = np.array(x)
    return None if arr.size == 0 else str(arr.ravel()[0])

df['label'] = df['failureType'].apply(get_label)
labeled = df[df['label'].notna()].copy()
labeled['label'] = labeled['label'].replace({'none': 'None'})
print('라벨 있는 웨이퍼 수:', len(labeled))  # 172,950 예상

# ------------------------------------------------------------
# 3. 클래스 분포
# ------------------------------------------------------------
counts = labeled['label'].value_counts()
ratio = (counts / counts.sum() * 100).round(2)
table = pd.DataFrame({'count': counts, 'ratio(%)': ratio})
print(table)
table.to_csv('class_counts.csv', encoding='utf-8-sig')

colors = ['#9e9e9e' if c == 'None' else '#2970E2' for c in counts.index]
fig, ax = plt.subplots(figsize=(10, 5.5))
bars = ax.bar(counts.index, counts.values, color=colors)
ax.set_yscale('log')
ax.set_ylabel('Number of wafers (log scale)')
ax.set_title(f'WM-811K class distribution (labeled wafers, n = {counts.sum():,})')
for b, n, r in zip(bars, counts.values, ratio.values):
    ax.text(b.get_x() + b.get_width() / 2, n, f'{n:,}\n({r}%)', ha='center', va='bottom', fontsize=8)
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig('fig1_class_distribution.png', dpi=250)
plt.show()

# ------------------------------------------------------------
# 4. 패턴별 예시 웨이퍼 맵 (0 = 칩 없음, 1 = 정상, 2 = 불량)
# ------------------------------------------------------------
order = ['Center', 'Donut', 'Edge-Loc', 'Edge-Ring', 'Loc', 'Random', 'Scratch', 'Near-full', 'None']
order = [c for c in order if c in counts.index]
fig, axes = plt.subplots(3, 3, figsize=(8, 8))
for ax in axes.ravel():
    ax.axis('off')
for ax, cls in zip(axes.ravel(), order):
    sample = labeled[labeled['label'] == cls].iloc[0]['waferMap']
    ax.imshow(sample, cmap='RdGy_r', vmin=0, vmax=2)
    ax.set_title(cls)
plt.suptitle('WM-811K defect pattern examples')
plt.tight_layout()
plt.savefig('fig2_pattern_examples.png', dpi=250)
plt.show()

# ------------------------------------------------------------
# 5. 클래스 불균형의 함정
# ------------------------------------------------------------
baseline = (labeled['label'] == 'None').mean() * 100
print(f"모든 웨이퍼를 '정상'으로 예측해도 정확도 = {baseline:.1f}%")
print('완료: fig1_class_distribution.png, fig2_pattern_examples.png, class_counts.csv')
