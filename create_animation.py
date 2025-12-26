import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import matplotlib.animation as animation

filenames = ['amazon.csv', 'apple.csv', 'meta.csv',
             'microsoft.csv', 'nvidia.csv', 'tesla.csv']
company_names = ['Amazon', 'Apple', 'Meta', 'Microsoft', 'NVIDIA', 'Tesla']

all_data = []

for file in filenames:
    try:

        df = pd.read_csv(file)
        df['Date'] = pd.to_datetime(df['Date'])
        df['Close'] = (df['Close/Last']
                       .str.replace('$', '', regex=False)
                       .str.replace(',', '', regex=False)
                       .astype(float))
        df = df.sort_values('Date').reset_index(drop=True)
        all_data.append(df)

    except Exception as e:
        print(f"Error loading{file}:{e}")

min_date = min(df['Date'].min() for df in all_data)
max_date = max(df['Date'].max() for df in all_data)
min_price = min(df['Close'].min() for df in all_data)
max_price = max(df['Close'].max() for df in all_data)

fig, ax = plt.subplots(figsize=(12, 6))
ax.set_xlim(min_date, max_date)
ax.set_ylim(min_price*0.9, max_price*1.1)


lines = []
for name in company_names:
    line, = ax.plot([], [], label=name, lw=2)
    lines.append(line)

ax.legend(loc='upper left')
ax.set_title('Multi-Company Stock Performance Comparision')
plt.xticks(rotation=45)


def init():
    for line in lines:
        line.set_data([], [])
    return lines


def animate(i):
    for j, df in enumerate(all_data):
        current_idx = min(i, len(df))
        x = df['Date'].values[:current_idx]
        y = df['Close'].values[:current_idx]
        lines[j].set_data(x, y)
    return lines


total_frames = max(len(df)for df in all_data)


ani = animation.FuncAnimation(
    fig, animate, init_func=init,
    frames=total_frames, interval=50, blit=True
)

plt.tight_layout()
plt.show()
