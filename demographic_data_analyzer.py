import os
import pandas as pd


def calculate_demographic_data(print_data: bool = True):
    # Expect dataset in the same directory as this script
    here = os.path.dirname(os.path.abspath(__file__))
    data_path = os.path.join(here, 'adult.data.csv')

    if not os.path.exists(data_path):
        raise FileNotFoundError(
            'adult.data.csv not found. Place it next to demographic_data_analyzer.py'
        )

    df = pd.read_csv(
        data_path,
        sep=',',
        skipinitialspace=True,
        na_values=['?']
    )

    # 1. How many people of each race are represented in this dataset?
    race_count = df['race'].value_counts()

    # 2. What is the average age of men?
    average_age_men = round(df.loc[df['sex'] == 'Male', 'age'].mean(), 1)

    # 3. What is the percentage of people who have a Bachelor's degree?
    percentage_bachelors = round((df['education'] == 'Bachelors').mean() * 100, 1)

    # 4 & 5. Advanced education vs not; percentage earning >50K
    higher_education_mask = df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])
    lower_education_mask = ~higher_education_mask

    higher_education_rich = round(
        (df.loc[higher_education_mask, 'salary'] == '>50K').mean() * 100, 1
    )
    lower_education_rich = round(
        (df.loc[lower_education_mask, 'salary'] == '>50K').mean() * 100, 1
    )

    # 6. Minimum number of hours a person works per week
    min_work_hours = int(df['hours-per-week'].min())

    # 7. Percentage of those working min hours who earn >50K
    min_workers = df['hours-per-week'] == min_work_hours
    rich_percentage = round((df.loc[min_workers, 'salary'] == '>50K').mean() * 100, 1)

    # 8. Country with highest percentage of people that earn >50K
    country_counts = df['native-country'].value_counts()
    country_rich_counts = df.loc[df['salary'] == '>50K', 'native-country'].value_counts()
    country_rich_share = (country_rich_counts / country_counts * 100).dropna()
    highest_earning_country = country_rich_share.idxmax()
    highest_earning_country_percentage = round(country_rich_share.max(), 1)

    # 9. Most popular occupation for those who earn >50K in India
    top_IN_occupation = (
        df.loc[(df['salary'] == '>50K') & (df['native-country'] == 'India'), 'occupation']
        .value_counts()
        .idxmax()
    )

    if print_data:
        print('Number of each race:')
        print(race_count)
        print(f'Average age of men: {average_age_men}')
        print(f'Percentage with Bachelors degrees: {percentage_bachelors}%')
        print(
            f'Percentage with higher education that earn >50K: {higher_education_rich}%'
        )
        print(
            f'Percentage without higher education that earn >50K: {lower_education_rich}%'
        )
        print(f'Min work time: {min_work_hours} hours/week')
        print(
            'Percentage of rich among those who work fewest hours: '
            f'{rich_percentage}%'
        )
        print(
            'Country with highest percentage of rich: '
            f'{highest_earning_country}: {highest_earning_country_percentage}%'
        )
        print(f'Top occupations in India: {top_IN_occupation}')

    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_education_rich,
        'lower_education_rich': lower_education_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage': rich_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage': highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation,
    }


if __name__ == '__main__':
    calculate_demographic_data(print_data=True)
