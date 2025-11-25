import kaggle
import os

# Create output folders
os.makedirs("../data", exist_ok=True)

# Download dataset (Spotify Global Music Dataset)
os.system("kaggle datasets download -d wardabilal/spotify-global-music-dataset-20092025 -p ../data --unzip")

print("Dataset downloaded to ../data")
