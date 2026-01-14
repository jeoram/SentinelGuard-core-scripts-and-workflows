from transformers import AutoTokenizer, AutoModelForSequenceClassification
import torch

def test_load():
    print("Testing tokenizer loading...")
    tokenizer = AutoTokenizer.from_pretrained("microsoft/codebert-base")
    print("Tokenizer loaded successfully.")
    
    print("Testing model loading (this might take a while)...")
    model = AutoModelForSequenceClassification.from_pretrained("microsoft/codebert-base", num_labels=2, ignore_mismatched_sizes=True)
    print("Model loaded successfully.")

if __name__ == "__main__":
    test_load()
