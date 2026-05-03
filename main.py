# app.py

from tkinter import *
from tkinter import messagebox
from urllib import response

from myapi import API
from mydb import Database



class NLPApp:

    def __init__(self):

        # create db object
        self.dbo = Database()
        self.apio= API()


        # login gui
        self.root =Tk()
        self.root.title("NLP App")
        self.root.geometry("500x500")
        self.root.resizable(width=0, height=0)
        self.root.configure(bg="#1f3a3d")

        # login_gui is method call
        self.login_gui()

        self.root.mainloop()


    def login_gui(self):
        self.clear()

        heading = Label(self.root, text="Welcome to NLP App", bg="#753a71")
        heading.pack()
        heading.configure(font=("Arial", 25, "bold"))

        label1= Label(self.root, text="Enter your Email", bg="#753a71")
        label1.pack(pady=(10, 10))

        self.email_input = Entry(self.root, bd=5, bg="#753a71", width=50)
        self.email_input.pack(pady=(10,10))

        label2= Label(self.root, text="Enter your password", bg="#753a71")
        label2.pack(pady=(10, 10))

        self.password_input = Entry(self.root, bd=5, bg="#753a71", width=50)
        self.password_input.pack(pady=(10, 10))

        login_btn= Button(self.root, text="login", width=40, bg="#753a71",height=2, command=self.perform_login)
        login_btn.pack(pady=(10, 10))
        login_btn.pack(pady=(10, 10))

        label3= Label(self.root, text="Not a Member?", bg="#753a71")
        label3.pack(pady=(10, 10))


        redirect_btn= Button(self.root, text="Register Now",command=self.register_gui )
        redirect_btn.pack(pady=(10, 10))


       # register function
    def register_gui(self):
        # clear gui
        self.clear()

        #new page gui
        heading = Label(self.root, text="Welcome to NLP Register Page", bg="#753a71")
        heading.pack()
        heading.configure(font=("Arial", 25, "bold"))

        label11 = Label(self.root, text="Enter your Name", bg="#753a71")
        label11.pack(pady=(5, 10), ipady=4)

        self.name_input = Entry(self.root, bd=5, bg="#753a71", width=50)
        self.name_input.pack(pady=(5, 10), ipady=4)

        label21 = Label(self.root, text="Enter your Email", bg="#753a71")
        label21.pack(pady=(10, 10))

        self.email_input = Entry(self.root, bd=5, bg="#753a71", width=50)
        self.email_input.pack(pady=(10, 10))

        label31 = Label(self.root, text="Enter your password", bg="#753a71")
        label31.pack(pady=(10, 10))

        self.password_input = Entry(self.root, bd=5, bg="#753a71", width=50)
        self.password_input.pack(pady=(10, 10), ipady=4)

        register_btn = Button(self.root, text="Register", width=40, bg="#753a71", height=2, command=self.perform_registration)
        register_btn.pack(pady=(10, 10))

        label41 = Label(self.root, text="Already a Member?", bg="#753a71")
        label41.pack(pady=(10, 10))

        redirect_btn = Button(self.root, text="Login Now", command=self.login_gui)
        redirect_btn.pack(pady=(10, 10))




      #utility function
    def clear(self):
        #clear gui everytime
       for i in self.root.pack_slaves():
           i.destroy()
    def perform_registration(self):
        # fetch data from the gui
        name = self.name_input.get()
        email = self.email_input.get()
        password = self.password_input.get()

        response = self.dbo.add_data(name, email, password)

        if response:
            messagebox.showinfo('Success', 'Registration successful. You can login now')
        else:
            messagebox.showerror('Error', 'Email already exists')
    def perform_login(self):
        email = self.email_input.get()
        password = self.password_input.get()

        response= self.dbo.search(email, password)
        if response:
            messagebox.showinfo('Success', 'Login successful. You can login now')
            self.home_gui()
        else:
            messagebox.showerror('Error', 'Email does not exist')

    def home_gui(self):
        self.clear()
        heading = Label(self.root, text="Welcome to NLP Register Page", bg="#753a71")
        heading.pack()
        heading.configure(font=("Arial", 25, "bold"))
        sentiment_btn = Button(self.root, text="Sentiment Analysis", width=45, bg="#34495E", height=3, fg='white',
                              command=self.sentiment_gui)
        sentiment_btn.pack(pady=(10, 10))

        ner_btn = Button(self.root, text="Named Entity Recognition", width=45, bg="#753a71", height=3, fg='white',
                              command=self.ner_gui)
        ner_btn.pack(pady=(10, 10))

        emotion_btn = Button(self.root, text="Emotion Prediction", width=45, bg="#753a81", height=3, fg='white',
                              command=self.emotion_gui)
        emotion_btn.pack(pady=(10, 10))

        logout_btn = Button(self.root, text="Login Out", command=self.login_gui)
        logout_btn.pack(pady=(10, 10))

    def sentiment_gui(self):
        self.clear()
        heading = Label(self.root, text="Welcome to NLP Register Page", bg="#753a71")
        heading.pack(pady=(30, 30))
        heading.configure(font=("Arial", 25, "bold"))

        heading2 = Label(self.root, text="Sentiment Analysis", bg="#753a71")
        heading2.pack(pady=(10, 20))
        heading2.configure(font=("Arial", 20))

        self.label1 = Label(self.root, text="Enter the Text", bg="#753a71")
        self.label1.pack(pady=(10, 10))

        self.sentiment_input = Entry(self.root, bd=5, bg="#753a71", width=50)
        self.sentiment_input.pack(pady=(10, 10), ipady=4)

        sentiment_btn = Button(self.root, text="Analyze Sentiment", command=self.do_sentiment_analysis)
        sentiment_btn.pack(pady=(10, 10))

        self.sentiment_result = Label(self.root, text="        ", bg="#753a71", fg="white")
        self.sentiment_result.pack(pady=(10, 10))
        self.sentiment_result.configure(font=("Arial", 15))


        goback_btn = Button(self.root, text="Go Back", command=self.home_gui)
        goback_btn.pack(pady=(10, 10))


    def do_sentiment_analysis(self):

        text = self.sentiment_input.get()
        polarity, subjectivity = self.apio.sentiment(text)

        # Convert polarity into meaningful label
        if polarity > 0:
            sentiment_label = "Positive 😊"
        elif polarity < 0:
            sentiment_label = "Negative 😞"
        else:
            sentiment_label = "Neutral 😐"

        output = (
            f"Sentiment: {sentiment_label}\n"
            f"Polarity Score: {polarity:.2f}\n"
            f"Subjectivity: {subjectivity:.2f}"
        )

        self.sentiment_result.configure(text=output)

    def ner_gui(self):
        self.clear()

        heading = Label(self.root, text="Welcome to NLP Register Page", bg="#753a71")
        heading.pack(pady=(30, 30))
        heading.configure(font=("Arial", 25, "bold"))

        heading2 = Label(self.root, text="Named Entity Recognition", bg="#753a71")
        heading2.pack(pady=(10, 20))
        heading2.configure(font=("Arial", 20))

        self.label11 = Label(self.root, text="Enter the Text", bg="#753a71")
        self.label11.pack(pady=(10, 10))

        self.ner_input = Entry(self.root, bd=5, bg="#753a71", width=50)
        self.ner_input.pack(pady=(10, 10), ipady=4)

        ner_btn = Button(self.root, text="Analyze", command=self.do_ner_analysis)
        ner_btn.pack(pady=(10, 10))

        self.ner_result = Label(self.root, text="        ", bg="#753a71", fg="white")
        self.ner_result.pack(pady=(10, 10))
        self.ner_result.configure(font=("Arial", 15))

        goback_btn = Button(self.root, text="Go Back", command=self.home_gui)
        goback_btn.pack(pady=(10, 10))

    def do_ner_analysis(self):
        text = self.ner_input.get()
        result= self.apio.ner(text)
        self.ner_result.configure(text=result)

        if not result:
            self.ner_result.configure(text="No entities found")
            return

        formatted = "\n".join([f"{ent} → {label}" for ent, label in result])

        self.ner_result.configure(text=formatted)


    def emotion_gui(self):
        self.clear()

        heading = Label(self.root, text="Welcome to NLP Register Page", bg="#753a71")
        heading.pack(pady=(30, 30))
        heading.configure(font=("Arial", 25, "bold"))

        heading2 = Label(self.root, text="Emotion Prediction", bg="#753a71")
        heading2.pack(pady=(10, 20))
        heading2.configure(font=("Arial", 20))

        self.label111 = Label(self.root, text="Enter the Text", bg="#753a71")
        self.label111.pack(pady=(10, 10))

        self.emotion_input = Entry(self.root, bd=5, bg="#753a71", width=50)
        self.emotion_input.pack(pady=(10, 10), ipady=4)
        emotion_btn = Button(self.root, text="Emotion Prediction", command=self.do_emotion_prediction)
        emotion_btn.pack(pady=(10, 10))

        self.emotion_result = Label(self.root, text="        ", bg="#753a71", fg="white")
        self.emotion_result.pack(pady=(10, 10))
        self.emotion_result.configure(font=("Arial", 15))

        goback_btn = Button(self.root, text="Go Back", command=self.home_gui)
        goback_btn.pack(pady=(10, 10))

    def do_emotion_prediction(self):
        text = self.emotion_input.get()

        result = self.apio.emotion_prediction(text)

        # Get highest emotion
        top_emotion = max(result, key=result.get)
        score = result[top_emotion]

        output = f"Emotion: {top_emotion} ({score:.2f})"
        self.emotion_result.config(text=output)


nlpapp= NLPApp()