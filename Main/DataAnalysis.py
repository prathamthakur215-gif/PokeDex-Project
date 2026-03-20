import pandas
import matplotlib.pyplot as plt
import numpy as np

pandas.set_option('display.max_rows', 50000)
pandas.set_option('display.max_columns', 25)
pandas.set_option('display.max_colwidth', 30)
pandas.set_option("display.width", 2000)

df = pandas.read_csv('Pokemon_cleaned.csv')

# Data Analysis Functions---------------------------------------------------------------------------------------------

def ShowType1Count():
    s = df['Type 1'].value_counts()
    s = s.sort_index()
    print()
    print(s)
    print()
    print('No. of records found: ', len(s))
    print()
    input('Press Enter To Continue.......')
    return

def ShowType2Count():
    s = df['Type 2'].value_counts()
    s = s.sort_index()
    print()
    print(s)
    print()
    print('No. of records found: ', len(s))
    print()
    input('Press Enter To Continue.......')
    return

def ShowTop20TotalStatsWiseCount():
    tempdf = df.sort_values('Total',ascending=False)
    print()
    print(tempdf.head(20))
    print()
    print('No. of records found: ', len(tempdf))
    print()
    input('Press Enter To Continue.......')
    return

def ShowTop20HPWiseCount():
    tempdf = df.sort_values('HP',ascending=False)
    print()
    print(tempdf.head(20))
    print()
    print('No. of records found: ', len(tempdf))
    print()
    input('Press Enter To Continue.......')
    return

def ShowTop20AttackWiseCount():
    tempdf = df.sort_values('Attack',ascending=False)
    print()
    print(tempdf.head(20))
    print()
    print('No. of records found: ', len(tempdf))
    print()
    input('Press Enter To Continue.......')
    return

def ShowTop20DefenseWiseCount():
    tempdf = df.sort_values('Defence',ascending=False)
    print()
    print(tempdf.head(20))
    print()
    print('No. of records found: ', len(tempdf))
    print()
    input('Press Enter To Continue.......')
    return

def ShowTop20SpeedWiseCount():
    tempdf = df.sort_values('Speed',ascending=False)
    print()
    print(tempdf.head(20))
    print()
    print('No. of records found: ', len(tempdf))
    print()
    input('Press Enter To Continue.......')
    return

def ShowGenerationWiseCount():
    s = df['Generation'].value_counts()
    s = s.sort_index()
    print()
    print(s)
    print()
    print('No. of records found: ', len(s))
    print()
    input('Press Enter To Continue.......')
    return




# End Of Data Analysis Functions--------------------------------------------------------------------------------------
