from pathlib import Path
from api_client import get_posts
from notepad_workflow import open_notepad_via_icon, type_in_notepad, save_file, close_notepad, close_notepad_botcity
from desktop_utils import wait, take_desktop_screenshot,  check_failsafe

####
def main():
    posts = get_posts(10)
    if not posts:
        print("No posts retrieved. Exiting.")
        return
    
    base_dir = Path.home() / "Desktop" / "tjm-project"


    for post in posts:
        print(f"Processing post {post['id']}")
        take_desktop_screenshot(tag=f"post_{post['id']}_before")
       
        check_failsafe()

        try:
            open_notepad_via_icon()
        except RuntimeError as ex:
            print(f"Failed to open Notepad via icon: {ex}")
            continue
        
        check_failsafe()

        content = f"Title: {post['title']}\n\n{post['body']}"
        type_in_notepad(content)

        filename = f"post_{post['id']}.txt"
        save_file(filename, base_dir)

        close_notepad_botcity()
        #close_notepad()
        wait(1)


if __name__ == "__main__":
    main()
