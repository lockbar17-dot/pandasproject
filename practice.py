import pandas as pd
mntb = pd.read_csv('khl_2014_15.csv')
games = mntb['Команда_1'].value_counts()
'''win = mntb[int((str(mntb['Период_1']))[0])>int((str(mntb['Период_1']))[2])]'''
wins = mntb['Период_1'].str.split(':', expand=True).astype(int)
win = mntb[wins[0] > wins[1]]
print(win['Период_1'])
