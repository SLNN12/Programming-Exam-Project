# Euroleague Analytics Dashboard

An interactive Streamlit web app built to explore Euroleague team, player, and shot data across seasons 2022 through 2026. I created this project for my university programming exam to combine basketball with the data analysis and machine learning tools covered in my Data Science studies.

Live app: [https://slnn12-euroleague-programming-project.streamlit.app](https://slnn12-euroleague-programming-project.streamlit.app)

## Features

The app is divided into four sections accessible from the sidebar:

### 1. Project Overview
A general look at the selected season (`2022` to `2026`), with an optional filter to focus on one or more teams. It shows team crests, four summary counters (teams, games, players, and total three-pointers made), and an interactive round-by-round standings chart.

### 2. Team Analysis
Team-level stats combining traditional, advanced, and opponent data (both accumulated and per game):
- Win-loss record from the latest played round of the season.
- Nine KPI cards with league rankings (highlighted in green for the top 5 and red for the bottom 5), including Offensive Rating, Defensive Rating (using the standard FIBA possessions formula), and a custom Hustle Index: `(steals + blocks + offensive rebounds + fouls drawn) / games played`.
- Offensive and defensive radar charts comparing the selected team against the league average or any other team. Values are scaled from 15 to 100 for readability (and inverted where lower is better, such as turnovers and opponent shooting percentages), while hovering shows the original numbers.

### 3. Player Analysis
Individual player stats across four modes: per game, accumulated, per 40 minutes (`PerMinute`), and per 100 possessions. You can filter by team and pick a player (the selection stays active when switching filters):
- Player photo, age, current team, logo, and a donut chart showing how scoring is split between two-pointers, three-pointers, and free throws.
- Player archetype predicted by an unsupervised clustering model.
- Nine KPI cards, including combined steals and blocks (*Stocks*), eFG%, and PIR.
- A comparison scatter plot with five presets (scoring efficiency, volume vs. productivity, minutes vs. points, points vs. assists, and defensive profile), highlighting the selected player against teammates or the rest of the league.

### 4. Shot Data
An interactive FIBA half-court shot chart filtered by season and team, with optional filters for players and rounds:
- Six shooting KPIs (2-pointers made, 3-pointers made, 3PT%, total FG%, and points with and without free throws).
- Made shots (green circles) and missed shots (red crosses) plotted with `mplbasketball` over a parquet court background (`court_parquet.jpeg`). Raw coordinates from the API are converted from centimeters to meters and shifted to match the court layout (`x / 100`, `y / 100 - 12.425`).
- A scrollable table next to the court showing shot type, clock time, distance from the basket in meters, and context details (player, round, or quarter) depending on the selected filters.

## Player Clustering

In `player_type_ml.py`, players from the 2022–2026 seasons are grouped into four archetypes using an unsupervised pipeline:

1. **Filtering:** Players with 4 or fewer games played are excluded to avoid small-sample noise and are shown as `Not enough data` in the app.
2. **Feature selection and scaling:** Nine per-game and rate metrics are used (`assists`, `turnoversRatio`, `assistsRatio`, `reboundsPercentage`, `blocks`, `steals`, `pointsFromThreePointersPercentage`, `freeThrowsRate`, and `pointsScored`). Features are scaled with `RobustScaler` to reduce the impact of outliers, and `pointsScored` is multiplied by `1.3` to separate high-volume scorers from playmakers and 3-and-D players more clearly.
3. **Dimensionality reduction and clustering:** `PCA` reduces the data to 3 components, followed by `KMeans` (`n_clusters=4`, `random_state=12`, `n_init=20`).
4. **Archetype labels:** Labels are assigned dynamically based on the standardized cluster averages rather than fixed cluster numbers:
   - **Rim protector:** highest combined rebounding percentage and blocks.
   - **Playmaker:** highest assists and assist ratio (with a small penalty for rebounding).
   - **Scorer:** highest points scored and free throw rate among the remaining clusters.
   - **3 and D:** the remaining cluster.

Clustering runs across all available seasons, and the app then filters the result to the season currently selected.

## Project Structure

```text
.
├── app.py                # Main entry point, page config, and sidebar navigation
├── data_loader.py        # Euroleague API calls and Streamlit caching
├── intro.py              # Project Overview section
├── teams.py              # Team Analysis section (KPIs, Hustle Index, radar charts)
├── players.py            # Player Analysis section (stats, donut chart, scatter presets)
├── player_type_ml.py     # Scaling, PCA, and K-Means clustering pipeline
├── shooters.py           # Shot Data section (half-court plot and shot table)
├── court_parquet.jpeg    # Court background image for the shot chart
└── requirements.txt      # Python dependencies
```

## How to Run Locally

You will need **Python 3.12** (recommended so all packages, including `pyarrow<20.0.0`, install smoothly without compatibility issues) and an internet connection to fetch Euroleague data.

1. Download the project by cloning this repository (or downloading it as a ZIP directly from GitHub):
   ```bash
    git clone https://github.com/SLNN12/Programming-Exam-Project.git
    cd Programming-Exam-Project
   ```

2. Install the required libraries:
   ```bash
   pip install -r requirements.txt
   ```

3. Launch the app:
   ```bash
   streamlit run app.py
   ```

## Notes and Known Limitations

- **Loading times:** Because all stats are pulled live from the Euroleague API, loading a season or a team's shot data for the first time can take a few seconds. Data is cached with `@st.cache_data`, so moving between filters after the first load is much faster.
- **API data quirks:** The shot chart plots the exact coordinates provided by the Euroleague API. Occasionally, a shot officially scored as a 2-pointer may appear slightly behind the three-point arc, or plays without recorded coordinates (such as some buzzer-beaters) may not show up in the shot data feed.

## Main Libraries

- **Data source:** [`euroleague-api`](https://pypi.org/project/euroleague-api/)
- **App and charts:** `streamlit`, `plotly`, `matplotlib`, [`mplbasketball`]((https://github.com/ml-sports/mplbasketball)
- **Data & ML:** Pandas, NumPy, scikit-learn)
- **Data processing and ML:** `pandas`, `numpy`, `scikit-learn`