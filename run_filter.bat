@echo off
git filter-repo --force --commit-callback "author_name = commit.author_name.decode('utf-8', errors='ignore')
if 'lovable' in author_name.lower():
    commit.author_name = b'Zubair'
    commit.author_email = b'zubair03222006@gmail.com'"