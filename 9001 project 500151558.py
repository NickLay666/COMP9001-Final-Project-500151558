#!/usr/bin/env python
# coding: utf-8

# In[1]:


import os
import shutil

target_dir = target_dir = input("Please enter the full path of the folder you want to organize: ")

def organize_test(target_path):
    mapping = {
        'Documents': ['.pdf', '.txt', '.docx'],
        'Images': ['.jpg', '.png'],
        'Data': ['.csv', '.xlsx', '.xls']
    }
    
    try:
        files = os.listdir(target_path)
        
        for file in files:
            file_path = os.path.join(target_path, file)
            if os.path.isfile(file_path):
                ext = os.path.splitext(file)[1].lower()
                
                moved = False
                for folder_name, extensions in mapping.items():
                    if ext in extensions:
                        dest_folder = os.path.join(target_path, folder_name)
                        os.makedirs(dest_folder, exist_ok=True)
                        shutil.move(file_path, os.path.join(dest_folder, file))
                        print(f"Successfully moved: {file} -> {folder_name}")
                        moved = True
                        break
                
                if not moved:
                    print(f"Skipped unknown file type: {file}")
                    
    except Exception as e:
        print(f"Error occurred: {e}")

organize_test(target_dir)


# In[ ]:




