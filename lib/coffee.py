#!/usr/bin/env python3

class Coffee:
    def __init__(self, size: str, price: int):
        self.size = size
        self.price = price
    
        valid_sizes = {"Small", "Medium", "Large"}
        if self.size not in valid_sizes:
            print("Size must be either: Small, Medium or large")

    def tip(self):
        print('This coffee is great, here’s a tip!')
        self.price += 1
