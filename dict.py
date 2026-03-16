Python 3.14.1 (tags/v3.14.1:57e0d17, Dec  2 2025, 14:05:07) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#dict
a={"name":"pooja","city":"vij"}
>>> print(a)
{'name': 'pooja', 'city': 'vij'}
>>> type(a)
<class 'dict'>
>>> a["name"]
'pooja'
>>> a.keys()
dict_keys(['name', 'city'])
>>> a.values()
dict_values(['pooja', 'vij'])
>>> a.items()
dict_items([('name', 'pooja'), ('city', 'vij')])
>>> #update
>>> a={"year":2026,"month":3}
>>> a.update({"date":14})
>>> a
{'year': 2026, 'month': 3, 'date': 14}
>>> a.update({"date":14},{"time":12})
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    a.update({"date":14},{"time":12})
TypeError: update expected at most 1 argument, got 2
>>> a.update({"date":14},"time":12})
... a
SyntaxError: closing parenthesis '}' does not match opening parenthesis '('
>>> a.update({"date":14},"time":12})
SyntaxError: closing parenthesis '}' does not match opening parenthesis '('
>>> a.update({"date":14},"time":12})
SyntaxError: closing parenthesis '}' does not match opening parenthesis '('
>>> a.update({"date":14},"time":12})
SyntaxError: closing parenthesis '}' does not match opening parenthesis '('
>>> a={"colour":"black","vehicle":"car"}
>>> a.setdefault("year",2026)
2026
>>> a
{'colour': 'black', 'vehicle': 'car', 'year': 2026}
>>> a{'colour': 'black', 'vehicle': 'car', 'year': 2026}{'colour': 'black', 'vehicle': 'car', 'year': 2026}
SyntaxError: invalid syntax
>>> 
