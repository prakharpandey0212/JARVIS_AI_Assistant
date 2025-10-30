import speech_recognition as sr
import webbrowser
import pyttsx3
import musiclibrary
from openai import OpenAI

recognizer=sr.Recognizer()
engine =pyttsx3.init()

def aiprocess(command):
    client=OpenAI(api_key="AIzaSyAO9BkpDQtJ3_MoRDgoBXUApPOoU2VGS57k",
    )
    
    comletion=client.chat.completions.create(
    model="gpt-3.5-turbo",
    meaasage=[
    {"role":"System","content":"you are virtual assistant named jarvis skilled in task like alexa in google"},
    {"role":"user","content":command}
    ]
) 
    return comletion.choice[0].message.content

def speak(text):
    engine.say(text)
    engine.runAndWait()
    
def processcommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif "open chrome" in c.lower():
        webbrowser.open("https://chrome.com")
    elif "open whatsapp" in c.lower():
        webbrowser.open("https://whatsapp.com") 
    elif c.lower().startswith("play"):
        song=c.lower().split(" ")[1]
        link=musiclibrary.music[song] 
        webbrowser.open(link)
    
    else:
        #openai
        output=aiprocess(c)
        pass
        

if __name__=="__main__":
    speak("initiaialising. jaarviss...")
    #listen to wake word
    while True:
        r=sr.Recognizer()
        #recoognising speech using sphinx
        print("recognising.. ")
        try:
            with sr.Microphone() as source:
                print("listening...")
                audio=r.listen(source,timeout=2,phrase_time_limit=1)
            word=r.recognize_google(audio)   
            if(word.lower()=="jarvis"):
                speak("yesss sirr...")
            #listen for command
                with sr.Microphone() as source:
                    print("jarvis active...")
                    audio=r.listen(source)
                    command=r.recognize_google(audio)
                    processcommand(command)
        except Exception as e:
            print("error:{0}".format(e))
            
    