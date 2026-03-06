#!/usr/bin/env python3
import sys
sys.argv = ['git-filter-repo', '--force', '--commit-callback', 'pass']

import git_filter_repo

def commit_callback(commit, metadata):
    # Decode bytes to string for comparison
    author_name = commit.author_name.decode('utf-8', errors='ignore')
    
    # Check if author contains 'lovable'
    if 'lovable' in author_name.lower():
        print(f"Rewriting commit {commit.original_id}: {author_name} -> Zubair")
        commit.author_name = b"Zubair"
        commit.author_email = b"zubair03222006@gmail.com"
        
        # Also check committer
        committer_name = commit.committer_name.decode('utf-8', errors='ignore')
        if 'lovable' in committer_name.lower():
            commit.committer_name = b"Zubair"
            commit.committer_email = b"zubair03222006@gmail.com"

# Create filter and set callback
filter = git_filter_repo.RepoFilter(args=['--force'])
filter._commit_callback = commit_callback

# Run the filter
filter.run()