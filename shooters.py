import streamlit as st
import pandas as pd
import plotly.express as pt 
import plotly.graph_objects as go
from data_loader import load_gamecodes_numbers, load_shot_data


def display_shot():
    st.write('---')

    header_col1, header_col2 = st.columns(2)

    with header_col1:

        st.subheader(':orange[Select  your preferencies]')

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
            key = r['hometeam'].strip()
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
        df_team_shots = load_shot_data(season, selected_team_code, df_game)

    #eliminate the row with Free Throw Made and fre thrrow attempted
    df_shot = df_team_shots.copy()
    shot_to_count = ['2FGM', '2FGA', '3FGM', '3FGA']
    df_shot = df_shot[df_shot['ID_ACTION'].str.strip().isin(shot_to_count)]

    #creating lists for round and players for the multiselect
    df_shot['PLAYER'] = df_shot['PLAYER'].str.strip()
    player_list = sorted(df_shot['PLAYER'].unique().tolist())

    round_list = sorted(df_shot['Round'].unique().tolist())

    multisel_col1, multisel_col2 = st.columns(2)

    with multisel_col1:
        selected_player = st.multiselect(
            'Select on or more players (empty for the full team)',
            options= player_list,
            default =[] 
        )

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
        df_filtered = df_filtered[df_filtered['Round'].isin(selected_round)]

    st.divider()

    #calculating the 4 shot kpi and putting them in a row
    fgm_2 = len(df_filtered[df_filtered['ID_ACTION'] == '2FGM'])
    fga_2 = len(df_filtered[df_filtered['ID_ACTION'] == '2FGA'])
    fgm_3 = len(df_filtered[df_filtered['ID_ACTION'] == '3FGM'])
    fga_3 = len(df_filtered[df_filtered['ID_ACTION'] == '3FGA'])

    #putting the 4 shot kpi before the graph

    st.subheader(':orange[Shot KPIs]')

    kpi_col1, kpi_col2, kpi_col3, kpi_col4 = st.columns(4)

    with kpi_col1:
        st.metric(
            label = '2FGM',
            value = fgm_2,
            help = 'Total field goal made from two-point range'
        )

    with kpi_col2:
        st.metric(
            label = '2FG%',
            value = f'{(fgm_2 / (fga_2+fgm_2) * 100):.1f}%' if (fga_2+fgm_2) != 0 else 0,
            help = 'Two-point field goal percentage'
        )

    with kpi_col3:
        st.metric(
            label = '3FGM',
            value = fgm_3,
            help = 'Total field goal made from three-point range'
        )

    with kpi_col4:
        st.metric(
            label = '3FG%',
            value = f'{(fgm_3 / (fga_3+fgm_3) * 100):.1f}%' if (fga_3+fgm_3) != 0 else 0,
            help = 'Three-point field goal percentage'
        )