import MeCab
import subprocess
import pandas as pd
import re
import numpy as np
import urllib
import matplotlib.pyplot as plt
import neologdn
import unicodedata
from pyknp import Juman
from sklearn.decomposition import PCA
import json

# step1
with open("data/dataset.json") as fp:
    obj=json.load(fp)
    all_sentence=[]
    ofp=open("data/sentences_doc.txt","w")
    for k,v in obj.items():
        if "sentences" in v and "title" in v:
            title=v["title"]
            for line in v["sentences"]:
                line=neologdn.normalize(unicodedata.normalize('NFKC',line))
                ofp.write(title.strip())
                ofp.write("\t")
                ofp.write(line.strip())
                ofp.write("\n")


# step2

m = MeCab.Tagger()
word_list={}
with open("data/sentences_doc.txt") as fp:
    for line in fp:
        arr=line.split("\t")
        title = arr[0]
        words = [w.split("\t") for w in m.parse(arr[1]).split("\n")]
        if title not in word_list:
            word_list[title]=[]
        word_list[title].extend(words)

word_counter={}
for title,obj in word_list.items():
    if title not in word_counter:
        word_counter[title]={}
    for w in obj:    
        if len(w)>1:
            #ww=w[1].split(",")[6] # stem
            ww=w[0]+"\t"+w[1].split(",")[0]  # pos
            #print(w[0],ww)
            if ww not in word_counter[title]:
                word_counter[title][ww]=0
            word_counter[title][ww]+=1
ofp=open("data_stat/doc_words_pos.txt","w")
for title,obj in word_counter.items():
    dd=[(v,k) for k,v in obj.items()]
    dd.sort(reverse=True)
    for k,v in dd:
        ofp.write(title)
        ofp.write("\t")
        ofp.write(str(k))
        ofp.write("\t")
        ofp.write(v)
        ofp.write("\n")

