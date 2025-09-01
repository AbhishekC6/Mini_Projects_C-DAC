import os
import shutil
import argparse

Files_Type = { "Images": [".jpg", ".png", ".jpeg", ".gif"], "Documents": [".pdf", ".docx", ".txt",".xlsx"],"Videos":[".mp4",".mkv",".mov"],"Music":[".mp3",".mav"],"Archives":[".zip",".tar",".gz"],}

def orignize_folder(folder_path):
	for filename in os.listdir(folder_path):
		file_path=os.path.join(folder_path, filename)
		if os.path.isfile(file_path):
			_ , ext=os.path.splitext(filename)
			ext = ext.lower()
			moved = False
			for category, extensions in  Files_Type.items():
				if ext.lower() in extensions:
					category_folder= os.path.join(folder_path, category)
					os.makedirs(category_folder, exist_ok= True)
					shutil.move(file_path,os.path.join(category_folder, filename))
					print(f"Moved {filename} -> {category}/")
					moved =True
					break
			if not moved:
				other_folder = os.path.join(folder_path,"others")
				os.makedirs(other_folder, exist_ok=True)
				shutil.move(file_path,				os.path.join(other_folder,filename))
				print(f"Moved {filename} --> Others/")

if __name__ == "__main__":
	parser = argparse.ArgumentParser(description="Organizer files by type.")
	parser.add_argument("path",help="Path of the folder to organize")
	args= parser.parse_args()

orignize_folder(args.path)
