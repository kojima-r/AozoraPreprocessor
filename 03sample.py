import os
import numpy as np

filename="data_stat/doc_words_pos.txt"
out_filename="data_stat/doc_words_pos.small.txt"
N=100

doc_set=set()
for line in open(filename):
    arr=line.strip().split("\t")
    doc_set.add(arr[0])
doc_list=sorted(doc_set)

print(len(doc_list))
idx=np.arange(0,len(doc_list))
np.random.seed(0)
np.random.shuffle(idx)
sampled_idx=idx[:N]
print(sampled_idx)
a=[doc_list[i] for i in sampled_idx]
print(a)


with open(out_filename,"w") as ofp:
    for line in open(filename):
        arr=line.strip().split("\t")
        if arr[0] in a:
            ofp.write(line)

