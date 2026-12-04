from max import esp,AI,SDcard
import os,sys,gc

"You can also use gemini but i don't recommend it"
W, H = 640, 480
api_chatbot = "YOUR_GROQ_API"
url_chatbot = "https://api.groq.com/openai/v1/chat/completions"
model_vision = "qwen/qwen3.8-27b"
model_chatbot = "openai/gpt-oss-120b"
api_search = "YOUR_SERPER_DEV_API"
url_search = "https://google.serper.dev/search"
api_weather = "YOUR_OPEN_WEATHER_API"
lon = xx.xxx
lat = xx.xxx
lang = "eng"
url_forcast = f"https://api.openweathermap.org/data/2.5/forecast?lat={lat}&lon={lon}&units=metric&lang={lang}&appid={api_weather}"
url_weather = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&units=metric&lang={lang}&appid={api_weather}"
intro = '''Introduction:-
I am a small AI chatbot running on an ESP microcontroller.
Built for edge computing, I provide light, fast responses.
Don't use emoji #^$$%*&';etc
Don't use blank lines and always write in paragraph even points also write secong point...
and remember every thing using chat
Operating with low power and high efficiency!\n'''
chat = "TEST.txt"

if not SDcard.avaliable():
  esp.rgb(255,0,0)
  sys.exit()
esp.wifi("iot","ARNAVtab")
esp.set_time()
if not chat in os.listdir("/sd/Chat"):
  SDcard.create_chat(chat,intro)
content_chatbot = SDcard.read_chat(chat)
print(content_chatbot)
message = [
  {"role":"system","content":'''Introduction:-
I am a small AI chatbot running on an ESP microcontroller.
Built for edge computing, I provide light, fast responses.
Don't use emoji #^$$%*&';etc
Don't use blank lines and always write in paragraph even points also write secong point...
and remember every thing using chat
Operating with low power and high efficiency!\n'''},
]
data = '''user:describe my background/environment
ai:image
user:solve this eqvation
ai:image
user:solve 2+2..
ai:general
user:whats up?
ai:general
user:what is date
ai:date
user:what is time
ai:time
user:what si weekday
ai:weekday
user:who is elon mask
ai:realtime
user:tell me stock of tata moters
ai:realtime
user:tell me temp
ai:temp
user:tell me humidity
ai:humidity
user:tell me rain poss
ai:rain
user:tell me next days rain poss
ai:rain(5)'''

while True:
  content_chatbot = SDcard.read_chat(chat)
  q  = input("Enter you question: ")
  query = AI.query(q,api_chatbot,url_chatbot,data,model_vision)
  print(query)
  if query == "image":
    gc.collect()
    message.append(  {"role":"user","content":q},)
    esp.rgb(255,255,255)
    img = esp.camera_capture(W, H, 90,hflip=True,rotate=180)
    esp.rgb(0,0,0)
    reply = AI.vision(api_chatbot,url_chatbot,model_vision,img,q,content_chatbot)
    print(reply)
    gc.collect()
    message.append(  {"role":"assistant","content":reply},)
    SDcard.save_chat(chat,q,reply)
  if query == "realtime":
    try:
      search = AI.search(q,api_search,url_search,99)
      gc.collect()
      message.append({"role":"user","content":f'take raw data from {search} and tell me about it in small paragraph and do not mation about raw data just say acording my serach'},)
      reply = AI.chatbot(api_chatbot,url_chatbot,model_chatbot,message)
      print(reply)
      gc.collect()
      message.append({"role":"assistant","content":reply},)
      SDcard.save_chat(chat,q,reply)
    except:
      print("retry")
      search = AI.search(q,api_search,url_search,99)
      gc.collect()
      message.append({"role":"user","content":f'take raw data from {search} and tell me about it in small paragraph and do not mation about raw data just say acording my serach'},)
      reply = AI.chatbot(api_chatbot,url_chatbot,model_chatbot,message)
      print(reply)
      gc.collect()
      message.append(  {"role":"assistant","content":reply},)
      SDcard.save_chat(chat,q,reply)
  if query == "temp":
    w = AI.weather(api_weather,url_weather,lat,lon,lang)
    print(w[1])
  if query == "humidity":
    w = AI.weather(api_weather,url_weather,lat,lon,lang)
    print(w[3])
  if query == "rain":
    f_w = AI.future_weather(api_weather,url_forcast,lat,lon,lang)
    reply = AI.chatbot(api_chatbot,url_chatbot,model_chatbot,[{"role":"system","content":"you have to answer like this no nor po... of rain or how much and the five data is in formate:[description, pop, temp, feels_like, humidity, wind_speed, visibility]0-7 mean one and tell only about of first day"},{"user":"role","content":f_w},])
  if query == "time":
    t = esp.time()
    print(f"{t[0]}:{t[1]} {t[2]}")
  if query == "date":
    d = esp.date()
    print(f"{d[0]} {d[1]} {d[2]}")
  if query == "weekday":
    weekday = esp.weekday()
    print(weekday)
  if query == "general":
    gc.collect()
    message.append(  {"role":"user","content":q},)
    reply = AI.chatbot(api_chatbot,url_chatbot,model_chatbot,message)
    if "Key" in str(reply):
      gc.mem_free()
      message.append( {"role":"assistant","content":"Internet problem plz try again"},)
      print("ERROR:",reply)
      message.pop(1)
    elif str(reply) in "rate_limit_exceeded":
      api_chatbot = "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"
      print("Plz try again")
    else:
      gc.mem_free()
      message.append( {"role":"assistant","content":reply},) 
      print(reply)
    SDcard.save_chat(chat,q,reply)
    