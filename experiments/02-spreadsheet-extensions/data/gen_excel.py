import pandas as pd

df = pd.DataFrame({
    'City': ['Beijing', 'Shanghai', 'Shenzhen', 'Hangzhou', 'Chengdu', 'Guangzhou', 'Nanjing', 'Wuhan'],
    'GDP (B¥)': [4161, 4465, 3460, 2005, 2085, 2823, 1742, 1886],
    'Population (M)': [21.5, 24.8, 17.5, 12.2, 20.9, 18.7, 9.5, 12.3],
    'Area (km²)': [16411, 6341, 1997, 16854, 14335, 7434, 6587, 8569],
})

df.to_excel('experiments/02-spreadsheet-extensions/data/cities.xlsx', index=False, sheet_name='Cities')
print('✅ cities.xlsx created')
