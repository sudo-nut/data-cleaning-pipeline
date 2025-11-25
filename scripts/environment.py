import os


os.environ['KAGGLE_USERNAME'] = "musje"
os.environ['KAGGLE_KEY'] = "KGAT_a139b58959793bcf105c8b175d63e271"

os.system("kaggle datasets download -d wardabilal/spotify-global-music-dataset-20092025 -p ../data --unzip")
