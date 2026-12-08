letter = '''Dear Harry <|Name|>, 
           You are selected!
           <|Date|>'''

print(letter.replace("<|Name|>", "Surya").replace("<|Date|>", "20/06/2024"))