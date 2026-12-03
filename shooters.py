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

    #creating lists for round and players for the multiselect
    df_team_shots['PLAYER'] = df_team_shots['PLAYER'].str.strip()
    player_list = sorted(df_team_shots['PLAYER'].unique())

    round_list = sorted(df_team_shots['Round'].unique())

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

    df_filtered = df_team_shots.copy()