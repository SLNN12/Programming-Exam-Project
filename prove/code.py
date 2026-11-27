# Separa i nomi uniti da ';' (giocatori trasferiti) e ricava la lista unica dei club
        clean_teams = (
            df_players['player.team.name']
            .dropna()
            .str.split(';')
            .explode()
            .str.strip()
            .unique()
            .tolist()
        )
        team_list = ['All Teams'] + sorted(clean_teams)

        # create a selectbox for team selection
        select_team = st.selectbox(
            'Select Team',
            options=team_list,
            key='player_team_select'
        )

        # filter the dataframe based on the selected team
        if select_team == 'All Teams':
            df_team_players = df_players.copy()
        else:
            df_team_players = df_players[
                df_players['player.team.name'].str.contains(select_team, regex=False, na=False)
            ].copy()