# NBA Basketball ML Project

## Problem Definition

**Primary Objective:** Predicting the Most Impactful Player (MIP) of an NBA Match

We define the "most impactful player" as the player whose individual performance most strongly correlates with their team's match outcome. This combines both offensive and defensive contributions, measured through advanced statistical metrics.

### Secondary Analysis
- Exploratory analysis of player performance patterns across seasons (2004-present)
- Temporal trends in game statistics and player contributions
- Clustering of player performance styles

## Dataset
- **Source:** NBA games data from 2004 onwards
- **Granularity:** Individual player contributions per game
- **Scope:** Multiple recent seasons

## Methodology

### 1. Data Exploration & Preprocessing
- Load and clean player-game statistics
- Handle missing values and outliers
- Feature engineering (advanced metrics: +/-, PER, efficiency ratings)
- Temporal analysis across seasons

### 2. Feature Engineering
- Per-game statistics normalization
- Advanced performance metrics
- Team context features
- Opponent strength indicators

### 3. Model Development
- Classification model to identify MIP for each match
- Baseline models and performance comparisons
- Cross-validation strategy across seasons

### 4. Evaluation & Visualization
- Confusion matrices and classification metrics
- Feature importance analysis
- Performance trends over time
- Player impact distribution analysis

## Results & Insights
*(To be updated with analysis results)*

## References
- NBA official statistics
- Advanced metrics documentation


This problem gives a bonus score of +1.

A dataset contains information about NBA games from several recent seasons (from 2004 on), at the level of the single player contribution to each game.

Different learning problems can be settled with this dataset. Some problem examples are:

    predicting the outcome of a season
    predicting the outcome of a match
    predicting some statistics of a player in a match
    predicting the most impactful player of a match
    grouping matches or players according to some interesting criterion

Focus on (at least) one specific problem and present a thorough and solid analysis (visualization tools are welcome both in exploration and communication of your results and reflections). Note that the problems in the short list above are just a suggestion and are described very briefly: the student is required to consider a problem (that has to be sound!) and to exactly define it.