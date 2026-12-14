from retriever import load_documents , retrieve

docuements = load_documents()

# for name, text in docuements.items():
#     print(name)
#     print(text)
#     print("-" * 50)
    
filename , content = retrieve("Weather")
print("Filename:", filename)
print()
print("Content:", content)