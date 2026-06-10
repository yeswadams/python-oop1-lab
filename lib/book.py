#!/usr/bin/env python3

class Book:
    def __init__(self, title: str, page_count: int):
        # attributes
        self.title = title
        self.page_count = page_count 

        #Method
    def turn_page(self):
        if type(self.page_count) is int:
            print("Flipping the page...wow, you read fast!")
        else:
            print("page count must be an interger")
    
        