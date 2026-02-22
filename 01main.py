from bs4 import BeautifulSoup
import sys
import glob

dataset={}
#path_to_html=sys.argv[1]
#path_to_html='aozorabunko/cards/000879/files/127_15260.html'
for path_to_html in glob.glob('aozorabunko/cards/**/files/*.html'):
    print(path_to_html)
    with open(path_to_html, 'rb') as html:
      soup = BeautifulSoup(html, 'lxml')

    data={}
    title = soup.find(class_='title')
    if title:
        print(title)
        title=title.text.strip()
        data["title"]=title
    author = soup.find(class_='author')
    if author:
        print(author)
        author=author.text.strip()
        data["author"]=author
    translator = soup.find(class_='translator')
    if translator:
        print(translator)
        translator=translator.text.strip()
        data["translator"]=translator
    main_text = soup.find("div", class_='main_text')
    if main_text:
        #ルビが振ってあるのを削除
        for yomigana in main_text.find_all(["rp","h4","rt"]):
          yomigana.decompose()
        sentences = [line.strip() for line in main_text.text.strip().splitlines()]

        data["sentences"]=sentences
        #print(sentences)
    dataset[path_to_html]=data
import json

fp=open("data/dataset.json","w")
json.dump(dataset,fp,ensure_ascii=False)


