import DataAndSearch
import DataAnalysis
import Charts


# Search Menu----------------------------------------------------------------------------
def SearchMenu():
    while True:
        print()
        print('----------------------------')
        print('Search Pokemon Data')
        print('----------------------------')
        print('1. Search By Pokemon Name')
        print('2. Search By Pokemon Type1 ')
        print('3. Search By Pokemon Type2 ')
        print('4. Search By Total Stat Points')
        print('5.  Search By HP')
        print('6. Search By Attack ')
        print('7.  Search By Defense')
        print('8.  Search By Speed ')
        print('0. Exit')
        print()

        ch = int(input('Enter Your Choice: '))
        if ch == 1:
            DataAndSearch.searchbypokemonname()
        elif ch == 2:
            DataAndSearch.searchbypokemontype1()
        elif ch == 3:
            DataAndSearch.searchbypokemontype2()
        elif ch == 4:
            DataAndSearch.SearchByTotalStatPoints()
        elif ch == 5:
            DataAndSearch.SearchByHP()
        elif ch == 6:
            DataAndSearch.SearchByAttack()
        elif ch == 7:
            DataAndSearch.SearchByDefense()
        elif ch == 8:
            DataAndSearch.SearchBySpeed()
        else:
            break


# End Of Search Menu----------------------------------------------------------------------------

# Data Analysis Menu----------------------------------------------------------------------------

def DataAnalysisMenu():
    while True:
        print()
        print('----------------------------')
        print('DATA ANALYSIS')
        print('----------------------------')
        print('1. Show Type 1 wise Pokemons')
        print('2. Show Type 2 wise Pokemons')
        print('3. Show Top 20 Stat Wise Pokemons')
        print('4. Show Top 20 HP Wise Pokemons')
        print('5. Show Top 20 Attack Wise Pokemons ')
        print('6. Show Top 20 Speed Wise Pokemons ')
        print('7. Show Generation Wise Pokemon Count')
        print('0. Exit')
        print()

        ch = int(input('Enter Your Choice: '))
        if ch == 1:
            DataAnalysis.ShowType1Count()
        elif ch == 2:
            DataAnalysis.ShowType2Count()
        elif ch == 3:
            DataAnalysis.ShowTop20TotalStatsWiseCount()
        elif ch == 4:
            DataAnalysis.ShowTop20HPWiseCount()
        elif ch == 5:
            DataAnalysis.ShowTop20AttackWiseCount()
        elif ch ==6:
            DataAnalysis.ShowTop20SpeedWiseCount()
        elif ch == 7:
            DataAnalysis.ShowGenerationWiseCount()
        else:
            break


# End Of Data Analysis Menu--------------------------------------------------------------------

# Charts Menu----------------------------------------------------------------------------------
def ChartsMenu():
    while True:
        print()
        print('-----------------')
        print('SHOW CHARTS')
        print('-----------------')
        print('1.Show Type 1 Wise Places Chart')
        print('2. Show Type 2 Wise Places Chart')
        print('3.Show Legendary_Non-Legendary percent')
        print('4. Show total stat wise histogram')
        print('5.Show Comparison of average stats between Legendary and non-Legendary Pokémon')
        print('6. Show Average stat by generation')
        print('7. Generation Wise Strength Trend')
        print('0. Exit')
        print()

        ch = int(input('Enter Your Choice: '))
        if ch == 1:
            Charts.ShowType1WisePlacesChart()
        elif ch == 2:
            Charts.ShowType2WisePlacesChart()
        elif ch == 3:
            Charts.Showlegendarpokemonpercent()
        elif ch == 4:
            Charts.Showtotalstatwisehistogram()
        elif ch == 5:
            Charts.ShowComparisonofaveragestatsbetweenLegendaryandnonLegendaryPokémon()
        elif ch == 6:
            Charts.Averagestatsbygeneration()
        elif ch == 7:
            Charts.GenerationStrengthTrend()
        
        else:
            break


# End Of Charts Menu----------------------------------------------------------------------------

while True:
    print('---------------------------')
    print("POKEMON STATS")
    print('--------------------------- ')
    print('1. Show All Data')
    print('2. Search Pokemon Data')
    print('3. Data Analysis')
    print('4. Charts')
    print('5. Compare Two Pokemons')
    print('0. Exit')
    print()
    ch = int(input('Enter Your Choice: '))
    if ch == 1:
        DataAndSearch.ShowAllData()
    elif ch == 2:
        SearchMenu()
    elif ch == 3:
        DataAnalysisMenu()
    elif ch == 4:
        ChartsMenu()
    elif ch == 5:
        DataAndSearch.CompareTwoPokemon()
    else:
        break
