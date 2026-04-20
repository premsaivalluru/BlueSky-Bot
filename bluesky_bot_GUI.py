from atproto import Client, models
from atproto.exceptions import AtProtocolError
import sys
from time import sleep
import tkinter as tk
from tkinter import filedialog, messagebox

class BlueSkyBot:
    def __init__(self,root):
        self.root = root
        self.client = None
        self.setup_ui()

    def setup_ui(self):
        self.root.title("Blue Sky Bot")
        self.root. geometry("400x400")

        self.title_label = tk.Label(self.root,text = "BLUE SKY BOT",font = ("Arial",18),fg = "blue")
        self.title_label.grid(row=0,column=1,columnspan=2,padx=10,pady=5)

        self.handle_label = tk.Label(self.root,text = "Enter Handle:",font = ("Helevitica",14))
        self.handle_label.grid(row=1,column=0,sticky="w",padx=10,pady=5)

        self.handle_entry = tk.Entry(self.root)
        self.handle_entry.grid(row=1,column=1,padx=10,pady=5)

        self.password_label = tk.Label(self.root,text = "Enter Password:",font = ("Helvitica",14))
        self.password_label.grid(row=2,column=0,sticky="w",pady=5,padx=10)

        self.password_entry = tk.Entry(self.root,show = "*")
        self.password_entry.grid(row=2,column=1,padx=10,pady=5)

        self.login_button = tk.Button(self.root,text="Login",command=self.login_user)
        self.login_button.grid(row=3,column=1,padx=10,pady=5)

        self.login = tk.Label(self.root,text="Login Result:",font=("Helvetica",14))
        self.login.grid(row=4, column=0,padx=10,pady=5,sticky="w")

        self.login_result = tk.Label(self.root,text = "",font=("Helevitica",14))
        self.login_result.grid(row=4,column=1,columnspan=2,padx=10,pady=5)
 
    def login_user(self):
        handle = str(self.handle_entry.get())
        password = str(self.password_entry.get())
        if handle.startswith('@'):
                handle = handle.lstrip('@')
        try:
            self.client = Client()
            self.client.login(handle,password)
            self.login_result.config(text="Successfull")
        except AtProtocolError as e:
            self.login_result.config(text="Unsuccessfull")
        if self.login_result.cget("text") == "Unsuccessfull":
            self.root.after(2000,self.root.destroy)
        else:
            self.button_frame = tk.Frame(self.root)
            self.button_frame.grid(row=5,column=0,padx=10,pady=5,columnspan=3,sticky="w")

            self.profile_info = tk.Button(self.button_frame,text = "Profile Info",command=self.get_profile_details)
            self.profile_info.grid(row=0,column=0,padx=10,pady=5)

            self.create_post = tk.Button(self.button_frame,text = "Create Post",command=self.create_post)
            self.create_post.grid(row=0,column=1,padx=10,pady=5)

            self.get_feed_info = tk.Button(self.button_frame,text = "Feed Info",command=self.get_feed_info)
            self.get_feed_info.grid(row=0,column=2,padx=10,pady=5)

            self.follow_unfollow = tk.Button(self.button_frame,text = "Follow/Unfollow User",command=self.follow_or_unfollow)
            self.follow_unfollow.grid(row=1,column=0,padx=10,pady=5)

            self.exit_button = tk.Button(self.button_frame,text = "Exit",command=self.root.destroy)
            self.exit_button.grid(row=1,column=1,padx=10,pady=5)           

    def get_profile_details(self):
        self.profile_window = tk.Toplevel(self.root)
        self.profile_window.title("Profile Details")
        self.profile_window.geometry("800x600")

        handle_label1 = tk.Label(self.profile_window,text="Enter handle to view:",font=("Helvetica",14))
        handle_label1.grid(row=0,column=0,sticky="w",padx=10,pady=5)

        handle_entry1 = tk.Entry(self.profile_window)
        handle_entry1.grid(row=0,column=1,padx=10,pady=5)
        
        def profile_details():
            try:
                handle = handle_entry1.get()
                if handle.startswith('@'):
                    handle = handle.lstrip('@')
                if handle_entry1.get() == None:
                    handle = self.client.me.handle
                profile = self.client.get_profile(handle)

                profile_frame = tk.Frame(self.profile_window)
                profile_frame.grid(row=2,column=1,padx=10,pady=5)
                
                name_label = tk.Label(profile_frame,text=f"Name: {profile.display_name}",font = ("Helvetica",14))
                name_label.pack(anchor="w",fill="x",padx=10,pady=5)

                did_label = tk.Label(profile_frame,text=f"DID: {profile.did}",font = ("Helvetica",14))
                did_label.pack(anchor="w",fill="x",padx=10,pady=5)

                handler_label = tk.Label(profile_frame,text=f"Handle: {profile.handle}",font = ("Helvetica",14))
                handler_label.pack(anchor="w",fill="x",padx=10,pady=5)

                description_label = tk.Label(profile_frame,text=f"Description: {profile.description}",font = ("Helvetica",14))
                description_label.pack(anchor="w",fill="x",padx=10,pady=5)

                followers_count = tk.Label(profile_frame,text=f"Followers Count: {profile.followers_count}",font = ("Helvetica",14))
                followers_count.pack(anchor="w",fill="x",padx=10,pady=5)

                following_count = tk.Label(profile_frame,text=f"Following Count: {profile.follows_count}",font = ("Helvetica",14))
                following_count.pack(anchor="w",fill="x",padx=10,pady=5)

                post_count = tk.Label(profile_frame,text=f"Post Count: {profile.posts_count}",font = ("Helvetica",14))
                post_count.pack(anchor="w",fill="x",padx=10,pady=5)

                result_label1 = tk.Label(profile_frame,text="Profile Details Fetched Successfully.......",font = ("Helvetica",14))
                result_label1.pack(padx=10,pady=5)
            except AtProtocolError as e:
                result_label1.config(text=f"Failed to fetch deatils...Error: {e}")

        profile_button = tk.Button(self.profile_window,text="View Profile",command=profile_details)
        profile_button.grid(row=1,column=1,padx=10,pady=5)

        
    def create_post(self):
            post_window = tk.Toplevel(self.root)
            post_window.title("Create Post")
            post_window.geometry("600x400")

            def update_upload_form():
                val = radio_var.get()
                for widget in upload_frame.winfo_children():
                    widget.destroy()

                if val == '1':
                    # Show text post input
                    text_label = tk.Label(upload_frame, text="Enter text to post: ", font=("Helvetica", 14))
                    text_label.grid(row=0, column=0, padx=10, pady=5, sticky="w")

                    text_entry = tk.Entry(upload_frame)
                    text_entry.grid(row=0, column=1, padx=10, pady=5)

                    result_label2 = tk.Label(upload_frame, text="", font=("Helvetica", 14))
                    result_label2.grid(row=1, column=0, columnspan=2, padx=10, pady=5)

                    def submit_text_post():
                        try:
                            self.client.send_post(text=text_entry.get())
                            result_label2.config(text="Text posted successfully")
                        except AtProtocolError as e:
                            result_label2.config(text=f"Can't upload post... Error: {e}")

                    submit_button = tk.Button(upload_frame, text="Post", command=submit_text_post)
                    submit_button.grid(row=2, column=1, padx=10, pady=5)

                elif val == '2':
                # Show image post input
                    for widget in upload_frame.winfo_children():
                        widget.destroy()
                    image_label = tk.Label(upload_frame,text="Select image path: ",font = ("Helvetica",14))
                    image_label.grid(row=0,column=0,sticky="w",padx=10,pady=5)

                    open_file_button = tk.Button(upload_frame,text = "Select File",command = self.open_file)
                    open_file_button.grid(row=0,column=1,padx=10,pady=5)
                        
                    image_text = tk.Label(upload_frame,text= "Enter your text for image post: ",font =("Helvetica",14))
                    image_text.grid(row=1,column=0,padx=10,pady=5,sticky="w")

                    image_text_entry = tk.Entry(upload_frame)
                    image_text_entry.grid(row=1,column=1,padx=10,pady=5)

                    alt_text = tk.Label(upload_frame,text="Enter alternative text(alt_text): ",font=("Helvetica",14))
                    alt_text.grid(row=2,column=0,padx=10,pady=5,sticky="w")

                    alt_text_entry = tk.Entry(upload_frame)
                    alt_text_entry.grid(row=2,column=1,padx=10,pady=5)

                    result_Label = tk.Label(upload_frame,text="",font=("Helvetica",14))
                    result_Label.grid(row=4,column=1,padx=10,pady=5,columnspan=2)
                    
                    def submit_image_post():
                        try:
                            with open(rf"{self.selected_file_path}","rb") as file:
                                image_data = file.read()
                            uploaded_image = self.client.upload_blob(image_data)
                            self.client.send_post(
                                text = str(image_text_entry.get()),
                                embed = models.AppBskyEmbedImages.Main(
                                    images = [models.AppBskyEmbedImages.Image(
                                        alt = str(alt_text_entry.get()),
                                        image = uploaded_image.blob
                                    )]
                                )
                            )
                            result_Label.config(text="Post Uploaded Successfully......\n")
                        except FileNotFoundError:
                            result_Label.config(text="File not found!!!!\n")
                        except AtProtocolError as e:
                            result_Label.config(text=f"Can't upload post....Error: {e}")
                    submit_button = tk.Button(upload_frame, text="Post", command=submit_image_post)
                    submit_button.grid(row=3, column=1, padx=10, pady=5)
        
            label = tk.Label(post_window,text="Choose the type of upload: ",font = ("Helvetica",14))
            label.grid(row=0,column=0,padx=10,pady=5)

            radio_var = tk.StringVar(value='1')
            radio_button1 = tk.Radiobutton(post_window,text="Post with text",variable=radio_var,value='1',command=update_upload_form)
            radio_button1.grid(row=1,column=1,padx=10,pady=5)
            
            radio_button2 = tk.Radiobutton(post_window,text="Post with image",variable=radio_var,value='2',command=update_upload_form)
            radio_button2.grid(row=2,column=1,padx=10,pady=5)

            upload_frame = tk.Frame(post_window)
            upload_frame.grid(row=3,column=0,columnspan=3,padx=10,pady=5)

            update_upload_form()            
                        
    def open_file(self):
        file_path = filedialog.askopenfilename(
            title = "Select a file",
            filetypes = [("PNG's","*.png"),("JPG's","*.jpg"),("All files", "*.*")]
            )
        if file_path:
            self.selected_file_path = file_path
        
    def find_follow_uri(self,target_did):
        cursor = None
        while True:
            follows = self.client.get_follows(actor = self.client.me.did,cursor = cursor)
            for follow in follows.follows:
                if target_did == follow.did:
                    return follow.viewer.following
            cursor = follows.cursor
            if not cursor:
                break
        return None

    def follow_or_unfollow(self):
        follow_unfollow_window = tk.Toplevel(self.root)
        follow_unfollow_window.title("Follow or Unfollow User")
        follow_unfollow_window.geometry("500x250")

        handler = tk.Label(follow_unfollow_window,text="Enter user's handle to follow/unfollow:",font=("Helvetica",14))
        handler.grid(row=0,column=0,sticky="w",padx=10,pady=5)

        handler_entry = tk.Entry(follow_unfollow_window)
        handler_entry.grid(row=0,column=1,padx=10,pady=5)
        
        choice_label = tk.Label(follow_unfollow_window,text="Choose the option: ",font=("Helvetica",14))
        choice_label.grid(row=1,column=0,sticky="w",padx=10,pady=5)

        radio_var = tk.StringVar(value = '1')
        radio_button1 = tk.Radiobutton(follow_unfollow_window,variable = radio_var,text = "Follow",value = '1')
        radio_button1.grid(row=2,column=0,padx=10,pady=5,sticky="w")

        radio_button2 = tk.Radiobutton(follow_unfollow_window,variable = radio_var,text = "Unfollow",value = '2')
        radio_button2.grid(row=3,column=0,padx=10,pady=5,sticky="w")

        Result_label = tk.Label(follow_unfollow_window,text="",font=("Helvetica",14))
        Result_label.grid(row=5,column=0,padx=10,pady=5)

       
        def perform_action():
            handler = str(handler_entry.get()).strip()
            if not handler:
                Result_label.config(text="Please enter valid handle!")
                return
            
            if handler.startswith('@'):
                handler = handler.lstrip('@')
            try:
                target_did = self.client.resolve_handle(handler).did
                if target_did == self.client.me.did:
                    Result_label.config(text=f"You can't follow/unfollow yourself!!!\n")
                    return
    
                profile = self.client.get_profile(handler)
            except AtProtocolError as e:
                Result_label.config(text="Invalid handle or error resolving handle.")
                return
            
            val = radio_var.get()
            if val == '1':
                try:
                    if self.find_follow_uri(target_did):
                        Result_label.config(text=f"You are already following {profile.display_name}")
                    else:
                        self.client.follow(target_did)
                        Result_label.config(text=f"{profile.display_name} followed successfully\n")
                except AtProtocolError as e:
                    Result_label.config(text="Unable to follow. Check handle!!\n")
            else:
                try:
                    follow_uri = self.find_follow_uri(target_did)
                    if follow_uri:
                        self.client.delete_follow(follow_uri)
                        Result_label.config(text=f"Unfollowed {profile.display_name} successfully....")
                    else:
                        Result_label.config(text=f"You are not following {profile.display_name}")
                except AtProtocolError as e:
                    Result_label.config(text=f"Follower not found!!!!")

        submit_button = tk.Button(follow_unfollow_window,text="Submit",command=perform_action)
        submit_button.grid(row=4,column=0,padx=10,pady=5)
            
    def get_feed_info(self):
        feed_window = tk.Toplevel(self.root)
        feed_window.title("Get Feed from Timeline")
        feed_window.geometry("400x400")
        feed_window.rowconfigure(1, weight=1)
        feed_window.columnconfigure(1, weight=1)

        
        posts = tk.Label(feed_window,text="Enter no. of posts: ",font = ("Helvetica",14))
        posts.grid(row=0,column=0,sticky="w",padx=10,pady=5)

        post_entry =tk.Entry(feed_window)
        post_entry.grid(row=0,column=1,padx=10,pady=5)

        text_frame = tk.Frame(feed_window)
        text_frame.grid(row=1,column=0,padx=10,pady=5,columnspan=3)

        text_area = tk.Text(text_frame,wrap="word")
        text_scrollbar = tk.Scrollbar(text_frame,command=text_area.yview)
        text_area.configure(yscrollcommand = text_scrollbar.set)

        text_area.grid(row=0, column=0, sticky="nsew")
        text_scrollbar.grid(row=0, column=1, sticky="ns")

        text_frame.columnconfigure(0, weight=1)
        text_frame.rowconfigure(0, weight=1)

        def fetch_feed():
            try:
                post_num = int(post_entry.get())
            except ValueError:
                messagebox.showerror("Invalid Input. Please enter a valid number")
            try:
                feed = self.client.get_timeline(limit = post_num, algorithm = "reverse-chronological")
                text_area.delete("1.0",tk.END)
                for item in feed.feed:
                    text_area.insert(tk.END,f"Author: {item.post.author.handle}\n")
                    text_area.insert(tk.END,f"URI: {item.post.uri}\n")
                    text_area.insert(tk.END,f"Content: {item.post.record.text[:100]}\n")
                    text_area.update()
                    sleep(1)
            except AtProtocolError as e:
                messagebox.showerror("Error", f"Can't get feed.\nError: {e}")

        fetch_button = tk.Button(feed_window,text="Fetch Feed",command=fetch_feed)
        fetch_button.grid(row=2,column=1,padx=10,pady=5)

if __name__ == "__main__":
    root = tk.Tk()
    bot = BlueSkyBot(root)
    root.mainloop()

