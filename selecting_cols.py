import pandas as pd

file_path = "ready_data.csv"
df = pd.read_csv(file_path)
selected_columns = ["PuzzleId", "FEN", "Moves", "Rating",]
df_slim = df[selected_columns]
df_slim.to_csv(file_path, index=False)
