import os
import sys
from github_utils import get_pr_details
from analyze import SentinelAnalyzer

def run():
    repo_name = os.getenv("GITHUB_REPOSITORY")
    pr_number_raw = os.getenv("GITHUB_PR_NUMBER")
    token = os.getenv("GITHUB_TOKEN")
    threshold = float(os.getenv("SENTINEL_THRESHOLD", 0.8))

    if not all([repo_name, pr_number_raw, token]):
        print("Missing required environment variables (GITHUB_REPOSITORY, GITHUB_PR_NUMBER, GITHUB_TOKEN).")
        sys.exit(0) # Exit gracefully if not in a PR context

    pr_number = int(pr_number_raw)
    
    print(f"Starting audit for {repo_name} PR #{pr_number}...")
    
    try:
        messages, diff = get_pr_details(repo_name, pr_number, token)
        
        analyzer = SentinelAnalyzer()
        result = analyzer.analyze(messages, diff)
        
        print("\n" + "="*30)
        print(f"Audit Result: {result['prediction']}")
        print(f"Confidence Score: {result['score']:.4f}")
        print("="*30 + "\n")
        
        if result['score'] >= threshold:
            print("❌ SECURITY ALERT: This Pull Request contains suspicious patterns.")
            # In a real scenario, you might want to use the GitHub API here to post a comment
            sys.exit(1)
        else:
            print("✅ PR Audit passed.")
            sys.exit(0)
            
    except Exception as e:
        print(f"Error during audit: {e}")
        sys.exit(1)

if __name__ == "__main__":
    run()
