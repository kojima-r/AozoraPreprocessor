import os
import numpy as np

filename="data_stat/doc_words_pos.small.txt"
out_filename="data_stat/tfidf.small.txt"

doc_list={}
for line in open(filename):
    arr=line.strip().split("\t")
    doc=arr[0]
    cnt=int(arr[1])
    word=(arr[2],arr[3])
    if doc not in doc_list:
        doc_list[doc]={}
    doc_list[doc][word]=cnt

tf={}
for doc,wc in doc_list.items():
    s=sum([c for w,c in wc.items()])
    tf[doc]={w:c/s for w,c in wc.items()}
idf={}
for doc,wc in doc_list.items():
    for w,_ in wc.items():
        if w not in idf:
            idf[w]=1
        else:
            idf[w]+=1

data=[]
for doc,wc in doc_list.items():
    data_doc=[]
    for w,c in wc.items():
        idf_val=float(np.log((len(tf)+1)/(idf[w]+1)))
        tf_val=tf[doc][w]
        tfidf=tf_val*idf_val
        arr=[doc,w[0],w[1],c,tf_val,idf_val,tfidf]
        data_doc.append((tfidf,arr))
    data.append((doc,sorted(data_doc,reverse=True)))

with open(out_filename,"w") as ofp:
    for doc,data_doc in data:
        for _,arr in data_doc[:3]:
            print(arr)
        for _,arr in data_doc:
            ofp.write("\t".join(map(str,arr)))
            ofp.write("\n")




