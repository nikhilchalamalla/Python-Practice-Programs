letter = '''Dear <|Name|>,
 You are selected!
  <|Date|> '''

print(letter.replace("<|Name|>", "Nikhil").replace("<|Date|>", "30 August 2025"))