# Simple Character-level Tokenizer for LLM Pre-training
text = "Artificial Intelligence is the future of technology."
chars = sorted(list(set(text)))
vocab_size = len(chars)

# Mapping characters to integers
stoi = { ch:i for i,ch in enumerate(chars) }
itos = { i:ch for i,ch in enumerate(chars) }
encode = lambda s: [stoi[c] for c in s] # encoder: take a string, output a list of integers

print(f"Vocab Size: {vocab_size}")
print(f"Encoded Text: {encode('AI is future')}")