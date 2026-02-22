`` `
git clone --branch master --depth 1 https://github.com/aozorabunko/aozorabunko.git
```

```
conda install -c anaconda swig
sudo apt-get install mecab mecab-ipadic-utf8 libmecab-dev
pip uninstall mecab-python3
sudo find / -iname mecabrc
export MECABRC='/etc/mecabrc'
git clone --depth 1 https://github.com/neologd/mecab-ipadic-neologd.git
echo yes | mecab-ipadic-neologd/bin/install-mecab-ipadic-neologd -n -a

```
辞書登録
/etc/mecabrcの書き替えなど
https://qiita.com/shimajiroxyz/items/e488e9b28a56e908e7cb

```
!wget https://github.com/ku-nlp/jumanpp/releases/download/v2.0.0-rc3/jumanpp-2.0.0-rc3.tar.xz && \
tar xJvf jumanpp-2.0.0-rc3.tar.xz && \
rm jumanpp-2.0.0-rc3.tar.xz && \
cd jumanpp-2.0.0-rc3/ && \
mkdir bld && \
cd bld && \
cmake .. \
  -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_INSTALL_PREFIX=/usr/local && \
make && \
sudo make install
```

```
http://svn.sourceforge.jp/svnroot/slothlib/CSharp/Version1/SlothLib/NLP/Filter/StopWord/word/Japanese.txt
```

```
mkdir fonts
cd fonts
wget https://noto-website-2.storage.googleapis.com/pkgs/NotoSansCJKjp-hinted.zipunzip NotoSansCJKjp-hinted.zip
mkdir ~/.fonts
mv *.otf ~/.fonts/
fc-cache -f -v

```


```
wget "https://nlp.ist.i.kyoto-u.ac.jp/DLcounter/lime.cgi?down=https://nlp.ist.i.kyoto-u.ac.jp/nl-resource/knp/knp-4.20.tar.bz2&name=knp-4.20.tar.bz2" -O knp-4.20.tar.bz2
tar xvf knp-4.20.tar.bz2
cd knp-4.20/
./configure CFLAGS="-O3" CXXFLAGS="-O3"
make -j 16
sudo make install

```

