import streamlit as st
import pandas as pd
import numpy as np
from mplbasketball import Court
import matplotlib.pyplot as plt
from data_loader import load_gamecodes_numbers, load_shot_data

def plot_shot_chart(df_made, df_missed):
    #drwaing the court thanks to the github repo mlpbasketball
    court = Court(court_type='fiba', origin = 'center', units='m')
    fig, ax = court.draw(orientation = 'vd', line_color = 'white')
    #reading the court image and setting the extent to match the court dimensions
    img = plt.imread('images/court_parquet.jpeg')
    ax.imshow(img, extent=[-7.5, 7.5, -14.0, 0.0], aspect="auto", zorder=0)
    #adjusting the axes from cm to meters and adjusting the y lenght to the half court draw
    x_made = df_made['COORD_X']/100
    y_made = (df_made['COORD_Y']/100) - 12.425
    x_missed = df_missed['COORD_X']/100
    y_missed = (df_missed['COORD_Y']/100) - 12.425
    #plotting the made and missed shots on the court
    ax.scatter(x_made, y_made, color='green', label='Made Shots', alpha=0.7, marker = 'o', s=30, edgecolors='white', linewidth=0.5)
    ax.scatter(x_missed, y_missed, color='red', label='Missed Shots', alpha=0.7, marker = 'x', s=18)
    ax.legend(
    loc="lower center", bbox_to_anchor=(0.5, 0.03), ncol=2, frameon=False)
    return fig 


def display_shot():
    st.write('---')

    st.subheader(':orange[Select  your preferencies]')

    header_col1, header_col2 = st.columns(2)

    with header_col1:

        #select season
        season = st.selectbox(
            'Select a season',
            options = [2026, 2025, 2024, 2023, 2022],
            key='gamecodes_season_select'
        )

        #load teh gamecodes data
        with st.spinner('Loading games codes'):
            df_game = load_gamecodes_numbers(season)

        #create a dictionary to match the name of the team with the code

        df_teams = df_game[['hometeam', 'homecode']].drop_duplicates()

        team_map = {}

        for i, r in df_teams.iterrows():
            key = r['hometeam'].strip().title()
            value = r['homecode'].strip()
            team_map[key] = value
        

    with header_col2:
        selected_team_name = st.selectbox(
            'Select a team',
            options = sorted(team_map.keys()),
            key ='team_shot_select'
        )
    
    selected_team_code = team_map[selected_team_name]

    #load the shot data for te selected team
    with st.spinner('Loading shot data for the selected team'):
        df_shot = load_shot_data(season, selected_team_code, df_game)

    df_shot['ID_ACTION'] = df_shot['ID_ACTION'].str.strip()

    #creating lists for round and players for the multiselect
    df_shot['PLAYER'] = df_shot['PLAYER'].str.strip()
    player_list = sorted(df_shot['PLAYER'].unique().tolist())


    multisel_col1, multisel_col2 = st.columns(2)

    with multisel_col1:
        selected_player = st.multiselect(
            'Select on or more players (empty for the full team)',
            options= player_list,
            default =[] 
        )

    #creting a new columns to show the round number and the opponent team for the multiselect
    df_shot['hometeam'] = df_shot['hometeam'].str.strip().str.title()
    df_shot['awayteam'] = df_shot['awayteam'].str.strip().str.title()
    df_shot['opponent'] = np.where(df_shot['hometeam'] == selected_team_name, df_shot['awayteam'], df_shot['hometeam'])
    #ordering the df for round number 
    df_shot = df_shot.sort_values(by='Round')
    df_shot['Round_label'] = 'Round ' + df_shot['Round'].astype(str) + ' - ' + df_shot['opponent'].str.title()
    round_list = df_shot['Round_label'].unique().tolist()

    #creating the multiselect for the round filter
    with multisel_col2:
        selected_round = st.multiselect(
            'Select one or more round(empty for all rounds)',
            options = round_list,
            default = []
        )

    #create a copy of the original dataset for the player and round filter
    df_filtered = df_shot.copy()

    if selected_player != []:
        df_filtered  = df_filtered[df_filtered['PLAYER'].isin(selected_player)]

    if selected_round != []:
        df_filtered = df_filtered[df_filtered['Round_label'].isin(selected_round)]

    st.divider()

    #calculating the 6 shot kpi and putting them in a row
    fgm_2 = len(df_filtered[df_filtered['ID_ACTION'] == '2FGM'])
    fga_2 = len(df_filtered[df_filtered['ID_ACTION'] == '2FGA'])
    fgm_3 = len(df_filtered[df_filtered['ID_ACTION'] == '3FGM'])
    fga_3 = len(df_filtered[df_filtered['ID_ACTION'] == '3FGA'])
    total_fg = fgm_2 + fga_2 + fgm_3 + fga_3
    total_fgm = fgm_2 + fgm_3

    points_scored = df_filtered[df_filtered['POINTS'].notnull()]['POINTS'].sum()
    points_scored_noFT = (fgm_2 * 2) + (fgm_3 * 3)

    #putting the 6 shot kpi before the graph

    st.subheader(':orange[Shot KPIs]')

    kpi_col1, kpi_col2, kpi_col3, kpi_col4, kpi_col5, kpi_col6 = st.columns(6)

    with kpi_col1:
        st.metric(
            label = '2-pointers FGM',
            value = fgm_2,
            help = 'Total field goal made from two-point range'
        )    

    with kpi_col2:
        st.metric(
            label = '3-pointers FGM',
            value = fgm_3,
            help = 'Total field goal made from three-point range'
        )

    with kpi_col3:
        st.metric(
            label = '3-pointers FG%',
            value = f'{(fgm_3 / (fga_3+fgm_3) * 100):.1f}%' if (fga_3+fgm_3) != 0 else '0.0%',
            help = 'Three-point field goal percentage'
        )
      
    with kpi_col4:
        st.metric(
            label = 'Total FG%',
            value = f'{(total_fgm / total_fg * 100):.1f}%' if total_fg != 0 else '0.0%',
            help = 'Total field goal percentage'
        )

    with kpi_col5:
        st.metric(
            label = 'Total Points (without FT)',
            value = points_scored_noFT,
            help = 'Total points scored (without free throws)'
        )

    with kpi_col6: 
        st.metric(
            label = 'Total Points (with FT)',
            value = points_scored,
            help = 'Total points scored (with free throws)'
        )

    #creing a new dataframe without the free throws and with the coordinates not null to plot the shot chart
    df_court = df_filtered[df_filtered['ID_ACTION'].isin(['2FGM', '2FGA', '3FGM', '3FGA'])]
    df_court = df_court[df_court['COORD_X'].notnull() & df_court['COORD_Y'].notnull()]
    df_court['Description'] = df_court['Round_label'] + ' - Player: ' + df_court['PLAYER']

    #divide the df_court into two dataframes, one for made shots and one for missed shots
    df_shot_made = df_court[df_court['ID_ACTION'].isin(['2FGM', '3FGM'])]
    df_shot_missed = df_court[df_court['ID_ACTION'].isin(['2FGA', '3FGA'])]

    st.divider()

    #inserting the shot chart and the shot information in two columns
    court_1, info_court = st.columns([1.5,1])
    with court_1: 
        st.subheader(':orange[Shot Chart]')
        fig = plot_shot_chart(df_shot_made, df_shot_missed)
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)

    with info_court:
        st.subheader(':orange[Shot information]')
        #creating a new dataframe to show the shot information in a table
        df_info = df_court.copy()
        df_info= df_info.rename(columns={'CONSOLE': 'Time'})
        df_info["distanza_m"] = round(((df_info['COORD_X'] ** 2 + df_info['COORD_Y'] ** 2) ** 0.5) / 100, 2)
        df_info['Quarter'] = (df_info['MINUTE']-1) // 10 +1

        #displaying the shot information in a table based on the selected player and round
        if selected_player != [] and selected_round != []:
            st.dataframe(df_info[[ 'ID_ACTION','Quarter', 'Time','distanza_m']], hide_index=True)
        elif selected_round != []:
            st.dataframe(df_info[['PLAYER', 'ID_ACTION','Quarter', 'Time','distanza_m']], hide_index=True)
        elif selected_player != []:
            st.dataframe(df_info[['Round_label', 'ID_ACTION','Time','distanza_m']], hide_index=True)
        else:
            st.dataframe(df_info[['Description', 'ID_ACTION','Time','distanza_m']], hide_index=True)

