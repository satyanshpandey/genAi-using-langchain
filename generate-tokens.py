import tiktoken 

tokenizer = tiktoken.encoding_for_model(model_name="gpt-4")

text = "satyansh is billionare he has 100 billion dollor rupees"
t1 = "Satyansh"
t3 = "satyansh"


token_ids = tokenizer.encode(text)
tids1 = tokenizer.encode(t1)
tids3 = tokenizer.encode(t3)


print(token_ids)
print(tids1)    
print(tids3)    



print(tokenizer.decode(token_ids))
print(tokenizer.decode(tids1))
print(tokenizer.decode(tids3))
