import pandas
import matplotlib.pyplot as plt
import numpy as np

from math import pi

pandas.set_option('display.max_rows', 50000)
pandas.set_option('display.max_columns', 25)
pandas.set_option('display.max_colwidth', 30)
pandas.set_option("display.width", 2000)

df = pandas.read_csv('Pokemon_cleaned.csv')


# Chart Functions---------------------------------------------------------------------------------------------
def ShowType1WisePlacesChart():
    type_counts = df['Type 1'].value_counts()

    # Plotting the bar chart

    type_counts.plot(kind='bar', color='skyblue', edgecolor='black')
    plt.title('Number of Pokémon by Primary Type (Type 1)', fontsize=16)
    plt.xlabel('Primary Type (Type 1)', fontsize=14)
    plt.ylabel('Number of Pokémon', fontsize=14)
    plt.xticks(rotation=45, ha='right')
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.tight_layout()
    plt.show()

def ShowType2WisePlacesChart():
    type2_counts = df['Type 2'].value_counts()

    # Plotting the bar chart for the number of Pokémon by secondary type

    type2_counts.plot(kind='bar', color='lightgreen', edgecolor='black')
    plt.title('Number of Pokémon by Secondary Type (Type 2)', fontsize=16)
    plt.xlabel('Secondary Type (Type 2)', fontsize=14)
    plt.ylabel('Number of Pokémon', fontsize=14)
    plt.xticks(rotation=45, ha='right')
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.tight_layout()
    plt.show()

def Showlegendarpokemonpercent():
    legendary_counts = df['Legendary'].value_counts()

    # Create a pie chart

    legendary_counts.plot.pie(
        labels=["Non-Legendary", "Legendary"],
        autopct='%1.1f%%',
        startangle=90,
        colors=["lightblue", "gold"]
    )
    plt.title("Distribution of Legendary Pokémon")
    plt.ylabel("")  # Hide the y-label for better aesthetics
    plt.tight_layout()
    plt.show()
def Showtotalstatwisehistogram():

    plt.hist(df['Total'], bins=[0,200,300,400,500,600,700,800], color='skyblue', edgecolor='black', alpha=0.7)
    plt.title('Distribution of Total Stats', fontsize=14)
    plt.xlabel('Total Stats', fontsize=12)
    plt.ylabel('Frequency', fontsize=12)
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.xticks([0,200,300,400,500,600,700,800])
    plt.show()


def ShowComparisonofaveragestatsbetweenLegendaryandnonLegendaryPokémon():
    average_stats_by_legendary = df.groupby('Legendary')[
        ['HP', 'Attack', 'Defense', 'Sp. Atk', 'Sp. Def', 'Speed']].mean()

    # Plotting the bar chart for average stats between Legendary and non-Legendary Pokémon
    average_stats_by_legendary.plot(kind='bar', figsize=(14, 8), edgecolor='black')
    plt.title('Comparison of Average Stats Between Legendary and Non-Legendary Pokémon', fontsize=16)
    plt.xlabel('Legendary Status', fontsize=14)
    plt.ylabel('Average Stats', fontsize=14)
    plt.xticks(rotation=0)
    plt.legend(title='Stats', bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.tight_layout()
    plt.show()


def Averagestatsbygeneration():
    average_stats_by_generation = df.groupby('Generation')[
        ['HP', 'Attack', 'Defense', 'Sp. Atk', 'Sp. Def', 'Speed']].mean()

    # Plotting the bar chart for average stats by generation
    average_stats_by_generation.plot(kind='bar', figsize=(14, 8), edgecolor='black')
    plt.title('Average Stats by Generation', fontsize=16)
    plt.xlabel('Generation', fontsize=14)
    plt.ylabel('Average Stats', fontsize=14)
    plt.xticks(rotation=0)
    plt.legend(title='Stats', bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.tight_layout()
    plt.show()
    
def CompareTwoPokemonGraph(name1, name2):
    p1 = df[df['Name'].str.lower() == name1.lower()]
    p2 = df[df['Name'].str.lower() == name2.lower()]

    if p1.empty or p2.empty:
        print("One or both Pokémon not found!")
        return

    p1 = p1.iloc[0]
    p2 = p2.iloc[0]

    stats = ['HP', 'Attack', 'Defense', 'Sp. Atk', 'Sp. Def', 'Speed']
    values1 = [p1[s] for s in stats]
    values2 = [p2[s] for s in stats]

    x = np.arange(len(stats))
    width = 0.35

    plt.figure(figsize=(10,6))
    plt.bar(x - width/2, values1, width, label=p1['Name'])
    plt.bar(x + width/2, values2, width, label=p2['Name'])

    plt.xlabel('Stats')
    plt.ylabel('Value')
    plt.title('Pokémon Stats Comparison')
    plt.xticks(x, stats)
    plt.legend()
    plt.grid(axis='y', linestyle='--', alpha=0.6)
    plt.tight_layout()
    plt.show()
    
def GenerationStrengthTrend():
    avg_total = df.groupby('Generation')['Total'].mean()

    plt.figure(figsize=(8,5))
    plt.plot(avg_total.index, avg_total.values, marker='o')
    plt.xlabel('Generation')
    plt.ylabel('Average Total Stats')
    plt.title('Average Pokémon Strength by Generation')
    plt.grid(True)
    plt.show()
# End Of Chart Functions---------------------------------------------------------------------------------------------
