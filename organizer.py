import os
import shutil
TARGET_DIR = os.getcwd()
RULES = {"images":[".jpg",".png",".jpeg",".gif"],"documents":[".pdf",".docx",".txt"],"archives":[".zip",".rar"]}
def organize_files():
    for filename in os.listdir(TARGET_DIR):
        file_path = os.path.join(TARGET_DIR,filename)
        if os.path.isfile(file_path):
            ext = os.path.splitext(filename)[1].lower()

            for folder,extensions in RULES.items():
                if ext in extensions:
                    folder_path = os.path.join(TARGET_DIR,folder)

                    os.makedirs(folder_path,exist_ok=True)

                    shutil.move(file_path,folder_path)

                    print(f"Moved{filename} -> {folder}") 

                    break



if __name__ =="__main__":
    organize_files()