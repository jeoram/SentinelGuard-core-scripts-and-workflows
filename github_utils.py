from github import Github
import os

def get_pr_details(repo_name, pr_number, token):
    """
    Fetches PR details including commit messages and diffs.
    """
    g = Github(token)
    repo = g.get_repo(repo_name)
    pr = repo.get_pull(pr_number)
    
    # Get combined commit messages
    commits = pr.get_commits()
    commit_messages = "\n".join([commit.commit.message for commit in commits])
    
    # Get combined diffs
    files = pr.get_files()
    diff_content = ""
    for file in files:
        diff_content += f"File: {file.filename}\n"
        diff_content += f"Diff:\n{file.patch}\n\n"
        
    return commit_messages, diff_content

if __name__ == "__main__":
    # Example usage (will require actual token and PR info)
    REPO = os.getenv("GITHUB_REPOSITORY")
    PR_NUMBER = int(os.getenv("GITHUB_PR_NUMBER", 0))
    TOKEN = os.getenv("GITHUB_TOKEN")
    
    if REPO and PR_NUMBER and TOKEN:
        msg, diff = get_pr_details(REPO, PR_NUMBER, TOKEN)
        print(f"Messages:\n{msg}")
        print(f"Diff Length: {len(diff)}")
    else:
        print("Environment variables GITHUB_REPOSITORY, GITHUB_PR_NUMBER, or GITHUB_TOKEN missing.")
