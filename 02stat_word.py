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
## step1
with open("data/dataset.json") as fp:
    obj=json.load(fp)
    all_sentence=[]
    ofp=open("data/sentences.txt","w")
    for k,v in obj.items():
        if "sentences" in v:
            for line in v["sentences"]:
                line=neologdn.normalize(unicodedata.normalize('NFKC',line))
                ofp.write(line.strip())
                ofp.write("\n")

## step2

m = MeCab.Tagger()
word_list=[]
word_counter={}
with open("data/sentences.txt") as fp:
    for line in fp:
        words = [w.split("\t") for w in m.parse(line).split("\n")]
        word_list.extend(words)

for w in word_list:    
    if len(w)>1:
        #ww=w[1].split(",")[6] # stem
        ww=w[0]+"\t"+w[1].split(",")[0]  # pos
        #print(w[0],ww)
        if ww not in word_counter:
            word_counter[ww]=0
        word_counter[ww]+=1
dd=[(v,k) for k,v in word_counter.items()]
dd.sort(reverse=True)
ofp=open("data_stat/words_pos.txt","w")
for k,v in dd:
    ofp.write(str(k))
    ofp.write("\t")
    ofp.write(v)
    ofp.write("\n")

