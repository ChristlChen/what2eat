from urllib.request import u
html = urlopen('http://pythonscraping.com/pages/page1.html')
#print(html.read())

from bs4 import BeautifulSoup
bs = BeautifulSoup(html.read(), 'html.parser')
print(bs.h1)
print(bs.html)

from urllib.request import urlopen
from urllib.error import HTTPError
from bs4 import BeautifulSoup

def getTitle(url):
    try:
        html = urlopen(url)
    except HTTPError as e:
        return None
    try:
        bs = BeautifulSoup(html.read(), 'html.parser')
        title = bs.body.h1
    except AttributeError as e:
        return None
    return title

title = getTitle('http://www.pythonscraping.com/pages/page1.html')
if title == None:
    print('Title could not be found')
else:
    print(title)

    
