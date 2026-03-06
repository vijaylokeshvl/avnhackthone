def commit_callback(commit, metadata):
    if b'Lovable' in commit.author_name: commit.author_name = b'Zubair'; commit.author_email = b'zubair03222006@gmail.com'