import pandas as pd
import matplotlib.pyplot as plt

# CSV 파일 읽기
df = pd.read_csv('Surv_res.csv')  # 'data.csv'를 원하는 파일명으로 바꿔주세요.

# 데이터 확인 (선택 사항)
print(df.head())

# 예시: 특정 열 시각화 (가정: 'x'와 'y' 열이 존재한다고 가정)
plt.plot(df['x'], df['y'], marker='o')

# 그래프 제목 및 레이블 추가
plt.title('CSV Data Visualization')
plt.xlabel('X-axis Label')
plt.ylabel('Y-axis Label')

# 그래프 표시
plt.show()