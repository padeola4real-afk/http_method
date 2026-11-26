## dir()
* This list all the method and attributes available for that specifed object e.g
* book = []
* print(dir(book))... This will list all the available method and attributes associated to defined book

## callable()
* This return boolean True if it's a method that can be with () and False if it's not e.g
* book = []
* def add_num(a b):
* print(callable(book)) return False and print(callable(add_num)) return True.

## Signature from inspect
* This return/print what parameter a function receive/can receive e.g
* print(signature(add_num)) return (a, b)