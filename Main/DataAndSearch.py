import pandas
import matplotlib.pyplot as plt
import numpy as np
import Charts

pandas.set_option('display.max_rows', 50000)
pandas.set_option('display.max_columns', 25)
pandas.set_option('display.max_colwidth', 30)
pandas.set_option("display.width", 2000)

df = pandas.read_csv('Pokemon_cleaned.csv')

def ShowAllData():
    print(df)
    print()
    input('Press Enter To Continue......')
    return ()

# Search Functions---------------------------------------------------------------------------------------------
def searchbypokemonname():
    tempdf =pandas.DataFrame(columns=df.columns)
    p=input('Enter Pokemon Name:')
    for i in df.index:
        if p.lower() in df.at[i,'Name'].lower():
            tempdf.loc[i]=df.loc[i]
    print()
    print(tempdf)
    print()
    print('Press enter to continue.......')

def searchbypokemontype1():
    tempdf2=pandas.DataFrame(columns=df.columns)
    t=input('Enter Pokemon type1:')
    for i in df.index:
        if t.lower() in df.at[i,"Type 1"].lower():
            tempdf2.loc[i]=df.loc[i]
    print()
    print(tempdf2)
    print()
    print('Press enter to continue.......')


def searchbypokemontype2():
    tempdf3=pandas.DataFrame(columns=df.columns)
    v=input('Enter Pokemon Type2 :')
    for i in df.index:
        if v.lower() in df.at[i,'Type 2'].lower():
            tempdf3.loc[i]=df.loc[i]
    print()
    print(tempdf3)
    print()
    print('Press enter to continue.......')

def SearchByTotalStatPoints():
    print('Enter An Option')
    print()
    print('1. Total Stats Points Greater Than')
    print('2. Total Stats Points Lesser Than')
    print('3. Total Stats Points Equal To')
    print('4. Total Stats Points In Range')
    print()
    choice = int(input('Enter Your Choice: '))
    print()
    tempdf = pandas.DataFrame(columns=df.columns)

    if choice == 1:
        n = int(input('Enter Stats Value Greater Than: '))
        for i in df.index:
            if df.at[i, 'Total'] > n:
                tempdf.loc[i] = df.loc[i]
    elif choice == 2:
        n = int(input('Enter Stats Value Lesser Than: '))
        for i in df.index:
            if df.at[i, 'Total'] < n:
                tempdf.loc[i] = df.loc[i]

    elif choice == 3:
        n = int(input('Enter Stats Value Equal To: '))
        for i in df.index:
            if df.at[i, 'Total'] == n:
                tempdf.loc[i] = df.loc[i]

    elif choice == 4:
        n1 = int(input('Enter Stats Min Value: '))
        n2 = int(input('Enter Stats Max Value: '))

        for i in df.index:
            if n1 <= df.at[i, 'Total'] <= n2:
                tempdf.loc[i] = df.loc[i]

    print()
    print(tempdf)
    print()
    print('No. of records found: ', len(tempdf))
    print()
    input('Press Enter To Continue.......')
    return ()

def SearchByHP():
    print('Enter An Option')
    print()
    print('1. HP Is Greater Than')
    print('2. HP Is Lesser Than')
    print('3. HP Is Equal To')
    print('4. HP In Range')
    print()
    choice = int(input('Enter Your Choice: '))
    print()
    tempdf = pandas.DataFrame(columns=df.columns)

    if choice == 1:
        n = int(input('Enter HP Value Greater Than: '))
        for i in df.index:
            if df.at[i, 'HP'] > n:
                tempdf.loc[i] = df.loc[i]
    elif choice == 2:
        n = int(input('Enter HP Value Lesser Than: '))
        for i in df.index:
            if df.at[i, 'HP'] < n:
                tempdf.loc[i] = df.loc[i]

    elif choice == 3:
        n = int(input('Enter HP Value Equal To: '))
        for i in df.index:
            if df.at[i, 'HP'] == n:
                tempdf.loc[i] = df.loc[i]

    elif choice == 4:
        n1 = int(input('Enter HP Min Value: '))
        n2 = int(input('Enter HP Max Value: '))

        for i in df.index:
            if n1 <= df.at[i, 'HP'] <= n2:
                tempdf.loc[i] = df.loc[i]

    print()
    print(tempdf)
    print()
    print('No. of records found: ', len(tempdf))
    print()
    input('Press Enter To Continue.......')
    return ()

def SearchByAttack():
    print('Enter An Option')
    print()
    print('1. Attack Is Greater Than')
    print('2. Attack Is Lesser Than')
    print('3. Attack Is Equal To')
    print('4. Attack In Range')
    print()
    choice = int(input('Enter Your Choice: '))
    print()
    tempdf = pandas.DataFrame(columns=df.columns)

    if choice == 1:
        n = int(input('Enter Attack Value Greater Than: '))
        for i in df.index:
            if df.at[i, 'Attack'] > n:
                tempdf.loc[i] = df.loc[i]
    elif choice == 2:
        n = int(input('Enter Attack Value Lesser Than: '))
        for i in df.index:
            if df.at[i, 'Attack'] < n:
                tempdf.loc[i] = df.loc[i]

    elif choice == 3:
        n = int(input('Enter Attack Value Equal To: '))
        for i in df.index:
            if df.at[i, 'Attack'] == n:
                tempdf.loc[i] = df.loc[i]

    elif choice == 4:
        n1 = int(input('Enter Min Attack Value: '))
        n2 = int(input('Enter Max Attack Value: '))

        for i in df.index:
            if n1 <= df.at[i, 'Attack'] <= n2:
                tempdf.loc[i] = df.loc[i]

    print()
    print(tempdf)
    print()
    print('No. of records found: ', len(tempdf))
    print()
    input('Press Enter To Continue.......')
    return ()

def SearchByDefense():
    print('Enter An Option')
    print()
    print('1. Defense Is Greater Than')
    print('2. Defense Is Lesser Than')
    print('3. Defense Is Equal To')
    print('4. Defense In Range')
    print()
    choice = int(input('Enter Your Choice: '))
    print()
    tempdf = pandas.DataFrame(columns=df.columns)

    if choice == 1:
        n = int(input('Enter Defense Value Greater Than: '))
        for i in df.index:
            if df.at[i, 'Defense'] > n:
                tempdf.loc[i] = df.loc[i]
    elif choice == 2:
        n = int(input('Enter Defense Value Lesser Than: '))
        for i in df.index:
            if df.at[i, 'Defense'] < n:
                tempdf.loc[i] = df.loc[i]

    elif choice == 3:
        n = int(input('Enter Defense Value Equal To: '))
        for i in df.index:
            if df.at[i, 'Defense'] == n:
                tempdf.loc[i] = df.loc[i]

    elif choice == 4:
        n1 = int(input('Enter Min Defense Value: '))
        n2 = int(input('Enter Max Defense Value: '))

        for i in df.index:
            if n1 <= df.at[i, 'Defense'] <= n2:
                tempdf.loc[i] = df.loc[i]

    print()
    print(tempdf)
    print()
    print('No. of records found: ', len(tempdf))
    print()
    input('Press Enter To Continue.......')
    return ()


def SearchBySpeed():
    print('Enter An Option')
    print()
    print('1. Speed Is Greater Than')
    print('2. Speed Is Lesser Than')
    print('3. Speed Is Equal To')
    print('4. Speed In Range')
    print()
    choice = int(input('Enter Your Choice: '))
    print()
    tempdf = pandas.DataFrame(columns=df.columns)

    if choice == 1:
        n = int(input('Enter Speed Value Greater Than: '))
        for i in df.index:
            if df.at[i, 'Speed'] > n:
                tempdf.loc[i] = df.loc[i]
    elif choice == 2:
        n = int(input('Enter Speed Value Lesser Than: '))
        for i in df.index:
            if df.at[i, 'Speed'] < n:
                tempdf.loc[i] = df.loc[i]

    elif choice == 3:
        n = int(input('Enter Speed Value Equal To: '))
        for i in df.index:
            if df.at[i, 'Speed'] == n:
                tempdf.loc[i] = df.loc[i]

    elif choice == 4:
        n1 = int(input('Enter Min Speed Value: '))
        n2 = int(input('Enter Max Speed Value: '))

        for i in df.index:
            if n1 <= df.at[i, 'Speed'] <= n2:
                tempdf.loc[i] = df.loc[i]

    print()
    print(tempdf)
    print()
    print('No. of records found: ', len(tempdf))
    print()
    input('Press Enter To Continue.......')
    return ()


def CompareTwoPokemon():
    name1 = input("Enter First Pokemon Name: ")
    name2 = input("Enter Second Pokemon Name: ")

    p1 = df[df['Name'].str.lower() == name1.lower()]
    p2 = df[df['Name'].str.lower() == name2.lower()]

    if p1.empty or p2.empty:
        print("One or both Pokémon not found!")
        input("Press Enter To Continue...")
        return

    p1 = p1.iloc[0]
    p2 = p2.iloc[0]

    stats = ['HP', 'Attack', 'Defense', 'Sp. Atk', 'Sp. Def', 'Speed', 'Total']
    score1 = 0
    score2 = 0

    print("\nComparison Result:\n")
    print(f"{'Stat':<12}{p1['Name']:<15}{p2['Name']:<15}")

    for stat in stats:
        print(f"{stat:<12}{p1[stat]:<15}{p2[stat]:<15}")
        if p1[stat] > p2[stat]:
            score1 += 1
        elif p2[stat] > p1[stat]:
            score2 += 1

    print("\nFinal Score:")
    print(f"{p1['Name']}: {score1}")
    print(f"{p2['Name']}: {score2}")

    if score1 > score2:
        print(f"\n🏆 {p1['Name']} is better overall!")
    elif score2 > score1:
        print(f"\n🏆 {p2['Name']} is better overall!")
    else:
        print("\n🤝 Both Pokémon are equally strong!")
    
    
    Charts.CompareTwoPokemonGraph(name1, name2)

    input("\nPress Enter To Continue...")

# End Of Search Functions---------------------------------------------------------------------------------------------

