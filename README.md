# TJM Desktop Automation Bot

This project automates the process of opening Notepad, writing content retrieved from an API, saving each post to a file, and closing Notepad.  
It uses **BotCity**, **PyAutoGUI**, and **image template matching** to visually control the Windows desktop.


## How the Automation Works

For each post retrieved from the API:

1. Takes a fresh screenshot of the desktop  
2. Locates the Notepad desktop icon using template matching  
3. Opens Notepad by double-clicking the icon  
4. Clears any existing text inside the Notepad window  
5. Types the formatted post
6. Saves the file using **Save As**, ensuring a unique filename  
7. If the file already exists, detects the overwrite popup and clicks **Yes**  
8. Closes Notepad using the template of the close button  
9. Repeats for all posts  
10. Allows emergency stop when moving the mouse to the **top-right corner**

---

##  Features

- Fully automated visual desktop interaction  
- Template-based icon detection and clicking  
- Auto-clearing Notepad content before each write  
- Automatic handling of “overwrite file” popups  
- Safe exit by moving the mouse to the top-right corner  
- Per-post desktop screenshots for debugging or logging  
- Saves output files into: Desktop/tjm-project/


## configuration
 - Run the script using: uv run src/main.py 