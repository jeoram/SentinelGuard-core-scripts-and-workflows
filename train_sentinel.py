import os
import torch
from transformers import (
    AutoTokenizer, 
    AutoModelForSequenceClassification, 
    Trainer, 
    TrainingArguments,
    DataCollatorWithPadding
)
from datasets import load_dataset
import numpy as np
from sklearn.metrics import accuracy_score, precision_recall_fscore_support

# Configuration
MODEL_NAME = "microsoft/codebert-base"
DATASET_NAME = "mrm8488/codebert-base-finetuned-detect-insecure-code" # Example dataset
OUTPUT_DIR = "./sentinel_model"

def compute_metrics(eval_pred):
    logits, labels = eval_pred
    predictions = np.argmax(logits, axis=-1)
    precision, recall, f1, _ = precision_recall_fscore_support(labels, predictions, average='binary')
    acc = accuracy_score(labels, predictions)
    return {
        'accuracy': acc,
        'f1': f1,
        'precision': precision,
        'recall': recall
    }

def train():
    print(f"Loading dataset: {DATASET_NAME}...")
    # For demonstration, we'll use a portion of the dataset
    dataset = load_dataset("json", data_files={"train": "mock_data.jsonl"}) # Fallback to mock if remote fails
    # In a real scenario, use: dataset = load_dataset(DATASET_NAME)
    
    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

    def tokenize_function(examples):
        return tokenizer(examples["text"], truncation=True, padding="max_length", max_length=512)

    tokenized_datasets = dataset.map(tokenize_function, batched=True)
    
    model = AutoModelForSequenceClassification.from_pretrained(MODEL_NAME, num_labels=2)

    training_args = TrainingArguments(
        output_dir=OUTPUT_DIR,
        learning_rate=2e-5,
        per_device_train_batch_size=8,
        per_device_eval_batch_size=8,
        num_train_epochs=3,
        weight_decay=0.01,
        evaluation_strategy="epoch",
        save_strategy="epoch",
        load_best_model_at_end=True,
    )

    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=tokenized_datasets["train"],
        eval_dataset=tokenized_datasets["train"], # Using train as eval for demo purposes
        tokenizer=tokenizer,
        compute_metrics=compute_metrics,
    )

    print("Starting training...")
    trainer.train()
    
    print(f"Saving model to {OUTPUT_DIR}...")
    trainer.save_model(OUTPUT_DIR)
    tokenizer.save_pretrained(OUTPUT_DIR)

if __name__ == "__main__":
    # Create mock data for demonstration if it doesn't exist
    if not os.path.exists("mock_data.jsonl"):
        with open("mock_data.jsonl", "w") as f:
            f.write('{"text": "def safe_func(): return 1", "label": 0}\n')
            f.write('{"text": "def vuln_func(): os.system(cmd)", "label": 1}\n')
            # Add more samples...
            for i in range(10):
                f.write('{"text": "safe code block ' + str(i) + '", "label": 0}\n')
                f.write('{"text": "malicious code block ' + str(i) + '", "label": 1}\n')

    train()
