import os
import sys
import argparse

# Configuration
# For a real implementation, you would use a model fine-tuned for malicious commit detection.
# For demonstration, we'll use a very small model (TinyBERT) to ensure it loads in this environment.
# On production/better hardware, use "microsoft/codebert-base".
MODEL_NAME = "google/bert_uncased_L-2_H-128_A-2" 

class SentinelAnalyzer:
    def __init__(self, model_path=MODEL_NAME):
        self.nlp_enabled = False
        print(f"Initializing SentinelAnalyzer...")
        
        if os.getenv("SENTINEL_NO_NLP") == "1":
            print("NLP disabled via environment variable. Using heuristic mode.")
            return

        try:
            import torch
            from transformers import AutoTokenizer, AutoModelForSequenceClassification
            print(f"Loading NLP model: {model_path}...")
            self.tokenizer = AutoTokenizer.from_pretrained(model_path, local_files_only=False)
            self.model = AutoModelForSequenceClassification.from_pretrained(model_path, num_labels=2, ignore_mismatched_sizes=True)
            self.model.eval()
            self.nlp_enabled = True
            print("NLP Model loaded successfully.")
        except Exception as e:
            print(f"Warning: NLP model could not be loaded ({e}). Falling back to heuristic-based analysis.")

    def heuristic_analyze(self, commit_message, diff_content):
        """
        Fallback analysis using security heuristics.
        """
        suspicious_keywords = ["backdoor", "malicious", "exploit", "socket", "eval(", "exec(", "base64.b64decode"]
        score = 0.0
        
        # Check message
        if any(kw in commit_message.lower() for kw in suspicious_keywords):
            score += 0.5
            
        # Check diff for common obfuscation patterns
        if "base64" in diff_content.lower() or "hex" in diff_content.lower():
            score += 0.4
        
        if "socket." in diff_content.lower() and ("connect(" in diff_content.lower() or "bind(" in diff_content.lower()):
            score += 0.6
            
        return min(score, 1.0)

    def analyze(self, commit_message, diff_content):
        if self.nlp_enabled:
            import torch
            input_text = f"Message: {commit_message}\nDiff: {diff_content}"
            inputs = self.tokenizer(input_text, return_tensors="pt", truncation=True, max_length=512)
            with torch.no_grad():
                outputs = self.model(**inputs)
                probabilities = torch.softmax(outputs.logits, dim=1)
                score = probabilities[0][1].item()
        else:
            score = self.heuristic_analyze(commit_message, diff_content)

        return {
            "prediction": "Suspicious" if score >= 0.8 else "Safe",
            "score": score,
            "method": "NLP" if self.nlp_enabled else "Heuristic"
        }

def main():
    parser = argparse.ArgumentParser(description="SentinelGuard - Malicious Commit Analyzer")
    parser.add_argument("--message", type=str, required=True, help="Commit message")
    parser.add_argument("--diff", type=str, required=True, help="Commit diff content")
    parser.add_argument("--threshold", type=float, default=0.8, help="Suspicion threshold (0-1)")
    
    args = parser.parse_args()
    
    analyzer = SentinelAnalyzer()
    result = analyzer.analyze(args.message, args.diff)
    
    print("-" * 30)
    print(f"Analysis Results:")
    print(f"Prediction: {result['prediction']}")
    print(f"Suspicion Score: {result['score']:.4f}")
    print("-" * 30)
    
    if result['score'] >= args.threshold:
        print("ALERT: Suspicious change detected!")
        sys.exit(1) # Exit with error code for CI/CD
    else:
        print("Change appears safe.")
        sys.exit(0)

if __name__ == "__main__":
    main()
