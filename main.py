from tkinter import *
import tkinter as tk
from tkinter import ttk
from deep_translator import GoogleTranslator
from tkinter import messagebox


root = tk.Tk()
root.title("Language Translator")
root.geometry("590x370")
root.resizable(False, False)

icon = tk.PhotoImage(file="Google.png")
root.iconphoto(False, icon)


def translate():
    text_to_translate = text_entry1.get("1.0", "end-1c")
    target_lang = choose_language.get()

    if text_to_translate.strip() == '':
        messagebox.showerror('Language Translator', 'Enter text to translate!')
        return

    if target_lang.strip() == '':
        messagebox.showerror('Language Translator', 'Select target language!')
        return

    text_entry2.delete("1.0", "end")
    try:
       
        translated_text = GoogleTranslator(source='auto', target=languages_dict[target_lang]).translate(text_to_translate)
        text_entry2.insert("end", translated_text)
    except Exception as e:
        messagebox.showerror("Error", f"Translation failed:\n{str(e)}")


def clear():
    text_entry1.delete("1.0", "end")
    text_entry2.delete("1.0", "end")


a = tk.StringVar()  
l = tk.StringVar()  

#languages code

languages_dict = {
'afrikaans':'af',
'albanian':'sq',
'amharic':'am',
'arabic':'ar',
'armenian':'hy',
'assamese':'as',
'aymara':'ay',
'azerbaijani':'az',
'bambara':'bm',
'basque':'eu',
'belarusian':'be',
'bengali':'bn',
'bhojpuri':'bho',
'bosnian':'bs',
'bulgarian':'bg',
'catalan':'ca',
'cebuano':'ceb',
'chichewa':'ny',
'chinese (simplified)':'zh-CN',
'chinese (traditional)':'zh-TW',
'corsican':'co',
'croatian':'hr',
'czech':'cs',
'danish':'da',
'dhivehi':'dv',
'dogri':'doi',
'dutch':'nl',
'english':'en',
'esperanto':'eo',
'estonian':'et',
'ewe':'ee',
'filipino':'tl',
'finnish':'fi',
'french':'fr',
'fritjann':'fy',
'galician':'gl',
'georgian':'ka',
'german':'de',
'greek':'el',
'guarani':'gn',
'gujarati':'gu',
'haitian creole':'ht',
'hausa':'ha',
'haʻawaiian':'haw',
'hebrew':'iw',
'hindi':'hi',
'hmong':'hmn',
'hungarian':'hu',
'icelandic':'is',
'igbo':'ig',
'ilocano':'ilo',
'indonesian':'id',
'irish':'ga',
'italian':'it',
'japanese':'ja',
'javanese':'jw',
'kannada':'kn',
'kazakh':'kk',
'khamer':'km',
'kinyarwanda':'rw',
'korean':'ko',
'kri':'kr',
'kurdish (kurmanji)':'ku',
'kurdish (sorani)':'ck',
'kyrgyz':'ky',
'lao':'lo',
'latin':'la',
'latvian':'lv',
'lingala':'ln',
'lithuanian':'lt',
'luganda':'lg',
'luxembourgish':'lb',
'macedonian':'mk',
'maithili':'mai',
'malagasy':'mg',
'malay':'ms',
'malayalam':'ml',
'maltese':'mt',
'maori':'mi',
'marathi':'mr',
'meiteilon (manipuri)':'mni-Mtei',
'mizo':'lus',
'mongolian':'mn',
'myanmar':'my',
'nepali':'ne',
'norwegian':'no',
'odia (orija)':'or',
'oreo':'om',
'pashto':'ps',
'persian':'fa',
'polish':'pl',
'portuguese':'pt',
'punjabi':'pa',
'quechua':'qu',
'romanian':'ro',
'russian':'ru',
'samoan':'sm',
'sanskrit':'sa',
'scots gaelic':'gd',
'sepedi':'nso',
'serbian':'sr',
'sesotho':'st',
'shona':'sn',
'sindhi':'sd',
'sinhala':'si',
'slovak':'sk',
'slovenian':'sl',
'somali':'so',
'spanish':'es',
'sundanese':'su',
'swahili':'sw',
'swedish':'sv',
'tajik':'tg',
'tamili':'ta',
'tatar':'tt',
'telugu':'te',
'thai':'th',
'tigrinya':'ti',
'tsonga':'ts',
'turkish':'tr',
'turkmen':'tk',
'twi':'ak',
'ukrainian':'uk',
'urdu':'ur',
'uyghur':'ug',
'uzbek':'uz',
'vietnamese':'vi',
'welsh':'cy',
'xhosa':'xh',
'yiddish':'yi',
'yoruba':'yo',
'zulu':'zu'

}

#frame
frame1 = Frame(root, width=590, height=370, relief=SOLID, borderwidth=3, bg="#F7DC6F")
frame1.place(x=0, y=0)

Label(root, text="Language Translator", font=("Helvetica", 20, "bold"), fg="black", bg="#F7DC6F").pack(pady=10)

#auto detect combobox
auto_select = ttk.Combobox(frame1, width=27, textvariable=a, state='readonly', font=('Verdana', 10, 'bold'))
auto_select['values'] = ('Auto Detect',)
auto_select.place(x=15, y=60)
auto_select.current(0)

#language combobox
choose_language = ttk.Combobox(frame1, width=27, textvariable=l, state='readonly', font=('Verdana', 10, 'bold'))
choose_language['values'] = list(languages_dict.keys())
choose_language.place(x=305, y=60)
choose_language.current(0)

#text area
text_entry1 = Text(frame1, width=20, height=7, borderwidth=2, relief=SOLID, font=('Verdana', 15))
text_entry1.place(x=10, y=100)

text_entry2 = Text(frame1, width=20, height=7, borderwidth=2, relief=SOLID, font=('Verdana', 15))
text_entry2.place(x=300, y=100)

#buttons
btn1 = Button(frame1, text="Translate", command=translate, relief=SOLID, borderwidth=1,
              font=('Verdana', 10, 'bold'), bg='#248AA2', fg="white", cursor="hand2")
btn1.place(x=185, y=300)

btn2 = Button(frame1, text="Clear", command=clear, relief=SOLID, borderwidth=1,
              font=('Verdana', 10, 'bold'), bg='#248AA2', fg="white", cursor="hand2")
btn2.place(x=300, y=300)


root.mainloop()
