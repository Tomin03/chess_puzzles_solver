import pandas as pd

input_file = "lichess_db_puzzle.csv"
output_file = "ready_data.csv"

print("Rozpoczynam przeszukiwanie pliku lichess_db_puzzle.csv...")

chunks = pd.read_csv(input_file, chunksize=100000)
extracted_puzzles = []
total_found = 0

for chunk in chunks:
    condition = chunk['Themes'].str.contains('mateIn2', na=False)
    filtered_chunk = chunk[condition]
    
    extracted_puzzles.append(filtered_chunk)
    total_found += len(filtered_chunk)
    
    print(f"Znaleziono do tej pory: {total_found} zadań...")
    
    if total_found >= 5000:
        break

final_df = pd.concat(extracted_puzzles).head(5000)

final_df.to_csv(output_file, index=False)

print(f"Sukces! Zapisano {len(final_df)} zadań do pliku: {output_file}")